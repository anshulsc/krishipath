/**
 * Everything the Study Assistant can do on this site. Chat and live voice share these tools, and each one
 * uses the same functions as the buttons, so a change made by voice is the same change made by hand.
 * A tool returns facts for Gemini and one step that the student sees, with a way to open or undo it.
 */
import { Type, type FunctionDeclaration, type Schema } from '@google/genai';
import { isOptionCorrect } from '../components/QuestionCard';
import type { AppContextValue } from '../context/AppContext';
import type { ActiveTab, LeafStatus, QuestionItem, SearchDoc, UserSettings } from '../types';
import { SKILLS } from './agentSkills';
import { loadChapter } from './data';
import { DEFAULT_PDF_OPTIONS, exportChapterAsPdf, printHtml } from './exportChapterPdf';
import { readWebPage, runLiveWebSearch, type WebSourceRef } from './gemini';
import { addLines, lineState, linesReady, removeLines, saveLines, saveVideos, setLineState, type Open } from './lineStore';
import { aiErrorMessage, clock, failureOf, lessonText, videoUrl, youtubeId } from './oneLinerAi';
import { addFirst, addLinks, linksIn, queueParts } from './videoQueue';
import { loadIcarSite, readOpen, searchIcar, searchOpen } from './openSearch';
import {
  loadIcarFeed,
  placePdfHtml,
  repeatsIn,
  settleFolder,
  settleGroup,
  settleTopic,
  similarLines,
  suggestPlaces,
  topicsOf,
  sourcesOf,
  type OneLiner,
  type PdfPlace,
} from './oneLiners';
import { NeedsStudent, pressControl, pressNamed, settled, Slip, viewPage } from './pageView';
import { searchCorpus } from './search';

/** The app as the tools see it, always in its latest state. */
export type App = AppContextValue & {
  /** Puts a message in the chat when long work has finished. */
  report: (text: string, open: Target) => void;
};

/** A place on the site. Plain data, so that a step can still be opened after a reload. */
export type Target =
  | { tab: ActiveTab }
  | { lessonId: string; figure?: string }
  | { chapterId: string; chapterTab?: string }
  | { oneLiners: Open }
  | { panel: 'settings' | 'notes' };

export type PdfWanted = { chapterId: string } | { oneLiners: PdfPlace };

export interface Step {
  id: string;
  /** Name of the tool, for its icon. */
  tool?: string;
  label: string;
  state: 'running' | 'done' | 'failed';
  /** What exactly was added or changed, one per line. */
  details?: string[];
  open?: Target;
  /** The page behind the chat has changed, so on a phone the chat makes room for it. */
  moved?: boolean;
  pdf?: PdfWanted;
  /** Takes the change back and returns the reason if that was refused. Gone after a reload. */
  undo?: () => Promise<string | null>;
  undone?: boolean;
}

interface Outcome {
  result: Record<string, unknown>;
  label: string;
  details?: string[];
  open?: Target;
  moved?: boolean;
  pdf?: PdfWanted;
  undo?: () => Promise<string | null> | void;
  sources?: WebSourceRef[];
  lessons?: string[];
  /** Gemini has to read the result before it may end the turn, although the tool worked. */
  unsettled?: boolean;
}

type Args = Record<string, unknown>;
interface Tool {
  description: string;
  parameters?: Record<string, Schema>;
  required?: string[];
  /** What the student reads while it runs. */
  doing: (args: Args) => string;
  run: (args: Args, app: App) => Promise<Outcome> | Outcome;
}

// ---- Small helpers ----

const text = (description: string): Schema => ({ type: Type.STRING, description });
const number = (description: string): Schema => ({ type: Type.INTEGER, description });
const flag = (description: string): Schema => ({ type: Type.BOOLEAN, description });
const oneOf = (values: string[], description: string): Schema => ({ type: Type.STRING, format: 'enum', enum: values, description });
const listOf = (properties: Record<string, Schema>, required: string[], description: string): Schema => ({
  type: Type.ARRAY,
  description,
  items: { type: Type.OBJECT, properties, required },
});

/** Gemini's arguments are not checked by anyone else, so read them carefully. */
const str = (value: unknown) => (typeof value === 'string' || typeof value === 'number' ? String(value).trim() : '');
const need = (args: Args, name: string) => {
  const value = str(args[name]);
  if (!value) throw new Slip(`"${name}" is missing.`);
  return value;
};
const rows = (value: unknown): Args[] => (Array.isArray(value) ? value.filter((x) => x && typeof x === 'object') : []);
const count = (n: number, what: string) => `${n} ${what}${n === 1 ? '' : 's'}`;

const lessonDoc = (app: App, id: string): SearchDoc => {
  const doc = app.searchIndex.find((d) => d.kind === 'leaf' && d.leafId === id);
  if (!doc) throw new Slip(`There is no lesson "${id}". Find its id with search_site.`);
  return doc;
};
const lessonName = (doc: SearchDoc) => `§${doc.sectionNum} ${doc.title}`;

const chaptersOf = (app: App) =>
  app.manifest ? [...app.manifest.books.prelims.parts, ...app.manifest.books.mains.parts].flatMap((p) => p.chapters) : [];
const chapterOf = (app: App, id: string) => {
  const chapter = chaptersOf(app).find((c) => c.unitId === id.toUpperCase());
  if (!chapter) throw new Slip(`There is no chapter "${id}".`);
  return chapter;
};

const folderOf = (name: string) => settleFolder(name, lineState().folders);
const placeName = (folder: string, topic?: string) => [folderOf(folder).title, topic].filter(Boolean).join(', ');
const lineFacts = (l: OneLiner) => ({
  id: l.id,
  folder: folderOf(l.folder).title,
  topic: l.topic,
  q: l.q,
  a: l.a,
  mine: l.at ? true : undefined,
  ai_filled_answer_to_check: l.check,
  videos: l.video || l.also ? sourcesOf(l).map((s) => s.video ?? s.url) : undefined,
  other_answers: l.also?.some((s) => s.a) ? l.also.filter((s) => s.a).map((s) => ({ a: s.a, from: s.video ?? s.url })) : undefined,
  deleted: l.deleted ? true : undefined,
});
const lineHistory = (l: OneLiner) => ({ ...lineFacts(l), earlier: l.past?.map((p) => ({ q: p.q, a: p.a, changed_on: new Date(p.at).toISOString().slice(0, 10), changed_by: p.by })) });
const asText = (l: Pick<OneLiner, 'q' | 'a'>) => `${l.q}: ${l.a}`;

