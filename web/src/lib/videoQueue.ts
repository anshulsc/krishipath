/**
 * Videos wait here until Gemini has worked through them, one at a time. The list is kept with the account, so
 * every device shows the same; whether it is paused, or waits for Google's daily limit, is kept on this device.
 */
import { playlistId, playlistVideos, videoFacts, videoLengths, videoUrl, youtubeId } from './oneLinerAi';
import { lineState, saveVideos, setLineState, type QueueState } from './lineStore';
import { runJob } from './lineJobs';
import { settleGroup, type VideoInfo } from './oneLiners';
import type { UserSettings } from '../types';

const KEY = 'krishipath_video_queue_v1';
/** Survives a reload, so that a tab does not take itself for another device. */
const TAB = (sessionStorage.krishipath_tab ??= crypto.randomUUID()) as string;
/** How long a device counts as working on a video after its last sign of life, and after the end of one, until it has taken the next. */
const LEASE = 4 * 60_000;
const CHANGEOVER = 15_000;

function setQueue(patch: Partial<QueueState>) {
  const queue = { ...lineState().queue, ...patch };
  setLineState({ queue });
  const { paused, resumeAt, why } = queue;
  localStorage.setItem(KEY, JSON.stringify({ ...JSON.parse(localStorage.getItem(KEY) ?? '{}'), paused, resumeAt, why }));
}
/** Whether this device knew of waiting videos when it was last used, so that the queue goes on from any page. */
export const queueExpected = () => !!JSON.parse(localStorage.getItem(KEY) ?? '{}').waiting;
export function expectQueue(waiting: boolean) {
  localStorage.setItem(KEY, JSON.stringify({ ...JSON.parse(localStorage.getItem(KEY) ?? '{}'), waiting }));
}
const kept = JSON.parse(localStorage.getItem(KEY) ?? '{}');
setLineState({ queue: { ...lineState().queue, paused: !!kept.paused, resumeAt: kept.resumeAt ?? 0, why: kept.why ?? '' } });

const infoOf = (url: string) => lineState().videoInfos?.find((v) => v.url === url);
const isWaiting = (v: VideoInfo) => !v.done && !v.problem;

/** Everything in the queue in its order, finished videos of a playlist included. */
export const queueOf = (infos: VideoInfo[] | null) => (infos ?? []).filter((v) => v.queued !== undefined).sort((x, y) => x.queued! - y.queued!);
export const waitingIn = (infos: VideoInfo[] | null) => queueOf(infos).filter(isWaiting);
/** What another device or tab is working on, the running video before one that it has just finished. */
export const elsewhere = (infos: VideoInfo[] | null, now: number) =>
  (infos ?? []).filter((v) => v.by !== TAB && (v.busy ?? 0) > now).sort((x, y) => Number(isWaiting(y)) - Number(isWaiting(x)));

export interface QueuePart {
  /** Playlist id, or empty for single videos. */
  list: string;
  title: string;
  videos: VideoInfo[];
}
/** The queue by playlist, single videos last. */
export function queueParts(infos: VideoInfo[] | null): QueuePart[] {
  const all = queueOf(infos);
  const lists = [...new Set(all.map((v) => v.list ?? ''))].sort((x, y) => Number(!x) - Number(!y));
  return lists.map((list) => {
    const videos = all.filter((v) => (v.list ?? '') === list);
    return { list, title: list ? (videos[0].playlist ?? 'Playlist') : 'Single videos', videos };
  });
}

/** What is left to do, and how many seconds of video that is, as far as the lengths are known. */
export function leftIn(videos: VideoInfo[]) {
  const left = videos.filter(isWaiting);
  return { videos: left.length, seconds: left.reduce((n, v) => n + Math.max(0, (v.length ?? 0) - (v.next ?? 0)), 0), unsure: left.some((v) => !v.length) };
}

// ---- Adding ----

const allOf = (text: string, link: RegExp) => [...new Set([...text.matchAll(link)].map((m) => m[1]))];
/** The videos and whole playlists that a text links to. A video opened from a playlist is just that video. */
export function linksIn(text: string) {
  const words = text.split(/\s+/);
  return {
    videos: [...new Set(words.flatMap((w) => youtubeId(w) ?? []))],
    playlists: allOf(text, /youtube\.com\/playlist\?(?:\S*?&)?list=([\w-]+)/g),
    /** Playlists that single videos were opened from: worth an offer. */
    from: [...new Set(words.flatMap((w) => (youtubeId(w) && playlistId(w)) || []))],
  };
}

