import type {
  CurrentAffairsItem,
  FlashcardItem,
  FSRSCardState,
  HighlightNote,
  LeafStatus,
  MockAttemptRecord,
  PinnedWebUpdate,
  QuestionItem,
  SavedAiNote,
  UserSettings,
} from '../types';

import { adoptKey } from './geminiKeys';

const STORAGE_KEY = 'krishipath_icar_2026_state_v1';

export const DEFAULT_CHAT_MODEL = 'gemini-3.5-flash-lite';
export const DEFAULT_LIVE_MODEL = 'gemini-4-live';

const LEGACY_CHAT_MODELS = new Set([
  'gemini-2.5-flash',
  'gemini-2.5-pro',
  'gemini-2.0-flash',
  'gemini-1.5-flash',
  'gemini-1.5-pro',
]);

const LEGACY_LIVE_MODELS = new Set([
  'gemini-2.5-flash-native-audio-preview-12-2025',
  'gemini-live-2.5-flash-preview',
  'gemini-2.0-flash-live-001',
]);

export interface PersistedState {
  leafStatus: Record<string, LeafStatus>;
  fsrs: Record<string, FSRSCardState>;
  mistakes: QuestionItem[];
  customCards: FlashcardItem[];
  mockAttempts: MockAttemptRecord[];
  pinnedUpdates: PinnedWebUpdate[];
  highlights: HighlightNote[];
  savedNotes: SavedAiNote[];
  liveCurrentAffairs: CurrentAffairsItem[];
  practiceDone: Record<string, { selected: string; correct: boolean; at: number }>;
  lastVisited: { bookId: 'prelims' | 'mains'; unitId: string; leafId: string };
  settings: UserSettings;
  streakDays: number;
  lastActiveDate: string;
}

const envKey =
  typeof import.meta !== 'undefined' && (import.meta as unknown as { env?: Record<string, string> }).env?.VITE_GEMINI_API_KEY
    ? (import.meta as unknown as { env: Record<string, string> }).env.VITE_GEMINI_API_KEY
    : '';

export const DEFAULT_SETTINGS: UserSettings = {
  theme: 'paper',
  fontFamily: 'serif',
  fontSize: 'md',
  hindiMode: 'full',
  foldDeeper: true,
  auditMode: false,
  readingMode: 'leaf',
  tutorLang: 'english-hindi',
  chatModel: DEFAULT_CHAT_MODEL,
  liveVoiceModel: DEFAULT_LIVE_MODEL,
  tokenSaver: true,
  aboutMe: '',
  voiceName: 'Kore',
  examDate: '2027-03-15',
  category: 'UR',
};

export function createDefaultState(): PersistedState {
  const today = new Date().toISOString().slice(0, 10);
  return {
    leafStatus: {},
    fsrs: {},
    mistakes: [],
    customCards: [],
    mockAttempts: [],
    pinnedUpdates: [],
    highlights: [],
    savedNotes: [],
    liveCurrentAffairs: [],
    practiceDone: {},
    lastVisited: { bookId: 'mains', unitId: 'U05', leafId: 'U05.T01.S01' },
    settings: { ...DEFAULT_SETTINGS },
    streakDays: 1,
    lastActiveDate: today,
  };
}

export function loadPersistedState(): PersistedState {
  try {
    if (envKey) adoptKey(envKey);
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return createDefaultState();
    const parsed = JSON.parse(raw) as Partial<PersistedState>;
    const def = createDefaultState();
    // Until December 2026 there was one key, among the settings.
    const { geminiApiKey: oldKey, ...settings } = (parsed.settings ?? {}) as Partial<UserSettings> & { geminiApiKey?: string };
    if (oldKey) adoptKey(oldKey);
    const rawChat = parsed.settings?.chatModel;
    const rawLive = parsed.settings?.liveVoiceModel;
    const migratedChat = !rawChat || LEGACY_CHAT_MODELS.has(rawChat) ? DEFAULT_CHAT_MODEL : rawChat;
    const migratedLive = !rawLive || LEGACY_LIVE_MODELS.has(rawLive) ? DEFAULT_LIVE_MODEL : rawLive;
    const merged: PersistedState = {
      ...def,
      ...parsed,
      savedNotes: Array.isArray(parsed.savedNotes) ? parsed.savedNotes : [],
      settings: {
        ...def.settings,
        ...settings,
        chatModel: migratedChat,
        liveVoiceModel: migratedLive,
        tokenSaver: parsed.settings?.tokenSaver ?? true,
      },
    };
    // Update daily streak
    const today = new Date().toISOString().slice(0, 10);
    if (merged.lastActiveDate !== today) {
      const prev = new Date(merged.lastActiveDate);
      const curr = new Date(today);
      const diff = Math.round((curr.getTime() - prev.getTime()) / (24 * 60 * 60 * 1000));
      merged.streakDays = diff === 1 ? (merged.streakDays || 0) + 1 : 1;
      merged.lastActiveDate = today;
    }
    return merged;
  } catch {
    return createDefaultState();
  }
}

export function savePersistedState(state: PersistedState): void {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch (e) {
    console.warn('Could not persist state to localStorage:', e);
  }
}

export function exportBackupJson(state: PersistedState): string {
  return JSON.stringify({ ...state, exportedAt: new Date().toISOString() }, null, 2);
}

export function importBackupJson(jsonText: string): PersistedState {
  const parsed = JSON.parse(jsonText) as Partial<PersistedState>;
  const def = createDefaultState();
  const rawChat = parsed.settings?.chatModel;
  const rawLive = parsed.settings?.liveVoiceModel;
  return {
    ...def,
    ...parsed,
    savedNotes: Array.isArray(parsed.savedNotes) ? parsed.savedNotes : [],
    settings: {
      ...def.settings,
      ...(parsed.settings || {}),
      chatModel: !rawChat || LEGACY_CHAT_MODELS.has(rawChat) ? DEFAULT_CHAT_MODEL : rawChat,
      liveVoiceModel: !rawLive || LEGACY_LIVE_MODELS.has(rawLive) ? DEFAULT_LIVE_MODEL : rawLive,
      tokenSaver: parsed.settings?.tokenSaver ?? true,
    },
  };
}
