import React, { useEffect, useRef, useState } from 'react';
import {
  ArrowDown, ArrowLeft, ArrowUp, AudioLines, Brush, CalendarCheck, Check, ChevronDown, CircleHelp, Clapperboard, ExternalLink, Globe, GraduationCap, HeartPulse, History,
  KeyRound, Library, ListPlus, Loader2, Maximize2, Mic, MicOff, Minimize2, Newspaper, PhoneOff, Plus, Settings, Square, SquarePen, StickyNote, X,
  Zap, type LucideIcon,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { aboutStudent, askAgent, before, onScreen, systemPrompt, type ChatMessage } from '../lib/agent';
import { SKILLS, skillOf, suggestionsFor, type Skill, type Suggestion } from '../lib/agentSkills';
import { openTarget, runTool, toolDeclarations, type App, type Step, type Target } from '../lib/agentTools';
import { loadChats, newChat, saveChats, type Chat } from '../lib/chats';
import { loadSearchIndex } from '../lib/data';
import { canDictate, dictate as listen } from '../lib/dictation';
import { GeminiLiveVoiceClient, type VoiceStatus } from '../lib/geminiLive';
import { startLines, useLineState } from '../lib/lineStore';
import { aiErrorMessage } from '../lib/oneLinerAi';
import type { UserSettings } from '../types';
import { MessageView, plainText, speak, Working } from './ChatFeed';
import { ChatList } from './ChatList';
import { LeafMark } from './LeafMark';
import { SavedNotes } from './SavedNotes';

const ROUND = 'w-10 h-10 shrink-0 inline-flex items-center justify-center rounded-full cursor-pointer disabled:opacity-40 disabled:cursor-default';
const QUIET = `${ROUND} text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] hover:text-[var(--ink-primary)]`;
const BAR = 'min-h-10 inline-flex items-center gap-2 px-3 rounded-lg text-sm font-medium text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] hover:text-[var(--ink-primary)] cursor-pointer';
const CHIP =
  'min-h-9 inline-flex items-center gap-2 px-3.5 rounded-full border border-[var(--border-strong)] bg-[var(--bg-elevated)] text-sm text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer';

const SKILL_ICONS: Record<string, LucideIcon> = {
  'add-facts': ListPlus,
  'build-topic': Library,
  video: Clapperboard,
  'explain-lesson': GraduationCap,
  quiz: CircleHelp,
  recall: Zap,
  'plan-today': CalendarCheck,
  news: Newspaper,
  tidy: Brush,
  'fix-weak': HeartPulse,
};

const LANGUAGES: { id: UserSettings['tutorLang']; label: string; hint: string }[] = [
  { id: 'english-hindi', label: 'English', hint: 'Hindi key terms in brackets' },
  { id: 'hinglish', label: 'Hinglish', hint: 'Hindi in English letters' },
  { id: 'hindi', label: 'हिंदी', hint: 'Devanagari' },
];
const FOLLOW_UPS: Suggestion[] = [
  { title: 'Explain it more simply', ask: 'Explain it more simply.' },
  { title: 'Quiz me on this', ask: 'Quiz me on this.', skill: 'quiz' },
  { title: 'Add this to my one-liners', ask: 'Add this to my one-liners.', skill: 'add-facts' },
];

const greeting = () => {
  const hour = new Date().getHours();
  return hour < 5 ? 'Working late' : hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';
};

const isPhone = () => innerWidth < 640;

export function GeminiDock() {
  const appValue = useApp();
  const { state, activeTab, activeContext, aiOpen, setAiOpen, aiDockTab, setAiDockTab, pendingAiAction, clearPendingAiAction, updateSettings, setSettingsModalOpen } = appValue;
  const { settings } = state;
  const { working, user, open: openPlace, folders, videos, queue } = useLineState();
  const lineJob = working || queue.says;

  const [chats, setChats] = useState<Chat[]>(loadChats);
  const [chatId, setChatId] = useState(chats[0].id);
  const messages = chats.find((c) => c.id === chatId)?.messages ?? [];
  const [listOpen, setListOpen] = useState(false);
  const [wide, setWide] = useState(false);
  const [marked, setMarked] = useState(''); // words from the page, waiting for a question about them
  const [input, setInput] = useState('');
  const [web, setWeb] = useState(true);
  const [menu, setMenu] = useState<'' | 'skills' | 'style'>('');
  const [answering, setAnswering] = useState<{ id: string; since: number } | null>(null); // the message being written
  const [stage, setStage] = useState('');
  const [away, setAway] = useState(false); // the end of the chat is out of sight
  const [peek, setPeek] = useState(''); // shown over the page while the chat is closed on a phone
  const [keyDraft, setKeyDraft] = useState('');
  const [dictating, setDictating] = useState(false);

  const [voice, setVoice] = useState<{ status: VoiceStatus; message: string }>({ status: 'idle', message: '' });
  const [micLevel, setMicLevel] = useState(0);
  const [muted, setMuted] = useState(false);
  const client = useRef<GeminiLiveVoiceClient | null>(null);
  const turn = useRef({ user: '', assistant: '' }); // ids of the two messages of the spoken turn
  const inCall = ['connecting', 'listening', 'speaking'].includes(voice.status);

  const stop = useRef<AbortController | null>(null);
  const field = useRef<HTMLTextAreaElement>(null);
  const feed = useRef<HTMLDivElement>(null);
  /** What stays in view while an answer grows: its start, its end, or nothing once the student scrolls by hand. */
  const following = useRef<'' | 'start' | 'end'>('start');
  const end = useRef<HTMLDivElement>(null);
  const messagesNow = useRef(messages);
  messagesNow.current = messages;
  const chatNow = useRef(chatId);
  chatNow.current = chatId;

  /**
   * Changes a message in whichever chat it is, or adds it to the open chat when it is new: at the end, or
   * ahead of the message with the id `ahead`.
   */
  const put = (id: string, role: ChatMessage['role'], change: (m: ChatMessage) => Partial<ChatMessage>, ahead?: string) =>
    setChats((all) => {
      const home = all.find((c) => c.messages.some((m) => m.id === id))?.id;
      return all.map((c) => {
        if (c.id !== (home ?? chatNow.current)) return c;
        if (home) return { ...c, messages: c.messages.map((m) => (m.id === id ? { ...m, ...change(m) } : m)) };
        const fresh: ChatMessage = { id, role, text: '', createdAt: Date.now() };
        const at = c.messages.findIndex((m) => m.id === ahead);
        const place = at < 0 ? c.messages.length : at;
        return { ...c, messages: [...c.messages.slice(0, place), { ...fresh, ...change(fresh) }, ...c.messages.slice(place)] };
      });
    });
  const putStep = (id: string, step: Step) =>
    put(id, 'assistant', ({ steps = [] }) => ({
      steps: steps.some((s) => s.id === step.id) ? steps.map((s) => (s.id === step.id ? step : s)) : [...steps, step],
    }));

  const report = (text: string, open: Target) => {
    const id = crypto.randomUUID();
    put(id, 'assistant', () => ({ text, steps: [{ id, tool: 'make_one_liners', label: 'Work finished', state: 'done', open, moved: true }] }));
    setPeek(text);
  };
  const app: App = { ...appValue, report };
  const appNow = useRef(app);
  appNow.current = app;

  // Not for every word that streams in.
  useEffect(() => {
    const timer = setTimeout(() => saveChats(chats), 300);
    return () => clearTimeout(timer);
  }, [chats]);

  // Have the book and the lines ready before the first question.
  useEffect(() => {
    if (!aiOpen) return;
    startLines();
    loadSearchIndex().catch(() => {}); // asked for again, and reported, with the question
  }, [aiOpen]);

  const empty = messages.length === 0;
  const showing = aiDockTab === 'notes' ? 'notes' : listOpen ? 'chats' : 'chat';
  // Keep up with a growing answer, but never push its first line out of sight: it is read from the top.
  useEffect(() => {
    const box = feed.current;
    if (!box) return;
    box.scrollTop = box.scrollHeight;
    following.current = 'start';
    const keep = () => {
      if (!following.current) return;
      const turn = box.querySelector('.chat-turn:last-child')!.getBoundingClientRect().top;
      const text = [...box.querySelectorAll('.chat-turn:last-child .chat-prose')].at(-1)?.getBoundingClientRect().top;
      const bottom = box.scrollHeight - box.clientHeight;
      // The question stays as well, unless a long list of steps stands between it and the answer.
      const first = text === undefined ? Infinity : (text - turn < box.clientHeight * 0.4 ? turn : text) - box.getBoundingClientRect().top + box.scrollTop - 12;
      const top = following.current === 'end' ? bottom : Math.min(bottom, first);
      const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (top > box.scrollTop) box.scrollTo({ top, behavior: calm || top - box.scrollTop < 80 ? 'auto' : 'smooth' });
    };
    const growth = new ResizeObserver(keep);
    growth.observe(box.firstElementChild!);
    return () => growth.disconnect();
  }, [aiOpen, showing, chatId, empty]);
  // The end moves into a new element with every question.
  const asked = messages.filter((m) => m.role === 'user').at(-1)?.id;
  useEffect(() => {
    if (!end.current) return;
    const sight = new IntersectionObserver(([e]) => setAway(!e.isIntersecting), { root: feed.current, rootMargin: '0px 0px 60px' });
    sight.observe(end.current);
    return () => sight.disconnect();
  }, [aiOpen, showing, chatId, asked]);
  useEffect(() => {
    if (aiOpen) setPeek('');
  }, [aiOpen]);

  // An open menu closes on a tap anywhere else, or on Escape.
  useEffect(() => {
    if (!menu) return;
    const close = (e: Event) => {
      if (e instanceof KeyboardEvent ? e.key === 'Escape' : !(e.target as Element).closest('[data-menu]')) setMenu('');
    };
    document.addEventListener('pointerdown', close);
    document.addEventListener('keydown', close);
    return () => {
      document.removeEventListener('pointerdown', close);
      document.removeEventListener('keydown', close);
    };
  }, [menu]);

  // The field grows with what is typed.
  useEffect(() => {
    const el = field.current;
    if (!el) return;
    el.style.height = 'auto';
    el.style.height = `${Math.min(el.scrollHeight, 160)}px`;
  }, [input, aiOpen]);

  useEffect(
    () => () => {
      client.current?.stop();
      stop.current?.abort();
    },
    []
  );

  /** On a phone the chat covers the page, so it makes room once something was opened there. */
  const makeRoom = (text: string) => {
    if (!isPhone()) return;
    setPeek(plainText(text) || 'Done.');
    setAiOpen(false);
  };

  const startNew = () => {
    setListOpen(false);
    setAiDockTab('chat');
    setMarked('');
    if (messagesNow.current.length) {
      const chat = newChat();
      setChats((all) => [chat, ...all]);
      setChatId(chat.id);
    }
    if (!isPhone()) field.current?.focus();
  };
  const changeChats = (next: Chat[]) => {
    const all = next.length ? next : [newChat()];
    setChats(all);
    if (!all.some((c) => c.id === chatId)) setChatId(all[0].id);
  };

  /** `instead`: the answer that is asked for again and goes away. */
  const send = async (question: string, more: { skill?: Skill; web?: boolean; quote?: string; instead?: string; aloud?: boolean } = {}) => {
    const asked = question.trim();
    if (!asked || answering || !settings.geminiApiKey) return;
    setMarked('');
    if (inCall) {
      put(crypto.randomUUID(), 'user', () => ({ text: asked, quote: more.quote, voice: true }));
      turn.current = { user: crypto.randomUUID(), assistant: crypto.randomUUID() };
      client.current?.sendTextTurn(more.quote ? `About "${more.quote}": ${asked}` : asked);
      return;
    }
    following.current = 'start';
    const id = crypto.randomUUID();
    const since = Date.now();
    let history = messagesNow.current;
    if (more.instead) {
      // The question stays in the chat and goes along anew, so it is not part of what came before.
      history = history.slice(0, history.findIndex((m) => m.id === more.instead) - 1);
      setChats((all) => all.map((c) => ({ ...c, messages: c.messages.filter((m) => m.id !== more.instead) })));
    } else put(crypto.randomUUID(), 'user', () => ({ text: asked, quote: more.quote }));
    put(id, 'assistant', () => ({}));
    setAnswering({ id, since });
    const controller = (stop.current = new AbortController());
    let moved = false;
    try {
      const answer = await askAgent({
        question: asked,
        history,
        skill: more.skill,
        web: more.web ?? web,
        selected: more.quote,
        app: () => appNow.current,
        signal: controller.signal,
        onText: (text) => put(id, 'assistant', () => ({ text })),
        onStep: (step) => {
          moved ||= step.state === 'done' && !!step.moved;
          if (step.state === 'running') setStage(step.label);
          putStep(id, step);
        },
        onStage: setStage,
      });
      put(id, 'assistant', () => ({ ...answer, took: Math.round((Date.now() - since) / 1000) }));
      if (more.aloud) speak(answer.text, settings.tutorLang);
      if (moved) makeRoom(answer.text);
    } catch (e) {
      put(id, 'assistant', (m) => (controller.signal.aborted ? { text: m.text || 'Stopped.' } : { text: aiErrorMessage(e), failed: true }));
    } finally {
      setAnswering(null);
      setStage('');
    }
  };

  const startCall = async (skill?: Skill) => {
    client.current?.stop();
    stop.current?.abort();
    setMenu('');
    setMuted(false);
    setVoice({ status: 'connecting', message: 'Connecting' });
    const live = (client.current = new GeminiLiveVoiceClient());
    const newTurn = () => (turn.current = { user: crypto.randomUUID(), assistant: crypto.randomUUID() });
    newTurn();
    const start = appNow.current;
    const instructions = [
      await systemPrompt(start, web, skill),
      'THIS IS A VOICE CALL. Speak in one to three short sentences and let the student talk. Never read out ids, links or long lists. Say a short "one moment" before work that takes a while.',
      aboutStudent(start),
      onScreen(start),
      before(messagesNow.current, 8),
    ].join('\n\n');
    if (client.current !== live) return; // ended while getting ready
    await live.start({
      apiKey: settings.geminiApiKey,
      liveModel: settings.liveVoiceModel,
      voiceName: settings.voiceName,
      systemInstruction: instructions,
      tools: toolDeclarations(web),
      opening: !skill ? 'Greet me in one short sentence and ask what to do.' : skill.ask.endsWith(': ') ? `Help me with this: ${skill.title}. Ask me what you need.` : skill.ask,
      callbacks: {
        onStatusChange: (status, message = '') => setVoice({ status, message }),
        onMicLevel: setMicLevel,
        // What the student said can be written down later than the answer to it.
        onUserTranscript: (text) => put(turn.current.user, 'user', () => ({ text, voice: true }), turn.current.assistant),
        onModelTranscript: (text) => put(turn.current.assistant, 'assistant', () => ({ text, voice: true })),
        onTurnEnd: newTurn,
        runTool: async (name, args) => {
          const id = turn.current.assistant;
          const run = await runTool(name, args, appNow.current, (step) => {
            putStep(id, step);
            if (step.state === 'done' && step.moved && !step.undone) makeRoom(step.label);
          });
          put(id, 'assistant', (m) => ({
            voice: true,
            lessons: [...new Set([...(m.lessons ?? []), ...run.lessons])].slice(0, 4),
            sources: [...(m.sources ?? []), ...run.sources],
          }));
          return run.response;
        },
      },
    });
  };
  const endCall = () => {
    client.current?.stop();
    client.current = null;
    setVoice({ status: 'idle', message: '' });
    setMicLevel(0);
  };
  const toggleMute = () => {
    client.current?.setMuted(!muted);
    setMuted(!muted);
  };

  /** Into the field, or with `aloud` sent at once and the answer read out. */
  const dictate = (aloud = false) => {
    setDictating(true);
    listen(
      settings.tutorLang,
      (said) => (aloud ? send(said, { aloud: true }) : setInput((now) => (now ? `${now} ${said}` : said))),
      () => setDictating(false)
    );
  };

  // Buttons elsewhere on the site that ask the assistant something or start a call.
  useEffect(() => {
    if (!pendingAiAction) return;
    const { kind, prompt = '', mode, selectedText, skill: skillId } = pendingAiAction;
    const skill = skillId ? skillOf(skillId) : undefined;
    setListOpen(false);
    if (!settings.geminiApiKey || (kind === 'chat' && !prompt)) {
      setInput(prompt);
      setMarked(selectedText ?? '');
      field.current?.focus();
    } else if (kind === 'voice') startCall(skill);
    else send(mode === 'web' ? `Check on the web: ${prompt}` : prompt, { skill, web: mode === 'book' ? false : mode === 'web' || web, quote: selectedText });
    clearPendingAiAction();
  }, [pendingAiAction]);

  /** A skill or suggestion that was tapped. One that ends in a colon waits for the student to finish it. */
  const pick = ({ title, ask, skill }: Suggestion) => {
    setMenu('');
    if (inCall) return send(ask.endsWith(': ') ? title : ask);
    if (!ask.endsWith(': ')) return send(ask, { skill: skill ? skillOf(skill) : undefined });
    setInput(ask);
    field.current?.focus();
  };
  const submit = () => {
    if (!input.trim() || answering) return;
    send(input, { quote: marked || undefined, skill: SKILLS.find((s) => s.ask.endsWith(': ') && input.startsWith(s.ask)) });
    setInput('');
    setMenu('');
  };

  const callControls = (
    <>
      <button type="button" onClick={toggleMute} aria-pressed={muted} aria-label={muted ? 'Turn the microphone on' : 'Turn the microphone off'} className={QUIET}>
        {muted ? <MicOff className="w-5 h-5 text-[var(--trap-border)]" /> : <Mic className="w-5 h-5" />}
      </button>
      <button type="button" onClick={endCall} aria-label="End the call" className={`${ROUND} bg-[var(--trap-border)] text-white`}>
        <PhoneOff className="w-5 h-5" />
      </button>
    </>
  );
  const voiceSays = muted && inCall ? 'Microphone is off' : voice.message;
  const pulse = (
    <span aria-hidden="true" className="w-9 h-9 shrink-0 rounded-full bg-[var(--accent-tint)] flex items-center justify-center">
      <span
        className="w-4 h-4 rounded-full bg-[var(--fact-border)] transition-transform"
        style={{ transform: `scale(${voice.status === 'speaking' ? 1.5 : 1 + Math.min(0.9, micLevel * 6)})` }}
      />
    </span>
  );

  if (!aiOpen) {
    if (!inCall && !peek) return null;
    return (
      <div
        role="status"
        className="fixed z-40 bottom-18 lg:bottom-5 inset-x-3 sm:left-auto sm:w-96 rounded-xl border border-[var(--border-strong)] bg-[var(--bg-elevated)] shadow-[var(--shadow-float)] p-2 flex items-center gap-2 no-print"
      >
        {inCall && pulse}
        <button type="button" onClick={() => setAiOpen(true)} className="flex-1 min-w-0 min-h-10 px-2 text-left text-sm cursor-pointer">
          <span className="line-clamp-3">{peek || voiceSays}</span>
          <span className="block text-xs font-medium text-[var(--accent-default)]">Open the chat</span>
        </button>
        {inCall ? (
          callControls
        ) : (
          <button type="button" onClick={() => setPeek('')} aria-label="Close" className={QUIET}>
            <X className="w-5 h-5" />
          </button>
        )}
      </div>
    );
  }

  const last = messages.at(-1);
  const questionBefore = (i: number) => messages.slice(0, i).filter((m) => m.role === 'user').at(-1)?.text ?? '';
  const askAgain = (m: ChatMessage, i: number) =>
    m === last && !answering && !inCall && !m.voice && messages[i - 1]?.role === 'user' ? () => send(messages[i - 1].text, { instead: m.id, quote: messages[i - 1].quote }) : undefined;

  const place =
    openPlace && 'folder' in openPlace
      ? (openPlace.topic ?? folders.find((f) => f.id === openPlace.folder)?.title)
      : openPlace && 'video' in openPlace
        ? videos.find((v) => v.url === openPlace.video)?.title
        : openPlace && 'group' in openPlace
          ? openPlace.group
          : undefined;
  const here = suggestionsFor(activeTab, activeContext ? `§${activeContext.sectionNum} ${activeContext.leafTitle}` : undefined, place);
  const days = Math.ceil((Date.parse(settings.examDate) - Date.now()) / 86_400_000);

  const skillRow = ({ id, title, hint, ask }: Skill) => {
    const Icon = SKILL_ICONS[id];
    return (
      <button key={id} type="button" onClick={() => pick({ title, ask, skill: id })} className="w-full flex items-center gap-3 text-left px-3 py-2 rounded-xl hover:bg-[var(--bg-subtle)] cursor-pointer">
        <Icon className="w-4.5 h-4.5 shrink-0 text-[var(--accent-default)]" />
        <span className="min-w-0">
          <span className="block text-sm font-medium">{title}</span>
          <span className="block text-xs text-[var(--ink-muted)]">{hint}</span>
        </span>
      </button>
    );
  };
  const icon = (s: Suggestion) => {
    const Icon = SKILL_ICONS[s.skill ?? ''] ?? (/one-liner/i.test(s.title) ? ListPlus : /note/i.test(s.title) ? StickyNote : CircleHelp);
    return <Icon className="w-4.5 h-4.5 shrink-0 text-[var(--accent-default)]" />;
  };
  const choice = (label: string, hint: string, on: boolean, choose: () => void) => (
    <button key={label} type="button" aria-pressed={on} onClick={() => { choose(); setMenu(''); }} className="w-full flex items-center gap-3 text-left px-3 py-2 rounded-xl hover:bg-[var(--bg-subtle)] cursor-pointer">
      <span className="flex-1 min-w-0">
        <span className="block text-sm font-medium">{label}</span>
        <span className="block text-xs text-[var(--ink-muted)]">{hint}</span>
      </span>
      {on && <Check className="w-4.5 h-4.5 shrink-0 text-[var(--fact-border)]" />}
    </button>
  );
  const list = (
    <ChatList
      chats={chats}
      current={chatId}
      onNew={startNew}
      onChange={changeChats}
      onOpen={(id) => {
        setChatId(id);
        setListOpen(false);
      }}
    />
  );

  const turns: ChatMessage[][] = [];
  for (const m of messages) {
    if (m.role === 'user' || !turns.length) turns.push([m]);
    else turns.at(-1)!.push(m);
  }
  const suggestions = [...here, ...['add-facts', 'video', 'quiz', 'fix-weak'].filter((id) => !here.some((h) => h.skill === id)).map((id) => ({ ...skillOf(id), skill: id }))].slice(0, 5);
  const middle = empty && wide;

  const start = (
    <div className={`w-full max-w-3xl mx-auto px-4 flex flex-col ${middle ? 'items-center pb-6' : 'flex-1 min-h-0 overflow-y-auto pb-2'}`}>
      <div className={middle ? 'flex items-center gap-3' : 'm-auto py-6 text-center'}>
        <LeafMark className={middle ? 'w-9 h-9' : 'w-9 h-9 mx-auto mb-3'} />
        <h2 className={`font-editorial leading-tight font-medium ${middle ? 'text-4xl' : 'text-[1.7rem]'}`}>
          {greeting()}
          {user?.name && `, ${user.name}`}
        </h2>
        {!middle && days > 0 && <p className="mt-2 text-[15px] text-[var(--ink-secondary)]">{days} days to the exam. What shall we do first?</p>}
      </div>
      {!middle && (
        <ul>
          {suggestions.map((s) => (
            <li key={s.title}>
              <button type="button" onClick={() => pick(s)} className="w-full min-h-11 flex items-center gap-3 px-3 rounded-xl text-left text-[15px] text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] hover:text-[var(--ink-primary)] cursor-pointer">
                {icon(s)} <span className="min-w-0 py-1.5 leading-snug">{s.title}</span>
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );

  const conversation = (
    <div
      ref={feed}
      role="log"
      onWheel={(e) => e.deltaY < 0 && (following.current = '')}
      onTouchMove={() => (following.current = '')}
      onScroll={(e) => {
        const { scrollHeight, scrollTop, clientHeight } = e.currentTarget;
        if (!following.current && scrollHeight - scrollTop - clientHeight < 4) following.current = 'end';
      }}
      className="chat-feed chat-scroll flex-1 min-h-0 overflow-y-auto overscroll-contain"
    >
      <div className="max-w-3xl mx-auto px-4 pt-3 pb-7 space-y-8">
        {turns.map((turn) => (
          <div key={turn[0].id} className="chat-turn space-y-5">
            {turn.map((m) => {
              const i = messages.indexOf(m);
              return (
                <MessageView
                  key={m.id}
                  message={m}
                  question={questionBefore(i)}
                  working={m.id === answering?.id}
                  last={m === last}
                  onRetry={askAgain(m, i)}
                  onEdit={(text) => {
                    setInput(text);
                    field.current?.focus();
                  }}
                  onLeave={() => setAiOpen(false)}
                />
              );
            })}
            {turn.at(-1) === last && (
              <>
                {answering && stage && last?.id === answering.id && <Working stage={stage} since={answering.since} />}
                {!answering && !inCall && last?.role === 'assistant' && !last.failed && last.text.length > 200 && settings.geminiApiKey && (
                  <div className="chat-in flex flex-wrap gap-2">
                    {FOLLOW_UPS.map((f) => (
                      <button key={f.title} type="button" onClick={() => pick(f)} className={CHIP}>
                        {f.title}
                      </button>
                    ))}
                  </div>
                )}
                <div ref={end} />
              </>
            )}
          </div>
        ))}
      </div>
    </div>
  );

  return (
    <aside
      aria-label="Study Assistant"
      className={`fixed inset-y-0 right-0 z-40 w-full ${wide ? '' : 'sm:w-[410px] xl:w-[430px] sm:border-l'} bg-[var(--bg-surface)] text-[var(--ink-primary)] border-[var(--border-strong)] flex no-print`}
    >
      {wide && <div className="hidden lg:flex w-72 shrink-0 border-r border-[var(--border-subtle)] bg-[var(--bg-subtle)]">{list}</div>}
      <div className="flex-1 min-w-0 flex flex-col">
        <header className="h-14 shrink-0 px-2 flex items-center">
          {showing === 'chat' ? (
            <>
              <button type="button" onClick={() => setListOpen(true)} className={`${BAR} ${wide ? 'lg:hidden' : ''}`}>
                <History className="w-4.5 h-4.5" /> Chats
              </button>
              <button type="button" onClick={startNew} className={`${BAR} ${wide ? 'lg:hidden' : ''}`}>
                <SquarePen className="w-4.5 h-4.5" /> New chat
              </button>
              {wide && !empty && <p className="max-lg:hidden min-w-0 truncate px-3 text-sm font-medium text-[var(--ink-secondary)]">{questionBefore(messages.length)}</p>}
            </>
          ) : (
            <button
              type="button"
              onClick={() => {
                setListOpen(false);
                setAiDockTab('chat');
              }}
              className={BAR}
            >
              <ArrowLeft className="w-4.5 h-4.5" /> Back to the chat
            </button>
          )}
          <span className="flex-1" />
          {showing !== 'notes' && (
            <button type="button" onClick={() => setAiDockTab('notes')} title="Saved notes" aria-label={`Saved notes, ${state.savedNotes.length}`} className={`${QUIET} relative`}>
              <StickyNote className="w-4.5 h-4.5" />
              {state.savedNotes.length > 0 && (
                <span aria-hidden="true" className="absolute top-0.5 right-0 min-w-4 h-4 px-1 rounded-full bg-[var(--accent-tint)] text-[10px] leading-4 font-semibold text-[var(--accent-default)] tabular-nums">
                  {state.savedNotes.length}
                </span>
              )}
            </button>
          )}
          <button type="button" onClick={() => setWide(!wide)} title={wide ? 'Beside the page' : 'Full page'} aria-label={wide ? 'Show beside the page' : 'Show on the full page'} className={`${QUIET} max-sm:hidden`}>
            {wide ? <Minimize2 className="w-4.5 h-4.5" /> : <Maximize2 className="w-4.5 h-4.5" />}
          </button>
          <button type="button" onClick={() => setAiOpen(false)} title="Close" aria-label="Close the assistant" className={QUIET}>
            <X className="w-5 h-5" />
          </button>
        </header>

        {showing === 'notes' && <SavedNotes />}
        {showing === 'chats' && list}
        {showing === 'chat' && (
          <div className={`flex-1 min-h-0 flex flex-col ${middle ? 'justify-center pb-[16vh]' : ''}`}>
            {empty ? start : conversation}
            <div className="relative shrink-0 w-full max-w-3xl mx-auto px-3 pb-3 space-y-2">
              {away && !empty && (
                <button
                  type="button"
                  onClick={() => {
                    following.current = 'end';
                    feed.current!.scrollTo({ top: feed.current!.scrollHeight, behavior: 'smooth' });
                  }}
                  aria-label="Go to the end of the chat"
                  className={`${ROUND} chat-in absolute -top-12 left-1/2 -ml-5 border border-[var(--border-strong)] bg-[var(--bg-elevated)] shadow-[var(--shadow-float)]`}
                >
                  <ArrowDown className="w-4.5 h-4.5" />
                </button>
              )}
              {menu && (
                <div
                  data-menu
                  className={`chat-in chat-scroll absolute bottom-full z-10 mb-1 overflow-y-auto rounded-2xl border border-[var(--border-strong)] bg-[var(--bg-elevated)] shadow-[var(--shadow-float)] p-2 ${middle ? 'max-h-[36vh]' : 'max-h-[65vh]'} ${menu === 'skills' ? 'left-3 right-3 sm:right-auto sm:w-96' : 'right-3 w-72'}`}
                >
                  {menu === 'skills' ? (
                    SKILLS.map(skillRow)
                  ) : (
                    <>
                      {LANGUAGES.map((l) => choice(l.label, l.hint, settings.tutorLang === l.id, () => updateSettings({ tutorLang: l.id })))}
                      <div className="my-2 border-t border-[var(--border-subtle)]" />
                      {choice('Short', 'Quick, and uses less of your free limit', settings.tokenSaver, () => updateSettings({ tokenSaver: true }))}
                      {choice('Detailed', 'Takes longer', !settings.tokenSaver, () => updateSettings({ tokenSaver: false }))}
                      <div className="my-2 border-t border-[var(--border-subtle)]" />
                      <button type="button" onClick={() => { setMenu(''); setSettingsModalOpen(true); }} className={`${BAR} w-full`}>
                        <Settings className="w-4.5 h-4.5" /> Key, models and memory
                      </button>
                    </>
                  )}
                </div>
              )}

              {lineJob && (
                <button
                  type="button"
                  onClick={() => {
                    openTarget({ tab: 'one-liners' }, appValue);
                    if (isPhone()) setAiOpen(false);
                  }}
                  className="w-full flex items-center gap-2.5 px-3.5 py-2.5 rounded-xl bg-[var(--bg-subtle)] text-left text-sm cursor-pointer"
                >
                  <Loader2 className="w-4 h-4 shrink-0 animate-spin text-[var(--ink-muted)]" />
                  <span className="flex-1 min-w-0">One-liners: {lineJob}…</span>
                  <ExternalLink className="w-4 h-4 shrink-0 text-[var(--ink-muted)]" />
                </button>
              )}

              {inCall && (
                <div className="flex items-center gap-2 p-2 rounded-2xl bg-[var(--bg-subtle)]" role="status">
                  {pulse}
                  <span className="flex-1 text-sm">
                    <span className="font-semibold">{voiceSays}</span>
                    <span className="block text-xs text-[var(--ink-muted)]">Talk in Hindi or English. You can interrupt at any time.</span>
                  </span>
                  {callControls}
                </div>
              )}
              {voice.status === 'error' && (
                <div role="alert" className="text-sm rounded-xl px-3 py-2.5 bg-[var(--trap-bg)] text-[var(--trap-ink)]">
                  {voice.message}{' '}
                  {canDictate && (
                    <button type="button" onClick={() => dictate(true)} className="font-semibold underline cursor-pointer">
                      {dictating ? 'Listening' : 'Speak in turns instead'}
                    </button>
                  )}
                </div>
              )}

              {!settings.geminiApiKey ? (
                <form
                  className="chat-card p-4 space-y-3"
                  onSubmit={(e) => {
                    e.preventDefault();
                    updateSettings({ geminiApiKey: keyDraft.trim() });
                    setKeyDraft('');
                  }}
                >
                  <p className="text-sm flex gap-2">
                    <KeyRound className="w-4 h-4 mt-0.5 shrink-0" /> The assistant needs your free Google AI Studio key. It stays in this browser.
                  </p>
                  <input
                    type="password"
                    value={keyDraft}
                    onChange={(e) => setKeyDraft(e.target.value)}
                    aria-label="Google AI Studio key"
                    placeholder="Paste the key here"
                    required
                    className="w-full px-3 py-2 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-strong)] text-base"
                  />
                  <div className="flex items-center justify-between gap-2">
                    <a href="https://aistudio.google.com/apikey" target="_blank" rel="noreferrer" className="text-sm underline underline-offset-2">
                      Get a free key
                    </a>
                    <button type="submit" className="min-h-10 px-4 rounded-lg bg-[#2E6A3E] text-white text-sm font-semibold cursor-pointer">
                      Save key
                    </button>
                  </div>
                </form>
              ) : (
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    submit();
                  }}
                  className="chat-card p-2"
                >
                  {marked && (
                    <div className="flex items-start gap-2 mx-1 mt-1 mb-1 pl-3 border-l-2 border-[var(--fact-border)]">
                      <p className="flex-1 text-[13px] leading-snug text-[var(--ink-secondary)] line-clamp-3">{marked}</p>
                      <button type="button" onClick={() => setMarked('')} aria-label="Leave out the marked words" className="w-8 h-8 shrink-0 inline-flex items-center justify-center rounded-lg text-[var(--ink-muted)] cursor-pointer">
                        <X className="w-4 h-4" />
                      </button>
                    </div>
                  )}
                  <textarea
                    ref={field}
                    rows={1}
                    value={input}
                    onChange={(e) => {
                      setInput(e.target.value);
                      setMenu(e.target.value === '/' ? 'skills' : '');
                    }}
                    onKeyDown={(e) => {
                      if (e.key !== 'Enter' || e.shiftKey || e.nativeEvent.isComposing) return;
                      e.preventDefault();
                      submit();
                    }}
                    aria-label="Message to the assistant"
                    placeholder={dictating ? 'Listening…' : marked ? 'What do you want to know about it?' : 'Ask, or say what to do'}
                    className="chat-scroll block w-full resize-none px-2.5 pt-2 pb-1 text-base leading-normal bg-transparent outline-none placeholder:text-[var(--ink-muted)]"
                  />
                  <div className="flex items-center gap-0.5">
                    <button type="button" data-menu onClick={() => setMenu(menu === 'skills' ? '' : 'skills')} aria-expanded={menu === 'skills'} title="Skills" aria-label="Skills" className={QUIET}>
                      <Plus className={`w-5 h-5 transition-transform ${menu === 'skills' ? 'rotate-45' : ''}`} />
                    </button>
                    <button
                      type="button"
                      onClick={() => setWeb(!web)}
                      aria-pressed={web}
                      title={web ? 'The assistant may search the web' : 'Only the book and your own content'}
                      className={`min-h-9 px-2.5 rounded-full inline-flex items-center gap-1.5 text-sm cursor-pointer hover:bg-[var(--bg-subtle)] ${web ? 'text-[var(--accent-default)] font-medium' : 'text-[var(--ink-muted)]'}`}
                    >
                      <Globe className="w-4 h-4" /> {web ? 'Web on' : 'Web off'}
                    </button>
                    <span className="flex-1" />
                    <button type="button" data-menu onClick={() => setMenu(menu === 'style' ? '' : 'style')} aria-expanded={menu === 'style'} aria-label="Answer style" className="min-h-9 px-2 rounded-full inline-flex items-center gap-1 text-sm whitespace-nowrap text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)] cursor-pointer">
                      {settings.tokenSaver ? 'Short' : 'Detailed'}
                      <ChevronDown className={`w-3.5 h-3.5 transition-transform ${menu === 'style' ? 'rotate-180' : ''}`} />
                    </button>
                    {canDictate && !inCall && (
                      <button type="button" onClick={() => dictate()} title="Dictate" aria-label="Dictate" className={`${QUIET} ${dictating ? 'text-[var(--trap-border)] animate-pulse' : ''}`}>
                        <Mic className="w-5 h-5" />
                      </button>
                    )}
                    {answering ? (
                      <button type="button" onClick={() => stop.current?.abort()} title="Stop" aria-label="Stop" className={`${ROUND} bg-[var(--ink-primary)] text-[var(--bg-canvas)]`}>
                        <Square className="w-3.5 h-3.5 fill-current" />
                      </button>
                    ) : input.trim() || inCall ? (
                      <button type="submit" disabled={!input.trim()} title="Send" aria-label="Send" className={`${ROUND} bg-[#2E6A3E] text-white`}>
                        <ArrowUp className="w-5 h-5" />
                      </button>
                    ) : (
                      <button type="button" onClick={() => startCall()} title="Talk to the assistant" aria-label="Talk to the assistant" className={`${ROUND} bg-[#2E6A3E] text-white`}>
                        <AudioLines className="w-5 h-5" />
                      </button>
                    )}
                  </div>
                </form>
              )}
            </div>
            {middle && (
              <div className="w-full max-w-3xl mx-auto px-3 pt-2 flex flex-wrap justify-center gap-2">
                {suggestions.map((s) => (
                  <button key={s.title} type="button" onClick={() => pick(s)} className={`${CHIP} max-w-full`}>
                    {icon(s)} <span className="truncate">{s.title}</span>
                  </button>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </aside>
  );
}
