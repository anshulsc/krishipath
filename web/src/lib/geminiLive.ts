import { type GoogleGenAI, Modality, type FunctionDeclaration } from '@google/genai';
import { withKey } from './geminiKeys';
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

const MICROPHONE_ERRORS: Record<string, string> = {
  NotAllowedError: 'The microphone is blocked. Allow it for this site in the browser, then try again.',
  NotFoundError: 'No microphone was found on this device.',
  NotReadableError: 'Another app is using the microphone. Close it, then try again.',
  TypeError: 'The browser only allows the microphone on a secure (https) address.',
};

const within = <T>(seconds: number, work: Promise<T>, otherwise: string) =>
  Promise.race([work, new Promise<never>((_, fail) => setTimeout(() => fail(new Error(otherwise)), seconds * 1000))]);

/** One call. Make it inside the tap that starts it: phones keep the sound off in an AudioContext made later. */
export class GeminiLiveVoiceClient {
  private session: Awaited<ReturnType<GoogleGenAI['live']['connect']>> | null = null;
  private inputCtx: AudioContext | null = null;
  private outputCtx: AudioContext | null = new AudioContext({ sampleRate: 24000 });
  private stream: MediaStream | null = null;
  private workletNode: AudioWorkletNode | null = null;
  private scriptNode: ScriptProcessorNode | null = null;
  private nextPlayTime = 0;
  private activeSources: AudioBufferSourceNode[] = [];
  private muted = false;
  private stopped = false;

  async start(params: {
    liveModel: string;
    voiceName: string;
    systemInstruction: string;
    tools: FunctionDeclaration[];
    /** Said for the student right after connecting, so that the assistant speaks first. */
    opening: string;
    callbacks: LiveVoiceCallbacks;
  }) {
    const { liveModel, voiceName, systemInstruction, tools, opening, callbacks } = params;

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
    } catch (e) {
      if (this.stopped) return;
      this.stop();
      const { name, message } = e as Error;
      callbacks.onStatusChange('error', MICROPHONE_ERRORS[name] ?? message);
      return;
    }
    if (this.stopped) return this.stop(); // ended while the browser was asking for the microphone
    this.setMuted(this.muted);

    let currentModelText = '';
    let currentUserText = '';
    const cancelled = new Set<string | undefined>();

    const model = liveModel || DEFAULT_LIVE_MODEL;
    const connect = (ai: GoogleGenAI, refused: (e: unknown) => void) => new Promise<void>((connected, failed) => {
      let talking = false;
      let setupDone = () => {};
      const ready = new Promise<void>((resolve) => (setupDone = resolve));
      ai.live.connect({
        model,
        config: {
          responseModalities: [Modality.AUDIO],
          speechConfig: {
            voiceConfig: {
              prebuiltVoiceConfig: { voiceName: voiceName || 'Kore' },
            },
          },
          // No thinkingConfig: the default is the fastest, and not every voice model accepts one.
          inputAudioTranscription: {},
          outputAudioTranscription: {},
          systemInstruction: { parts: [{ text: systemInstruction }] },
          tools: [{ functionDeclarations: tools }],
          // Without this Google ends a voice call after 15 minutes.
          contextWindowCompression: { slidingWindow: {} },
        },
        callbacks: {
          onmessage: async (message: unknown) => {
            if (this.stopped) return;
            const msg = message as {
              setupComplete?: object;
              toolCallCancellation?: { ids?: string[] };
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

            if (msg.setupComplete) {
              talking = true;
              setupDone();
            }
            for (const id of msg.toolCallCancellation?.ids ?? []) cancelled.add(id);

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
                if (cancelled.has(id)) continue; // the student spoke in between
                functionResponses.push({ id, name, response: await callbacks.runTool(name, args) });
              }
              const wanted = functionResponses.filter((r) => !cancelled.has(r.id));
              if (wanted.length) this.session?.sendToolResponse({ functionResponses: wanted });
            }
          },
          // A lost connection comes here as well, so there is no need for onerror.
          onclose: (ev: CloseEvent) => {
            if (this.stopped) return;
            // Google gives its reason here, for example a wrong key, an unknown model or a used-up limit.
            const why = ev.reason
              ? `Google says: ${ev.reason}`
              : ev.code === 1006
                ? 'The connection was lost. Check the internet, then call again.'
                : `Google gave no reason (code ${ev.code}). Call again, or choose another voice model in Settings.`;
            const cut = new Error(`The voice call was cut off. ${why}`);
            if (!talking) return failed(cut); // another key may work
            refused(cut);
            this.stop();
            callbacks.onStatusChange('error', cut.message);
          },
        },
      }).then((session) => {
        this.session = session;
        if (this.stopped) session.close(); // ended while connecting
        return ready; // Google wants nothing sent before this
      }).then(connected, failed);
    });
    try {
      const silent = 'Google did not answer the call. Check the internet, or choose another voice model in Settings.';
      await withKey(model, 'voice', (ai, refused) => within(20, connect(ai, refused), silent));
      if (this.stopped) return;

      await this.startMicCapture(callbacks);
      const sound = Promise.all([this.inputCtx!.resume(), this.outputCtx!.resume()]);
      await within(3, sound, 'The browser keeps the sound off. Tap the call button once more.');
      if (this.stopped) return;

      callbacks.onStatusChange('listening', 'Listening');
      this.sendTextTurn(opening);
    } catch (err) {
      if (this.stopped) return;
      this.stop();
      callbacks.onStatusChange('error', (err as Error).message);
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
        if (this.stopped || !this.session) return;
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
        if (this.stopped || !this.session) return;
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
    if (this.outputCtx.state !== 'running') {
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

  /** A muted microphone sends silence. Google ends a call in which nothing arrives for two minutes. */
  setMuted(muted: boolean) {
    this.muted = muted;
    this.stream?.getAudioTracks().forEach((track) => (track.enabled = !muted));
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
