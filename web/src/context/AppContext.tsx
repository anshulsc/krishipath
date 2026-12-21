import React, { createContext, useCallback, useContext, useEffect, useState } from 'react';
import type {
  ActiveTab,
  CurrentAffairsItem,
  FlashcardItem,
  PastNote,
  LeafStatus,
  Manifest,
  MockAttemptRecord,
  PinnedWebUpdate,
  QuestionItem,
  SavedAiNote,
  SearchDoc,
  UserSettings,
} from '../types';
import { loadManifest, loadSearchIndex } from '../lib/data';
import { reviewCard, type ReviewRating } from '../lib/fsrs';
import {
  exportBackupJson,
  importBackupJson,
  loadPersistedState,
  savePersistedState,
  type PersistedState,
} from '../lib/storage';

export interface ActiveReadingContext {
  bookId: 'prelims' | 'mains';
  unitId: string;
  chapterTitle: string;
  leafId: string;
  sectionNum: string;
  leafTitle: string;
  leafExcerpt: string;
}

export interface PendingAiAction {
  id: number;
  kind: 'chat' | 'voice';
  prompt?: string;
  mode?: 'book' | 'web' | 'hybrid';
  selectedText?: string;
  /** Skill to start with. */
  skill?: string;
}

export interface AppContextValue {
  manifest: Manifest | null;
  searchIndex: SearchDoc[];
  state: PersistedState;
  activeTab: ActiveTab;
  setActiveTab: (tab: ActiveTab) => void;
  selectedBook: 'prelims' | 'mains';
  selectedUnitId: string;
  selectedLeafId: string;
  chapterSubTab: string;
  setChapterSubTab: (tab: string) => void;
  openFigureModal: { unitId: string; figNum: string } | null;
  setOpenFigureModal: (v: { unitId: string; figNum: string } | null) => void;
  navigateToLeaf: (leafId: string, opts?: { subTab?: string; figureNum?: string }) => void;
  navigateToChapter: (unitId: string, subTab?: string) => void;
  activeContext: ActiveReadingContext | null;
  setActiveContext: (ctx: ActiveReadingContext | null) => void;

  // Gemini Dock & Settings
  aiOpen: boolean;
  setAiOpen: (open: boolean) => void;
  aiDockTab: 'chat' | 'notes';
  setAiDockTab: (tab: 'chat' | 'notes') => void;
  pendingAiAction: PendingAiAction | null;
  /** Asks the assistant. Without a prompt, the marked text waits in the chat for the student's own question. */
  triggerAiChat: (prompt: string, opts?: { mode?: 'book' | 'web' | 'hybrid'; selectedText?: string; skill?: string }) => void;
  triggerAiVoice: (skill?: string) => void;
  clearPendingAiAction: () => void;
  settingsModalOpen: boolean;
  setSettingsModalOpen: (open: boolean) => void;
  cmdPaletteOpen: boolean;
  setCmdPaletteOpen: (open: boolean) => void;

  // State mutators
  updateSettings: (patch: Partial<UserSettings>) => void;
  setLeafStatus: (leafId: string, status: LeafStatus) => void;
  recordPracticeAnswer: (q: QuestionItem, selected: string, isCorrect: boolean) => void;
  recordFlashcardReview: (cardId: string, rating: ReviewRating) => void;
  addCustomCards: (cards: Omit<FlashcardItem, 'id'>[]) => FlashcardItem[];
  removeCustomCards: (ids: string[]) => void;
  addMockAttempt: (attempt: MockAttemptRecord, wrongQuestions: QuestionItem[]) => void;
  pinWebUpdate: (update: Omit<PinnedWebUpdate, 'id'>) => void;
  removePinnedUpdate: (id: string) => void;
  removeHighlight: (id: string) => void;
  /** A deleted note comes back as it was when it is added again with its id and date. */
  addSavedNote: (note: Omit<SavedAiNote, 'id' | 'createdAt'> & Partial<SavedAiNote>) => SavedAiNote;
  /** With `by`, the old words are kept in the note's history. */
  updateSavedNote: (id: string, patch: Partial<Pick<SavedAiNote, 'question' | 'answer' | 'past'>>, by?: PastNote['by']) => void;
  removeSavedNote: (id: string) => void;
  addLiveCurrentAffairs: (items: CurrentAffairsItem[]) => void;
  clearMistake: (qId: string) => void;
  exportProgress: () => string;
  importProgress: (jsonText: string) => void;
}

