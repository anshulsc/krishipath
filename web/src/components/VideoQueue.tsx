import React, { useEffect, useRef, useState } from 'react';
import { ArrowUpToLine, Check, ChevronRight, Clock, Hourglass, KeyRound, ListVideo, Loader2, MonitorSmartphone, Pause, Play, TriangleAlert, X, type LucideIcon } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { FREE_HOURS, keyInUse, poolOf, useKeys } from '../lib/geminiKeys';
import { aiErrorMessage, clock } from '../lib/oneLinerAi';
import { saveVideos, startLines, useLineState } from '../lib/lineStore';
import {
  addLinks, addPlaylist, doNext, elsewhere, expectQueue, leftIn, linksIn, lookUp, pauseQueue, queueExpected, queueOf, queueParts, runHere,
  startQueue, takeOut, waitingIn, workOn, type QueuePart,
} from '../lib/videoQueue';
import type { VideoInfo } from '../lib/oneLiners';
import { Thumbnail } from './VideoIdeas';
import { clockTime, duration, FIELD, ICON_BUTTON, PRIMARY, SECONDARY } from './ui';
import { keyName } from './GeminiKeys';

const LINK = 'min-h-9 text-sm font-medium text-[var(--accent-default)] underline underline-offset-2 cursor-pointer';

const countVideos = (n: number) => `${n} ${n === 1 ? 'video' : 'videos'}`;
const titleOf = (v: VideoInfo) => v.title ?? 'Looking up the title';

/** The time, moving on by itself while something waits for it. */
function useNow(waits: boolean) {
  const [now, setNow] = useState(Date.now);
  useEffect(() => {
    if (!waits) return;
    setNow(Date.now());
    const timer = setInterval(() => setNow(Date.now()), 10_000);
    return () => clearInterval(timer);
  }, [waits]);
  return now;
}

/** Works through the queue while the site is open, on any page of it. Shows nothing. */
export function QueueRunner() {
  const { settings } = useApp().state;
  const keys = useKeys();
  const { user, savedLoaded, starters, videoInfos, queue } = useLineState();
  const waiting = waitingIn(videoInfos);
  const next = waiting[0]?.url;
  const now = useNow(!!next && !queue.url);
  const [other] = elsewhere(videoInfos, now);
  const ready = !!user && savedLoaded && starters.length > 0 && keys.length > 0;

  useEffect(() => {
    if (queueExpected()) startLines();
  }, []);
  useEffect(() => {
    if (videoInfos) expectQueue(waiting.length > 0);
  }, [videoInfos]);
  useEffect(() => {
    if (ready && next && !queue.url && !other && (next === queue.wanted || (!queue.paused && queue.resumeAt <= now))) workOn(next, settings);
  }, [ready, next, queue, now, other]);
  // Another key or model may be free: whatever was in the way, try again.
  const asks = [settings.chatModel, ...keys.map((k) => k.key)].join();
  const before = useRef(asks);
  useEffect(() => {
    if (asks !== before.current && queue.why) startQueue();
    before.current = asks;
  }, [asks]);
  // Titles and lengths of the others, for the list and the time it will take.
  const bare = waiting.some((v) => v.length === undefined && v.url !== queue.url);
  useEffect(() => {
    if (bare) lookUp();
  }, [bare]);
  return null;
}

/** One cell for every video, filled as far as it is done. */
function Strip({ videos, className = 'h-2' }: { videos: VideoInfo[]; className?: string }) {
  const done = videos.filter((v) => v.done).length;
  return (
    <div role="img" aria-label={`${done} of ${videos.length} done`} className={`flex overflow-hidden rounded-full ${className} ${videos.length > 60 ? '' : videos.length > 25 ? 'gap-px' : 'gap-[3px]'}`}>
      {videos.map((v) => {
        const part = v.done ? 100 : v.length && v.next ? Math.min(95, (v.next / v.length) * 100) : 0;
        const rest = v.problem ? 'var(--trap-border)' : 'var(--border-subtle)';
        return <span key={v.url} className="flex-1 transition-[background] duration-500" style={{ background: `linear-gradient(90deg, var(--fact-border) ${part}%, ${rest} ${part}%)` }} />;
      })}
    </div>
  );
}

