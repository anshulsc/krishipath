/**
 * The reader's Gemini keys, in the order in which they are used. When Google says that one is used up, the next one
 * takes over. Google never tells how much is left, so what each key did today is counted here, for this device.
 */
import { GoogleGenAI, type Content, type GenerateContentParameters, type GenerateContentResponse } from '@google/genai';
import { useSyncExternalStore } from 'react';

const STORE = 'krishipath_gemini_keys_v1';
/** Google's free tier takes at most 8 hours of YouTube video a day (rate limits page, December 2026). */
export const FREE_HOURS = 8;

/** Google has separate limits for these, so a key can be used up for one and fine for the others. */
export type Use = 'text' | 'video' | 'search' | 'voice';
export type Limit = 'minute-limit' | 'day-limit' | 'key';

export interface GeminiKey {
  key: string;
  name: string;
  /** The day in California that the counts are for: Google's daily limits start again at midnight there. */
  day: string;
  /** By model and use, as `poolOf` writes them. */
  requests: Record<string, number>;
  tokens: number;
  /** Seconds of video. */
  video: number;
  /** Where Google refused this key, and until when it is left alone. `all` when the key itself does not work. */
  rests: Record<string, { until: number; why: Limit }>;
  /** Requests a day for a model, once Google has named the number in a refusal. */
  most: Record<string, number>;
}

// ---- The list ----

const today = () => new Date(Date.now()).toLocaleDateString('en-CA', { timeZone: 'America/Los_Angeles' });
const unused = () => ({ day: today(), requests: {}, tokens: 0, video: 0, rests: {} });
/** When Google's daily limits start again. */
export function nextReset(now = Date.now()): number {
  const there = new Date(new Date(now).toLocaleString('en-US', { timeZone: 'America/Los_Angeles' }));
  const midnight = new Date(there).setHours(24, 2, 0, 0); // two minutes later, to be safe
  return now + midnight - there.getTime();
}

const read = (): GeminiKey[] => JSON.parse(localStorage.getItem(STORE) ?? '[]').map((k: GeminiKey) => (k.day === today() ? k : { ...k, ...unused() }));
let keys = read();
const listeners = new Set<() => void>();
const show = (next: GeminiKey[]) => {
  keys = next;
  listeners.forEach((l) => l());
};
export const refreshKeys = () => show(read());
addEventListener('storage', (e) => e.key === STORE && refreshKeys());
/** Always from what is stored: another tab may have counted something in between. */
function change(next: (now: GeminiKey[]) => GeminiKey[]) {
  const list = next(read());
  localStorage.setItem(STORE, JSON.stringify(list));
  show(list);
}
export const changeKey = (key: string, patch: (k: GeminiKey) => Partial<GeminiKey>) => change((now) => now.map((k) => (k.key === key ? { ...k, ...patch(k) } : k)));

export const useKeys = () => useSyncExternalStore((l) => (listeners.add(l), () => listeners.delete(l)), () => keys);

/** Puts a key at the end of the list without asking Google. */
export const adoptKey = (key: string, name = '') => change((now) => (now.some((k) => k.key === key) ? now : [...now, { key, name, ...unused(), most: {} }]));
export async function addKey(key: string, name: string, model: string) {
  if (keys.some((k) => k.key === key)) throw new Error('This key is in the list already.');
  await checkKey(key, model);
  adoptKey(key, name);
}
/** Asks Google about the model, which costs nothing. Fails only when the key is the problem: without internet it is taken as it is. */
export async function checkKey(key: string, model: string) {
  try {
    await new GoogleGenAI({ apiKey: key }).models.get({ model });
  } catch (e) {
    if (limitOf(e) === 'key') throw new Error('Google does not accept this key. Copy it once more from AI Studio.');
  }
}
export const putFirst = (key: string) => change((now) => [...now.filter((k) => k.key === key), ...now.filter((k) => k.key !== key)]);
/** Returns what puts it back in its place. */
export function removeKey(key: string) {
  const at = keys.findIndex((k) => k.key === key);
  const gone = keys[at];
  change((now) => now.filter((k) => k.key !== key));
  return () => change((now) => [...now.slice(0, at), gone, ...now.slice(at)]);
}

// ---- Asking ----

/** Every key was refused. `limit` is what stands in the way of the one that is back first. */
class NoKeyLeft extends Error {
  constructor(
    readonly limit: Limit,
    message: string
  ) {
    super(message);
  }
}

