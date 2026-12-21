import { GoogleGenAI, Modality, ThinkingLevel, type FunctionDeclaration } from '@google/genai';
import { arrayBufferToBase64 } from './oneLinerAi';
import { DEFAULT_LIVE_MODEL } from './storage';

export type VoiceStatus = 'idle' | 'connecting' | 'listening' | 'speaking' | 'error';

export interface LiveVoiceCallbacks {
  onStatusChange: (status: VoiceStatus, msg?: string) => void;
  onMicLevel: (rms: number) => void;
  /** What was said in this turn so far. */
  onUserTranscript: (text: string) => void;
  onModelTranscript: (text: string) => void;
  onTurnEnd: () => void;
  /** Runs one tool and returns what Gemini should know. Never throws. */
  runTool: (name: string, args: Record<string, unknown>) => Promise<Record<string, unknown>>;
}

function base64ToInt16(base64: string): Int16Array {
  const binary = atob(base64);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) {
    bytes[i] = binary.charCodeAt(i);
  }
  return new Int16Array(bytes.buffer);
}

export class GeminiLiveVoiceClient {
  private session: Awaited<ReturnType<GoogleGenAI['live']['connect']>> | null = null;
  private inputCtx: AudioContext | null = null;
  private outputCtx: AudioContext | null = null;
  private stream: MediaStream | null = null;
  private workletNode: AudioWorkletNode | null = null;
  private scriptNode: ScriptProcessorNode | null = null;
  private nextPlayTime = 0;
  private activeSources: AudioBufferSourceNode[] = [];
  private isMuted = false;
  private stopped = false;

  async start(params: {
    apiKey: string;
    liveModel: string;
    voiceName: string;
    systemInstruction: string;
    tools: FunctionDeclaration[];
    /** Said for the student right after connecting, so that the call starts with a task. */
    opening?: string;
    callbacks: LiveVoiceCallbacks;
  }) {
    const { apiKey, liveModel, voiceName, systemInstruction, tools, opening, callbacks } = params;

    this.stopped = false;
    callbacks.onStatusChange('connecting', 'Connecting');

    // Request microphone access first
    try {
      this.stream = await navigator.mediaDevices.getUserMedia({
        audio: {
          echoCancellation: true,
          noiseSuppression: true,
          autoGainControl: true,
        },
      });
    } catch {
      callbacks.onStatusChange('error', 'The microphone is blocked. Allow it for this site in the browser, then try again.');
      return;
    }
    if (this.stopped) return this.stop(); // ended while the browser was asking for the microphone

    const ai = new GoogleGenAI({
      apiKey,
      httpOptions: { apiVersion: 'v1beta' },
    });

    this.outputCtx = new AudioContext({ sampleRate: 24000 });
    this.nextPlayTime = this.outputCtx.currentTime;

    const modelToUse = liveModel || DEFAULT_LIVE_MODEL;
    const supportsThinkingLevel =
      modelToUse.toLowerCase().startsWith('gemini-4') ||
      modelToUse.toLowerCase().startsWith('gemini-3');
    let currentModelText = '';
    let currentUserText = '';

    try {
      this.session = await ai.live.connect({
        model: modelToUse,
        config: {
          responseModalities: [Modality.AUDIO],
          speechConfig: {
            voiceConfig: {
              prebuiltVoiceConfig: { voiceName: voiceName || 'Kore' },
            },
          },
          ...(supportsThinkingLevel
            ? { thinkingConfig: { thinkingLevel: ThinkingLevel.LOW } }
            : {}),
          inputAudioTranscription: {},
          outputAudioTranscription: {},
          systemInstruction: { parts: [{ text: systemInstruction }] },
          tools: [{ functionDeclarations: tools }],
          // Without this Google ends a voice call after 15 minutes.
          contextWindowCompression: { slidingWindow: {} },
        },
        callbacks: {
          onopen: () => {
            if (this.stopped) return;
            callbacks.onStatusChange('listening', 'Listening');
          },
          onmessage: async (message: unknown) => {
            if (this.stopped) return;
            const msg = message as {
              serverContent?: {
                interrupted?: boolean;
                turnComplete?: boolean;
                inputTranscription?: { text?: string };
                outputTranscription?: { text?: string };
                modelTurn?: {
                  parts?: Array<{
                    inlineData?: { data?: string; mimeType?: string };
                    text?: string;
                  }>;
                };
              };
              toolCall?: {
                functionCalls?: Array<{
                  id?: string;
                  name?: string;
                  args?: Record<string, unknown>;
                }>;
              };
            };

            const sc = msg.serverContent;
            if (sc?.interrupted) {
              this.clearPlaybackQueue();
              currentUserText = '';
              currentModelText = '';
              callbacks.onTurnEnd();
              callbacks.onStatusChange('listening', 'Listening');
            }

            if (sc?.inputTranscription?.text) {
              currentUserText += sc.inputTranscription.text;
              callbacks.onUserTranscript(currentUserText.trim());
            }
            if (sc?.outputTranscription?.text) {
              currentModelText += sc.outputTranscription.text;
              callbacks.onModelTranscript(currentModelText.trim());
            }

            if (sc?.modelTurn?.parts) {
              for (const part of sc.modelTurn.parts) {
                if (part.inlineData?.data) {
                  callbacks.onStatusChange('speaking', 'Speaking');
                  this.enqueueAudio(part.inlineData.data);
                }
              }
            }

            if (sc?.turnComplete) {
              currentUserText = '';
              currentModelText = '';
              callbacks.onTurnEnd();
              callbacks.onStatusChange('listening', 'Listening');
            }

            if (msg.toolCall?.functionCalls?.length) {
              // One after the other: a later call may build on what an earlier one changed.
              const functionResponses = [];
              for (const { id, name = '', args = {} } of msg.toolCall.functionCalls) {
                functionResponses.push({ id, name, response: await callbacks.runTool(name, args) });
              }
              this.session?.sendToolResponse({ functionResponses });
            }
          },
          onerror: (ev: unknown) => {
            if (this.stopped) return;
            const errMsg =
              ev && typeof ev === 'object' && 'message' in ev
                ? String((ev as { message: string }).message)
                : 'The voice call was cut off. Check the internet connection, or the key and voice model in Settings.';
            this.stop();
            callbacks.onStatusChange('error', errMsg);
          },
          onclose: (ev: CloseEvent) => {
            if (this.stopped) return;
            this.stop();
            // Google gives its reason here, for example a wrong key, an unknown model or a used-up limit.
            if (ev.reason) callbacks.onStatusChange('error', `The voice call was cut off. Google says: ${ev.reason}`);
            else callbacks.onStatusChange('idle', 'The call has ended');
          },
        },
      });

      if (this.stopped) return this.stop(); // ended while connecting

      // Start mic capture pipeline
      await this.startMicCapture(callbacks);

      if (opening) this.sendTextTurn(opening);
    } catch (err) {
      this.stop();
      callbacks.onStatusChange(
        'error',
        err instanceof Error
          ? err.message
          : 'The voice call could not start. Check the voice model in Settings.'
      );
    }
  }

