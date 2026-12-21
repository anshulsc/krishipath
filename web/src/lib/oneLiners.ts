import { fetchJson } from './data';

export interface Folder {
  id: string;
  title: string;
  hint: string;
  /** Made by the reader, so it can be renamed and deleted. */
  own?: boolean;
}

/** Folder ids are stored with every saved line: rename a title freely, never an id. */
export const FOLDERS: Folder[] = [
  { id: 'history-ancient', title: 'Ancient History', hint: 'Stone Age, Vedic, Mauryan, Gupta' },
  { id: 'history-medieval', title: 'Medieval History', hint: 'Sultanate, Mughal, Maratha' },
  { id: 'history-modern', title: 'Modern History', hint: 'Europeans, 1857, freedom struggle' },
  { id: 'polity', title: 'Polity', hint: 'Constitution, articles, Parliament' },
  { id: 'geography', title: 'Geography', hint: 'Dams, rivers, soils, parks, world' },
  { id: 'economy', title: 'Economy', hint: 'Plans, RBI, budget terms' },
  { id: 'culture', title: 'Culture & Static GK', hint: 'Dances, instruments, headquarters' },
  { id: 'current', title: 'Current Affairs', hint: 'BRICS, G20, awards, sports, schemes' },
  { id: 'icar', title: 'Scientific Research (ICAR)', hint: 'New varieties, technology, collaborations' },
  { id: 'static-agri', title: 'Agriculture Static GK', hint: 'Production, MSP, ranks, top states' },
];

/** A reader's own folder is just its name on the lines in it, so it lasts as long as it has lines. */
export const ownFolder = (name: string): Folder => ({ id: name, title: name, hint: 'Your folder', own: true });

export function foldersOf(lines: OneLiner[]): Folder[] {
  const fixed = new Set(FOLDERS.map((f) => f.id));
  return [...FOLDERS, ...[...new Set(lines.map((l) => l.folder))].filter((id) => !fixed.has(id)).map(ownFolder)];
}

/** The folder a typed name stands for: a known one in any spelling, or a new one. */
export function settleFolder(name: string, folders: Folder[]): Folder {
  const wanted = name.trim().slice(0, 30);
  const same = (s: string) => s.toLowerCase() === wanted.toLowerCase();
  return folders.find((f) => same(f.title) || same(f.id)) ?? ownFolder(wanted);
}

/** Another video or web page that gives the same fact. `a` is set when it words the answer differently. */
export interface Source {
  url: string;
  video?: string;
  at: number;
  a?: string;
}

/** What a line said until the change at `at`. */
export interface Past {
  at: number;
  by: 'you' | 'assistant';
  q: string;
  a: string;
}

export interface OneLiner {
  id: string;
  folder: string;
  /** Subject inside the folder, such as BRICS. Older lines of the reader may have none. */
  topic?: string;
  q: string;
  a: string;
  /** Where the fact came from: a lesson of the book, or a web page or video. */
  leafId?: string;
  url?: string;
  /** Title of the YouTube video in `url`. */
  video?: string;
  /** Set on the reader's own lines; starter lines have none. */
  at?: number;
  /** The answer was filled in by AI, not stated by the reader or the video. */
  check?: boolean;
  /** Further places that give the same fact, so that two videos do not make two lines. */
  also?: Source[];
  /** Earlier versions, oldest first. */
  past?: Past[];
  /** When the reader deleted it. Kept, so that the history can bring it back. Early deletions have no time. */
  deleted?: number | boolean;
}

export interface IcarFeed {
  checked: string;
  items: { title: string; url: string; date: string; note: string }[];
}

export const loadStarterLines = () => fetchJson<OneLiner[]>('./data/oneliners.json');
export const loadIcarFeed = () => fetchJson<IcarFeed>('./data/icar_feed.json');

/** The reader's lines first, oldest to newest, then the starters, deleted ones included. For a starter, only what the reader changed is saved. */
export function mergeLines(starters: OneLiner[], saved: OneLiner[]): OneLiner[] {
  const edits = new Map(saved.map((l) => [l.id, l]));
  const starterIds = new Set(starters.map((l) => l.id));
  const own = saved.filter((l) => !starterIds.has(l.id)).sort((x, y) => (x.at ?? 0) - (y.at ?? 0));
  return [...own, ...starters.map((l) => ({ ...l, ...edits.get(l.id) }))];
}

