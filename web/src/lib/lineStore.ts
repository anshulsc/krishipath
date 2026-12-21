/**
 * The reader's one-liners and what the One-Liners page has open. Kept outside React so that the page and
 * the assistant work on the same list, also when the page was never opened.
 */
import { useSyncExternalStore } from 'react';
import {
  foldersOf, loadStarterLines, mergeLines, settleTopic, sortNew, videoFolders, withPast,
  type Folder, type OneLiner, type Past, type VideoFolder, type VideoInfo,
} from './oneLiners';

export const loadCloud = () => import('./cloud');
type Cloud = Awaited<ReturnType<typeof loadCloud>>;
type StoredLine = import('./cloud').StoredLine;

/** What is open: a folder, a topic inside it, a video, a folder of videos, the history, or the video queue. Null is the main page. `named`: just started, may be empty. */
export type Open = { folder: string; topic?: string; named?: boolean } | { video: string } | { group: string } | { history: true } | { queue: true } | null;

/** Long work the assistant asks the page to do: lines from a lesson of the book. */
export type LineRequest = {
  leafId: string;
  folder: string | null;
  topic?: string;
  onDone: (report: string) => void;
};

export interface QueueState {
  /** The video this tab is working on, and what is happening to it. */
  url: string;
  says: string;
  paused: boolean;
  /** Asked for by name: runs even when the rest is stopped or waits. */
  wanted: string;
  /** When to go on after a limit or a lost connection, and the reason. */
  resumeAt: number;
  why: string;
  /** A video just asked for: its folder opens with the first lines, unless the reader has left `from`. */
  follow: { url: string; from: Open } | null;
  /** What came of the last video. */
  report: { url: string; text: string; problem?: string } | null;
}

interface LineState {
  starters: OneLiner[];
  saved: OneLiner[];
  /** Starters and saved lines together, also the deleted ones. */
  all: OneLiner[];
  /** The same as the reader sees them: without the deleted ones. */
  lines: OneLiner[];
  folders: Folder[];
  /** Null until the cloud has told. */
  videoInfos: VideoInfo[] | null;
  /** The videos the lines came from, newest first. */
  videos: VideoFolder[];
  user: { uid: string; name: string } | null | undefined; // undefined: not known yet
  savedLoaded: boolean;
  error: string;
  open: Open;
  /** What the running job is doing, or empty. */
  working: string;
  justAdded: ReadonlySet<string>;
  request: LineRequest | null;
  queue: QueueState;
}

let state: LineState = {
  starters: [],
  saved: [],
  all: [],
  lines: [],
  folders: foldersOf([]),
  videoInfos: null,
  videos: [],
  user: undefined,
  savedLoaded: false,
  error: '',
  open: null,
  working: '',
  justAdded: new Set(),
  request: null,
  queue: { url: '', says: '', paused: false, wanted: '', resumeAt: 0, why: '', follow: null, report: null },
};
const listeners = new Set<() => void>();

export const lineState = () => state;
export function setLineState(patch: Partial<Omit<LineState, 'all' | 'lines' | 'folders' | 'videos'>>) {
  state = { ...state, ...patch };
  if (patch.starters || patch.saved) {
    const all = mergeLines(state.starters, state.saved);
    const lines = all.filter((l) => !l.deleted);
    state = { ...state, all, lines, folders: foldersOf(lines) };
  }
  if (patch.starters || patch.saved || patch.videoInfos) state = { ...state, videos: videoFolders(state.lines, state.videoInfos ?? []) };
  listeners.forEach((l) => l());
}
function subscribe(listener: () => void) {
  listeners.add(listener);
  return () => void listeners.delete(listener);
}
export const useLineState = () => useSyncExternalStore(subscribe, lineState);

let started = false;
/** Loads the lines and follows the signed-in reader's changes from then on. */
export function startLines() {
  if (started) return;
  started = true;
  loadStarterLines()
    .then((starters) => setLineState({ starters }))
    .catch((e) => setLineState({ error: e.message }));
  loadCloud()
    .then((c) => {
      let unwatch: (() => void)[] = [];
      c.watchUser((user) => {
        unwatch.forEach((stop) => stop());
        unwatch = [];
        unsent.clear();
        setLineState({ user, saved: [], savedLoaded: false, videoInfos: null });
        if (!user) return;
        const refused = (e: unknown) => setLineState({ error: c.cloudErrorMessage(e) });
        unwatch = [
          c.watchLines(user.uid, (saved) => setLineState({ saved, savedLoaded: true }), refused),
          c.watchVideos(user.uid, (videoInfos) => {
            setLineState({ videoInfos: [...unsent].reduce(withPatches, videoInfos) });
            adoptOldProgress();
          }, refused),
        ];
      });
    })
    .catch(() => setLineState({ error: 'Could not load your saved lines. Check the internet connection and reload.' }));
}