interface Place {
  /** In front of everything else. */
  first?: boolean;
  /** All lines go into this folder; otherwise each finds its own. */
  folder?: string | null;
  /** Folder of videos to put them in. */
  group?: string;
  list?: string;
  playlist?: string;
}
/** Puts videos into the queue and returns how many are new in it. Finished ones are not done again. */
function add(videos: string[], { first, folder, group, list, playlist }: Place): number {
  // A finished single video has nothing to wait for; in a playlist it counts as done.
  const ids = list ? videos : videos.filter((id) => !infoOf(videoUrl(id))?.done);
  const queue = queueOf(lineState().videoInfos);
  const idle = !queue.some(isWaiting);
  if (idle) setQueue({ paused: false, resumeAt: 0, why: '' });
  // Taken by this tab at once, before another open device sees something to do.
  const taken = first || idle ? ids.find((id) => !infoOf(videoUrl(id))?.done) : undefined;
  const start = first ? Math.min(Date.now(), ...queue.map((v) => v.queued!)) - ids.length : Math.max(Date.now(), ...queue.map((v) => v.queued! + 1));
  const patches = ids.map((id, i): VideoInfo => {
    const url = videoUrl(id);
    const before = infoOf(url);
    return {
      url,
      queued: first || before?.queued === undefined ? start + i : before.queued,
      problem: undefined,
      ...(list && { list }),
      ...(playlist && { playlist }),
      ...(folder && { folder }),
      ...(group && !(list && before?.group) && { group }),
      ...(id === taken && { busy: Date.now() + LEASE, by: TAB }),
    };
  });
  const fresh = patches.filter((p) => !infoOf(p.url)?.done && infoOf(p.url)?.queued === undefined).length;
  saveVideos(patches);
  return fresh;
}

const count = (n: number) => `${n} ${n === 1 ? 'video' : 'videos'}`;

/** A whole playlist, as a folder of videos with its name. */
export async function addPlaylist(list: string): Promise<string> {
  const [ids, { playlist }] = await Promise.all([playlistVideos(list), videoFacts(undefined, list)]);
  const title = playlist ?? 'Playlist';
  const fresh = add(ids, { list, playlist: title, group: settleGroup(title, lineState().videos) });
  const known = ids.length - fresh;
  return `${title}: ${count(fresh)} added to the queue${known ? `, ${count(known)} ${known === 1 ? 'was' : 'were'} there or done already` : ''}.${ids.length >= 200 ? ' YouTube tells only the first 200 of a playlist.' : ''}`;
}

/** Everything a text links to. Returns what was done, in words. */
export async function addLinks(text: string, group?: string): Promise<string> {
  const { videos, playlists } = linksIn(text);
  if (!videos.length && !playlists.length) throw new Error('There is no YouTube link in this.');
  const said: string[] = [];
  for (const list of playlists) said.push(await addPlaylist(list));
  if (videos.length) {
    const fresh = add(videos, { group });
    const known = videos.length - fresh;
    said.push(`${count(fresh)} added to the queue${known ? `, ${count(known)} ${known === 1 ? 'was' : 'were'} there or done already` : ''}.`);
  }
  return said.join(' ');
}

/** One video right now, before all others: the running one goes on after it. Returns what came of it. */
export async function addFirst(id: string, place: Pick<Place, 'folder' | 'group'>): Promise<string> {
  const url = videoUrl(id);
  if (infoOf(url)?.done) {
    if (lineState().videos.some((v) => v.url === url)) return 'This video is already done.';
    saveVideos([{ url, done: undefined, next: undefined }]); // its lines are gone, so start again
  }
  add([id], { ...place, first: true });
  setQueue({ wanted: url, follow: { url, from: lineState().open }, report: null });
  return new Promise((resolve) => settled.set(url, resolve));
}
/** Who waits for the outcome of a video. */
const settled = new Map<string, (report: string) => void>();

// ---- Changing ----

let stopAsked = false;
export function pauseQueue() {
  stopAsked = true;
  setQueue({ paused: true, wanted: '', why: '', ...(lineState().queue.url && { says: 'Stopping after this part' }) });
}
export const startQueue = () => setQueue({ paused: false, resumeAt: 0, why: '' });
/** Also for a video that stood still or could not be read. A stopped queue stays stopped after it. */
export function doNext(url: string) {
  const first = Math.min(Date.now(), ...queueOf(lineState().videoInfos).map((v) => v.queued!));
  saveVideos([{ url, queued: first - 1, problem: undefined }]);
  setQueue({ wanted: url });
}
export const takeOut = (urls: string[]) => saveVideos(urls.map((url) => ({ url, queued: undefined, list: undefined, problem: undefined })));
/** Takes the queue over from another device, which stops after its part. */
export function runHere() {
  saveVideos(elsewhere(lineState().videoInfos, Date.now()).map(({ url }) => ({ url, by: TAB })));
  startQueue();
}