const NO_TOPIC = 'Other';

export interface Topic {
  title: string;
  lines: OneLiner[];
}

/** Lines grouped by topic. Ready-made topics keep their order, then come the ones the reader started. */
export function topicsOf(lines: OneLiner[]): Topic[] {
  const groups = new Map<string, OneLiner[]>();
  for (const l of [...lines.filter((x) => !x.at), ...lines.filter((x) => x.at)]) {
    const title = l.topic || NO_TOPIC;
    groups.set(title, [...(groups.get(title) ?? []), l]);
  }
  return [...groups].map(([title, inTopic]) => ({ title, lines: inTopic }));
}

/** Spells a topic the way the folder already does, so "brics" does not start a second BRICS. */
export function settleTopic(topic: string | undefined, folder: string, lines: OneLiner[]): string | undefined {
  const name = topic?.trim().slice(0, 60);
  const known = lines.find((l) => l.folder === folder && l.topic?.toLowerCase() === name?.toLowerCase());
  return known?.topic ?? (name || undefined);
}

const wordsOf = (text: string) => [
  ...new Set((text.toLowerCase().match(/[\p{L}\p{M}\p{N}]+/gu) ?? []).filter((w) => w.length > 2).map((w) => w.replace(/s$/, ''))),
];

export type Place = Pick<OneLiner, 'folder' | 'topic'>;

/**
 * Up to three topics that share the rarest words with the text, best first. Leaving out each of the 440
 * ready-made lines in turn, its own topic came first 65% of the time and was among the three 78% of the
 * time: good enough to offer, not to file a line by itself.
 */
export function suggestPlaces(text: string, lines: OneLiner[]): Place[] {
  const topics = new Map<string, { place: Place; title: string[]; words: Set<string> }>();
  for (const { folder, topic, q, a } of lines) {
    if (!topic) continue;
    const key = `${folder}/${topic}`;
    const known = topics.get(key) ?? { place: { folder, topic }, title: wordsOf(topic), words: new Set(wordsOf(topic)) };
    wordsOf(`${q} ${a}`).forEach((w) => known.words.add(w));
    topics.set(key, known);
  }
  const all = [...topics.values()];
  const weight = new Map(wordsOf(text).map((w) => [w, Math.log(all.length / all.filter((t) => t.words.has(w)).length)]));
  return all
    .map((t) => ({
      place: t.place,
      score: [...weight].reduce((n, [w, x]) => n + (t.words.has(w) ? x : 0) + (t.title.includes(w) ? x : 0), 0),
    }))
    .filter((t) => t.score >= 2)
    .sort((x, y) => y.score - x.score)
    .slice(0, 3)
    .map((t) => t.place);
}

/** Words cut to six letters, so that Maurya finds Mauryan and founder finds founded. */
const stemsOf = (text: string) => new Set(wordsOf(text).map((w) => w.slice(0, 6)));
/** How much a word says about a line: rare ones count, everyday ones hardly, unknown ones (often Hinglish) not at all. */
function rarity(sets: Set<string>[]): (word: string) => number {
  const counts = new Map<string, number>();
  for (const set of sets) for (const w of set) counts.set(w, (counts.get(w) ?? 0) + 1);
  return (word) => (counts.has(word) ? Math.log((sets.length + 1) / counts.get(word)!) : 0);
}
const sum = (words: string[], of: (word: string) => number) => words.reduce((n, w) => n + of(w), 0);

/** Lines that share the most telling words with the text, best first. */
export function similarLines(text: string, lines: OneLiner[], limit: number): OneLiner[] {
  const sets = lines.map((l) => stemsOf(`${l.q} ${l.a} ${l.topic ?? ''}`));
  const weight = rarity(sets);
  const wanted = [...stemsOf(text)];
  const least = 0.3 * sum(wanted, weight);
  return lines
    .map((line, i) => ({ line, score: sum(wanted.filter((w) => sets[i].has(w)), weight) }))
    .filter((x) => x.score > 0 && x.score >= least)
    .sort((x, y) => y.score - x.score)
    .slice(0, limit)
    .map((x) => x.line);
}