/** What is going on, with the one button that helps. `video` limits it to that video. `bar` where no strip shows how far it is. */
export function QueueNow({ video, bar = !!video }: { video?: VideoInfo; bar?: boolean }) {
  const { state, setSettingsModalOpen } = useApp();
  const keys = useKeys();
  const { videoInfos, queue } = useLineState();
  const waiting = waitingIn(videoInfos);
  const now = useNow(waiting.length > 0 && !queue.url);
  const [other] = elsewhere(videoInfos, now);
  const about = video ?? videoInfos?.find((v) => v.url === queue.url) ?? waiting[0];
  if (!about || about.done) return null;

  const row = (Icon: LucideIcon, title: string, detail: React.ReactNode, button?: React.ReactNode, tone = 'text-[var(--accent-default)]') => (
    <div className="flex flex-wrap items-center gap-x-4 gap-y-3" role="status">
      <Icon className={`w-5 h-5 shrink-0 ${tone} ${Icon === Loader2 ? 'animate-spin' : ''}`} />
      <div className="flex-1 min-w-52">
        <p className="text-[15px] font-semibold leading-snug line-clamp-2">{title}</p>
        <p className="text-[13px] text-[var(--ink-muted)] tabular-nums">{detail}</p>
        {bar && !!about.length && !!about.next && (
          <div className="mt-2 h-1 rounded-full bg-[var(--border-subtle)] overflow-hidden">
            <div className="h-full bg-[var(--fact-border)] transition-[width] duration-700" style={{ width: `${(about.next / about.length) * 100}%` }} />
          </div>
        )}
      </div>
      {button}
    </div>
  );
  const upTo = about.next ? `Done up to ${clock(about.next)}${about.length ? ` of ${clock(about.length)}` : ''}. ` : '';
  const goOn = (label: string) => (
    <button type="button" onClick={() => (video ? doNext(video.url) : startQueue())} className={PRIMARY}>
      <Play className="w-4 h-4" /> {label}
    </button>
  );
  const from = about.next ? `Carry on from ${clock(about.next)}` : 'Start';
  const place = video ? waiting.findIndex((v) => v.url === video.url) : 0;

  const inUse = keyInUse(keys, poolOf(state.settings.chatModel, 'video'));
  if (queue.url === about.url) {
    return row(
      Loader2,
      video ? 'Making one-liners from this video' : titleOf(about),
      `${queue.says}. ${keys.length > 1 && inUse ? `Uses ${keyName(inUse)}. ` : ''}Goes on while this site is open, on any page.`,
      !queue.paused && (
        <button type="button" onClick={pauseQueue} className={SECONDARY}>
          <Pause className="w-4 h-4" /> Stop
        </button>
      )
    );
  }
  if (about.problem) return row(TriangleAlert, video ? 'This video could not be read' : titleOf(about), about.problem, goOn('Try again'), 'text-[var(--trap-border)]');
  if (about.queued === undefined) return about.next ? row(Hourglass, 'Not finished yet', upTo, goOn(from)) : null;
  if (!keys.length) {
    return row(KeyRound, 'Your Gemini key is missing', 'The queue starts as soon as it is in the Settings.', (
      <button type="button" onClick={() => setSettingsModalOpen(true)} className={PRIMARY}>Open Settings</button>
    ));
  }
  if (other) {
    return row(MonitorSmartphone, 'Running on another device', `It is working on ${titleOf(other)}.`, (
      <button type="button" onClick={runHere} className={SECONDARY}>Run it here</button>
    ));
  }
  if (queue.wanted === about.url && !queue.url) return row(Loader2, titleOf(about), 'Starting');
  if (queue.paused) return row(queue.why ? TriangleAlert : Pause, queue.why || 'Stopped on this device', `${upTo}${countVideos(waiting.length)} left.`, goOn(from), queue.why ? 'text-[var(--trap-border)]' : undefined);
  if (queue.resumeAt > now) return row(Clock, queue.why, `${upTo}Goes on by itself ${clockTime(queue.resumeAt)} if this site is open.`, (
      <div className="flex flex-wrap items-center gap-x-4 gap-y-1">
        {goOn('Try now')}
        <button type="button" onClick={() => setSettingsModalOpen(true)} className={LINK}>Keys and limits</button>
      </div>
    ));
  if (place > 0 || queue.url) {
    return row(Hourglass, 'In the queue', `${upTo}${place > 0 ? `${countVideos(place)} before it.` : 'It is next.'}`, place > 0 && (
      <button type="button" onClick={() => doNext(about.url)} className={SECONDARY}>
        <ArrowUpToLine className="w-4 h-4" /> Do it next
      </button>
    ));
  }
  return row(Loader2, titleOf(about), 'Starting');
}