/** Whether Google refused the key, and why. Anything else that went wrong would go wrong with every key. */
export function limitOf(e: unknown): Limit | undefined {
  if (e instanceof NoKeyLeft) return e.limit;
  const { status } = e as { status?: number };
  const said = String(e);
  if (status === 401 || /API[_ ]key|SERVICE_DISABLED/i.test(said)) return 'key';
  // A voice call has no status, only the reason with which Google hangs up.
  if (status !== 429 && (status || !/current quota|RESOURCE_EXHAUSTED/i.test(said))) return undefined;
  return /per ?day|daily|quota_exceeded/i.test(said) ? 'day-limit' : 'minute-limit';
}

export const poolOf = (model: string, use: Use) => `${model} ${use}`;
export const restOf = (k: GeminiKey, pool: string) => [k.rests.all, k.rests[pool]].find((r) => r && r.until > Date.now());
/** The key that the next request goes to, if one is free. */
export const keyInUse = (list: GeminiKey[], pool: string) => list.find((k) => !restOf(k, pool));

function refuse(key: string, model: string, use: Use, e: unknown) {
  const why = limitOf(e);
  if (!why) return;
  const said = String(e);
  const seconds = Number(/"retryDelay"\s*:\s*"(\d+)/.exec(said)?.[1] ?? 60);
  const most = Number(/"quotaId"\s*:\s*"[^"]*RequestsPerDay[^\]]*?"quotaValue"\s*:\s*"(\d+)"/.exec(said)?.[1]);
  changeKey(key, (k) => ({
    rests: { ...k.rests, [why === 'key' ? 'all' : poolOf(model, use)]: { until: why === 'minute-limit' ? Date.now() + seconds * 1000 : nextReset(), why } },
    ...(most && use !== 'search' && { most: { ...k.most, [model]: most } }),
  }));
}

/** Runs one request with the first key that is free, and goes on to the next as long as Google refuses the key. */
export async function withKey<T>(model: string, use: Use, run: (ai: GoogleGenAI, refused: (e: unknown) => void) => Promise<T>): Promise<{ made: T; key: string }> {
  const pool = poolOf(model, use);
  const free = keys.filter((k) => !restOf(k, pool));
  let last: unknown = new Error('There is no Gemini key');
  // With none free, ask all the same: only Google knows for sure, and the limit may have been raised.
  for (const { key } of free.length ? free : keys) {
    const refused = (e: unknown) => refuse(key, model, use, e);
    try {
      const made = await run(new GoogleGenAI({ apiKey: key }), refused);
      changeKey(key, (k) => {
        const { all, [pool]: over, ...rests } = k.rests;
        return { rests, requests: { ...k.requests, [pool]: (k.requests[pool] ?? 0) + 1 } };
      });
      return { made, key };
    } catch (e) {
      if (!limitOf(e)) throw e;
      refused(e);
      last = e;
    }
  }
  const reasons = keys.map((k) => restOf(k, pool)?.why);
  throw new NoKeyLeft((['minute-limit', 'day-limit'] as const).find((w) => reasons.includes(w)) ?? 'key', (last as Error).message);
}

const videosIn = ({ contents }: GenerateContentParameters) => (Array.isArray(contents) ? (contents as Content[]) : []).flatMap((c) => c.parts ?? []).filter((p) => p.fileData);
const useIn = (request: GenerateContentParameters): Use =>
  videosIn(request).length ? 'video' : request.config?.tools?.some((t) => 'googleSearch' in t) ? 'search' : 'text';
const count = (key: string, request: GenerateContentParameters, answer?: GenerateContentResponse) =>
  changeKey(key, (k) => ({
    tokens: k.tokens + (answer?.usageMetadata?.totalTokenCount ?? 0),
    video: videosIn(request).reduce((n, { videoMetadata: v }) => n + parseInt(v?.endOffset ?? '0') - parseInt(v?.startOffset ?? '0'), k.video),
  }));

export async function generate(request: GenerateContentParameters): Promise<GenerateContentResponse> {
  const { made, key } = await withKey(request.model, useIn(request), (ai) => ai.models.generateContent(request));
  count(key, request, made);
  return made;
}

export async function* generateStream(request: GenerateContentParameters): AsyncGenerator<GenerateContentResponse> {
  const { made, key } = await withKey(request.model, useIn(request), (ai) => ai.models.generateContentStream(request));
  let last: GenerateContentResponse | undefined;
  try {
    for await (const chunk of made) yield (last = chunk);
  } finally {
    count(key, request, last); // the last piece has the number of tokens of the whole answer
  }
}