  private async startMicCapture(callbacks: LiveVoiceCallbacks) {
    if (!this.stream) return;
    this.inputCtx = new AudioContext();
    const source = this.inputCtx.createMediaStreamSource(this.stream);

    try {
      await this.inputCtx.audioWorklet.addModule('./audio-processor.js');
      this.workletNode = new AudioWorkletNode(this.inputCtx, 'pcm-capture-processor');
      this.workletNode.port.onmessage = (event) => {
        if (this.stopped || this.isMuted || !this.session) return;
        const { pcm16, rms } = event.data as { pcm16: ArrayBuffer; rms: number };
        callbacks.onMicLevel(rms);
        const b64 = arrayBufferToBase64(pcm16);
        this.session.sendRealtimeInput({
          audio: {
            data: b64,
            mimeType: 'audio/pcm;rate=16000',
          },
        });
      };
      source.connect(this.workletNode);
      this.workletNode.connect(this.inputCtx.destination);
    } catch {
      // Fallback to ScriptProcessorNode if AudioWorklet unavailable
      const sr = this.inputCtx.sampleRate;
      const ratio = sr / 16000;
      this.scriptNode = this.inputCtx.createScriptProcessor(4096, 1, 1);
      this.scriptNode.onaudioprocess = (ev) => {
        if (this.stopped || this.isMuted || !this.session) return;
        const input = ev.inputBuffer.getChannelData(0);
        let sum = 0;
        for (let i = 0; i < input.length; i++) sum += input[i] * input[i];
        callbacks.onMicLevel(Math.sqrt(sum / input.length));
        const outLen = Math.floor(input.length / ratio);
        const pcm16 = new Int16Array(outLen);
        for (let i = 0; i < outLen; i++) {
          const s = Math.max(-1, Math.min(1, input[Math.floor(i * ratio)] || 0));
          pcm16[i] = s < 0 ? s * 0x8000 : s * 0x7fff;
        }
        this.session.sendRealtimeInput({
          audio: {
            data: arrayBufferToBase64(pcm16.buffer),
            mimeType: 'audio/pcm;rate=16000',
          },
        });
      };
      source.connect(this.scriptNode);
      this.scriptNode.connect(this.inputCtx.destination);
    }
  }

  private enqueueAudio(base64Pcm: string) {
    if (!this.outputCtx) return;
    if (this.outputCtx.state === 'suspended') {
      this.outputCtx.resume();
    }
    const int16 = base64ToInt16(base64Pcm);
    const float32 = new Float32Array(int16.length);
    for (let i = 0; i < int16.length; i++) {
      float32[i] = int16[i] / 32768;
    }
    const audioBuffer = this.outputCtx.createBuffer(1, float32.length, 24000);
    audioBuffer.getChannelData(0).set(float32);

    const src = this.outputCtx.createBufferSource();
    src.buffer = audioBuffer;
    src.connect(this.outputCtx.destination);

    const now = this.outputCtx.currentTime;
    const startAt = Math.max(now + 0.02, this.nextPlayTime);
    src.start(startAt);
    this.nextPlayTime = startAt + audioBuffer.duration;
    this.activeSources.push(src);
    src.onended = () => {
      this.activeSources = this.activeSources.filter((s) => s !== src);
    };
  }

  private clearPlaybackQueue() {
    for (const s of this.activeSources) {
      try {
        s.stop();
      } catch {
        // ignore
      }
    }
    this.activeSources = [];
    if (this.outputCtx) {
      this.nextPlayTime = this.outputCtx.currentTime;
    }
  }

  setMuted(muted: boolean) {
    this.isMuted = muted;
  }

  sendTextTurn(text: string) {
    if (!this.session) return;
    this.session.sendClientContent({
      turns: [{ role: 'user', parts: [{ text }] }],
      turnComplete: true,
    });
  }

  stop() {
    this.stopped = true;
    this.clearPlaybackQueue();
    try {
      this.session?.close();
    } catch {
      // ignore
    }
    this.session = null;
    try {
      this.workletNode?.disconnect();
      this.scriptNode?.disconnect();
      this.inputCtx?.close();
      this.outputCtx?.close();
    } catch {
      // ignore
    }
    this.stream?.getTracks().forEach((t) => t.stop());
    this.stream = null;
    this.workletNode = null;
    this.scriptNode = null;
    this.inputCtx = null;
    this.outputCtx = null;
  }
}