/**
 * Pairs that may say the same thing in other words, most alike first. Only pairs with a line of the reader's
 * own: the ready-made list is checked by hand and full of lines that merely look alike (MSP of wheat, of gram).
 */
export function repeatsIn(lines: OneLiner[]): [OneLiner, OneLiner][] {
  const sets = lines.map((l) => stemsOf(`${l.q} ${l.a}`));
  const weight = rarity(sets);
  const total = sets.map((s) => sum([...s], weight));
  const pairs: { pair: [OneLiner, OneLiner]; share: number }[] = [];
  lines.forEach((x, i) => {
    for (let j = i + 1; j < lines.length; j++) {
      if (!x.at && !lines[j].at) continue;
      const both = sum([...sets[i]].filter((w) => sets[j].has(w)), weight);
      const share = both / (total[i] + total[j] - both);
      if (share >= 0.35) pairs.push({ pair: [x, lines[j]], share });
    }
  });
  return pairs.sort((x, y) => y.share - x.share).map((p) => p.pair);
}

/** What is known of a YouTube video besides its lines. */
export interface VideoInfo {
  url: string;
  /** The reader's folder in which the video stands with others. */
  group?: string;
  channel?: string;
  /** Name of the playlist it came from. */
  playlist?: string;
  /** What YouTube calls it. The reader may have given its lines another name. */
  title?: string;
  /** In seconds, 0 when YouTube does not say. */
  length?: number;
  /** The second up to which its lines are made, and when the end was reached. */
  next?: number;
  done?: number;
  /** Its place in the queue. Without one it is not in it. */
  queued?: number;
  /** Id of the playlist that was put into the queue as a whole. */
  list?: string;
  /** All its lines go into this folder; otherwise each finds its own. */
  folder?: string;
  /** Why it could not be read. */
  problem?: string;
  /** The tab that is working on it, and until when that counts. */
  by?: string;
  busy?: number;
}

export interface VideoFolder extends VideoInfo {
  title: string;
  /** When its first line was added. */
  at: number;
  lines: OneLiner[];
}

/** One folder per YouTube video, newest first. It is a second view of the same lines, not a copy. */
export function videoFolders(lines: OneLiner[], infos: VideoInfo[]): VideoFolder[] {
  const byUrl = new Map<string, VideoFolder>();
  for (const l of lines) {
    for (const { url, video, at } of sourcesOf(l)) {
      if (!video) continue;
      const known = byUrl.get(url);
      if (known) known.lines.push(l);
      else byUrl.set(url, { ...infos.find((i) => i.url === url), url, title: video, at, lines: [l] });
    }
  }
  return [...byUrl.values()].sort((x, y) => y.at - x.at);
}

export interface VideoGroup {
  title: string;
  videos: VideoFolder[];
  /** The lines of all its videos, each once. */
  lines: OneLiner[];
}

/** The reader's folders of videos. Like every own folder, one lasts as long as something is in it. */
export const groupsOf = (videos: VideoFolder[]): VideoGroup[] =>
  [...new Set(videos.flatMap((v) => v.group ?? []))].map((title) => {
    const inside = videos.filter((v) => v.group === title);
    return { title, videos: inside, lines: [...new Set(inside.flatMap((v) => v.lines))] };
  });

/** Spells a folder of videos the way it is already spelt. Nothing for an empty name. */
export function settleGroup(name: string, videos: VideoFolder[]): string | undefined {
  const wanted = name.trim().slice(0, 60);
  return videos.find((v) => v.group?.toLowerCase() === wanted.toLowerCase())?.group ?? (wanted || undefined);
}

// ---- The same fact from several places ----

/** Every video or page a line came from, the first one first. */
export const sourcesOf = (l: OneLiner): Source[] => [...(l.url ? [{ url: l.url, video: l.video, at: l.at ?? 0 }] : []), ...(l.also ?? [])];

/** The line without this video, or null when nothing else gives the fact. */
export function withoutVideo(l: OneLiner, url: string): OneLiner | null {
  const also = l.also?.filter((s) => s.url !== url) ?? [];
  if (l.url !== url) return { ...l, also: also.length ? also : undefined };
  const [next, ...rest] = also;
  return next ? { ...l, url: next.url, video: next.video, also: rest.length ? rest : undefined } : null;
}