// ---- Working ----

/** Google's free daily limits start again at midnight in California. */
function nextReset(now = Date.now()): number {
  const there = new Date(new Date(now).toLocaleString('en-US', { timeZone: 'America/Los_Angeles' }));
  const midnight = new Date(there).setHours(24, 2, 0, 0); // two minutes later, to be safe
  // Up to a minute more, so that two devices do not start in the same second.
  return now + midnight - there.getTime() + Math.random() * 60_000;
}

let looking = false;
/** Finds title, channel and length of waiting videos that have none yet, a few at a time. */
export async function lookUp() {
  if (looking) return;
  looking = true;
  for (;;) {
    const some = waitingIn(lineState().videoInfos).filter((v) => v.length === undefined && v.url !== lineState().queue.url).slice(0, 12);
    if (!some.length) break;
    const ids = some.map((v) => youtubeId(v.url)!);
    const [lengths, facts] = await Promise.all([videoLengths(ids), Promise.all(ids.map((id) => videoFacts(id)))]);
    saveVideos(some.map(({ url }, n) => ({ url, title: facts[n].title, length: lengths[n], ...(facts[n].channel && { channel: facts[n].channel }) })));
  }
  looking = false;
}

/** Works on one video until it is done, stopped, or something is in the way. */
export async function workOn(url: string, settings: UserSettings) {
  stopAsked = false;
  setQueue({ url, says: 'Looking up the video', report: null });
  const mine = () => infoOf(url)?.by === TAB;
  const alive = () => saveVideos([{ url, busy: Date.now() + LEASE, by: TAB }]);
  alive();
  const heartbeat = setInterval(() => mine() && alive(), 90_000);
  const id = youtubeId(url)!;
  if (infoOf(url)?.length === undefined) {
    const [[length], facts] = await Promise.all([videoLengths([id]), videoFacts(id)]);
    saveVideos([{ url, length, title: facts.title, ...(facts.channel && { channel: facts.channel }) }]);
  }
  const info = infoOf(url);
  const { report, failure } = await runJob(
    {
      clip: { id, length: info?.length ?? 0 },
      url,
      video: lineState().videos.find((v) => v.url === url)?.title ?? info?.title ?? 'YouTube video',
      folder: info?.folder ?? null,
      next: info?.next ?? 0,
    },
    settings,
    {
      say: (says) => !stopAsked && setQueue({ says }),
      // Also when it was taken out, another video was put in front, another device took over, or the reader signed out.
      stopped: () => stopAsked || waitingIn(lineState().videoInfos)[0]?.url !== url || !mine(),
      // A finished single video leaves the queue; those of a playlist stay, so that its progress can be seen.
      reached: (next, length, done) => mine() && saveVideos([{ url, next, length, ...(done && { done: Date.now(), ...(!infoOf(url)?.list && { queued: undefined }) }) }]),
    }
  );
  clearInterval(heartbeat);
  const later: Partial<QueueState> =
    failure?.kind === 'day-limit'
      ? { resumeAt: nextReset(), why: "Today's free Gemini limit is used up." }
      : failure?.kind === 'minute-limit'
        ? { resumeAt: Date.now() + 3_600_000, why: "Gemini's free limit is used up for now." }
        : failure?.kind === 'busy'
          ? { resumeAt: Date.now() + 300_000, why: failure.message }
          : failure?.kind === 'key'
            ? { paused: true, why: failure.message }
            : {};
  const problem = failure && !Object.keys(later).length ? failure.message.slice(0, 400) : undefined;
  const after = waitingIn(lineState().videoInfos).find((v) => v.url !== url);
  const resting = stopAsked || Object.keys(later).length > 0 || (after?.by !== TAB && (after?.busy ?? 0) > Date.now());
  if (mine()) saveVideos([{ url, busy: resting ? undefined : Date.now() + CHANGEOVER, by: resting ? undefined : TAB, ...(problem && { problem }) }]);
  // Nothing to tell yet when it only made way for another video.
  const over = failure || stopAsked || !waitingIn(lineState().videoInfos).some((v) => v.url === url);
  const { why, wanted } = lineState().queue;
  setQueue({
    url: '',
    says: '',
    report: over ? { url, text: report, problem } : null,
    ...(wanted === url && { wanted: '' }),
    ...(!failure && why && { paused: false, resumeAt: 0, why: '' }), // what was in the way is gone
    ...later,
  });
  if (!over) return;
  settled.get(url)?.([report, problem ?? later.why, later.resumeAt && 'The rest is made as soon as the limit allows, while the site is open.'].filter(Boolean).join(' '));
  settled.delete(url);
}