const BOX = 'rounded-[20px] border border-[var(--border-strong)] p-4 space-y-4';

/** How far the open video is, or nothing when it is done or was never in the queue. */
export function VideoProgress({ video }: { video: VideoInfo }) {
  if (video.done || (video.queued === undefined && !video.next)) return null;
  return (
    <section aria-label="Progress" className={BOX}>
      <QueueNow video={video} />
    </section>
  );
}

/** The queue in short, on the main page. */
export function QueueCard({ onOpen }: { onOpen: () => void }) {
  const { videoInfos } = useLineState();
  const all = queueOf(videoInfos);
  const waiting = waitingIn(videoInfos);
  const stuck = all.filter((v) => v.problem);
  if (!waiting.length && !stuck.length) return null;
  const done = all.filter((v) => v.done).length;
  return (
    <section aria-label="Video queue" className={BOX}>
      <button type="button" onClick={onOpen} className="w-full flex items-center gap-2 text-left cursor-pointer">
        <ListVideo className="w-5 h-5 text-[var(--accent-default)]" />
        <span className="font-editorial text-lg font-semibold">Video queue</span>
        <span className="ml-auto text-sm text-[var(--ink-secondary)] tabular-nums">{all.length > 1 ? `${done} of ${all.length} done` : 'Open'}</span>
        <ChevronRight className="w-4 h-4 text-[var(--ink-muted)]" />
      </button>
      {all.length > 1 && <Strip videos={all} />}
      <QueueNow video={waiting.length ? undefined : stuck[0]} bar={all.length === 1} />
    </section>
  );
}

/** The whole queue: what is done, what is left, how long it takes, and a box for more. */
export function QueuePage({ onOpenVideo }: { onOpenVideo: (url: string) => void }) {
  const { user, videoInfos } = useLineState();
  const free = Math.max(1, useKeys().length);
  const [undo, setUndo] = useState<{ said: string; run: () => void } | null>(null);
  const parts = queueParts(videoInfos);
  const all = parts.flatMap((p) => p.videos);
  const left = leftIn(all);
  const stuck = all.filter((v) => v.problem).length;
  const days = Math.ceil(left.seconds / (free * FREE_HOURS * 3600));

  const remove = (videos: VideoInfo[], what: string) => {
    takeOut(videos.map((v) => v.url));
    setUndo({ said: `${what} taken out of the queue. Lines made so far stay.`, run: () => saveVideos(videos.map(({ url, queued, list, problem }) => ({ url, queued, list, problem }))) });
  };

  return (
    <div className="space-y-7">
      {all.length > 0 && (
        <section aria-label="Status" className={BOX}>
          <div>
            <p className="font-editorial text-2xl font-semibold leading-tight">
              {left.videos ? `${countVideos(left.videos)} left` : stuck ? `${countVideos(stuck)} could not be read` : 'Everything is done'}
              <span className="font-sans-ui text-sm font-normal text-[var(--ink-muted)] ml-2 tabular-nums">
                {all.filter((v) => v.done).length} of {all.length} done
              </span>
            </p>
            {left.seconds > 0 && (
              <p className="mt-1 text-sm text-[var(--ink-muted)]">
                {left.unsure ? 'At least ' : ''}
                {duration(left.seconds)} of video. {free > 1 ? `With ${free} free keys Gemini` : 'Free Gemini'} reads about {free * FREE_HOURS} hours a day, so {days < 2 ? 'this fits into one day' : `this takes about ${days} days`}.
              </p>
            )}
          </div>
          <Strip videos={all} className="h-2.5" />
          <QueueNow />
        </section>
      )}
      {user && <AddLinks />}
      {undo && (
        <p role="status" className="text-sm rounded-md px-3 py-2 bg-[var(--fact-bg)] text-[var(--fact-ink)]">
          {undo.said}
          <button
            type="button"
            onClick={() => {
              undo.run();
              setUndo(null);
            }}
            className="ml-2 font-semibold underline cursor-pointer"
          >
            Undo
          </button>
        </p>
      )}
      {parts.map((part) => (
        <Part key={part.list} part={part} onOpenVideo={onOpenVideo} onRemove={remove} />
      ))}
    </div>
  );
}

