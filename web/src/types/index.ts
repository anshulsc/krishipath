export interface AccentPair {
  dark: string;
  tint: string;
}

export interface LeafSummary {
  id: string;
  sectionNum: string;
  title: string;
  hindi: string;
  estimatedMinutes: number;
  figureCount: number;
  pyqCount: number;
  exerciseCount: number;
  visual: boolean;
}

export interface TopicSummary {
  id: string;
  letter: string;
  title: string;
  leaves: LeafSummary[];
}

export interface ChapterSummary {
  unitId: string;
  number: number;
  title: string;
  subtitle: string;
  officialTitle: string;
  accentKey: string;
  accent: AccentPair;
  stats: {
    leaves: number;
    figures: number;
    practiceMcqs: number;
    exercises: number;
    pyqs: number;
    estimatedMinutes: number;
  };
  topics: TopicSummary[];
}

export interface PartSummary {
  numeral?: string | null;
  title: string;
  subtitle: string;
  accentKey: string;
  accent: AccentPair;
  chapters: ChapterSummary[];
}

export interface BookManifest {
  id: 'prelims' | 'mains';
  volume: number;
  title: string;
  paper: string;
  tagline: string;
  blurb: string;
  accentKey: string;
  accent: AccentPair;
  parts: PartSummary[];
}

export interface Manifest {
  exam: {
    name: string;
    posts: string;
    group: string;
    mode: string;
    languages: string;
    prelims: {
      title: string;
      qualifying: boolean;
      questions: number;
      maxMarks: number;
      minutes: number;
      right: number;
      wrong: number;
      qualifyingPct: Record<string, number>;
      sections: { unit: string; title: string; questions: number; marks: number }[];
    };
    mains: {
      title: string;
      qualifying: boolean;
      questions: number;
      maxMarks: number;
      minutes: number;
      right: number;
      wrong: number;
      qualifyingPct: Record<string, number>;
    };
  };
  palette: Record<string, AccentPair>;
  books: {
    prelims: BookManifest;
    mains: BookManifest;
  };
  stats: {
    chapters: number;
    leaves: number;
    prelimsLeaves: number;
    mainsLeaves: number;
    practiceMcqs: number;
    exercises: number;
    pyqs: number;
    mockTests: number;
    figures: number;
    flashcards: number;
    currentAffairs: number;
    glossaryTerms: number;
  };
}

export type Block =
  | { type: 'prose'; content: string; auditContent?: string }
  | { type: 'heading'; level: number; text: string; auditText?: string }
  | { type: 'math'; content: string }
  | {
      type: 'table';
      headers: string[];
      rows: string[][];
      auditRows?: string[][];
    }
  | {
      type: 'figure';
      figId: string;
      figNum: string;
      url: string;
      width: number;
      height: number;
      caption: string;
      auditCaption?: string;
      credit: string;
      auditCredit?: string;
      unitId: string;
      leafId?: string | null;
      category?: string;
    }
  | {
      type: 'callout';
      kind: 'trap' | 'worked' | 'memo' | 'note' | 'deeper' | 'fact';
      label: string;
      title?: string | null;
      content: string;
      auditContent?: string;
      leafId?: string | null;
    };

export interface QuestionOption {
  label: string;
  text: string;
}

export interface QuestionItem {
  id: string;
  number: number;
  qno?: number;
  kind?: 'practice' | 'pyq' | 'exercise' | 'mock' | 'ai';
  topic?: string;
  stem: string;
  stemFigure?: {
    figId: string;
    url: string;
    width: number;
    height: number;
    caption?: string;
  } | null;
  options: QuestionOption[];
  answer: string;
  answerText?: string;
  explanation: string;
  leafId?: string | null;
  unitId?: string;
  bookId?: string;
  chapterTitle?: string;
  passageId?: string | null;
  caution?: string;
}

export interface LeafData extends LeafSummary {
  topicLetter: string;
  topicId: string;
  topicTitle: string;
  wordCount: number;
  blocks: Block[];
  exercises: QuestionItem[];
}

export interface ChapterData {
  bookId: 'prelims' | 'mains';
  volume: number;
  unitId: string;
  number: number;
  file: string;
  title: string;
  subtitle: string;
  accentKey: string;
  accent: AccentPair;
  partNumeral?: string | null;
  partTitle: string;
  partSubtitle: string;
  officialTitle: string;
  lead: string;
  auditLead: string;
  topics: {
    id: string;
    letter: string;
    title: string;
    leaves: LeafData[];
  }[];
  keyFacts: Block[];
  memoryAids: Block[];
  deeper: Block[];
  revisionCard: { focus: string; recall: string; caution: string }[];
  revisionBlocks: Block[];
  practiceMcqs: QuestionItem[];
  pyqNote: string;
  pyqs: QuestionItem[];
  sources: { id: string; meta: string; text: string }[];
  evidenceBoundary: string;
  figures: Extract<Block, { type: 'figure' }>[];
  stats: ChapterSummary['stats'];
}

export interface MockTest {
  id: string;
  paper: 'prelims' | 'mains';
  title: string;
  subtitle: string;
  badge: string;
  questionsCount: number;
  minutes: number;
  right: number;
  wrong: number;
  passages: Record<string, string>;
  sections: {
    title: string;
    chapter: number;
    questions: QuestionItem[];
  }[];
}

