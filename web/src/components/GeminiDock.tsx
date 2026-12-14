import React, { useEffect, useRef, useState } from 'react';
import {
  BookmarkCheck,
  BookmarkPlus,
  BookOpen,
  Check,
  Copy,
  ExternalLink,
  Globe,
  KeyRound,
  Loader2,
  MessageSquare,
  Mic,
  MicOff,
  Pencil,
  PhoneOff,
  Pin,
  Plus,
  Search,
  Send,
  Settings,
  Sparkles,
  StickyNote,
  Trash2,
  Volume2,
  X,
  Zap,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { askGeminiTutor, type TutorMessage, type WebSourceRef } from '../lib/gemini';
import { GeminiLiveVoiceClient, type VoicePreset } from '../lib/geminiLive';
import { RichMarkdown } from '../lib/renderRichText';

const VOICE_PRESETS: { id: VoicePreset; label: string; desc: string }[] = [
  { id: 'explain', label: 'Explain Section', desc: 'Walks through your current syllabus leaf aloud' },
  { id: 'viva', label: 'Oral Viva Quiz', desc: 'Hands-free spoken ICAR Q&A with instant coaching' },
  { id: 'doubt', label: 'Doubt Solver', desc: 'Ask anything across 24 chapters + live Google Search' },
  { id: 'briefing', label: 'Daily CA Briefing', desc: '5-min spoken India & Agriculture Current Affairs' },
];

export function GeminiDock() {
  const {
    manifest,
    state,
    searchIndex,
    activeContext,
    aiOpen,
    setAiOpen,
    aiDockTab,
    setAiDockTab,
    pendingAiAction,
    clearPendingAiAction,
    navigateToLeaf,
    pinWebUpdate,
    addSavedNote,
    updateSavedNote,
    removeSavedNote,
    updateSettings,
    setSettingsModalOpen,
  } = useApp();

  const { settings } = state;
  const [chatMode, setChatMode] = useState<'hybrid' | 'book' | 'web'>('hybrid');
  const [messages, setMessages] = useState<TutorMessage[]>([]);
  const [input, setInput] = useState('');
  const [sending, setSending] = useState(false);
  const [pinnedIds, setPinnedIds] = useState<Record<string, boolean>>({});
  const [savedMsgIds, setSavedMsgIds] = useState<Record<string, boolean>>({});
  const [inlineKeyDraft, setInlineKeyDraft] = useState('');

  // Saved Notes tab UI state
  const [notesScope, setNotesScope] = useState<'lesson' | 'all'>('all');
  const [notesSearch, setNotesSearch] = useState('');
  const [editingNoteId, setEditingNoteId] = useState<string | null>(null);
  const [editNoteDraft, setEditNoteDraft] = useState({ question: '', answer: '' });
  const [copiedNoteId, setCopiedNoteId] = useState<string | null>(null);
  const [manualNoteOpen, setManualNoteOpen] = useState(false);
  const [manualNoteDraft, setManualNoteDraft] = useState({ question: '', answer: '' });

  // Live Voice state
  const liveClientRef = useRef<GeminiLiveVoiceClient | null>(null);
  const lastVoiceQuestionRef = useRef<string>('');
  const [voiceStatus, setVoiceStatus] = useState<'idle' | 'connecting' | 'listening' | 'speaking' | 'error'>('idle');
  const [voiceMsg, setVoiceMsg] = useState('Choose a mode below to start talking with Gemini Live Voice.');
  const [micLevel, setMicLevel] = useState(0);
  const [muted, setMuted] = useState(false);
  const [activePreset, setActivePreset] = useState<VoicePreset>('explain');
  const [toolActivity, setToolActivity] = useState<string | null>(null);
  const [liveUserDraft, setLiveUserDraft] = useState('');
  const [liveModelDraft, setLiveModelDraft] = useState('');
  const [voiceWebSources, setVoiceWebSources] = useState<{ query: string; sources: WebSourceRef[] }[]>([]);

  // Standard Web Speech fallback (STT -> Gemini Chat -> TTS)
  const [speechFallbackActive, setSpeechFallbackActive] = useState(false);
  const [dictating, setDictating] = useState(false);

  const scrollEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    scrollEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, sending, liveUserDraft, liveModelDraft]);

  // Clean up Live Voice on unmount
  useEffect(() => {
    return () => {
      liveClientRef.current?.stop();
    };
  }, []);

  const weakLeafTitles = Object.entries(state.leafStatus)
    .filter(([, st]) => st === 'weak')
    .map(([id]) => {
      const doc = searchIndex.find((d) => d.leafId === id);
      return doc ? `§${doc.sectionNum} ${doc.title}` : id;
    });

  const handleSendChat = async (
    customPrompt?: string,
    opts?: { mode?: 'book' | 'web' | 'hybrid'; selectedText?: string; speakReply?: boolean }
  ) => {
    const q = (customPrompt ?? input).trim();
    if (!q || sending) return;
    if (!settings.geminiApiKey) return;

    const useMode = opts?.mode || chatMode;
    const userMsg: TutorMessage = {
      id: `u-${Date.now()}`,
      role: 'user',
      text: q,
      createdAt: Date.now(),
      mode: useMode,
    };
    setMessages((prev) => [...prev, userMsg]);
    if (!customPrompt) setInput('');
    setSending(true);

    try {
      const reply = await askGeminiTutor({
        apiKey: settings.geminiApiKey,
        model: settings.chatModel,
        tutorLang: settings.tutorLang,
        tokenSaver: settings.tokenSaver,
        query: q,
        mode: useMode,
        history: messages,
        searchIndex,
        activeContext: activeContext
          ? { ...activeContext, selectedText: opts?.selectedText }
          : undefined,
        weakLeafTitles,
      });
      setMessages((prev) => [...prev, reply]);
      if (opts?.speakReply && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const plain = reply.text
          .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
          .replace(/[*_`#$]/g, '')
          .slice(0, 700);
        const utt = new SpeechSynthesisUtterance(plain);
        utt.lang = settings.tutorLang === 'hindi' ? 'hi-IN' : 'en-IN';
        window.speechSynthesis.speak(utt);
      }
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          id: `err-${Date.now()}`,
          role: 'assistant',
          text: `**Could not reach Gemini API:** ${err instanceof Error ? err.message : 'Unknown error'}. Verify your API key or model in Settings.`,
          createdAt: Date.now(),
          mode: 'book',
        },
      ]);
    } finally {
      setSending(false);
    }
  };

  const startLiveVoice = async (preset: VoicePreset) => {
    if (!settings.geminiApiKey) return;
    liveClientRef.current?.stop();
    setActivePreset(preset);
    setMuted(false);
    setLiveUserDraft('');
    setLiveModelDraft('');
    setToolActivity(null);

    const client = new GeminiLiveVoiceClient();
    liveClientRef.current = client;

    await client.start({
      apiKey: settings.geminiApiKey,
      liveModel: settings.liveVoiceModel,
      chatModel: settings.chatModel,
      voiceName: settings.voiceName,
      tutorLang: settings.tutorLang,
      preset,
      searchIndex,
      activeContext: activeContext || undefined,
      weakTopics: weakLeafTitles,
      callbacks: {
        onStatusChange: (st, msg) => {
          setVoiceStatus(st);
          if (msg) setVoiceMsg(msg);
        },
        onMicLevel: (rms) => setMicLevel(rms),
        onUserTranscript: (text, isFinal) => {
          if (isFinal) {
            setLiveUserDraft('');
            lastVoiceQuestionRef.current = text;
            setMessages((prev) => [
              ...prev,
              { id: `vu-${Date.now()}`, role: 'user', text, createdAt: Date.now(), mode: 'voice' },
            ]);
          } else {
            setLiveUserDraft(text);
          }
        },
        onModelTranscript: (text, isFinal) => {
          if (isFinal) {
            setLiveModelDraft('');
            const askedQ =
              lastVoiceQuestionRef.current ||
              (activeContext ? `Voice note on ${activeContext.leafTitle}` : 'Voice Tutor Q&A');
            setMessages((prev) => [
              ...prev,
              {
                id: `vm-${Date.now()}`,
                role: 'assistant',
                text,
                askedQuestion: askedQ,
                createdAt: Date.now(),
                mode: 'voice',
              },
            ]);
          } else {
            setLiveModelDraft(text);
          }
        },
        onToolActivity: (lbl) => setToolActivity(lbl),
        onWebSources: (sources, query) => {
          if (sources.length > 0) {
            setVoiceWebSources((prev) => [{ query, sources }, ...prev].slice(0, 6));
          }
        },
        onNavigate: (leafId, figureNum) => {
          navigateToLeaf(leafId, { subTab: 'notes', figureNum });
        },
        onSaveNote: (question, answer, leafId) => {
          const targetLeaf = leafId || activeContext?.leafId || 'GENERAL';
          const doc = searchIndex.find((d) => d.leafId === targetLeaf);
          addSavedNote({
            leafId: targetLeaf,
            unitId: targetLeaf === 'GENERAL' ? 'GENERAL' : targetLeaf.slice(0, 3),
            sectionNum:
              targetLeaf === activeContext?.leafId ? activeContext?.sectionNum : doc?.sectionNum,
            lessonTitle:
              targetLeaf === activeContext?.leafId ? activeContext?.leafTitle : doc?.title,
            question,
            answer,
            mode: 'voice',
          });
          setVoiceMsg('Saved note to your study notebook ✓');
        },
      },
    });
  };

  const stopLiveVoice = () => {
    liveClientRef.current?.stop();
    liveClientRef.current = null;
    setVoiceStatus('idle');
    setMicLevel(0);
    setToolActivity(null);
    setVoiceMsg('Voice session ended. Start any preset below whenever you are ready.');
  };

  // Standard Web Speech Push-to-Talk (works in Chat AND as fallback if Live Audio preview fails)
  const startDictation = (autoSendAndSpeak = false) => {
    const SpeechRec =
      (window as unknown as { SpeechRecognition?: new () => unknown; webkitSpeechRecognition?: new () => unknown })
        .SpeechRecognition ||
      (window as unknown as { webkitSpeechRecognition?: new () => unknown }).webkitSpeechRecognition;

    if (!SpeechRec) {
      setVoiceMsg('Browser Speech Recognition is not supported here. Use Chrome/Edge/Safari.');
      return;
    }

    const rec = new SpeechRec() as {
      lang: string;
      interimResults: boolean;
      onresult: (e: { results: { [i: number]: { [j: number]: { transcript: string } } } }) => void;
      onend: () => void;
      onerror: () => void;
      start: () => void;
    };
    rec.lang = settings.tutorLang === 'hindi' ? 'hi-IN' : 'en-IN';
    rec.interimResults = false;
    setDictating(true);
    rec.onresult = (ev) => {
      const transcript = ev.results[0]?.[0]?.transcript || '';
      setDictating(false);
      if (transcript) {
        if (autoSendAndSpeak) {
          handleSendChat(transcript, { mode: 'hybrid', speakReply: true });
        } else {
          setInput((prev) => (prev ? `${prev} ${transcript}` : transcript));
        }
      }
    };
    rec.onend = () => setDictating(false);
    rec.onerror = () => setDictating(false);
    rec.start();
  };

  // Handle pending actions triggered from Reader / Mocks / Vaults
  useEffect(() => {
    if (!pendingAiAction) return;
    if (pendingAiAction.kind === 'chat' && pendingAiAction.prompt) {
      if (settings.geminiApiKey) {
        handleSendChat(pendingAiAction.prompt, {
          mode: pendingAiAction.mode || 'hybrid',
          selectedText: pendingAiAction.selectedText,
        });
      } else {
        setInput(pendingAiAction.prompt);
      }
    } else if (pendingAiAction.kind === 'voice' && pendingAiAction.voicePreset) {
      setActivePreset(pendingAiAction.voicePreset);
      if (settings.geminiApiKey) {
        startLiveVoice(pendingAiAction.voicePreset);
      }
    }
    clearPendingAiAction();
  }, [pendingAiAction]);

  if (!aiOpen) return null;

  const isLiveActive = voiceStatus === 'connecting' || voiceStatus === 'listening' || voiceStatus === 'speaking';

  const cycleLang = () => {
    const order: ('english-hindi' | 'hinglish' | 'hindi')[] = ['english-hindi', 'hinglish', 'hindi'];
    updateSettings({ tutorLang: order[(order.indexOf(settings.tutorLang) + 1) % order.length] });
  };

  const saveMessageAsNote = (msg: TutorMessage) => {
    const idx = messages.findIndex((m) => m.id === msg.id);
    let question = msg.askedQuestion || '';
    if (!question && idx > 0) {
      for (let i = idx - 1; i >= 0; i--) {
        if (messages[i].role === 'user') {
          question = messages[i].text;
          break;
        }
      }
    }
    const targetLeafId = activeContext?.leafId || msg.bookRefs?.[0]?.leafId || 'GENERAL';
    const targetDoc =
      targetLeafId !== 'GENERAL' ? searchIndex.find((d) => d.leafId === targetLeafId) : undefined;
    const sectionNum =
      targetLeafId === activeContext?.leafId
        ? activeContext?.sectionNum
        : msg.bookRefs?.[0]?.sectionNum || targetDoc?.sectionNum;
    const lessonTitle =
      targetLeafId === activeContext?.leafId
        ? activeContext?.leafTitle
        : msg.bookRefs?.[0]?.title || targetDoc?.title;

    addSavedNote({
      leafId: targetLeafId,
      unitId: targetLeafId === 'GENERAL' ? 'GENERAL' : targetLeafId.slice(0, 3),
      sectionNum,
      lessonTitle,
      question: (question || lessonTitle || 'Study Question').slice(0, 220),
      answer: msg.text,
      mode: msg.mode,
      webSources: msg.webSources,
    });
    setSavedMsgIds((prev) => ({ ...prev, [msg.id]: true }));
  };

  const lessonNotesCount = activeContext?.leafId
    ? state.savedNotes.filter((n) => n.leafId === activeContext.leafId).length
    : 0;

  const filteredSavedNotes = state.savedNotes.filter((n) => {
    if (notesScope === 'lesson' && activeContext?.leafId && n.leafId !== activeContext.leafId) {
      return false;
    }
    if (notesSearch.trim()) {
      const q = notesSearch.toLowerCase();
      return (
        n.question.toLowerCase().includes(q) ||
        n.answer.toLowerCase().includes(q) ||
        (n.lessonTitle || '').toLowerCase().includes(q)
      );
    }
    return true;
  });

  return (
    <aside className="fixed inset-y-0 right-0 z-40 w-full sm:w-[410px] xl:w-[430px] bg-[var(--bg-surface)] border-l border-[var(--border-strong)] shadow-2xl flex flex-col no-print">
      {/* Header */}
      <div className="px-4 py-3 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)] flex items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-xl bg-gradient-to-br from-[#2E6A3E] to-[#3A4A9C] flex items-center justify-center text-white shadow-xs">
            <Sparkles className="w-4 h-4" />
          </div>
          <div className="leading-tight">
            <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
              Gemini Study Tutor
            </div>
            <div className="text-[10px] text-[var(--ink-muted)] font-semibold font-mono-code">
              {settings.chatModel} · {settings.tokenSaver ? 'Low-Token' : 'Full'}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-1">
          <button
            type="button"
            onClick={() => updateSettings({ tokenSaver: !settings.tokenSaver })}
            title={
              settings.tokenSaver
                ? 'Token-Saver ON (minimal thinking & compact context). Click for detailed mode.'
                : 'Detailed Mode ON. Click to switch to low-token Lite mode.'
            }
            className={`px-2 py-1 rounded-lg text-[10px] font-bold flex items-center gap-0.5 cursor-pointer transition-colors ${
              settings.tokenSaver
                ? 'bg-emerald-500/15 text-emerald-800 dark:text-emerald-300'
                : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
            }`}
          >
            <Zap className="w-3 h-3" />
            {settings.tokenSaver ? 'Lite' : 'Full'}
          </button>
          <button
            type="button"
            onClick={cycleLang}
            title="Switch Tutor Language (English+Hindi / Hinglish / Hindi)"
            className="px-2 py-1 rounded-lg bg-[var(--bg-subtle)] text-[10px] font-bold text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer font-hindi"
          >
            {settings.tutorLang === 'hindi'
              ? 'हिंदी'
              : settings.tutorLang === 'hinglish'
                ? 'Hinglish'
                : 'Eng+हिंदी'}
          </button>
          <button
            type="button"
            onClick={() => setSettingsModalOpen(true)}
            title="Gemini API Key & Model Settings"
            className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] text-[var(--ink-muted)] cursor-pointer"
          >
            <Settings className="w-4 h-4" />
          </button>
          <button
            type="button"
            onClick={() => setAiOpen(false)}
            className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] text-[var(--ink-muted)] cursor-pointer"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Chat vs Live Voice vs Saved Notes Switcher */}
      <div className="px-3 py-2 border-b border-[var(--border-subtle)] bg-[var(--bg-subtle)]/50 space-y-2">
        <div className="grid grid-cols-3 gap-1 p-1 rounded-xl bg-[var(--bg-subtle)]">
          <button
            type="button"
            onClick={() => setAiDockTab('chat')}
            className={`py-1.5 rounded-lg text-xs font-bold flex items-center justify-center gap-1 cursor-pointer transition-all ${
              aiDockTab === 'chat'
                ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-2xs'
                : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
            }`}
          >
            <MessageSquare className="w-3.5 h-3.5" /> Chat
          </button>
          <button
            type="button"
            onClick={() => setAiDockTab('voice')}
            className={`py-1.5 rounded-lg text-xs font-bold flex items-center justify-center gap-1 cursor-pointer transition-all ${
              aiDockTab === 'voice'
                ? 'bg-[#2E6A3E] text-white shadow-2xs'
                : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
            }`}
          >
            <Mic className="w-3.5 h-3.5" /> Voice
            {isLiveActive && <span className="w-2 h-2 rounded-full bg-emerald-300 animate-ping" />}
          </button>
          <button
            type="button"
            onClick={() => setAiDockTab('notes')}
            className={`py-1.5 rounded-lg text-xs font-bold flex items-center justify-center gap-1 cursor-pointer transition-all ${
              aiDockTab === 'notes'
                ? 'bg-[var(--bg-surface)] text-[#2E6A3E] shadow-2xs'
                : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
            }`}
          >
            <StickyNote className="w-3.5 h-3.5" /> Notes
            {state.savedNotes.length > 0 && (
              <span className="px-1.5 py-0.2 rounded-full bg-[#2E6A3E]/15 text-[#2E6A3E] text-[10px] font-mono-code">
                {state.savedNotes.length}
              </span>
            )}
          </button>
        </div>

        {/* Live Screen Context Pill */}
        {activeContext && (
          <div className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[11px] text-[var(--ink-secondary)]">
            <BookOpen className="w-3.5 h-3.5 text-[#2E6A3E] shrink-0" />
            <span className="truncate">
              <strong>Context:</strong> {activeContext.chapterTitle} · §{activeContext.sectionNum}{' '}
              {activeContext.leafTitle}
            </span>
          </div>
        )}
      </div>

      {/* SAVED NOTES TAB (Always works offline — no API key needed!) */}
      {aiDockTab === 'notes' ? (
        <div className="flex-1 flex flex-col min-h-0">
          <div className="p-3 border-b border-[var(--border-subtle)] space-y-2">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-1 p-0.5 rounded-lg bg-[var(--bg-subtle)] text-[11px] font-semibold">
                <button
                  type="button"
                  onClick={() => setNotesScope('all')}
                  className={`px-2.5 py-1 rounded-md cursor-pointer ${
                    notesScope === 'all'
                      ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-2xs'
                      : 'text-[var(--ink-muted)]'
                  }`}
                >
                  All ({state.savedNotes.length})
                </button>
                {activeContext?.leafId && (
                  <button
                    type="button"
                    onClick={() => setNotesScope('lesson')}
                    className={`px-2.5 py-1 rounded-md cursor-pointer ${
                      notesScope === 'lesson'
                        ? 'bg-[var(--bg-surface)] text-[#2E6A3E] shadow-2xs'
                        : 'text-[var(--ink-muted)]'
                    }`}
                  >
                    §{activeContext.sectionNum} ({lessonNotesCount})
                  </button>
                )}
              </div>
              <button
                type="button"
                onClick={() => setManualNoteOpen((v) => !v)}
                className="px-2.5 py-1 rounded-lg bg-[#2E6A3E] text-white text-[11px] font-bold flex items-center gap-1 cursor-pointer"
              >
                <Plus className="w-3 h-3" /> New Note
              </button>
            </div>

            <div className="relative">
              <Search className="w-3.5 h-3.5 text-[var(--ink-muted)] absolute left-2.5 top-2.5" />
              <input
                type="text"
                value={notesSearch}
                onChange={(e) => setNotesSearch(e.target.value)}
                placeholder="Search saved Q&A notes…"
                className="w-full pl-8 pr-2.5 py-1.5 rounded-lg bg-[var(--bg-subtle)] text-xs text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] outline-none"
              />
            </div>

            {manualNoteOpen && (
              <div className="p-2.5 rounded-xl bg-[var(--bg-subtle)]/70 border border-[var(--border-strong)] space-y-2 text-xs">
                <input
                  type="text"
                  value={manualNoteDraft.question}
                  onChange={(e) => setManualNoteDraft((d) => ({ ...d, question: e.target.value }))}
                  placeholder="Question or heading…"
                  className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-surface)] text-[var(--ink-primary)] outline-none"
                />
                <textarea
                  rows={3}
                  value={manualNoteDraft.answer}
                  onChange={(e) => setManualNoteDraft((d) => ({ ...d, answer: e.target.value }))}
                  placeholder="Write your note…"
                  className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-surface)] text-[var(--ink-primary)] outline-none resize-y"
                />
                <div className="flex justify-end gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      setManualNoteOpen(false);
                      setManualNoteDraft({ question: '', answer: '' });
                    }}
                    className="px-2 py-1 text-[var(--ink-muted)] cursor-pointer"
                  >
                    Cancel
                  </button>
                  <button
                    type="button"
                    disabled={!manualNoteDraft.answer.trim()}
                    onClick={() => {
                      addSavedNote({
                        leafId: activeContext?.leafId || 'GENERAL',
                        unitId: activeContext?.unitId || 'GENERAL',
                        sectionNum: activeContext?.sectionNum,
                        lessonTitle: activeContext?.leafTitle,
                        question:
                          manualNoteDraft.question.trim() ||
                          activeContext?.leafTitle ||
                          'Personal Study Note',
                        answer: manualNoteDraft.answer.trim(),
                        mode: 'book',
                      });
                      setManualNoteDraft({ question: '', answer: '' });
                      setManualNoteOpen(false);
                    }}
                    className="px-3 py-1 rounded-lg bg-[#2E6A3E] text-white font-bold disabled:opacity-40 cursor-pointer"
                  >
                    Save
                  </button>
                </div>
              </div>
            )}
          </div>

          <div className="flex-1 overflow-y-auto p-3 space-y-2.5">
            {filteredSavedNotes.length === 0 ? (
              <div className="py-10 px-4 text-center space-y-2">
                <StickyNote className="w-8 h-8 text-[var(--ink-muted)] mx-auto opacity-50" />
                <div className="font-editorial font-bold text-base text-[var(--ink-primary)]">
                  No Saved Notes Yet
                </div>
                <p className="text-xs text-[var(--ink-muted)] leading-relaxed">
                  Click <strong>Save as Note</strong> under any Gemini answer (Chat or Voice) — or say
                  “save this as a note” aloud — and it will appear right here AND on the lesson page &amp; Chapter PDF.
                </p>
              </div>
            ) : (
              filteredSavedNotes.map((note) => {
                const isEditing = editingNoteId === note.id;
                return (
                  <div
                    key={note.id}
                    className="p-3 rounded-xl bg-[var(--bg-subtle)]/65 border border-[var(--border-subtle)] text-xs space-y-2"
                  >
                    <div className="flex items-center justify-between gap-2">
                      {note.leafId !== 'GENERAL' ? (
                        <button
                          type="button"
                          onClick={() => navigateToLeaf(note.leafId, { subTab: 'notes' })}
                          className="text-[10.5px] font-bold text-[#2E6A3E] hover:underline truncate text-left cursor-pointer"
                        >
                          {note.sectionNum ? `§${note.sectionNum} · ` : ''}
                          {note.lessonTitle || note.leafId}
                        </button>
                      ) : (
                        <span className="text-[10.5px] font-bold text-[var(--ink-muted)]">
                          General Notebook
                        </span>
                      )}
                      <div className="flex items-center gap-1 shrink-0">
                        <button
                          type="button"
                          title="Copy Q&A"
                          onClick={() => {
                            navigator.clipboard?.writeText(`Q: ${note.question}\n\n${note.answer}`);
                            setCopiedNoteId(note.id);
                            setTimeout(() => setCopiedNoteId(null), 1500);
                          }}
                          className="p-1 rounded text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer"
                        >
                          {copiedNoteId === note.id ? (
                            <Check className="w-3.5 h-3.5 text-emerald-600" />
                          ) : (
                            <Copy className="w-3.5 h-3.5" />
                          )}
                        </button>
                        <button
                          type="button"
                          title="Edit note"
                          onClick={() => {
                            setEditingNoteId(note.id);
                            setEditNoteDraft({ question: note.question, answer: note.answer });
                          }}
                          className="p-1 rounded text-[var(--ink-muted)] hover:text-[#2E6A3E] cursor-pointer"
                        >
                          <Pencil className="w-3.5 h-3.5" />
                        </button>
                        <button
                          type="button"
                          title="Delete note"
                          onClick={() => removeSavedNote(note.id)}
                          className="p-1 rounded text-[var(--ink-muted)] hover:text-rose-600 cursor-pointer"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </div>

                    {isEditing ? (
                      <div className="space-y-2">
                        <input
                          type="text"
                          value={editNoteDraft.question}
                          onChange={(e) =>
                            setEditNoteDraft((d) => ({ ...d, question: e.target.value }))
                          }
                          className="w-full px-2 py-1.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-primary)] outline-none"
                        />
                        <textarea
                          rows={4}
                          value={editNoteDraft.answer}
                          onChange={(e) =>
                            setEditNoteDraft((d) => ({ ...d, answer: e.target.value }))
                          }
                          className="w-full px-2 py-1.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-primary)] outline-none resize-y"
                        />
                        <div className="flex justify-end gap-2">
                          <button
                            type="button"
                            onClick={() => setEditingNoteId(null)}
                            className="px-2 py-1 text-[var(--ink-muted)] cursor-pointer"
                          >
                            Cancel
                          </button>
                          <button
                            type="button"
                            onClick={() => {
                              updateSavedNote(note.id, {
                                question: editNoteDraft.question.trim() || note.question,
                                answer: editNoteDraft.answer.trim() || note.answer,
                              });
                              setEditingNoteId(null);
                            }}
                            className="px-3 py-1 rounded-lg bg-[#2E6A3E] text-white font-bold cursor-pointer"
                          >
                            Save
                          </button>
                        </div>
                      </div>
                    ) : (
                      <>
                        <div className="font-bold text-[var(--ink-primary)] leading-snug">
                          Q: {note.question}
                        </div>
                        <div className="text-[var(--ink-primary)] leading-relaxed">
                          <RichMarkdown
                            text={note.answer}
                            options={{
                              hindiMode: settings.hindiMode,
                              onLeafClick: (lid) => navigateToLeaf(lid, { subTab: 'notes' }),
                            }}
                          />
                        </div>
                        <div className="text-[10px] text-[var(--ink-muted)]">
                          {new Date(note.createdAt).toLocaleDateString()} ·{' '}
                          {note.mode === 'voice'
                            ? 'Voice Tutor'
                            : note.mode === 'web'
                              ? 'Live Web'
                              : 'Gemini Tutor'}
                        </div>
                      </>
                    )}
                  </div>
                );
              })
            )}
          </div>
        </div>
      ) : !settings.geminiApiKey ? (
        <div className="flex-1 p-5 flex flex-col justify-center gap-4">
          <div className="p-4 rounded-2xl bg-[var(--bg-subtle)]/70 border border-[var(--border-strong)] space-y-3">
            <div className="flex items-center gap-2 font-editorial text-lg font-bold text-[var(--ink-primary)]">
              <KeyRound className="w-5 h-5 text-[#3A4A9C]" /> Connect Your Gemini API Key
            </div>
            <p className="text-xs text-[var(--ink-secondary)] leading-relaxed">
              Because KrishiPath is hosted statically on GitHub Pages, your personal Google AI Studio
              key stays <strong>100% private in your browser</strong> and connects directly to Gemini
              for Book Q&A, Live Voice Tutoring, and real-time Google Search updates.
            </p>
            <input
              type="password"
              value={inlineKeyDraft}
              onChange={(e) => setInlineKeyDraft(e.target.value)}
              placeholder="Paste AIzaSy… API key here"
              className="w-full px-3 py-2 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-strong)] font-mono-code text-xs text-[var(--ink-primary)] outline-none focus:border-[#3A4A9C]"
            />
            <div className="flex items-center justify-between gap-2">
              <a
                href="https://aistudio.google.com/apikey"
                target="_blank"
                rel="noreferrer"
                className="text-xs font-semibold text-[#3A4A9C] flex items-center gap-1 hover:underline"
              >
                Get free key at AI Studio <ExternalLink className="w-3 h-3" />
              </a>
              <button
                type="button"
                disabled={!inlineKeyDraft.trim()}
                onClick={() => {
                  updateSettings({ geminiApiKey: inlineKeyDraft.trim() });
                  setInlineKeyDraft('');
                }}
                className="px-4 py-1.5 rounded-xl bg-[#2E6A3E] text-white text-xs font-bold disabled:opacity-40 cursor-pointer"
              >
                Save & Connect
              </button>
            </div>
          </div>
        </div>
      ) : aiDockTab === 'voice' ? (
        /* ==================== LIVE VOICE TAB ==================== */
        <div className="flex-1 overflow-y-auto p-4 flex flex-col justify-between gap-4">
          <div className="space-y-4">
            {/* Animated Botanical Voice Orb */}
            <div className="py-6 px-4 rounded-2xl bg-[var(--bg-subtle)]/65 border border-[var(--border-subtle)] flex flex-col items-center text-center gap-3">
              <div className="relative flex items-center justify-center">
                {isLiveActive && (
                  <div
                    className="absolute w-28 h-28 rounded-full bg-[#2E6A3E]/25 animate-voice-pulse"
                    style={{
                      transform: `scale(${1 + Math.min(0.45, micLevel * 4)})`,
                    }}
                  />
                )}
                <button
                  type="button"
                  onClick={() => (isLiveActive ? stopLiveVoice() : startLiveVoice(activePreset))}
                  className={`relative z-10 w-20 h-20 rounded-full flex items-center justify-center text-white shadow-lg transition-transform hover:scale-105 cursor-pointer ${
                    voiceStatus === 'speaking'
                      ? 'bg-gradient-to-br from-[#3A4A9C] to-[#2E6A3E]'
                      : isLiveActive
                        ? 'bg-[#2E6A3E]'
                        : voiceStatus === 'error'
                          ? 'bg-rose-600'
                          : 'bg-[#1C1B18] dark:bg-[#2E6A3E]'
                  }`}
                >
                  {voiceStatus === 'connecting' ? (
                    <Loader2 className="w-8 h-8 animate-spin" />
                  ) : voiceStatus === 'speaking' ? (
                    <Volume2 className="w-8 h-8" />
                  ) : (
                    <Mic className="w-8 h-8" />
                  )}
                </button>
              </div>

              <div className="space-y-1">
                <div className="text-xs font-bold uppercase tracking-wider text-[#2E6A3E]">
                  {voiceStatus === 'idle'
                    ? 'Ready for Live Voice'
                    : voiceStatus === 'connecting'
                      ? 'Connecting WebSocket…'
                      : voiceStatus === 'speaking'
                        ? 'Gemini Speaking · Interrupt Anytime'
                        : voiceStatus === 'listening'
                          ? 'Listening (Hands-Free)'
                          : 'Connection Issue'}
                </div>
                <p className="text-xs text-[var(--ink-secondary)] max-w-xs">{voiceMsg}</p>
              </div>

              {toolActivity && (
                <div className="px-3 py-1 rounded-full bg-[#E8EAF7] text-[#3A4A9C] text-[11px] font-semibold flex items-center gap-1.5">
                  <Loader2 className="w-3 h-3 animate-spin" /> {toolActivity}
                </div>
              )}

              {isLiveActive && (
                <div className="flex items-center gap-2 pt-1">
                  <button
                    type="button"
                    onClick={() => {
                      const next = !muted;
                      setMuted(next);
                      liveClientRef.current?.setMuted(next);
                    }}
                    className={`px-3 py-1.5 rounded-xl text-xs font-semibold flex items-center gap-1.5 cursor-pointer ${
                      muted
                        ? 'bg-amber-600 text-white'
                        : 'bg-[var(--bg-surface)] border border-[var(--border-strong)] text-[var(--ink-primary)]'
                    }`}
                  >
                    {muted ? <MicOff className="w-3.5 h-3.5" /> : <Mic className="w-3.5 h-3.5" />}
                    {muted ? 'Unmute' : 'Mute Mic'}
                  </button>
                  <button
                    type="button"
                    onClick={stopLiveVoice}
                    className="px-3 py-1.5 rounded-xl bg-rose-600 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
                  >
                    <PhoneOff className="w-3.5 h-3.5" /> End Call
                  </button>
                </div>
              )}

              {/* Standard Speech Fallback when needed */}
              {(voiceStatus === 'error' || speechFallbackActive) && (
                <div className="w-full pt-2 border-t border-[var(--border-subtle)] space-y-2">
                  <p className="text-[11px] text-[var(--ink-muted)]">
                    Tip: You can edit the Live Voice model ID in Settings OR use reliable Push-to-Talk Voice:
                  </p>
                  <button
                    type="button"
                    onClick={() => {
                      setSpeechFallbackActive(true);
                      startDictation(true);
                    }}
                    className="w-full py-2 rounded-xl bg-[#3A4A9C] text-white text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer"
                  >
                    <Mic className="w-3.5 h-3.5" />
                    {dictating ? 'Listening… Speak Now' : 'Push-to-Talk (Book + Web + Read Aloud)'}
                  </button>
                </div>
              )}
            </div>

            {/* 4 One-Tap Voice Presets */}
            <div className="space-y-1.5">
              <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--ink-muted)]">
                Voice Tutor Modes
              </div>
              <div className="grid grid-cols-2 gap-2">
                {VOICE_PRESETS.map((p) => (
                  <button
                    key={p.id}
                    type="button"
                    onClick={() => startLiveVoice(p.id)}
                    className={`p-3 rounded-xl border text-left transition-all cursor-pointer ${
                      activePreset === p.id && isLiveActive
                        ? 'border-[#2E6A3E] bg-[#E8F1EA]/70 dark:bg-[#2E6A3E]/20'
                        : 'border-[var(--border-subtle)] bg-[var(--bg-canvas)] hover:border-[var(--border-strong)]'
                    }`}
                  >
                    <div className="text-xs font-bold text-[var(--ink-primary)]">{p.label}</div>
                    <div className="text-[10.5px] text-[var(--ink-muted)] mt-0.5 leading-snug">
                      {p.desc}
                    </div>
                  </button>
                ))}
              </div>
            </div>

            {/* Live Web Sources triggered during Voice */}
            {voiceWebSources.length > 0 && (
              <div className="p-3 rounded-xl bg-[#E6EEF6]/60 dark:bg-[#2C5880]/15 border border-[#2C5880]/30 space-y-1.5 text-xs">
                <div className="font-bold text-[#2C5880] flex items-center gap-1">
                  <Globe className="w-3.5 h-3.5" /> Live Web Citations Checked Aloud
                </div>
                {voiceWebSources.map((entry, idx) => (
                  <div key={idx} className="space-y-1">
                    <div className="text-[11px] font-semibold text-[var(--ink-primary)]">
                      “{entry.query}”
                    </div>
                    <div className="flex flex-wrap gap-1.5">
                      {entry.sources.slice(0, 3).map((s, si) => (
                        <a
                          key={si}
                          href={s.url}
                          target="_blank"
                          rel="noreferrer"
                          className="text-[10.5px] px-2 py-0.5 rounded-full bg-[var(--bg-surface)] text-[#2C5880] underline"
                        >
                          {s.domain}
                        </a>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            )}

            {/* Live Synced Transcript Preview */}
            {(liveUserDraft || liveModelDraft || messages.some((m) => m.mode === 'voice')) && (
              <div className="space-y-2">
                <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--ink-muted)]">
                  Live Transcript
                </div>
                <div className="space-y-2 max-h-56 overflow-y-auto pr-1">
                  {messages
                    .filter((m) => m.mode === 'voice')
                    .slice(-6)
                    .map((m) => (
                      <div
                        key={m.id}
                        className={`p-2.5 rounded-xl text-xs leading-relaxed ${
                          m.role === 'user'
                            ? 'bg-[var(--bg-subtle)] text-[var(--ink-primary)] ml-6'
                            : 'bg-[#E8F1EA]/60 dark:bg-[#2E6A3E]/15 text-[var(--ink-primary)] mr-4'
                        }`}
                      >
                        <strong className="block text-[10px] uppercase opacity-70 mb-0.5">
                          {m.role === 'user' ? 'You' : 'Gemini Voice'}
                        </strong>
                        <div>{m.text}</div>
                        {m.role === 'assistant' && (
                          <button
                            type="button"
                            onClick={() =>
                              savedMsgIds[m.id] ? setAiDockTab('notes') : saveMessageAsNote(m)
                            }
                            className="mt-1.5 inline-flex items-center gap-1 text-[10.5px] font-bold text-[#2E6A3E] hover:underline cursor-pointer"
                          >
                            {savedMsgIds[m.id] ? (
                              <>
                                <BookmarkCheck className="w-3 h-3" /> Saved to Notes ✓
                              </>
                            ) : (
                              <>
                                <BookmarkPlus className="w-3 h-3" /> Save as Note
                              </>
                            )}
                          </button>
                        )}
                      </div>
                    ))}
                  {liveUserDraft && (
                    <div className="p-2.5 rounded-xl text-xs bg-[var(--bg-subtle)] opacity-80 italic ml-6">
                      {liveUserDraft}…
                    </div>
                  )}
                  {liveModelDraft && (
                    <div className="p-2.5 rounded-xl text-xs bg-[#E8F1EA]/50 dark:bg-[#2E6A3E]/15 mr-4">
                      {liveModelDraft}…
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        </div>
      ) : (
        /* ==================== CHAT + HYBRID BOOK/WEB SEARCH TAB ==================== */
        <>
          {/* Mode Bar */}
          <div className="px-3 py-2 border-b border-[var(--border-subtle)] flex items-center justify-between gap-1.5">
            <div className="flex items-center gap-1">
              {(
                [
                  { id: 'hybrid', label: 'Smart (Book+Web)' },
                  { id: 'book', label: '🟢 Book Only' },
                  { id: 'web', label: '🔵 Live Web' },
                ] as const
              ).map((m) => (
                <button
                  key={m.id}
                  type="button"
                  onClick={() => setChatMode(m.id)}
                  className={`px-2 py-1 rounded-lg text-[10.5px] font-bold cursor-pointer transition-colors ${
                    chatMode === m.id
                      ? 'bg-[var(--ink-primary)] text-[var(--bg-canvas)]'
                      : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)] hover:bg-[var(--border-subtle)]'
                  }`}
                >
                  {m.label}
                </button>
              ))}
            </div>
            {messages.length > 0 && (
              <button
                type="button"
                onClick={() => setMessages([])}
                title="Clear conversation"
                className="p-1 text-[var(--ink-muted)] hover:text-rose-600 cursor-pointer"
              >
                <Trash2 className="w-3.5 h-3.5" />
              </button>
            )}
          </div>

          {/* Messages Feed */}
          <div className="flex-1 overflow-y-auto p-3.5 space-y-3.5">
            {messages.length === 0 && (
              <div className="py-6 space-y-4">
                <div className="text-center space-y-1">
                  <div className="font-editorial text-lg font-bold text-[var(--ink-primary)]">
                    Ask Anything About the Syllabus or Latest Updates
                  </div>
                  <p className="text-xs text-[var(--ink-muted)]">
                    Searches all {manifest?.stats.leaves || 304} study lessons, 1,100+ MCQs &amp; vaults AND live Google Search
                    for 2026–2027 current affairs & MSP updates.
                  </p>
                </div>
                <div className="space-y-1.5">
                  {[
                    activeContext
                      ? `Explain §${activeContext.sectionNum} (${activeContext.leafTitle}) simply with key exam traps`
                      : 'Compare C3, C4 and CAM photosynthesis in an exam table',
                    'What is the latest 2026–27 Kharif & Rabi MSP and compare with my book notes?',
                    'Quiz me with 3 tricky Soil Science & Irrigation MCQs',
                    'Explain PPV&FR Act 2001 vs Seeds Act 1966 in Hinglish',
                  ].map((prompt, i) => (
                    <button
                      key={i}
                      type="button"
                      onClick={() => handleSendChat(prompt)}
                      className="w-full text-left px-3 py-2 rounded-xl bg-[var(--bg-subtle)]/75 hover:bg-[var(--border-subtle)]/70 border border-[var(--border-subtle)] text-xs text-[var(--ink-primary)] cursor-pointer transition-colors"
                    >
                      {prompt}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {messages.map((msg) => (
              <div
                key={msg.id}
                className={`flex flex-col gap-1.5 ${
                  msg.role === 'user' ? 'items-end' : 'items-start'
                }`}
              >
                <div
                  className={`max-w-[94%] rounded-2xl px-3.5 py-2.5 text-[0.84rem] leading-relaxed ${
                    msg.role === 'user'
                      ? 'bg-[#2E6A3E] text-white rounded-br-sm'
                      : 'bg-[var(--bg-subtle)]/75 border border-[var(--border-subtle)] text-[var(--ink-primary)] rounded-bl-sm'
                  }`}
                >
                  {/* Epistemic Trust Badges on Assistant Messages */}
                  {msg.role === 'assistant' && (
                    <div className="flex items-center gap-1.5 flex-wrap mb-2">
                      {msg.bookRefs && msg.bookRefs.length > 0 && (
                        <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-800 dark:text-emerald-300">
                          🟢 In-Book Grounded
                        </span>
                      )}
                      {msg.webSources && msg.webSources.length > 0 && (
                        <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-sky-500/15 text-sky-800 dark:text-sky-300">
                          🔵 Live Web · Verified {msg.verifiedDate}
                        </span>
                      )}
                      {msg.mode === 'voice' && (
                        <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-purple-500/15 text-purple-800 dark:text-purple-300">
                          🎙️ Voice Transcript
                        </span>
                      )}
                      {msg.tokensUsed && (
                        <span className="text-[10px] font-mono-code px-1.5 py-0.5 rounded-full bg-[var(--bg-surface)] text-[var(--ink-muted)] border border-[var(--border-subtle)]">
                          ⚡ {msg.tokensUsed} tok
                        </span>
                      )}
                    </div>
                  )}

                  {msg.role === 'user' ? (
                    <p className="whitespace-pre-wrap">{msg.text}</p>
                  ) : (
                    <RichMarkdown
                      text={msg.text}
                      options={{
                        hindiMode: settings.hindiMode,
                        onLeafClick: (lid) => navigateToLeaf(lid, { subTab: 'notes' }),
                      }}
                    />
                  )}

                  {/* Clickable In-Book Leaf Citations */}
                  {msg.role === 'assistant' && msg.bookRefs && msg.bookRefs.length > 0 && (
                    <div className="mt-2.5 pt-2 border-t border-[var(--border-subtle)] flex flex-wrap gap-1.5">
                      {msg.bookRefs.map((ref) => (
                        <button
                          key={ref.leafId}
                          type="button"
                          onClick={() => navigateToLeaf(ref.leafId, { subTab: 'notes' })}
                          className="text-[10.5px] font-semibold px-2 py-0.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[#2E6A3E] hover:border-[#2E6A3E] cursor-pointer"
                        >
                          {ref.sectionNum ? `§${ref.sectionNum}` : ref.leafId} · {ref.title.slice(0, 26)}
                        </button>
                      ))}
                    </div>
                  )}

                  {/* 1-Click Save Q&A as Study Note (Available on EVERY Answer!) */}
                  {msg.role === 'assistant' && !msg.id.startsWith('err-') && (
                    <div className="mt-2.5 pt-2 border-t border-[var(--border-subtle)] flex items-center justify-between gap-2 flex-wrap">
                      <button
                        type="button"
                        onClick={() =>
                          savedMsgIds[msg.id] ? setAiDockTab('notes') : saveMessageAsNote(msg)
                        }
                        className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-[11px] font-bold cursor-pointer transition-colors ${
                          savedMsgIds[msg.id]
                            ? 'bg-emerald-600 text-white'
                            : 'bg-[var(--bg-surface)] border border-[#2E6A3E]/40 text-[#2E6A3E] hover:bg-[#2E6A3E] hover:text-white'
                        }`}
                      >
                        {savedMsgIds[msg.id] ? (
                          <>
                            <BookmarkCheck className="w-3.5 h-3.5" /> Saved to Notes · View
                          </>
                        ) : (
                          <>
                            <BookmarkPlus className="w-3.5 h-3.5" />
                            {activeContext?.sectionNum
                              ? `Save as Note (§${activeContext.sectionNum})`
                              : 'Save as Note'}
                          </>
                        )}
                      </button>

                      {msg.webSources && msg.webSources.length > 0 && msg.suggestedPinLeafId && (
                        <button
                          type="button"
                          disabled={pinnedIds[msg.id]}
                          onClick={() => {
                            pinWebUpdate({
                              leafId: msg.suggestedPinLeafId!,
                              unitId: msg.suggestedPinLeafId!.slice(0, 3),
                              title: msg.suggestedPinTitle || 'Pinned Live Web Update',
                              summary: msg.text.slice(0, 900),
                              sources: msg.webSources || [],
                              verifiedDate: msg.verifiedDate || new Date().toISOString().slice(0, 10),
                            });
                            setPinnedIds((prev) => ({ ...prev, [msg.id]: true }));
                          }}
                          className="text-[11px] font-bold text-[#2C5880] dark:text-sky-300 flex items-center gap-1 hover:underline cursor-pointer disabled:opacity-60"
                        >
                          <Pin className="w-3 h-3" />
                          {pinnedIds[msg.id]
                            ? `Pinned Update ✓`
                            : `Pin Live Update`}
                        </button>
                      )}
                    </div>
                  )}

                  {/* Clickable Live Web Sources */}
                  {msg.role === 'assistant' && msg.webSources && msg.webSources.length > 0 && (
                    <div className="mt-2 pt-1.5 border-t border-[var(--border-subtle)]/70 flex flex-wrap gap-1.5">
                      {msg.webSources.slice(0, 5).map((s, si) => (
                        <a
                          key={si}
                          href={s.url}
                          target="_blank"
                          rel="noreferrer"
                          className="text-[10.5px] font-semibold px-2 py-0.5 rounded-lg bg-sky-500/10 text-[#2C5880] dark:text-sky-300 hover:underline flex items-center gap-1"
                        >
                          <Globe className="w-3 h-3" /> {s.domain}
                        </a>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {sending && (
              <div className="flex items-center gap-2 text-xs text-[var(--ink-muted)] px-2">
                <Loader2 className="w-4 h-4 animate-spin text-[#3A4A9C]" />
                <span>
                  {chatMode === 'web'
                    ? 'Searching live web via Google Grounding…'
                    : `Searching ${manifest?.stats.leaves || 304} study lessons & thinking…`}
                </span>
              </div>
            )}
            <div ref={scrollEndRef} />
          </div>

          {/* Chat Composer */}
          <form
            onSubmit={(e) => {
              e.preventDefault();
              handleSendChat();
            }}
            className="p-3 border-t border-[var(--border-subtle)] bg-[var(--bg-surface)] flex items-end gap-2"
          >
            <button
              type="button"
              onClick={() => startDictation(false)}
              title="Speak to type your question"
              className={`p-2.5 rounded-xl border cursor-pointer shrink-0 ${
                dictating
                  ? 'bg-rose-600 text-white border-rose-600 animate-pulse'
                  : 'bg-[var(--bg-subtle)] border-[var(--border-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
              }`}
            >
              <Mic className="w-4 h-4" />
            </button>
            <textarea
              rows={1}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSendChat();
                }
              }}
              placeholder="Ask about this leaf, formulas, or latest 2026/27 news…"
              className="flex-1 resize-none max-h-28 px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] outline-none focus:border-[#3A4A9C]"
            />
            <button
              type="submit"
              disabled={sending || !input.trim()}
              className="p-2.5 rounded-xl bg-[#2E6A3E] hover:opacity-90 text-white disabled:opacity-40 cursor-pointer shrink-0"
            >
              <Send className="w-4 h-4" />
            </button>
          </form>
        </>
      )}
    </aside>
  );
}
