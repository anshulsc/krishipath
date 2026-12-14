import { GoogleGenAI, Modality, ThinkingLevel, Type, type FunctionDeclaration } from '@google/genai';
import type { SearchDoc, UserSettings } from '../types';
import { loadChapter } from './data';
import { runLiveWebSearch, type WebSourceRef } from './gemini';
import { searchCorpus } from './search';
import { DEFAULT_LIVE_MODEL } from './storage';

export type VoicePreset = 'explain' | 'viva' | 'doubt' | 'briefing';

export interface LiveVoiceCallbacks {
  onStatusChange: (status: 'idle' | 'connecting' | 'listening' | 'speaking' | 'error', msg?: string) => void;
  onMicLevel: (rms: number) => void;
  onUserTranscript: (text: string, isFinal?: boolean) => void;
  onModelTranscript: (text: string, isFinal?: boolean) => void;
  onToolActivity: (label: string | null) => void;
  onWebSources: (sources: WebSourceRef[], query: string) => void;
  onNavigate: (leafId: string, figureNum?: string) => void;
  onSaveNote?: (question: string, answer: string, leafId?: string) => void;
}

function arrayBufferToBase64(buffer: ArrayBuffer): string {
  const bytes = new Uint8Array(buffer);
  let binary = '';
  const chunkSize = 0x8000;
  for (let i = 0; i < bytes.length; i += chunkSize) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunkSize));
  }
  return btoa(binary);
}

function base64ToInt16(base64: string): Int16Array {
  const binary = atob(base64);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) {
    bytes[i] = binary.charCodeAt(i);
  }
  return new Int16Array(bytes.buffer);
}