const AppContext = createContext<AppContextValue | null>(null);

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [manifest, setManifest] = useState<Manifest | null>(null);
  const [searchIndex, setSearchIndex] = useState<SearchDoc[]>([]);
  const [state, setState] = useState<PersistedState>(() => loadPersistedState());

  const [activeTab, setActiveTab] = useState<ActiveTab>('dashboard');
  const [selectedBook, setSelectedBook] = useState<'prelims' | 'mains'>(state.lastVisited.bookId);
  const [selectedUnitId, setSelectedUnitId] = useState<string>(state.lastVisited.unitId);
  const [selectedLeafId, setSelectedLeafId] = useState<string>(state.lastVisited.leafId);
  const [chapterSubTab, setChapterSubTab] = useState<string>('notes');
  const [openFigureModal, setOpenFigureModal] = useState<{ unitId: string; figNum: string } | null>(null);
  const [activeContext, setActiveContext] = useState<ActiveReadingContext | null>(null);

  const [aiOpen, setAiOpen] = useState<boolean>(false);
  const [aiDockTab, setAiDockTab] = useState<'chat' | 'notes'>('chat');
  const [pendingAiAction, setPendingAiAction] = useState<PendingAiAction | null>(null);
  const [settingsModalOpen, setSettingsModalOpen] = useState<boolean>(false);
  const [cmdPaletteOpen, setCmdPaletteOpen] = useState<boolean>(false);

  // Load manifest + search index once
  useEffect(() => {
    loadManifest().then(setManifest).catch(console.error);
    loadSearchIndex().then(setSearchIndex).catch(console.error);
  }, []);

  // Sync theme attribute to <html>
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', state.settings.theme);
  }, [state.settings.theme]);

  // Persist state on change
  useEffect(() => {
    savePersistedState(state);
  }, [state]);

  // Global Cmd+K / Ctrl+K shortcut
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setCmdPaletteOpen((prev) => !prev);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  const updateState = useCallback((fn: (prev: PersistedState) => PersistedState) => {
    setState((prev) => fn(prev));
  }, []);

  const navigateToChapter = useCallback(
    (unitId: string, subTab = 'notes') => {
      const bookId: 'prelims' | 'mains' = unitId.startsWith('P') ? 'prelims' : 'mains';
      let firstLeaf = `${unitId}.T01.S01`;
      if (manifest) {
        const book = manifest.books[bookId];
        for (const p of book.parts) {
          const ch = p.chapters.find((c) => c.unitId === unitId);
          if (ch && ch.topics[0]?.leaves[0]) {
            firstLeaf = ch.topics[0].leaves[0].id;
            break;
          }
        }
      }
      setSelectedBook(bookId);
      setSelectedUnitId(unitId);
      setSelectedLeafId(firstLeaf);
      setChapterSubTab(subTab);
      setActiveTab('study');
      updateState((prev) => ({
        ...prev,
        lastVisited: { bookId, unitId, leafId: firstLeaf },
      }));
    },
    [manifest, updateState]
  );

  const navigateToLeaf = useCallback(
    (leafId: string, opts?: { subTab?: string; figureNum?: string }) => {
      if (!leafId) return;
      const unitId = leafId.slice(0, 3);
      const bookId: 'prelims' | 'mains' = unitId.startsWith('P') ? 'prelims' : 'mains';
      setSelectedBook(bookId);
      setSelectedUnitId(unitId);
      setSelectedLeafId(leafId);
      setChapterSubTab(opts?.subTab || 'notes');
      setActiveTab('study');
      if (opts?.figureNum) {
        setOpenFigureModal({ unitId, figNum: opts.figureNum });
      }
      updateState((prev) => ({
        ...prev,
        lastVisited: { bookId, unitId, leafId },
        leafStatus:
          !prev.leafStatus[leafId] || prev.leafStatus[leafId] === 'unread'
            ? { ...prev.leafStatus, [leafId]: 'reading' }
            : prev.leafStatus,
      }));
    },
    [updateState]
  );

  const triggerAiChat = useCallback(
    (prompt: string, opts?: { mode?: 'book' | 'web' | 'hybrid'; selectedText?: string; skill?: string }) => {
      setAiDockTab('chat');
      setAiOpen(true);
      setPendingAiAction({
        id: Date.now(),
        kind: 'chat',
        prompt,
        mode: opts?.mode || 'hybrid',
        selectedText: opts?.selectedText,
        skill: opts?.skill,
      });
    },
    []
  );

  const triggerAiVoice = useCallback((skill?: string) => {
    setAiDockTab('chat');
    setAiOpen(true);
    setPendingAiAction({
      id: Date.now(),
      kind: 'voice',
      skill,
    });
  }, []);

  const clearPendingAiAction = useCallback(() => setPendingAiAction(null), []);

  const updateSettings = useCallback(
    (patch: Partial<UserSettings>) => {
      updateState((prev) => ({ ...prev, settings: { ...prev.settings, ...patch } }));
    },
    [updateState]
  );

  const setLeafStatus = useCallback(
    (leafId: string, status: LeafStatus) => {
      updateState((prev) => ({
        ...prev,
        leafStatus: { ...prev.leafStatus, [leafId]: status },
      }));
    },
    [updateState]
  );

  const recordPracticeAnswer = useCallback(
    (q: QuestionItem, selected: string, isCorrect: boolean) => {
      updateState((prev) => {
        const nextMistakes = isCorrect
          ? prev.mistakes.filter((m) => m.id !== q.id)
          : prev.mistakes.some((m) => m.id === q.id)
            ? prev.mistakes
            : [q, ...prev.mistakes].slice(0, 250);
        return {
          ...prev,
          practiceDone: {
            ...prev.practiceDone,
            [q.id]: { selected, correct: isCorrect, at: Date.now() },
          },
          mistakes: nextMistakes,
        };
      });
    },
    [updateState]
  );

  const recordFlashcardReview = useCallback(
    (cardId: string, rating: ReviewRating) => {
      updateState((prev) => ({
        ...prev,
        fsrs: {
          ...prev.fsrs,
          [cardId]: reviewCard(prev.fsrs[cardId], rating),
        },
      }));
    },
    [updateState]
  );

  const addCustomCards = useCallback(
    (cards: Omit<FlashcardItem, 'id'>[]) => {
      const full = cards.map((card) => ({ ...card, id: `custom-${crypto.randomUUID()}` }));
      updateState((prev) => ({ ...prev, customCards: [...full, ...prev.customCards] }));
      return full;
    },
    [updateState]
  );
  const removeCustomCards = useCallback(
    (ids: string[]) => {
      updateState((prev) => ({ ...prev, customCards: prev.customCards.filter((c) => !ids.includes(c.id)) }));
    },
    [updateState]
  );

  const addMockAttempt = useCallback(
    (attempt: MockAttemptRecord, wrongQuestions: QuestionItem[]) => {
      updateState((prev) => {
        const existingIds = new Set(prev.mistakes.map((m) => m.id));
        const added = wrongQuestions.filter((q) => !existingIds.has(q.id));
        // Auto-flag leaves with wrong questions as 'weak' unless mastered
        const nextLeafStatus = { ...prev.leafStatus };
        for (const wq of wrongQuestions) {
          if (wq.leafId && nextLeafStatus[wq.leafId] !== 'mastered') {
            nextLeafStatus[wq.leafId] = 'weak';
          }
        }
        return {
          ...prev,
          mockAttempts: [attempt, ...prev.mockAttempts].slice(0, 50),
          mistakes: [...added, ...prev.mistakes].slice(0, 250),
          leafStatus: nextLeafStatus,
        };
      });
    },
    [updateState]
  );

  const pinWebUpdate = useCallback(
    (update: Omit<PinnedWebUpdate, 'id'>) => {
      const full: PinnedWebUpdate = { ...update, id: `pin-${Date.now()}` };
      updateState((prev) => ({
        ...prev,
        pinnedUpdates: [full, ...prev.pinnedUpdates],
      }));
    },
    [updateState]
  );

  const removePinnedUpdate = useCallback(
    (id: string) => {
      updateState((prev) => ({
        ...prev,
        pinnedUpdates: prev.pinnedUpdates.filter((p) => p.id !== id),
      }));
    },
    [updateState]
  );

  const removeHighlight = useCallback(
    (id: string) => {
      updateState((prev) => ({
        ...prev,
        highlights: prev.highlights.filter((h) => h.id !== id),
      }));
    },
    [updateState]
  );

  const addSavedNote = useCallback(
    (note: Omit<SavedAiNote, 'id' | 'createdAt'> & Partial<SavedAiNote>): SavedAiNote => {
      const full: SavedAiNote = {
        id: `snote-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        createdAt: Date.now(),
        ...note,
      };
      updateState((prev) => ({
        ...prev,
        savedNotes: [full, ...prev.savedNotes].slice(0, 400),
      }));
      return full;
    },
    [updateState]
  );

  const updateSavedNote = useCallback(
    (id: string, patch: Partial<Pick<SavedAiNote, 'question' | 'answer' | 'past'>>, by?: PastNote['by']) => {
      const change = (n: SavedAiNote): SavedAiNote => {
        const next = { ...n, ...patch };
        if (!by || (next.question === n.question && next.answer === n.answer)) return next;
        return { ...next, past: [...(n.past ?? []), { at: Date.now(), by, question: n.question, answer: n.answer }].slice(-10) };
      };
      updateState((prev) => ({
        ...prev,
        savedNotes: prev.savedNotes.map((n) => (n.id === id ? change(n) : n)),
      }));
    },
    [updateState]
  );

  const removeSavedNote = useCallback(
    (id: string) => {
      updateState((prev) => ({
        ...prev,
        savedNotes: prev.savedNotes.filter((n) => n.id !== id),
      }));
    },
    [updateState]
  );

  const addLiveCurrentAffairs = useCallback(
    (items: CurrentAffairsItem[]) => {
      updateState((prev) => ({
        ...prev,
        liveCurrentAffairs: [...items, ...prev.liveCurrentAffairs].slice(0, 60),
      }));
    },
    [updateState]
  );

  const clearMistake = useCallback(
    (qId: string) => {
      updateState((prev) => ({
        ...prev,
        mistakes: prev.mistakes.filter((m) => m.id !== qId),
      }));
    },
    [updateState]
  );

  const exportProgress = useCallback(() => exportBackupJson(state), [state]);
  const importProgress = useCallback(
    (jsonText: string) => {
      const next = importBackupJson(jsonText, state.settings.geminiApiKey);
      setState(next);
    },
    [state.settings.geminiApiKey]
  );

  return (
    <AppContext.Provider
      value={{
        manifest,
        searchIndex,
        state,
        activeTab,
        setActiveTab,
        selectedBook,
        selectedUnitId,
        selectedLeafId,
        chapterSubTab,
        setChapterSubTab,
        openFigureModal,
        setOpenFigureModal,
        navigateToLeaf,
        navigateToChapter,
        activeContext,
        setActiveContext,
        aiOpen,
        setAiOpen,
        aiDockTab,
        setAiDockTab,
        pendingAiAction,
        triggerAiChat,
        triggerAiVoice,
        clearPendingAiAction,
        settingsModalOpen,
        setSettingsModalOpen,
        cmdPaletteOpen,
        setCmdPaletteOpen,
        updateSettings,
        setLeafStatus,
        recordPracticeAnswer,
        recordFlashcardReview,
        addCustomCards,
        removeCustomCards,
        addMockAttempt,
        pinWebUpdate,
        removePinnedUpdate,
        removeHighlight,
        addSavedNote,
        updateSavedNote,
        removeSavedNote,
        addLiveCurrentAffairs,
        clearMistake,
        exportProgress,
        importProgress,
      }}
    >
      {children}
    </AppContext.Provider>
  );
}

export function useApp() {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error('useApp must be used inside AppProvider');
  return ctx;
}