type Fact = Pick<OneLiner, 'folder' | 'topic' | 'q' | 'a'>;
const plain = (text: string) => text.toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu, '');
const partsOf = (text: string) => new Set(text.toLowerCase().match(/[\p{L}\p{M}\p{N}]+/gu) ?? []);
const numbersIn = (text: string) => (text.match(/\d+/g) ?? []).sort().join();
const within = (inner: Set<string>, outer: Set<string>) => [...inner].every((w) => outer.has(w));

/**
 * Whether two lines are the same fact. Careful on purpose: a wrong yes would lose a fact, a wrong no only
 * leaves a repeat. The same question counts within a topic ("Headquarters" of BRICS or of SCO). Another
 * wording counts when the answers match and one question only adds words to the other, so that the largest
 * producer of rice and of wheat, both China, stay two lines. So do questions with different numbers.
 */
function sameFact(x: Fact, y: Fact): boolean {
  const sameAnswer = plain(x.a) === plain(y.a);
  if (plain(x.q) === plain(y.q)) return sameAnswer || (x.folder === y.folder && plain(x.topic ?? '') === plain(y.topic ?? ''));
  if (!sameAnswer || numbersIn(x.q) !== numbersIn(y.q)) return false;
  const [short, long] = [stemsOf(x.q), stemsOf(y.q)].sort((a, b) => a.size - b.size);
  return short.size > 0 && short.size / long.size >= 0.6 && within(short, long);
}

/**
 * Sorts new lines into really new ones and those already in the list. A known fact from a new video or page
 * is not added twice: the line gets that source as well, with its answer when that says something else.
 */
export function sortNew<T extends Fact & Pick<OneLiner, 'url' | 'video'>>(made: T[], lines: OneLiner[]) {
  const fresh: T[] = [];
  const known = new Map<string, OneLiner>();
  for (const m of made) {
    if (fresh.some((f) => plain(f.q) === plain(m.q) && plain(f.a) === plain(m.a))) continue;
    const found = lines.find((l) => sameFact(l, m));
    const line = found && (known.get(found.id) ?? found);
    if (!line) {
      fresh.push(m);
      continue;
    }
    const agrees = within(partsOf(m.a), partsOf(line.a));
    const before = sourcesOf(line).find((s) => s.url === m.url);
    if (m.url && !before) {
      known.set(line.id, { ...line, also: [...(line.also ?? []), { url: m.url, video: m.video, at: Date.now(), a: agrees ? undefined : m.a }].slice(-20) });
    } else if (!agrees && plain(before?.a ?? '') !== plain(m.a)) fresh.push(m); // the same place, or the reader, says something else: keep both
  }
  return { fresh, known: [...known.values()] };
}

// ---- History ----

/** The line with its old words added to its history, if they change. */
export function withPast(line: OneLiner, old: OneLiner | undefined, by: Past['by']): OneLiner {
  if (!old || (old.q === line.q && old.a === line.a)) return line;
  return { ...line, past: [...(old.past ?? []), { at: Date.now(), by, q: old.q, a: old.a }].slice(-10) };
}

/** One entry of the history: lines added or deleted together, or one line that was reworded. */
export interface Change {
  at: number;
  kind: 'added' | 'edited' | 'deleted';
  lines: OneLiner[];
  /** Title of the video the lines came from. */
  video?: string;
  /** For an edit: the words before, and the words it was changed to. */
  before?: Past;
  after?: Pick<OneLiner, 'q' | 'a'>;
}