function AddLinks() {
  const [text, setText] = useState('');
  const [busy, setBusy] = useState(false);
  const [said, setSaid] = useState('');
  const [error, setError] = useState('');
  const [offer, setOffer] = useState<string[]>([]);
  const add = async (work: () => Promise<string>) => {
    setBusy(true);
    setSaid('');
    setError('');
    try {
      setSaid(await work());
      setText('');
    } catch (e) {
      setError(aiErrorMessage(e));
    } finally {
      setBusy(false);
    }
  };
  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        const { from } = linksIn(text);
        setOffer(from);
        add(() => addLinks(text));
      }}
      className="space-y-2"
    >
      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        rows={3}
        required
        aria-label="Playlist or video links"
        placeholder={'Playlist link, or video links\none per line'}
        className={`${FIELD} !rounded-[20px] !p-4 resize-y`}
      />
      <div className="flex flex-wrap items-center gap-3">
        <button type="submit" disabled={busy} className={PRIMARY}>
          {busy ? <Loader2 className="w-4 h-4 animate-spin" /> : <ListVideo className="w-4 h-4" />} {busy ? 'Reading from YouTube' : 'Add to queue'}
        </button>
        {!said && !error && <span className="text-[13px] text-[var(--ink-muted)]">A playlist also becomes a folder with its name.</span>}
      </div>
      {error && (
        <p role="alert" className="text-sm rounded-md px-3 py-2 bg-[var(--trap-bg)] text-[var(--trap-ink)]">
          {error}
        </p>
      )}
      {said && (
        <p role="status" className="text-sm text-[var(--fact-ink)]">
          {said}{' '}
          {offer.length > 0 && (
            <button
              type="button"
              onClick={() => {
                setOffer([]);
                add(async () => (await Promise.all(offer.map(addPlaylist))).join(' '));
              }}
              className={LINK}
            >
              Add the whole playlist {offer.length > 1 ? 'of each' : 'it is from'}
            </button>
          )}
        </p>
      )}
    </form>
  );
}

const FEW = 5;