/** The list once it is complete, or as far as it is known after `ms`. */
export function linesReady(ms: number): Promise<LineState> {
  startLines();
  const ready = () => state.starters.length > 0 && (state.user === null || (state.savedLoaded && !!state.videoInfos));
  return new Promise((resolve) => {
    if (ready()) return resolve(state);
    const done = () => {
      clearTimeout(timer);
      unsubscribe();
      resolve(state);
    };
    const timer = setTimeout(done, ms);
    const unsubscribe = subscribe(() => ready() && done());
  });
}

/**
 * Resolves with the reason when the cloud refused, else null, and only once the change is synced. The list
 * shows a change at once, so the page does not wait for this.
 */
async function write(action: (c: Cloud, uid: string) => Promise<unknown>): Promise<string | null> {
  const c = await loadCloud();
  try {
    await action(c, state.user!.uid);
    return null;
  } catch (e) {
    const error = c.cloudErrorMessage(e);
    setLineState({ error });
    return error;
  }
}

/** Of a ready-made line only the changed fields are stored, so later corrections to the rest still arrive. */
function changesIn(line: OneLiner): StoredLine {
  const starter = state.starters.find((s) => s.id === line.id);
  if (!starter) return line;
  const changed = Object.entries(line).filter(([k, v]) => v !== starter[k as keyof OneLiner]);
  return { ...Object.fromEntries(changed), id: line.id };
}

/** Saves lines as they are given. With `by`, a line that is reworded keeps its old words in its history. */
export async function saveLines(changed: OneLiner[], by?: Past['by']): Promise<string | null> {
  if (!changed.length) return null;
  const next = by ? changed.map((l) => withPast(l, state.all.find((x) => x.id === l.id), by)) : changed;
  return write((c, uid) => c.saveLines(uid, next.map(changesIn)));
}

/** Changes to videos that are not stored yet. The cloud's list lags behind them, so they are put on top of it. */
const unsent = new Set<VideoInfo[]>();
function withPatches(infos: VideoInfo[], patches: VideoInfo[]): VideoInfo[] {
  const byUrl = new Map(infos.map((v) => [v.url, v]));
  for (const patch of patches) byUrl.set(patch.url, { ...byUrl.get(patch.url), ...patch });
  return [...byUrl.values()];
}
/** Changes what is known of videos: only the given fields; one given as undefined is taken away. The state has it at once. */
export function saveVideos(patches: VideoInfo[]) {
  unsent.add(patches);
  if (state.videoInfos) setLineState({ videoInfos: withPatches(state.videoInfos, patches) });
  return write((c, uid) => c.saveVideos(uid, patches)).finally(() => unsent.delete(patches));
}

/** How far videos had come was kept on the device until December 2026. */
function adoptOldProgress() {
  const KEY = 'krishipath_video_progress_v1';
  const old: Record<string, { next: number; length: number; done: boolean; folder: string | null }> = JSON.parse(localStorage.getItem(KEY) ?? '{}');
  localStorage.removeItem(KEY);
  const unknown = Object.entries(old).filter(([url]) => state.videoInfos!.find((v) => v.url === url)?.next === undefined);
  if (unknown.length) saveVideos(unknown.map(([url, p]) => ({ url, next: p.next, length: p.length, ...(p.done && { done: Date.now() }), ...(p.folder && { folder: p.folder }) })));
}

/** Deleted lines leave the list but stay in the history. */
export const removeLines = (gone: OneLiner[]) => {
  const deleted = Date.now();
  return saveLines(gone.map((l) => ({ ...l, deleted })));
};

/** Takes the reader's own deleted lines out of the history as well, for good. */
export const forgetDeleted = () => {
  const ready = new Set(state.starters.map((l) => l.id));
  return write((c, uid) => c.deleteLines(uid, state.all.filter((l) => l.deleted && !ready.has(l.id)).map((l) => l.id)));
};

/**
 * Adds the lines that are not in the list yet and returns those, with the known ones that got a further
 * source and the outcome of saving.
 */
export function addLines(made: Omit<OneLiner, 'id' | 'at'>[]) {
  const now = Date.now();
  const sorted = sortNew(made, state.lines);
  const fresh: OneLiner[] = sorted.fresh.map((l, i) => ({
    ...l,
    topic: settleTopic(l.topic, l.folder, state.lines),
    id: crypto.randomUUID(),
    at: now + i,
  }));
  if (fresh.length) setLineState({ justAdded: new Set([...state.justAdded, ...fresh.map((l) => l.id)]) });
  return { fresh, known: sorted.known, outcome: saveLines([...fresh, ...sorted.known]) };
}

/** Waits until this device has stored new lines: they then come back through watchLines. */
export async function stored(fresh: OneLiner[]) {
  const last = fresh.at(-1);
  for (let tries = 0; last && !state.lines.some((l) => l.id === last.id); tries++) {
    if (tries === 200) throw new Error('The new lines could not be saved. Reload the page and carry on.');
    await new Promise((r) => setTimeout(r, 50));
  }
}