/** Changing one-liners needs the account they are saved in. */
async function signedIn() {
  const state = await linesReady(8000);
  if (!state.user) {
    throw new NeedsStudent(
      'The student is not signed in, so nothing was saved. Ask them to sign in on the One-Liners page (username and password, once per device).',
      'You are not signed in yet, so nothing was saved. Sign in once on the One-Liners page.',
      { tab: 'one-liners' }
    );
  }
  return state;
}
/** A change is on the device at once; the cloud may still refuse it, which it does within a moment. */
const refusal = (outcome: Promise<string | null>) => Promise.race([outcome, new Promise<null>((r) => setTimeout(() => r(null), 2500))]);
async function saved(outcome: Promise<string | null>) {
  const refused = await refusal(outcome);
  if (refused) throw new Error(refused);
}
function findLines(ids: unknown, inside = lineState().lines): OneLiner[] {
  const wanted = Array.isArray(ids) ? ids.map(str) : [];
  if (!wanted.length) throw new Slip('No ids were given.');
  return wanted.map((id) => {
    const line = inside.find((l) => l.id === id);
    if (!line) throw new Slip(`There is no one-liner with the id "${id}". Get the ids from list_one_liners or search_site.`);
    return line;
  });
}

/** Questions handed out for a quiz, so that an answer can be recorded in the student's progress. */
const askedQuestions = new Map<string, QuestionItem>();

const CHAPTER_TABS = ['notes', 'overview', 'facts', 'visuals', 'revision', 'practice', 'sources'];
const SECTIONS: Record<string, ActiveTab> = {
  home: 'dashboard',
  study_book: 'study',
  practice_tests: 'mocks',
  revision_cards: 'flashcards',
  one_liners: 'one-liners',
  quick_reference: 'vaults',
  current_affairs: 'current-affairs',
};
const REFERENCE_KINDS: SearchDoc['kind'][] = ['glossary', 'abbreviation', 'formula', 'sciname', 'institution', 'scheme', 'figure'];

// ---- Opening places and PDFs, also from the buttons on a step ----

export function openTarget(target: Target, app: AppContextValue) {
  if ('tab' in target) app.setActiveTab(target.tab);
  else if ('lessonId' in target) app.navigateToLeaf(target.lessonId, { figureNum: target.figure });
  else if ('chapterId' in target) app.navigateToChapter(target.chapterId, target.chapterTab);
  else if ('oneLiners' in target) {
    app.setActiveTab('one-liners');
    setLineState({ open: target.oneLiners });
  } else if (target.panel === 'settings') app.setSettingsModalOpen(true);
  else app.setAiDockTab('notes');
  window.scrollTo(0, 0);
}

export async function savePdf(wanted: PdfWanted, app: AppContextValue) {
  if ('oneLiners' in wanted) {
    const { lines, folders } = await linesReady(3000);
    return printHtml(placePdfHtml(wanted.oneLiners, lines, folders, await loadIcarFeed()));
  }
  const { pinnedUpdates, savedNotes } = app.state;
  const inChapter = (x: { unitId: string }) => x.unitId === wanted.chapterId;
  exportChapterAsPdf(await loadChapter(wanted.chapterId), DEFAULT_PDF_OPTIONS, pinnedUpdates.filter(inChapter), savedNotes.filter(inChapter));
}

const asSource = ({ title, url }: { title: string; url: string }): WebSourceRef => ({ title, url, domain: new URL(url).hostname.replace(/^www\./, '') });

// ---- The tools ----