/** Everything the reader or the assistant did to the list, newest first. Works from the lines themselves. */
export function historyOf(all: OneLiner[]): Change[] {
  const together = new Map<string, Change>();
  const join = (key: string, change: Change) => {
    const known = together.get(key);
    if (known) known.lines.push(...change.lines);
    else together.set(key, change);
  };
  const edits: Change[] = [];
  for (const line of all) {
    const day = line.at && new Date(line.at).toDateString();
    // What a video gave on one day is one entry; typed and spoken lines go together by the minute.
    if (line.at) join(`added ${line.video ? `${line.url} ${day}` : Math.floor(line.at / 60000)}`, { at: line.at, kind: 'added', lines: [line], video: line.video });
    line.past?.forEach((before, i) => edits.push({ at: before.at, kind: 'edited', lines: [line], before, after: line.past![i + 1] ?? line }));
    if (line.deleted) join(`deleted ${line.deleted}`, { at: Number(line.deleted) > 1 ? Number(line.deleted) : 0, kind: 'deleted', lines: [line] });
  }
  return [...together.values(), ...edits].sort((x, y) => y.at - x.at);
}

export const formatDate = (iso: string) =>
  new Date(`${iso}T00:00:00`).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' });

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

/** A folder, a topic in it, or one or more videos; null is the whole list. */
export type PdfPlace = { folder: string; topic?: string } | { title: string; videos: VideoFolder[] } | null;

export function placePdfHtml(place: PdfPlace, lines: OneLiner[], folders: Folder[], feed: IcarFeed | null): string {
  if (place && 'videos' in place) return oneLinersPdfHtml(place.videos, null, place.title);
  if (place?.topic) {
    return oneLinersPdfHtml(topicsOf(lines.filter((l) => l.folder === place.folder)).filter((t) => t.title === place.topic), null);
  }
  const wanted = folders.filter((f) => !place || f.id === place.folder);
  const sections = wanted.map((f) => ({ title: f.title, lines: lines.filter((l) => l.folder === f.id) }));
  return oneLinersPdfHtml(sections, !place || place.folder === 'icar' ? feed : null);
}

/** A5 pages with one column, so the text stays readable on a phone without zooming. */
function oneLinersPdfHtml(sections: Topic[], feed: IcarFeed | null, name = 'all folders'): string {
  const total = sections.reduce((n, s) => n + s.lines.length, 0);
  const title = `One-Liners: ${sections.length === 1 ? sections[0].title : name}`;
  const body = sections.map((s) => {
    const topics = topicsOf(s.lines);
    const lists = topics.map(
      (t) => `${topics.length > 1 ? `<h3>${esc(t.title)}</h3>` : ''}
<ol>${t.lines.map((l) => `<li>${esc(l.q)} <b>${esc(l.a)}</b></li>`).join('')}</ol>`
    );
    return `<h2>${esc(s.title)} <small>${s.lines.length}</small></h2>${lists.join('')}`;
  });
  if (feed) {
    body.push(`<h2>Latest from ICAR <small>checked ${formatDate(feed.checked)}</small></h2>
<ol>${feed.items.map((i) => `<li>${esc(i.title)}${i.date ? ` <b>${formatDate(i.date)}</b>` : ''}</li>`).join('')}</ol>`);
  }
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>${esc(title)}</title>
<style>
  @page { size: A5; margin: 11mm 10mm; }
  body { font: 11.5pt/1.45 'Plus Jakarta Sans', 'Noto Sans Devanagari', system-ui, sans-serif; color: #111827; margin: 0 auto; max-width: 148mm; }
  h1 { font-size: 17pt; margin: 0; }
  h1 + p { margin: 2pt 0 0; color: #4B5563; font-size: 9.5pt; }
  h2 { font-size: 13pt; margin: 16pt 0 4pt; padding-bottom: 3pt; border-bottom: 1.5pt solid #1B4D3E; color: #1B4D3E; break-after: avoid; }
  h2 small { font-weight: 400; font-size: 9pt; color: #4B5563; }
  h3 { font-size: 11.5pt; margin: 10pt 0 2pt; break-after: avoid; }
  ol { margin: 0; padding-left: 24pt; }
  li { padding: 3.5pt 0; border-bottom: 0.5pt solid #E5E7EB; break-inside: avoid; }
  li::marker { color: #6B7280; font-size: 9pt; }
  b { display: block; color: #1C6130; }
  @media screen { body { padding: 16px; } }
</style>
</head>
<body>
<h1>${esc(title)}</h1>
<p>${total} lines, ${new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' })}</p>
${body.join('\n')}
<script>addEventListener('load', () => setTimeout(() => print(), 300));</script>
</body>
</html>`;
}