export interface FlashcardItem {
  id: string;
  deck: string;
  unitId: string;
  bookId: string;
  leafId: string;
  sectionNum: string;
  front: string;
  frontImage?: string;
  back: string;
  tag: string;
}

export interface FlashcardsPayload {
  decks: {
    id: string;
    title: string;
    subtitle: string;
    accent: string;
    icon: string;
  }[];
  cards: FlashcardItem[];
}

export interface VaultsData {
  glossary: { term: string; hindi: string; meaning: string; evidence: string; leafId: string }[];
  bilingualIndex: { term: string; hindi: string; leafId: string; unitId: string }[];
  abbreviations: { abbr: string; expansion: string; scope: string; evidence: string }[];
  formulas: { category: string; name: string; formula: string; explanation: string; evidence: string }[];
  scientificNames: { group: string; commonName: string; scientificName: string; evidence: string }[];
  quantFormulas: { title: string; items: string[] }[];
  institutions: { title: string; headers: string[]; rows: string[][] }[];
  varietiesSchemesDates: { title: string; headers: string[]; rows: string[][]; notes: string[] }[];
  pictureAtlas: {
    figId: string;
    unitId: string;
    bookId: string;
    chapterTitle: string;
    leafId: string;
    sectionNum: string;
    leafTitle: string;
    url: string;
    width: number;
    height: number;
    caption: string;
    credit: string;
    category: string;
  }[];
  pyqBank: {
    id: string;
    qno: number;
    section: string;
    stem: string;
    options: QuestionOption[];
    answer: string;
    answerText: string;
    caution: string;
    pointer: string;
    leafId: string;
    unitId: string;
    explanation: string;
  }[];
}

export interface CurrentAffairsItem {
  id: string;
  category: string;
  title: string;
  url: string;
  fetchedDate: string;
  excerpt: string;
  content: string;
  linkedLeaves: string[];
  sourceType: string;
  isLiveWeb?: boolean;
}

export interface SearchDoc {
  id: string;
  kind: 'leaf' | 'glossary' | 'abbreviation' | 'formula' | 'sciname' | 'institution' | 'scheme' | 'figure' | 'pyq' | 'current_affairs' | 'icar';
  title: string;
  hindi?: string;
  bookId?: string;
  unitId?: string;
  chapterNum?: number;
  chapterTitle?: string;
  leafId?: string;
  sectionNum?: string;
  keywords?: string;
  url?: string;
  body: string;
}

export type LeafStatus = 'unread' | 'reading' | 'mastered' | 'weak';

export interface FSRSCardState {
  due: number; // timestamp ms
  interval: number; // days
  ease: number;
  reps: number;
  lapses: number;
}

export interface PinnedWebUpdate {
  id: string;
  leafId: string;
  unitId: string;
  title: string;
  summary: string;
  sources: { title: string; url: string; domain?: string }[];
  verifiedDate: string;
  bookComparison?: string;
}

export interface HighlightNote {
  id: string;
  leafId: string;
  unitId: string;
  quote: string;
  note: string;
  createdAt: number;
}

export interface SavedAiNote {
  id: string;
  leafId: string;
  unitId: string;
  sectionNum?: string;
  lessonTitle?: string;
  question: string;
  answer: string;
  mode: 'book' | 'web' | 'hybrid' | 'voice';
  webSources?: { title: string; url: string; domain: string }[];
  createdAt: number;
  /** Earlier versions, oldest first. */
  past?: PastNote[];
}

/** What a note said until the change at `at`. */
export interface PastNote {
  at: number;
  by: 'you' | 'assistant';
  question: string;
  answer: string;
}

export interface MockAttemptRecord {
  id: string;
  mockId: string;
  title: string;
  paper: 'prelims' | 'mains';
  completedAt: number;
  score: number;
  maxMarks: number;
  correct: number;
  wrong: number;
  unanswered: number;
  timeSpentSec: number;
  guessStats: {
    marksLostToNeg: number;
    avgSecPerQ: number;
    weakUnits: { unitId: string; wrong: number; total: number }[];
  };
}

export interface UserSettings {
  theme: 'paper' | 'sepia' | 'slate';
  fontFamily: 'serif' | 'sans';
  fontSize: 'sm' | 'md' | 'lg' | 'xl';
  hindiMode: 'full' | 'hover' | 'off';
  foldDeeper: boolean;
  auditMode: boolean;
  readingMode: 'leaf' | 'scroll';
  tutorLang: 'english-hindi' | 'hinglish' | 'hindi';
  geminiApiKey: string;
  chatModel: string;
  liveVoiceModel: string;
  tokenSaver: boolean;
  /** What the assistant should keep in mind about the student, one thing per line. */
  aboutMe: string;
  voiceName: string;
  examDate: string; // YYYY-MM-DD
  category: 'UR' | 'EWS/OBC' | 'SC/ST/PwBD';
}

export type ActiveTab = 'dashboard' | 'study' | 'mocks' | 'flashcards' | 'vaults' | 'current-affairs' | 'one-liners';