const TOOLS: Record<string, Tool> = {
  search_site: {
    description:
      "Search everything on this site: the student's one-liners, 338 lessons, formulas, glossary, institutes, schemes, diagrams, 2016 past questions, current affairs, ICAR news, a map of ICAR's own website (icar_website: pages with links, institutes with their websites) and saved notes. Also use it to look for similar content before adding, and to see where a new fact fits (fits_in).",
    parameters: {
      query: text('A few telling words, best in English: "Hirakud dam", not a whole sentence'),
      where: oneOf(['everywhere', 'lessons', 'one_liners', 'reference', 'past_questions', 'current_affairs', 'icar_news', 'icar_website', 'notes'], 'Default everywhere'),
    },
    required: ['query'],
    doing: (a) => `Looking for ${str(a.query)}`,
    run: async (a, app) => {
      const query = need(a, 'query');
      const where = str(a.where) || 'everywhere';
      const inside = (part: string) => where === part || where === 'everywhere';
      const limit = where === 'everywhere' ? 4 : 10;
      const corpus = (kinds: SearchDoc['kind'][], n = limit) =>
        searchCorpus(app.searchIndex, query, { limit: n, kinds, snippet: 420 }).map((h) => ({
          lesson_id: h.doc.leafId,
          section: h.doc.sectionNum && `§${h.doc.sectionNum}`,
          title: h.doc.title,
          text: h.snippet,
        }));
      const found: Record<string, unknown[]> = {};
      if (inside('one_liners')) {
        const { lines } = await linesReady(4000);
        found.one_liners = similarLines(query, lines, limit * 2).map(lineFacts);
        found.fits_in = suggestPlaces(query, lines).map((p) => placeName(p.folder, p.topic));
      }
      if (inside('lessons')) found.lessons = corpus(['leaf']);
      if (inside('reference')) found.reference = corpus(REFERENCE_KINDS);
      if (inside('past_questions')) found.past_questions = corpus(['pyq'], where === 'everywhere' ? 2 : 10);
      if (inside('current_affairs')) found.current_affairs = corpus(['current_affairs'], where === 'everywhere' ? 3 : 10);
      if (inside('icar_news')) {
        const { items } = await loadIcarFeed();
        const words = query.toLowerCase().split(/\W+/).filter((w) => w.length > 3);
        const hits = items.filter((i) => words.some((w) => `${i.title} ${i.note}`.toLowerCase().includes(w)));
        found.icar_news = where === 'icar_news' && !hits.length ? items.slice(0, 12) : hits.slice(0, limit);
      }
      let sources: WebSourceRef[] | undefined;
      if (inside('icar_website')) {
        const pages = (await searchIcar(query, limit)).filter((p) => p.from.startsWith('ICAR website'));
        found.icar_website = pages;
        if (where === 'icar_website') {
          sources = pages.slice(0, 4).map(asSource);
          if (!pages.length) {
            const site = await loadIcarSite();
            found.whole_map = [...new Set(site.pages.map((p) => p.section))].map((s) => `${s}: ${site.pages.filter((p) => p.section === s).slice(0, 14).map((p) => p.title).join('; ')}`);
          }
        }
      }
      if (inside('notes')) {
        const words = query.toLowerCase().split(/\s+/);
        found.notes = app.state.savedNotes
          .filter((n) => words.some((w) => w.length > 3 && `${n.question} ${n.answer}`.toLowerCase().includes(w)))
          .slice(0, limit)
          .map((n) => ({ note_id: n.id, question: n.question, answer: n.answer.slice(0, 300) }));
      }
      const lessons = (found.lessons as { lesson_id?: string }[] | undefined)?.flatMap((l) => l.lesson_id ?? []);
      return { result: found, label: `Looked for ${query}`, lessons: lessons?.slice(0, 3), sources };
    },
  },

  read_source: {
    description: 'Read one source in full: a lesson of the book (lesson_id) or a public web page (url). Read the lesson before you explain it or make lines from it.',
    parameters: { lesson_id: text('Such as U05.T02.S01'), url: text('Web address'), question: text('What to look for on a web page') },
    doing: (a) => (str(a.url) ? `Reading ${str(a.url)}` : 'Reading the lesson'),
    run: async (a, app) => {
      const url = str(a.url);
      if (url) {
        if (youtubeId(url)) throw new Slip('This is a YouTube video. Use make_one_liners for it.');
        const { geminiApiKey, chatModel } = app.state.settings;
        const page = new URL(url);
        const said = (await readOpen(page))?.slice(0, 12000) ?? (await readWebPage(geminiApiKey, chatModel, page.href, str(a.question)));
        return {
          result: { url: page.href, content: said },
          label: `Read ${page.hostname}`,
          sources: [{ title: page.hostname, url: page.href, domain: page.hostname.replace(/^www\./, '') }],
        };
      }
      const doc = lessonDoc(app, need(a, 'lesson_id'));
      const content = await lessonText(doc.leafId!);
      return {
        result: { lesson_id: doc.leafId, title: doc.title, content: content.slice(0, 12000), cut_short: content.length > 12000 || undefined },
        label: `Read ${lessonName(doc)}`,
        lessons: [doc.leafId!],
      };
    },
  },

  search_web: {
    description:
      "Search outside this site. Without google it looks in Wikipedia and on ICAR's website: free, best for summits, organisations, persons, schemes, institutes, places, history; ask it with the few words such a page would have. With google true it asks Google, which uses up the student's limit: for prices, MSP, appointments, exam notices and news of the last weeks, or when the free search did not have the answer.",
    parameters: { query: text('With the year, if it matters'), google: flag('Ask Google') },
    required: ['query'],
    doing: (a) => `Searching the web for ${str(a.query)}`,
    run: async (a, app) => {
      const { geminiApiKey, chatModel } = app.state.settings;
      const query = need(a, 'query');
      const free = async (note: string) => {
        const { found, silent } = await searchOpen(query, 4);
        return {
          result: { found, no_answer_from: silent.length ? silent : undefined, note },
          label: `Searched Wikipedia and ICAR for ${query}`,
          sources: found.slice(0, 4).map(asSource),
        };
      };
      if (a.google !== true) return free('Use only what these texts say. If the answer is not in them, read_source a page, or search again with google true.');
      try {
        const web = await runLiveWebSearch(geminiApiKey, chatModel, query, undefined, false);
        return {
          result: { checked_on: web.verifiedDate, summary: web.text, sources: web.sources.slice(0, 5) },
          label: `Searched Google for ${query}`,
          sources: web.sources,
        };
      } catch (e) {
        if (!['day-limit', 'minute-limit'].includes(failureOf(e))) throw e;
        return free("The free limit for Google is used up, so this is from Wikipedia and ICAR's website. Tell the student that, and that newer facts may be missing.");
      }
    },
  },

  get_progress: {
    description: "The student's progress: days to the exam, weak and finished lessons, test scores, past mistakes, cards due, saved notes. Use it for plans and advice.",
    doing: () => 'Checking your progress',
    run: async (_, { state, searchIndex, manifest }) => {
      const now = Date.now();
      const withStatus = (status: LeafStatus) => Object.keys(state.leafStatus).filter((id) => state.leafStatus[id] === status);
      const named = (ids: string[]) =>
        ids.slice(0, 12).map((id) => ({ lesson_id: id, title: searchIndex.find((d) => d.kind === 'leaf' && d.leafId === id)?.title }));
      const mistakes = new Map<string, number>();
      for (const q of state.mistakes) mistakes.set(q.unitId ?? 'other', (mistakes.get(q.unitId ?? 'other') ?? 0) + 1);
      const { lines } = await linesReady(3000);
      return {
        label: 'Checked your progress',
        open: { tab: 'dashboard' },
        result: {
          today: new Date().toISOString().slice(0, 10),
          exam_date: state.settings.examDate,
          days_left: Math.ceil((new Date(state.settings.examDate).getTime() - now) / 86_400_000),
          lessons_total: manifest?.stats.leaves,
          lessons_finished: withStatus('mastered').length,
          lessons_started: withStatus('reading').length,
          weak_lessons: named(withStatus('weak')),
          last_lesson: named([state.lastVisited.leafId])[0],
          past_mistakes_by_chapter: Object.fromEntries(mistakes),
          last_tests: state.mockAttempts.slice(0, 3).map((t) => ({ title: t.title, score: t.score, out_of: t.maxMarks, weak_chapters: t.guessStats.weakUnits.slice(0, 4) })),
          cards_due_again: Object.values(state.fsrs).filter((c) => c.due <= now).length,
          saved_notes: state.savedNotes.length,
          one_liners: { total: lines.length, own: lines.filter((l) => l.at).length, answers_to_check: lines.filter((l) => l.check).length },
          days_in_a_row: state.streakDays,
        },
      };
    },
  },

  list_one_liners: {
    description:
      'The one-liners as they are now, with ids. Without a folder it gives all folders, topics and videos with their number of lines, and the queue of videos: what is done and what is left. possible_repeats finds lines that may say the same thing twice, different_answers lines that two videos answer differently, edited and deleted the history of changes.',
    parameters: {
      folder: text('Folder name'),
      topic: text('Topic in that folder'),
      only: oneOf(['all', 'added_by_student', 'answers_to_check', 'possible_repeats', 'different_answers', 'edited', 'deleted'], 'Default all'),
    },
    doing: () => 'Reading the one-liners',
    run: async (a) => {
      const state = await linesReady(6000);
      const only = str(a.only) || 'all';
      const folder = str(a.folder) && folderOf(str(a.folder)).id;
      const topic = str(a.topic).toLowerCase();
      if (!folder && only === 'all') {
        return {
          label: 'Read the list of folders',
          open: { oneLiners: null },
          result: {
            folders: state.folders.map((f) => ({
              folder: f.title,
              topics: topicsOf(state.lines.filter((l) => l.folder === f.id)).map((t) => `${t.title} (${t.lines.length})`),
            })),
            videos: state.videos.map((v) => ({ title: v.title, url: v.url, lines: v.lines.length, channel: v.channel, playlist: v.playlist, in_folder: v.group })),
            video_queue: {
              now: state.queue.says || (state.queue.paused ? 'stopped' : state.queue.why || 'nothing running'),
              playlists: queueParts(state.videoInfos).map((p) => ({
                name: p.title,
                done: p.videos.filter((v) => v.done).length,
                left: p.videos.filter((v) => !v.done).map((v) => `${v.title ?? v.url}${v.next ? `, done up to ${clock(v.next)}` : ''}${v.problem ? `, problem: ${v.problem}` : ''}`),
              })),
            },
          },
        };
      }
      const wanted = (only === 'deleted' ? state.all.filter((l) => l.deleted) : state.lines).filter((l) => (!folder || l.folder === folder) && (!topic || l.topic?.toLowerCase() === topic));
      if (only === 'possible_repeats') {
        const pairs = repeatsIn(wanted).slice(0, 25);
        return { label: `Found ${count(pairs.length, 'possible repeat')}`, result: { pairs: pairs.map((p) => p.map(lineFacts)) } };
      }
      const has: Record<string, (l: OneLiner) => unknown> = {
        added_by_student: (l) => l.at,
        answers_to_check: (l) => l.check,
        different_answers: (l) => l.also?.some((s) => s.a),
        edited: (l) => l.past,
      };
      const lines = wanted.filter(has[only] ?? (() => true));
      const past = only === 'edited' || only === 'deleted';
      return {
        label: `Read ${count(lines.length, 'one-liner')}`,
        open: { oneLiners: past ? { history: true } : folder ? { folder, topic: str(a.topic) || undefined } : null },
        result: { total: lines.length, lines: lines.slice(0, 80).map(past ? lineHistory : lineFacts), more: lines.length > 80 || undefined },
      };
    },
  },

  add_one_liners: {
    description:
      'Save new one-liners in the right folder and topic. One fact per line; q is a short cue (at most 14 words), a is only the answer (at most 18 words). A fact that is there already is not added twice, and similar lines are reported back.',
    parameters: {
      lines: listOf(
        {
          q: text('Short question or cue'),
          a: text('Only the answer'),
          folder: text('Folder name from the list you know; a new name starts a new folder'),
          topic: text('Topic in the folder, exactly as written there when one fits, else a new one of at most 4 words'),
          source: oneOf(['student', 'book', 'web', 'own_knowledge'], 'Where the answer comes from. own_knowledge is marked for the student to check.'),
          lesson_id: text('When the source is the book'),
          url: text('When the source is a web page'),
        },
        ['q', 'a', 'folder', 'topic', 'source'],
        'At most 30 at a time'
      ),
    },
    required: ['lines'],
    doing: (a) => `Adding ${count(rows(a.lines).length, 'one-liner')}`,
    run: async (a, app) => {
      await signedIn();
      const made = rows(a.lines).map((l) => {
        const lessonId = str(l.lesson_id);
        const url = str(l.url);
        return {
          q: need(l, 'q').slice(0, 500),
          a: need(l, 'a').slice(0, 500),
          folder: folderOf(need(l, 'folder')).id,
          topic: str(l.topic) || undefined,
          leafId: lessonId ? lessonDoc(app, lessonId).leafId : undefined,
          url: /^https?:\/\//.test(url) ? url : undefined,
          check: l.source === 'own_knowledge' || undefined,
        };
      });
      if (!made.length) throw new Slip('No lines were given.');
      const before = lineState().lines;
      const { fresh, known, outcome } = addLines(made);
      await saved(outcome);
      const alike = repeatsIn([...fresh, ...before]).filter((pair) => pair.some((l) => fresh.includes(l)) && pair.some((l) => before.includes(l)));
      const places = [...new Set(fresh.map((l) => placeName(l.folder, l.topic)))];
      const [first] = fresh;
      return {
        label: fresh.length
          ? `Added ${count(fresh.length, 'one-liner')} to ${places.length === 1 ? places[0] : count(places.length, 'topic')}`
          : 'Already in your one-liners',
        details: fresh.map(asText),
        open: { oneLiners: first ? { folder: first.folder, topic: places.length === 1 ? first.topic : undefined } : null },
        undo: fresh.length ? () => refusal(removeLines(fresh)) : undefined,
        unsettled: alike.length > 0 || fresh.length < made.length,
        result: {
          added: fresh.map(lineFacts),
          already_there: made.length - fresh.length || undefined,
          already_there_now_with_this_source: known.length ? known.map(lineFacts) : undefined,
          similar_lines_that_were_already_there: alike.length ? alike.slice(0, 6).map((p) => p.map(lineFacts)) : undefined,
        },
      };
    },
  },

  edit_one_liners: {
    description: 'Change one-liners: wording, answer, folder or topic, or bring a deleted one back. Give only the fields that change. Moving a line is changing its folder and topic. The old words stay in the history of the line.',
    parameters: {
      changes: listOf(
        {
          id: text('Id of the line'),
          q: text('New question'),
          a: text('New answer'),
          folder: text('New folder'),
          topic: text('New topic'),
          answer_checked: flag('True when an AI-filled answer has now been checked against a source, or when it is settled which of two answers is right'),
          bring_back: flag('True to bring a deleted line back'),
        },
        ['id'],
        'The changes'
      ),
    },
    required: ['changes'],
    doing: (a) => `Changing ${count(rows(a.changes).length, 'one-liner')}`,
    run: async (a) => {
      await signedIn();
      const changes = rows(a.changes);
      const old = findLines(changes.map((c) => c.id), lineState().all);
      const lost = old.findIndex((l, i) => l.deleted && changes[i].bring_back !== true);
      if (lost >= 0) throw new Slip(`The line "${old[lost].id}" is deleted. Bring it back with bring_back, if the student wants that.`);
      const all = lineState().lines;
      const next = old.map((line, i) => {
        const c = changes[i];
        const folder = str(c.folder) ? folderOf(str(c.folder)).id : line.folder;
        return {
          ...line,
          q: str(c.q).slice(0, 500) || line.q,
          a: str(c.a).slice(0, 500) || line.a,
          folder,
          topic: str(c.topic) ? settleTopic(str(c.topic), folder, all.filter((l) => l !== line)) : line.topic,
          check: c.answer_checked === true ? undefined : line.check,
          also: c.answer_checked === true ? line.also?.map((s) => ({ ...s, a: undefined })) : line.also,
          deleted: undefined,
        };
      });
      await saved(saveLines(next, 'assistant'));
      const [first] = next;
      return {
        label: `Changed ${count(next.length, 'one-liner')} in ${placeName(first.folder, first.topic)}`,
        details: next.map(asText),
        open: { oneLiners: { folder: first.folder, topic: first.topic } },
        undo: () => refusal(saveLines(old)),
        result: { changed: next.map(lineFacts) },
      };
    },
  },

  delete_one_liners: {
    description:
      'Delete one-liners by id, or a whole topic, or a whole folder the student made. Only when the student asked for it. The student gets an Undo button.',
    parameters: { ids: { type: Type.ARRAY, items: { type: Type.STRING }, description: 'Ids of the lines' }, folder: text('For a whole topic or folder'), topic: text('For a whole topic') },
    doing: () => 'Deleting one-liners',
    run: async (a) => {
      const { lines } = await signedIn();
      let gone: OneLiner[];
      if (str(a.folder)) {
        const folder = folderOf(str(a.folder));
        const topic = str(a.topic).toLowerCase();
        if (!topic && !folder.own) throw new Slip(`${folder.title} is a fixed folder. Delete a topic in it, or single lines.`);
        gone = lines.filter((l) => l.folder === folder.id && (!topic || l.topic?.toLowerCase() === topic));
        if (!gone.length) throw new Slip('There are no lines in that place.');
      } else gone = findLines(a.ids);
      await saved(removeLines(gone));
      return {
        label: `Deleted ${count(gone.length, 'one-liner')} from ${placeName(gone[0].folder, gone[0].topic)}`,
        details: gone.map(asText),
        open: { oneLiners: { folder: gone[0].folder } },
        undo: () => refusal(saveLines(gone)),
        result: { deleted: gone.length },
      };
    },
  },

  rename_place: {
    description:
      'Rename a topic, move a whole topic to another folder, or rename a folder the student made. If the new name exists already, the two are joined. Or, with videos: put YouTube videos that belong together into the folder new_name; without new_name they stand alone again.',
    parameters: {
      videos: { type: Type.ARRAY, items: { type: Type.STRING }, description: 'Links of YouTube videos that have one-liners; then only new_name counts' },
      folder: text('Folder now'),
      topic: text('Topic now; leave out for a folder'),
      new_name: text('New name'),
      new_folder: text('Folder to move the topic to'),
    },
    doing: () => 'Renaming',
    run: async (a) => {
      const { lines, videos } = await signedIn();
      if (Array.isArray(a.videos) && a.videos.length) {
        const inside = a.videos.map((link) => {
          const video = videos.find((v) => youtubeId(v.url) === youtubeId(str(link)));
          if (!video) throw new Slip(`${str(link)} has no one-liners yet. See list_one_liners for the videos.`);
          return video;
        });
        const group = settleGroup(str(a.new_name), videos);
        const before = inside.map(({ url, group }) => ({ url, group }));
        await saved(saveVideos(before.map((v) => ({ ...v, group }))));
        return {
          label: group ? `Put ${count(inside.length, 'video')} into ${group}` : `Took ${count(inside.length, 'video')} out of the folder`,
          details: inside.map((v) => v.title),
          open: { oneLiners: group ? { group } : null },
          undo: () => refusal(saveVideos(before)),
          result: { videos: inside.length, folder: group ?? null },
        };
      }
      const folder = folderOf(need(a, 'folder'));
      const topic = str(a.topic).toLowerCase();
      if (!topic && !folder.own) throw new Slip(`${folder.title} is a fixed folder and keeps its name. Its topics can be renamed.`);
      const old = lines.filter((l) => l.folder === folder.id && (!topic || l.topic?.toLowerCase() === topic));
      if (!old.length) throw new Slip('There are no lines in that place.');
      const to = topic ? (str(a.new_folder) ? folderOf(str(a.new_folder)).id : folder.id) : folderOf(need(a, 'new_name')).id;
      const others = lines.filter((l) => !old.includes(l));
      const name = topic ? settleTopic(str(a.new_name) || old[0].topic, to, others) : undefined;
      await saved(saveLines(old.map((l) => ({ ...l, folder: to, topic: name ?? l.topic }))));
      const now = placeName(to, name);
      return {
        label: `${placeName(folder.id, topic ? old[0].topic : undefined)} is now ${now}`,
        open: { oneLiners: { folder: to, topic: name } },
        undo: () => refusal(saveLines(old)),
        result: { moved_lines: old.length, now },
      };
    },
  },

  make_one_liners: {
    description:
      'Start long work on the One-Liners page: turn a YouTube video (any length, done in parts, gets its own folder), a whole playlist, several videos, or a lesson into one-liners. One video starts at once and the chat gets a message when it is done. A playlist or several videos go into the queue, which works through them one by one as far as the free Gemini limit allows.',
    parameters: { youtube_links: text('Links to public videos or playlists, separated by spaces'), lesson_id: text('Lesson of the book'), folder: text('For one video or a lesson, only when all lines belong in one folder'), topic: text('Only for a lesson: just this topic') },
    doing: () => 'Starting',
    run: async (a, app) => {
      await signedIn();
      const folder = str(a.folder) ? folderOf(str(a.folder)).id : null;
      const links = str(a.youtube_links);
      const { videos, playlists } = linksIn(links);
      if (links && !videos.length && !playlists.length) throw new Slip('There is no link to a YouTube video or playlist in this.');
      if (playlists.length || videos.length > 1) {
        const open: Target = { oneLiners: { queue: true } };
        const said = await addLinks(links);
        openTarget(open, app);
        return { label: 'Added to the video queue', details: [said], open, moved: true, result: { added: said, note: 'The queue runs by itself while the site is open. Do not wait for it.' } };
      }
      app.setActiveTab('one-liners');
      const [id] = videos;
      if (id) {
        setLineState({ open: null });
        addFirst(id, { folder }).then((report) => app.report(`The video: ${report}`, { oneLiners: { video: videoUrl(id) } }));
      } else {
        const lesson = lessonDoc(app, need(a, 'lesson_id'));
        if (lineState().working) throw new Error(`Another job is still running: ${lineState().working}. Only one runs at a time.`);
        const onDone = (report: string) => app.report(`${lessonName(lesson)}: ${report}`, { oneLiners: folder ? { folder } : null });
        setLineState({ open: null, request: { leafId: lesson.leafId!, folder, topic: str(a.topic) || undefined, onDone } });
      }
      return {
        label: id ? 'Started on the video' : 'Started on the lesson',
        open: { tab: 'one-liners' },
        moved: true,
        result: { started: true, note: 'It runs by itself while this tab stays open. Do not wait for it.' },
      };
    },
  },

  notes: {
    description: "The student's saved notes (longer than a one-liner, shown on the lesson page and in the chapter PDF): list, save, edit or delete them.",
    parameters: {
      action: oneOf(['list', 'save', 'edit', 'delete'], 'What to do'),
      note_id: text('For edit and delete'),
      question: text('Heading or question'),
      answer: text('The note itself, in Markdown'),
      lesson_id: text('Lesson it belongs to; default the open lesson'),
    },
    required: ['action'],
    doing: (a) => ({ save: 'Saving the note', edit: 'Changing the note', delete: 'Deleting the note' })[str(a.action)] ?? 'Reading your notes',
    run: (a, app) => {
      const action = need(a, 'action');
      const open: Target = { panel: 'notes' };
      const notes = app.state.savedNotes;
      if (action === 'list') {
        const wanted = notes.filter((n) => !str(a.lesson_id) || n.leafId === str(a.lesson_id));
        return {
          label: `Read ${count(wanted.length, 'note')}`,
          open,
          unsettled: true,
          result: { total: wanted.length, notes: wanted.slice(0, 30).map((n) => ({ note_id: n.id, lesson_id: n.leafId, question: n.question, answer: n.answer.slice(0, 400) })) },
        };
      }
      if (action === 'save') {
        const id = str(a.lesson_id) || app.activeContext?.leafId;
        const doc = id ? lessonDoc(app, id) : undefined;
        const note = app.addSavedNote({
          leafId: doc?.leafId ?? 'GENERAL',
          unitId: doc?.unitId ?? 'GENERAL',
          sectionNum: doc?.sectionNum,
          lessonTitle: doc?.title,
          question: need(a, 'question').slice(0, 220),
          answer: need(a, 'answer'),
          mode: 'hybrid',
        });
        return { label: `Saved a note${doc ? ` on ${lessonName(doc)}` : ''}`, details: [note.question], open, undo: () => app.removeSavedNote(note.id), result: { note_id: note.id } };
      }
      const note = notes.find((n) => n.id === str(a.note_id));
      if (!note) throw new Slip('There is no such note. Get the ids with action "list".');
      if (action === 'delete') {
        app.removeSavedNote(note.id);
        return { label: 'Deleted a note', details: [note.question], open, undo: () => void app.addSavedNote(note), result: { deleted: true } };
      }
      const patch = { question: str(a.question) || note.question, answer: str(a.answer) || note.answer };
      app.updateSavedNote(note.id, patch, 'assistant');
      return {
        label: 'Changed a note',
        details: [patch.question],
        open,
        undo: () => app.updateSavedNote(note.id, { question: note.question, answer: note.answer, past: note.past }),
        result: { changed: true },
      };
    },
  },

  add_flashcards: {
    description: 'Make revision cards for the student (deck "My Cards", asked again after growing breaks). Front is a question, back the short answer.',
    parameters: { cards: listOf({ front: text('Question'), back: text('Answer'), lesson_id: text('Lesson it comes from') }, ['front', 'back'], 'At most 20') },
    required: ['cards'],
    doing: (a) => `Making ${count(rows(a.cards).length, 'card')}`,
    run: (a, app) => {
      const cards = app.addCustomCards(
        rows(a.cards).map((c) => {
          const doc = str(c.lesson_id) ? lessonDoc(app, str(c.lesson_id)) : undefined;
          return {
            deck: 'my-cards',
            unitId: doc?.unitId ?? 'GEN',
            bookId: doc?.bookId ?? 'prelims',
            leafId: doc?.leafId ?? '',
            sectionNum: doc?.sectionNum ?? '',
            front: need(c, 'front'),
            back: need(c, 'back'),
            tag: 'My Cards',
          };
        })
      );
      if (!cards.length) throw new Slip('No cards were given.');
      return {
        label: `Made ${count(cards.length, 'revision card')}`,
        details: cards.map((c) => `${c.front}: ${c.back}`),
        open: { tab: 'flashcards' },
        undo: () => app.removeCustomCards(cards.map((c) => c.id)),
        result: { made: cards.length },
      };
    },
  },

  practice: {
    description:
      "Real exam questions for a quiz in this chat. action get returns questions with their answers: ask them one at a time and never show the answer first. After each answer call action record, so that mistakes are kept in the student's Mistake Notebook.",
    parameters: {
      action: oneOf(['get', 'record'], 'What to do'),
      from: oneOf(['chapter', 'past_paper_2016', 'my_mistakes'], 'Which questions; default chapter'),
      lesson_id: text('Questions on this lesson first'),
      chapter_id: text('P01 to P04 or U01 to U20'),
      count: number('How many, 1 to 10'),
      question_id: text('For record'),
      chosen: text('For record: the letter the student chose'),
    },
    required: ['action'],
    doing: (a) => (a.action === 'record' ? 'Noting your answer' : 'Picking questions'),
    run: async (a, app) => {
      if (a.action === 'record') {
        const q = askedQuestions.get(need(a, 'question_id'));
        if (!q) throw new Slip('This question was not handed out. Use action "get" first.');
        const chosen = need(a, 'chosen').toUpperCase().slice(0, 1);
        const correct = isOptionCorrect(chosen, q.answer);
        app.recordPracticeAnswer(q, chosen, correct);
        return {
          label: correct ? 'Right answer noted' : 'Mistake noted for revision',
          result: { correct, right_answer: q.answer, answer_text: q.answerText, explanation: q.explanation, lesson_id: q.leafId },
          lessons: q.leafId ? [q.leafId] : undefined,
        };
      }
      const lessonId = str(a.lesson_id);
      const from = str(a.from) || 'chapter';
      const unit = str(a.chapter_id) || lessonId.slice(0, 3) || app.selectedUnitId;
      let pool = app.state.mistakes;
      if (from !== 'my_mistakes') {
        const chapter = await loadChapter(chapterOf(app, unit).unitId);
        pool = from === 'past_paper_2016' ? chapter.pyqs : [...chapter.practiceMcqs, ...chapter.topics.flatMap((t) => t.leaves.flatMap((l) => l.exercises))];
      }
      // Pictures and passages can not be shown or spoken here.
      const usable = pool.filter((q) => q.options.length > 1 && !q.stemFigure && !q.passageId && !/fig:\/\//.test(q.stem));
      const done = app.state.practiceDone;
      const rank = (q: QuestionItem) => (lessonId && q.leafId !== lessonId ? 2 : 0) + (done[q.id]?.correct ? 1 : 0) + Math.random();
      const wanted = Math.min(10, Math.max(1, Number(a.count) || 5));
      const picked = usable.map((q) => ({ q, r: rank(q) })).sort((x, y) => x.r - y.r).slice(0, wanted).map((x) => x.q);
      if (!picked.length) throw new Slip(from === 'my_mistakes' ? 'There are no past mistakes yet.' : 'There are no such questions for this chapter.');
      picked.forEach((q) => askedQuestions.set(q.id, q));
      return {
        label: `Picked ${count(picked.length, 'question')}`,
        result: {
          questions: picked.map((q) => ({ question_id: q.id, question: q.stem, options: q.options.map((o) => `${o.label}. ${o.text}`), answer: q.answer, explanation: q.explanation, lesson_id: q.leafId })),
        },
      };
    },
  },

  mark_lesson: {
    description: 'Mark a lesson as mastered, weak, reading or unread. Weak lessons come back on the home page for revision.',
    parameters: { lesson_id: text('Lesson'), status: oneOf(['mastered', 'weak', 'reading', 'unread'], 'New status') },
    required: ['lesson_id', 'status'],
    doing: () => 'Marking the lesson',
    run: (a, app) => {
      const doc = lessonDoc(app, need(a, 'lesson_id'));
      const status = need(a, 'status') as LeafStatus;
      const before = app.state.leafStatus[doc.leafId!] ?? 'unread';
      app.setLeafStatus(doc.leafId!, status);
      return {
        label: `Marked ${lessonName(doc)} as ${status}`,
        open: { lessonId: doc.leafId! },
        undo: () => app.setLeafStatus(doc.leafId!, before),
        result: { ok: true, before },
      };
    },
  },

  change_settings: {
    description: 'Change how the site looks and how you answer, or remember something lasting about the student (level, weak subjects, how they like to learn) for all later chats.',
    parameters: {
      theme: oneOf(['paper', 'sepia', 'slate'], 'paper is white, sepia is warm cream, slate is dark'),
      font_size: oneOf(['sm', 'md', 'lg', 'xl'], 'Reading size'),
      font: oneOf(['serif', 'sans'], 'Reading font'),
      hindi_terms: oneOf(['full', 'hover', 'off'], 'Hindi words in the lessons'),
      your_language: oneOf(['english-hindi', 'hinglish', 'hindi'], 'Language you answer in'),
      your_answers: oneOf(['short', 'detailed'], 'Length of your answers'),
      exam_date: text('YYYY-MM-DD'),
      remember: text('One short sentence to remember from now on'),
      forget: text('Words of a remembered sentence that no longer holds'),
    },
    doing: (a) => (str(a.remember) ? 'Remembering this' : 'Changing the settings'),
    run: (a, app) => {
      const examDate = str(a.exam_date);
      if (examDate && Number.isNaN(Date.parse(examDate))) throw new Slip('The exam date must look like 2027-03-15.');
      const forget = str(a.forget).toLowerCase();
      const known = app.state.settings.aboutMe.split('\n').filter((l) => l.trim() && !(forget && l.toLowerCase().includes(forget)));
      const aboutMe = [...known, str(a.remember).slice(0, 200)].filter(Boolean).join('\n');
      const wanted: Partial<UserSettings> = {
        theme: a.theme as UserSettings['theme'],
        fontSize: a.font_size as UserSettings['fontSize'],
        fontFamily: a.font as UserSettings['fontFamily'],
        hindiMode: a.hindi_terms as UserSettings['hindiMode'],
        tutorLang: a.your_language as UserSettings['tutorLang'],
        tokenSaver: a.your_answers ? a.your_answers === 'short' : undefined,
        examDate: examDate || undefined,
        aboutMe: aboutMe === app.state.settings.aboutMe ? undefined : aboutMe,
      };
      const patch = Object.fromEntries(Object.entries(wanted).filter(([, v]) => v !== undefined)) as Partial<UserSettings>;
      if (!Object.keys(patch).length) throw new Slip('No setting was given.');
      const before = Object.fromEntries(Object.keys(patch).map((k) => [k, app.state.settings[k as keyof UserSettings]])) as Partial<UserSettings>;
      app.updateSettings(patch);
      const label = patch.aboutMe === undefined ? 'Changed the settings' : str(a.remember) ? `Will remember: ${str(a.remember)}` : 'Forgot it';
      return { label, open: { panel: 'settings' }, undo: () => app.updateSettings(before), result: { changed: patch } };
    },
  },

  make_pdf: {
    description: 'Prepare a PDF for the phone: one-liners (all, a folder or a topic) or a whole chapter. The student gets a button to save it, because the browser needs their own tap.',
    parameters: { folder: text('One-liners of this folder'), topic: text('Only this topic of the folder'), chapter_id: text('A chapter instead, such as U05') },
    doing: () => 'Preparing the PDF',
    run: async (a, app) => {
      if (str(a.chapter_id)) {
        const chapter = chapterOf(app, str(a.chapter_id));
        await loadChapter(chapter.unitId); // so that the tap opens it at once
        return { label: `PDF of ${chapter.title} is ready`, pdf: { chapterId: chapter.unitId }, result: { ready: 'The student must press "Save as PDF" below.' } };
      }
      const [{ lines }] = [await linesReady(4000), await loadIcarFeed()];
      const folder = str(a.folder) ? folderOf(str(a.folder)) : null;
      const topic = folder && topicsOf(lines.filter((l) => l.folder === folder.id)).find((t) => t.title.toLowerCase() === str(a.topic).toLowerCase())?.title;
      if (str(a.topic) && !topic) throw new Slip(`There is no topic "${str(a.topic)}" in that folder.`);
      return {
        label: `PDF of ${folder ? placeName(folder.id, topic || undefined) : 'all one-liners'} is ready`,
        pdf: { oneLiners: folder ? { folder: folder.id, topic: topic || undefined } : null },
        result: { ready: 'The student must press "Save as PDF" below.' },
      };
    },
  },

  open_page: {
    description:
      'Open a place on the site for the student: a section, a lesson, a chapter tab, or a one-liner folder, topic or video. Use part to also press a tab inside the section, such as "Glossary" or "Mistake Notebook".',
    parameters: {
      section: oneOf([...Object.keys(SECTIONS), 'video_queue', 'saved_notes', 'settings'], 'Leave out when a lesson, chapter or folder is given'),
      part: text('Name of a tab or deck inside the section'),
      lesson_id: text('Open this lesson'),
      figure: text('Diagram number in that lesson, such as 5.6'),
      chapter_id: text('Open this chapter'),
      chapter_tab: oneOf(CHAPTER_TABS, 'notes is the lessons, facts is Key Facts, visuals is Diagrams, revision is Quick Revision'),
      folder: text('Open this one-liner folder'),
      topic: text('Topic in the folder'),
      video_url: text('Open the one-liners of this YouTube video'),
      video_folder: text('Open this folder of YouTube videos'),
    },
    doing: () => 'Opening the page',
    run: async (a, app) => {
      let target: Target;
      let name: string;
      const section = str(a.section);
      if (str(a.lesson_id)) {
        const doc = lessonDoc(app, str(a.lesson_id));
        target = { lessonId: doc.leafId!, figure: str(a.figure) || undefined };
        name = lessonName(doc);
      } else if (str(a.chapter_id)) {
        const chapter = chapterOf(app, str(a.chapter_id));
        target = { chapterId: chapter.unitId, chapterTab: str(a.chapter_tab) || 'notes' };
        name = chapter.title;
      } else if (str(a.video_url)) {
        const video = (await linesReady(4000)).videos.find((v) => youtubeId(v.url) === youtubeId(str(a.video_url)));
        if (!video) throw new Slip('This video has no one-liners yet. Use make_one_liners.');
        target = { oneLiners: { video: video.url } };
        name = video.title;
      } else if (str(a.video_folder)) {
        const { videos } = await linesReady(4000);
        const group = settleGroup(str(a.video_folder), videos)!;
        if (!videos.some((v) => v.group === group)) throw new Slip('There is no such folder of videos. See list_one_liners.');
        target = { oneLiners: { group } };
        name = group;
      } else if (str(a.folder)) {
        const { lines, folders } = await linesReady(4000);
        const folder = settleFolder(str(a.folder), folders);
        const topic = settleTopic(str(a.topic), folder.id, lines);
        if (!lines.some((l) => l.folder === folder.id && (!topic || l.topic === topic))) throw new Slip('There is no such folder or topic. See list_one_liners.');
        target = { oneLiners: { folder: folder.id, topic } };
        name = placeName(folder.id, topic);
      } else if (section === 'video_queue') {
        target = { oneLiners: { queue: true } };
        name = 'Video queue';
      } else if (section === 'settings' || section === 'saved_notes') {
        target = { panel: section === 'settings' ? 'settings' : 'notes' };
        name = section === 'settings' ? 'Settings' : 'Saved notes';
      } else {
        const tab = SECTIONS[section];
        if (!tab) throw new Slip('Say which section, lesson, chapter or folder to open.');
        target = tab === 'one-liners' ? { oneLiners: null } : { tab };
        name = section.replace(/_/g, ' ');
      }
      openTarget(target, app);
      await settled();
      const part = str(a.part);
      const pressed = part ? await pressNamed(part) : undefined;
      return {
        label: `Opened ${pressed ? part : name}`,
        open: target,
        moved: target && !('panel' in target),
        unsettled: pressed === false,
        result: { opened: name, part_opened: pressed, title: viewPage().title, note: pressed === false ? 'That part was not found. Look with use_page.' : undefined },
      };
    },
  },

  use_page: {
    description:
      'See and use the page that is open, like the student does. Without a number it returns the text and the numbered buttons and fields. With a number it presses that button, or fills that field or choice with text, and returns the page as it is then. Use it for anything the other tools do not cover: start a test, choose an option, flip a card, use a calculator, filter a list.',
    parameters: { number: number('Number of the button or field from the last look'), text: text('What to fill in, or which choice to take'), find: text('Show only parts with this word') },
    doing: (a) => (a.number ? 'Using the page' : 'Looking at the page'),
    run: async (a) => {
      const find = str(a.find);
      if (!a.number) return { label: 'Looked at the page', result: viewPage(find) };
      const pressed = await pressControl(Number(a.number), a.text === undefined ? undefined : str(a.text));
      return { label: `Used "${pressed}"`, moved: true, result: { used: pressed, page_now: viewPage(find) } };
    },
  },

  undo_last_change: {
    description: 'Take back the last change you made (one-liners, notes, cards, lesson status or settings).',
    doing: () => 'Undoing',
    run: async () => {
      const step = undoable.at(-1);
      if (!step) throw new Slip('There is nothing to undo.');
      const refused = await step.undo!();
      if (refused) throw new Error(refused);
      return { label: `Undone: ${step.label}`, result: { undone: step.label } };
    },
  },

  load_skill: {
    description: 'Get the instructions for a task you know a skill for. Load it before you start such a task.',
    parameters: { skill: oneOf(SKILLS.map((s) => s.id), 'Skill') },
    required: ['skill'],
    doing: () => 'Getting ready',
    run: (a) => {
      const skill = SKILLS.find((s) => s.id === a.skill);
      if (!skill) throw new Slip('There is no such skill.');
      return { label: skill.title, result: { instructions: skill.guide } };
    },
  },
};

const NEEDS_WEB = ['search_web'];
/** Only read, so several can run at once. */
export const LOOK_UPS = new Set(['search_site', 'read_source', 'search_web', 'get_progress', 'list_one_liners', 'load_skill']);
/** Can be the last thing in a turn: the step shows the student what was done. */
const CAN_FINISH = new Set(['add_one_liners', 'edit_one_liners', 'delete_one_liners', 'rename_place', 'make_one_liners', 'notes', 'add_flashcards', 'mark_lesson', 'change_settings', 'make_pdf', 'open_page', 'undo_last_change']);
const FINISHED = { finished: flag('True when nothing is left to do after this call') };

/** `chat`: also let a change end the turn, which saves a request. In a voice call Gemini speaks after the tool anyway. */
export const toolDeclarations = (web: boolean, chat = false): FunctionDeclaration[] =>
  Object.entries(TOOLS)
    .filter(([name]) => web || !NEEDS_WEB.includes(name))
    .map(([name, t]) => {
      const properties = { ...t.parameters, ...(chat && CAN_FINISH.has(name) ? FINISHED : {}) };
      return {
        name,
        description: t.description,
        parameters: Object.keys(properties).length ? { type: Type.OBJECT, properties, required: t.required } : undefined,
      };
    });

/** Steps that can still be taken back, oldest first. */
let undoable: Step[] = [];

export interface ToolRun {
  /** What Gemini gets back. */
  response: Record<string, unknown>;
  sources: WebSourceRef[];
  lessons: string[];
  /** It worked and leaves nothing for Gemini to react to. */
  settled: boolean;
}

/** Runs one tool. The step is passed on when it starts and again whenever it changes. */
export async function runTool(name: string, args: Args, app: App, onStep: (step: Step) => void): Promise<ToolRun> {
  const tool = TOOLS[name];
  let step: Step = { id: crypto.randomUUID(), tool: name, label: tool?.doing(args) ?? name, state: 'running' };
  const show = (patch: Partial<Step>) => onStep((step = { ...step, ...patch }));
  show({});
  try {
    if (!tool) throw new Slip(`There is no tool "${name}".`);
    const { result, undo, sources = [], lessons = [], unsettled = false, ...seen } = await tool.run(args, app);
    show({ ...seen, state: 'done' });
    if (undo) {
      const takeBack = async () => {
        show({ undo: undefined }); // no second tap meanwhile
        const refused = (await undo()) ?? null;
        if (refused) show({ undo: takeBack, details: [`Could not be undone: ${refused}`] });
        else {
          undoable = undoable.filter((s) => s.id !== step.id);
          show({ undone: true });
        }
        return refused;
      };
      show({ undo: takeBack });
      undoable.push(step);
    }
    return { response: result, sources, lessons, settled: !unsettled };
  } catch (e) {
    const message = e instanceof Slip || e instanceof NeedsStudent ? e.message : aiErrorMessage(e);
    if (e instanceof Slip) show({ state: 'failed', label: `${step.label}: did not work` });
    else if (e instanceof NeedsStudent) show({ state: 'failed', details: [e.seen], open: e.place as Target | undefined });
    else show({ state: 'failed', details: [message] });
    return { response: { error: message }, sources: [], lessons: [], settled: false };
  }
}