const LIVE_TOOLS: FunctionDeclaration[] = [
  {
    name: 'search_study_material',
    description:
      'Search the verified ICAR T-3/T-4 2026 study books (24 chapters, 317 study lessons — complete SSC-pattern accessible syllabus covering GK science/world geography/battles/viceroys/12 schedules/computers/census, English grammar/tenses/articles/voice/narration/idioms/one-word/homonyms, Quant arithmetic/geometry/mensuration/trigonometry/ages/trains/pipes/HCF-LCM/DI, General Agriculture schemes/revolutions/seed rates, all 20 Mains units with topper compendia, glossary, formulas, 2016 PYQs, 2026 PIB current affairs). Always call this when the student asks about any syllabus topic.',
    parameters: {
      type: Type.OBJECT,
      properties: {
        query: { type: Type.STRING, description: 'Search query in English or Hindi' },
        unit_id: { type: Type.STRING, description: 'Optional unit ID like P01..P04 or U01..U20' },
      },
      required: ['query'],
    },
  },
  {
    name: 'get_leaf_content',
    description:
      'Read the full verified study notes of a specific syllabus leaf (e.g., U05.T02.S01) to teach or quiz the student accurately.',
    parameters: {
      type: Type.OBJECT,
      properties: {
        leaf_id: { type: Type.STRING, description: 'Exact leaf ID like P04.T01.S01 or U05.T02.S01' },
      },
      required: ['leaf_id'],
    },
  },
  {
    name: 'search_latest_web',
    description:
      'Search Google live for the latest 2026/2027 current affairs, MSP rates, government schemes, Union Budget, ICAR updates, or exam notifications.',
    parameters: {
      type: Type.OBJECT,
      properties: {
        query: { type: Type.STRING, description: 'Specific factual search query' },
      },
      required: ['query'],
    },
  },
  {
    name: 'get_user_weak_spots',
    description:
      'Retrieve the student’s flagged weak syllabus leaves and recent wrong MCQ topics so you can personalize verbal quizzes and revision.',
    parameters: {
      type: Type.OBJECT,
      properties: {},
    },
  },
  {
    name: 'navigate_or_highlight',
    description:
      'Navigate screen to a syllabus leaf or open a diagram figure.',
    parameters: {
      type: Type.OBJECT,
      properties: {
        leaf_id: { type: Type.STRING, description: 'Leaf ID (e.g. U05.T01.S02)' },
        figure_num: { type: Type.STRING, description: 'Optional figure number (e.g. 5.6)' },
      },
      required: ['leaf_id'],
    },
  },
  {
    name: 'save_study_note',
    description:
      'Save a concise Q&A study note to the student’s notebook whenever they ask to save, bookmark, or note down an explanation.',
    parameters: {
      type: Type.OBJECT,
      properties: {
        question: { type: Type.STRING, description: 'Short topic or question asked by the student' },
        answer: { type: Type.STRING, description: 'Concise exam-ready study note to save' },
        leaf_id: { type: Type.STRING, description: 'Optional leaf ID to attach the note to' },
      },
      required: ['question', 'answer'],
    },
  },
];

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
    chatModel: string;
    voiceName: string;
    tutorLang: UserSettings['tutorLang'];
    preset: VoicePreset;
    searchIndex: SearchDoc[];
    activeContext?: {
      unitId?: string;
      chapterTitle?: string;
      leafId?: string;
      sectionNum?: string;
      leafTitle?: string;
      leafExcerpt?: string;
    };
    weakTopics: string[];
    callbacks: LiveVoiceCallbacks;
  }) {
    const {
      apiKey,
      liveModel,
      chatModel,
      voiceName,
      tutorLang,
      preset,
      searchIndex,
      activeContext,
      weakTopics,
      callbacks,
    } = params;

    this.stopped = false;
    callbacks.onStatusChange('connecting', 'Connecting to Gemini Live Voice…');

    const langRule =
      tutorLang === 'hindi'
        ? 'Speak primarily in clear Hindi with English scientific terms where needed.'
        : tutorLang === 'hinglish'
          ? 'Speak in natural, warm Indian Hinglish (English + Hindi concepts) like an encouraging ICAR professor.'
          : 'Speak in clear, natural English with Hindi agricultural terms when helpful.';

    const presetGuide: Record<VoicePreset, string> = {
      explain: `MODE: Professor Walkthrough. Start immediately by warmly explaining the student's current syllabus section (${activeContext?.leafTitle || 'the selected topic'}) clearly in 3-4 bite-sized points, highlight the #1 exam trap, and ask if they want a quick oral check.`,
      viva: `MODE: Oral Viva Rapid Quiz. Start immediately by asking ONE crisp ICAR-level question aloud (from ${activeContext?.leafTitle || 'their current chapter or weak topics'}). Wait for their spoken answer, then evaluate it, explain any trap briefly, and ask the next question!`,
      doubt: `MODE: Hands-Free Doubt Solver. Greet briefly in one sentence and invite their question. Use search_study_material for syllabus questions and search_latest_web for latest 2026/2027 facts.`,
      briefing: `MODE: 5-Minute Current Affairs Briefing. Use search_latest_web immediately to fetch the latest Indian agriculture, ICAR, MSP/schemes, and national GK updates, then deliver a crisp, structured spoken exam briefing!`,
    };

    const systemInstruction = [
      `You are KrishiPath Voice Tutor for ICAR T-3/T-4 (2026) & SSC-pattern Prelims.`,
      langRule,
      presetGuide[preset],
      `Keep spoken replies crisp (15–30 sec). Use save_study_note if the student says "save this as a note".`,
      activeContext?.leafId
        ? `SCREEN: ${activeContext.chapterTitle} §${activeContext.sectionNum} ${activeContext.leafTitle} (${activeContext.leafId})\n${(activeContext.leafExcerpt || '').slice(0, 620)}`
        : '',
    ]
      .filter(Boolean)
      .join('\n');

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
      callbacks.onStatusChange('error', 'Microphone permission denied. Allow mic access or use Chat.');
      return;
    }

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
          tools: [{ functionDeclarations: LIVE_TOOLS }],
        },
        callbacks: {
          onopen: () => {
            if (this.stopped) return;
            callbacks.onStatusChange('listening', 'Live Voice connected — speak naturally');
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
                  args?: Record<string, string>;
                }>;
              };
            };

            const sc = msg.serverContent;
            if (sc?.interrupted) {
              this.clearPlaybackQueue();
              callbacks.onStatusChange('listening', 'Listening…');
            }

            if (sc?.inputTranscription?.text) {
              currentUserText += sc.inputTranscription.text;
              callbacks.onUserTranscript(currentUserText, false);
            }
            if (sc?.outputTranscription?.text) {
              currentModelText += sc.outputTranscription.text;
              callbacks.onModelTranscript(currentModelText, false);
            }

            if (sc?.modelTurn?.parts) {
              for (const part of sc.modelTurn.parts) {
                if (part.inlineData?.data) {
                  callbacks.onStatusChange('speaking', 'Tutor speaking (interrupt anytime)');
                  this.enqueueAudio(part.inlineData.data);
                }
              }
            }

            if (sc?.turnComplete) {
              if (currentUserText.trim()) {
                callbacks.onUserTranscript(currentUserText.trim(), true);
                currentUserText = '';
              }
              if (currentModelText.trim()) {
                callbacks.onModelTranscript(currentModelText.trim(), true);
                currentModelText = '';
              }
              callbacks.onStatusChange('listening', 'Listening…');
            }

            // Handle Live Function Calling Tools!
            if (msg.toolCall?.functionCalls?.length) {
              const responses = [];
              for (const fc of msg.toolCall.functionCalls) {
                const name = fc.name || '';
                const args = fc.args || {};
                let result: Record<string, unknown> = {};

                try {
                  if (name === 'search_study_material') {
                    callbacks.onToolActivity(`Searching books: "${args.query}"`);
                    const hits = searchCorpus(searchIndex, args.query || '', {
                      limit: 3,
                      unitId: args.unit_id || undefined,
                    });
                    result = {
                      hits: hits.map((h) => ({
                        leafId: h.doc.leafId,
                        sectionNum: h.doc.sectionNum,
                        title: h.doc.title,
                        excerpt: h.doc.body.slice(0, 260),
                      })),
                    };
                  } else if (name === 'get_leaf_content') {
                    const lid = args.leaf_id || '';
                    callbacks.onToolActivity(`Reading §${lid}`);
                    const unitId = lid.slice(0, 3);
                    const ch = await loadChapter(unitId);
                    const leaf = ch.topics.flatMap((t) => t.leaves).find((l) => l.id === lid);
                    if (leaf) {
                      const text = leaf.blocks
                        .map((b) =>
                          b.type === 'prose' || b.type === 'callout'
                            ? b.content
                            : b.type === 'figure'
                              ? `[Fig. ${b.figNum}: ${b.caption}]`
                              : ''
                        )
                        .join('\n')
                        .slice(0, 1350);
                      result = { leafId: lid, title: leaf.title, content: text };
                    } else {
                      result = { error: `Leaf ${lid} not found` };
                    }
                  } else if (name === 'search_latest_web') {
                    callbacks.onToolActivity(`Searching live web: "${args.query}"`);
                    const web = await runLiveWebSearch(apiKey, chatModel, args.query || '', undefined, true);
                    callbacks.onWebSources(web.sources, args.query || '');
                    result = {
                      verifiedDate: web.verifiedDate,
                      summary: web.text.slice(0, 900),
                      sources: web.sources.slice(0, 3),
                    };
                  } else if (name === 'get_user_weak_spots') {
                    callbacks.onToolActivity('Checking weak topics…');
                    result = {
                      weakTopics: weakTopics.length
                        ? weakTopics.slice(0, 6)
                        : ['No flagged weak topics yet — quiz on the current chapter.'],
                    };
                  } else if (name === 'navigate_or_highlight') {
                    callbacks.onToolActivity(`Opening ${args.leaf_id}`);
                    if (args.leaf_id) {
                      callbacks.onNavigate(args.leaf_id, args.figure_num);
                    }
                    result = { navigated: true, leaf_id: args.leaf_id, figure_num: args.figure_num };
                  } else if (name === 'save_study_note') {
                    callbacks.onToolActivity('Saving note to notebook…');
                    if (callbacks.onSaveNote && args.question && args.answer) {
                      callbacks.onSaveNote(args.question, args.answer, args.leaf_id || activeContext?.leafId);
                    }
                    result = { saved: true, leaf_id: args.leaf_id || activeContext?.leafId || 'GENERAL' };
                  }
                } catch (e) {
                  result = { error: e instanceof Error ? e.message : 'Tool error' };
                }

                responses.push({
                  id: fc.id,
                  name,
                  response: result,
                });
              }

              callbacks.onToolActivity(null);
              this.session?.sendToolResponse({ functionResponses: responses });
            }
          },
          onerror: (ev: unknown) => {
            if (this.stopped) return;
            const errMsg =
              ev && typeof ev === 'object' && 'message' in ev
                ? String((ev as { message: string }).message)
                : 'Live Voice WebSocket error. Check API key or model in Settings.';
            callbacks.onStatusChange('error', errMsg);
          },
          onclose: () => {
            if (!this.stopped) {
              callbacks.onStatusChange('idle', 'Session ended');
            }
          },
        },
      });

      // Start mic capture pipeline
      await this.startMicCapture(callbacks);

      // Kick off the selected preset automatically!
      if (preset === 'explain' || preset === 'viva' || preset === 'briefing') {
        const kickPrompt =
          preset === 'explain'
            ? `Please start walking me through ${activeContext?.leafTitle || 'this topic'} right now.`
            : preset === 'viva'
              ? `Start the oral viva quiz now with Question 1.`
              : `Give me today's 5-minute ICAR Agriculture & India GK current affairs briefing by searching the latest news.`;
        this.session.sendClientContent({
          turns: [{ role: 'user', parts: [{ text: kickPrompt }] }],
          turnComplete: true,
        });
      }
    } catch (err) {
      this.stop();
      callbacks.onStatusChange(
        'error',
        err instanceof Error
          ? err.message
          : 'Could not connect to Gemini Live API. Try updating the Live Voice model name in Settings or use Quick Voice Mode.'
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