/** One playlist, or the single videos: what is left first, then what is done. */
function Part({ part, onOpenVideo, onRemove }: { part: QueuePart; onOpenVideo: (url: string) => void; onRemove: (videos: VideoInfo[], what: string) => void }) {
  const { videos: folders, queue } = useLineState();
  const [all, setAll] = useState(false);
  const [showDone, setShowDone] = useState(false);
  const done = part.videos.filter((v) => v.done);
  const open = part.videos.filter((v) => !v.done);
  const left = leftIn(part.videos);
  const stuck = open.length - left.videos;
  const linesOf = (v: VideoInfo) => folders.find((f) => f.url === v.url)?.lines.length ?? 0;

  const row = (v: VideoInfo, detail: string, tone = 'text-[var(--ink-muted)]') => {
    const words = (
      <>
        <Thumbnail url={v.url} className="w-16 h-9" />
        <span className="flex-1 min-w-0">
          <span className="text-sm font-medium leading-snug line-clamp-2">{titleOf(v)}</span>
          <span className={`block text-[13px] tabular-nums ${tone}`}>{detail}</span>
        </span>
      </>
    );
    return (
      <li key={v.url} className="flex items-center gap-1 py-2">
        {linesOf(v) ? (
          <button type="button" onClick={() => onOpenVideo(v.url)} className="flex-1 min-w-0 flex items-center gap-3 text-left cursor-pointer">
            {words}
          </button>
        ) : (
          <span className="flex-1 min-w-0 flex items-center gap-3">{words}</span>
        )}
        {!v.done && v.url !== queue.url && (
          <button type="button" onClick={() => doNext(v.url)} aria-label={`${v.problem ? 'Try again' : 'Do next'}: ${titleOf(v)}`} title={v.problem ? 'Try again' : 'Do next'} className={ICON_BUTTON}>
            <ArrowUpToLine className="w-4 h-4" />
          </button>
        )}
        {!v.done && (
          <button type="button" onClick={() => onRemove([v], titleOf(v))} aria-label={`Take out: ${titleOf(v)}`} title="Take out of the queue" className={ICON_BUTTON}>
            <X className="w-4 h-4" />
          </button>
        )}
      </li>
    );
  };
  const state = (v: VideoInfo) => {
    if (v.url === queue.url) return row(v, queue.says, 'text-[var(--accent-default)]');
    if (v.problem) return row(v, v.problem, 'text-[var(--trap-ink)]');
    return row(v, v.next ? `Done up to ${clock(v.next)}${v.length ? ` of ${clock(v.length)}` : ''}` : v.length ? clock(v.length) : v.length === 0 ? 'Length unknown' : '');
  };

  return (
    <section aria-label={part.title}>
      <div className="flex items-start justify-between gap-4 mb-2">
        <div className="min-w-0">
          <h2 className="font-editorial text-lg font-semibold leading-snug break-words">{part.title}</h2>
          <p className="text-[13px] text-[var(--ink-muted)] tabular-nums">
            {open.length
              ? `${done.length} done, ${left.videos} left${left.seconds ? ` (${duration(left.seconds)})` : ''}${stuck ? `, ${stuck} could not be read` : ''}`
              : `All ${done.length} done`}
          </p>
        </div>
        <button type="button" onClick={() => onRemove(part.videos, part.title)} className="min-h-9 shrink-0 text-[13px] font-medium text-[var(--ink-secondary)] underline underline-offset-2 cursor-pointer">
          {open.length ? 'Take out' : 'Clear'}
        </button>
      </div>
      {part.videos.length > 1 && <Strip videos={part.videos} className="h-1.5 mb-1" />}
      <ul className="divide-y divide-[var(--border-subtle)]">{(all ? open : open.slice(0, FEW)).map(state)}</ul>
      {open.length > FEW && (
        <button type="button" onClick={() => setAll(!all)} className={LINK}>
          {all ? 'Show fewer' : `Show all ${open.length} that are left`}
        </button>
      )}
      {done.length > 0 && (
        <>
          <button type="button" aria-expanded={showDone} onClick={() => setShowDone(!showDone)} className="mt-1 min-h-10 flex items-center gap-1.5 text-sm font-medium text-[var(--ink-secondary)] cursor-pointer">
            <Check className="w-4 h-4 text-[var(--fact-border)]" /> {done.length} done
            <ChevronRight className={`w-4 h-4 transition-transform ${showDone ? 'rotate-90' : ''}`} />
          </button>
          {showDone && <ul className="divide-y divide-[var(--border-subtle)]">{done.map((v) => row(v, linesOf(v) ? `${linesOf(v)} ${linesOf(v) === 1 ? 'line' : 'lines'}` : 'No exam facts in it'))}</ul>}
        </>
      )}
    </section>
  );
}
