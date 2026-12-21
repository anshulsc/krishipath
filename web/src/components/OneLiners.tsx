import React, { useEffect, useId, useMemo, useRef, useState } from 'react';
import {
  ArrowLeft, BookOpen, Castle, ExternalLink, Eye, EyeOff, FileDown, FlagTriangleRight, FlaskConical, Folder as FolderIcon, FolderPlus, Globe, History,
  IndianRupee, Landmark, Loader2, Mic, Newspaper, Pencil, PenLine, Plus, Scale, Sparkles, Square, Theater, Wheat, type LucideIcon,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { AskForFolders, IdeaCard, Thumbnail, useVideoIdeas } from './VideoIdeas';
import { disagrees, LineDetails, LineHistory, noteOn } from './LineHistory';
import { FIELD, ICON_BUTTON, PRIMARY, SECONDARY } from './ui';
import { printHtml } from '../lib/exportChapterPdf';
import {
  aiErrorMessage,
  clock,
  failureOf,
  improveLine,
  keepVideoProgress,
  lessonMaterial,
  LONGEST_VIDEO,
  makeLines,
  MAX_RECORDING_MS,
  micErrorMessage,
  PART_SECONDS,
  playlistId,
  SHORTEST_PART,
  startRecording,
  videoFacts,
  videoLength,
  videoPart,
  videoProgress,
  videoUrl,
  youtubeId,
  type Material,
  type Recording,
} from '../lib/oneLinerAi';
import {
  addLines,
  loadCloud,
  removeLines,
  saveLines,
  saveVideos,
  setLineState,
  startLines,
  stored,
  useLineState,
  lineState,
  type LineRequest,
  type Open,
} from '../lib/lineStore';
import {
  FOLDERS,
  formatDate,
  groupsOf,
  loadIcarFeed,
  ownFolder,
  placePdfHtml,
  settleFolder,
  settleGroup,
  settleTopic,
  suggestPlaces,
  topicsOf,
  withoutVideo,
  type Folder,
  type IcarFeed,
  type OneLiner,
  type VideoFolder,
  type VideoGroup,
  type VideoInfo,
} from '../lib/oneLiners';

/** Something to make lines from. A video is given by its id and length and cut into parts on the way. */
type Source = { materials: Material[] } | { clip: { id: string; length: number } };

/** `next` is where to go on: the material's number, or the second of the video. */
type Job = Source & { next: number; folder: string | null; topic?: string; url?: string; video?: string };

/** What the reader can change in a line. */
type Draft = Pick<OneLiner, 'folder' | 'topic' | 'q' | 'a' | 'check'>;

const FOLDER_ICONS: Record<string, LucideIcon> = {
  'history-ancient': Landmark,
  'history-medieval': Castle,
  'history-modern': FlagTriangleRight,
  polity: Scale,
  geography: Globe,
  economy: IndianRupee,
  culture: Theater,
  current: Newspaper,
  icar: FlaskConical,
  'static-agri': Wheat,
};
const TOOL =
  'inline-flex items-center gap-2 min-h-9 px-3 rounded-full text-[13px] font-medium border border-[var(--border-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] hover:border-[var(--border-strong)] cursor-pointer disabled:opacity-60 disabled:cursor-default';
const QUIET = 'inline-flex items-center gap-1.5 min-h-10 px-2.5 rounded-full text-[13px] font-medium text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] hover:text-[var(--ink-primary)] cursor-pointer disabled:opacity-60 disabled:cursor-default';
const CHIP = `${TOOL} !text-sm !text-[var(--ink-primary)] text-left`;

const count = (n: number) => `${n} ${n === 1 ? 'line' : 'lines'}`;

const Notice = ({ children }: { children: React.ReactNode }) => (
  <p role="alert" className="text-sm rounded-md px-3 py-2 bg-[var(--trap-bg)] text-[var(--trap-ink)]">
    {children}
  </p>
);

export default function OneLiners() {
  const { state } = useApp();
  const { lines, folders: known, videos, user, error, open, working, justAdded, request } = useLineState();
  const [feed, setFeed] = useState<IcarFeed | null>(null);
  const [naming, setNaming] = useState<'new' | 'edit' | null>(null);
  const [done, setDone] = useState('');
  const [undo, setUndo] = useState<{ said: string; run: () => void } | null>(null); // the last change that can be taken back
  const [covered, setCovered] = useState(false); // answers hidden, for recall
  const [failedJob, setFailedJob] = useState<Job | null>(null);
  const stopRequested = useRef(false);
  const linesNow = useRef(lines);
  linesNow.current = lines;
  const setError = (message: string) => setLineState({ error: message });
  const setWorking = (what: string) => setLineState({ working: what });

  useEffect(() => {
    startLines();
    loadIcarFeed().then(setFeed).catch((e) => setError(e.message));
  }, []);

  // The assistant can open another place while a name is being typed.
  useEffect(() => setNaming(null), [open]);

  const suggested = useVideoIdeas();
  const groups = useMemo(() => groupsOf(videos), [videos]);
  const video = open && 'video' in open ? videos.find((v) => v.url === open.video) : undefined;
  const group = open && 'group' in open ? groups.find((g) => g.title === open.group) : undefined;
  const inHistory = !!open && 'history' in open;
  const at = open && 'folder' in open ? open : null;
  // Without lines only a folder or topic just named stays open; otherwise the page above it shows.
  const base = at ? (known.find((f) => f.id === at.folder) ?? (at.named ? ownFolder(at.folder) : undefined)) : undefined;
  const folder = base?.id ?? null;
  const folders = base && !known.includes(base) ? [...known, base] : known;
  const topics = useMemo(() => topicsOf(lines.filter((l) => l.folder === folder)), [lines, folder]);
  const topic = at?.topic
    ? (topics.find((t) => t.title === at.topic) ?? (at.named ? { title: at.topic, lines: [] } : undefined))
    : undefined;
  const single = topic ?? video;
  const current = single ?? group ?? base;
  const shown = single || group ? (single ?? group)!.lines : folder ? lines.filter((l) => l.folder === folder) : lines;

  const go = (to: Open) => {
    setLineState({ open: to });
    setNaming(null);
    setDone('');
    setUndo(null);
    window.scrollTo(0, 0);
  };

  const save = (line: OneLiner) => {
    const others = lines.filter((l) => l.id !== line.id);
    saveLines([{ ...line, topic: settleTopic(line.topic, line.folder, others) }], 'you');
  };
  const remove = (gone: OneLiner[]) => {
    removeLines(gone);
    setDone('');
    setUndo({ said: `${count(gone.length)} deleted.`, run: () => saveLines(gone) });
  };
  const addMade = (made: Omit<OneLiner, 'id' | 'at'>[]) => {
    setUndo(null);
    return addLines(made);
  };

  const infoOf = ({ url, group, channel, playlist }: VideoFolder): VideoInfo => ({ url, group, channel, playlist });
  /** Puts videos into a folder of videos, or out of theirs. The lines stay where they are. */
  const putTogether = (inside: VideoFolder[], name: string | undefined) => {
    const before = inside.map(infoOf);
    saveVideos(before.map((v) => ({ ...v, group: name })));
    setDone('');
    const which = inside.length === 1 ? 'The video is' : `${inside.length} videos are`;
    setUndo({ said: name ? `${which} now in ${name}.` : `${which} on ${inside.length === 1 ? 'its' : 'their'} own again. No line was deleted.`, run: () => saveVideos(before) });
  };

  /** Counts down in the status line; ends early when the reader presses Stop. */
  const wait = async (seconds: number, why: string) => {
    for (let left = seconds; left > 0 && !stopRequested.current; left--) {
      setWorking(`${why}. Trying again in ${left} s`);
      await new Promise((r) => setTimeout(r, 1000));
    }
  };

  /** Works through a job piece by piece and returns what came of it. */
  const run = async (job: Job): Promise<string> => {
    setError('');
    setDone('');
    setFailedJob(null);
    stopRequested.current = false;
    // A phone that goes to sleep halfway would cut the work off.
    const awake = await navigator.wakeLock?.request('screen').catch(() => undefined);
    const clip = 'clip' in job ? job.clip : null;
    const end = 'clip' in job ? job.clip.length || LONGEST_VIDEO : job.materials.length;
    const unread: string[] = [];
    let { next } = job;
    let limit = clip ? PART_SECONDS : 1; // longest part Gemini has not found too much
    let size = limit;
    let added = 0;
    let known = 0; // facts that were in the list already
    let differ = 0; // of those, the ones with another answer
    let tries = 0;
    let failed = '';

    const finishPiece = (to: number) => {
      next = to;
      tries = 0;
      size = limit;
      if (clip) keepVideoProgress(job.url!, { next, length: clip.length, done: next >= end, folder: job.folder });
    };

    while (next < end && !stopRequested.current) {
      const to = Math.min(next + size, end);
      const piece = clip
        ? `${clock(next)} to ${clock(to)}${clip.length ? ` of ${clock(end)}` : ''}`
        : end > 1
          ? `Part ${to} of ${end}`
          : 'Making one-liners';
      setWorking(added ? `${piece}, ${count(added)} so far` : piece);
      try {
        const material = 'clip' in job ? videoPart(job.clip.id, next, to) : job.materials[next];
        const made = await makeLines(material, job, linesNow.current, folders, state.settings);
        const { fresh, known: joined } = addMade(made.map((l) => ({ ...l, url: job.url, video: job.video, leafId: material.leafId })));
        added += fresh.length;
        known += joined.length;
        differ += joined.filter((l) => l.also!.at(-1)!.a).length;
        // Only then count the piece as done: a tab closed in between must not skip it.
        await stored(fresh);
        finishPiece(to);
        // Show the video's new folder, unless the reader has moved elsewhere meanwhile.
        if (added + known && clip && lineState().open === open) setLineState({ open: { video: job.url! } });
      } catch (e) {
        const failure = failureOf(e);
        const smaller = clip && size > SHORTEST_PART;
        if (clip && !clip.length && next > 0 && failure === 'other' && (e as { status?: number }).status === 400) {
          // The length was unknown, and Gemini refuses a part that starts after the end.
          clip.length = next;
          keepVideoProgress(job.url!, { next, length: next, done: true, folder: job.folder });
          break;
        }
        if (failure === 'too-much' && smaller) {
          size = limit = Math.max(SHORTEST_PART, size / 2);
        } else if (clip && (failure === 'too-much' || failure === 'refused')) {
          unread.push(`${clock(next)} to ${clock(to)}`);
          finishPiece(to);
        } else if (failure === 'minute-limit' && tries < 3) {
          tries++;
          await wait(62, "Gemini's free limit for this minute is used up");
        } else if (failure === 'busy' && tries < 3) {
          if (smaller) size = Math.max(SHORTEST_PART, size / 2);
          await wait([5, 20, 60][tries++], 'No answer from Gemini');
        } else {
          failed = aiErrorMessage(e);
          setError(failed);
          setFailedJob({ ...job, next });
          break;
        }
      }
    }
    awake?.release();
    setWorking('');
    const report = [
      added && `${count(added)} added.`,
      known && `${count(known)} you had already now ${known === 1 ? 'shows' : 'show'} this ${clip ? 'video' : 'source'} too.`,
      differ && `${differ === 1 ? 'One has' : `${differ} have`} a different answer here: see the red note on the line.`,
      unread.length && `Gemini could not read ${unread.join(', ')}.`,
      clip && stopRequested.current && next < end && `Stopped at ${clock(next)}.`,
    ];
    const told = report.filter(Boolean).join(' ');
    setDone(told);
    if (told || failed) return `${told} ${failed}`.trim();
    const nothing = 'No new exam facts were found in this.';
    if (!stopRequested.current) setError(nothing);
    return nothing;
  };

  const startVideo = async (id: string, playlist?: string, into = folder): Promise<string> => {
    setWorking('Looking up the video');
    const [length, { title, ...facts }] = await Promise.all([videoLength(id), videoFacts(id, playlist)]);
    setWorking('');
    const url = videoUrl(id);
    const before = videos.find((v) => v.url === url);
    // Pasted inside a folder of videos, it goes in there.
    saveVideos([{ url, group: group?.title ?? before?.group, channel: facts.channel ?? before?.channel, playlist: facts.playlist ?? before?.playlist }]);
    const progress = before && videoProgress(url);
    if (progress?.done) {
      const already = 'This video is already done. Its lines are below.';
      go({ video: url });
      setDone(already);
      return already;
    }
    return run({ clip: { id, length }, url, video: before?.title ?? title, folder: progress?.folder ?? into, next: progress?.next ?? 0 });
  };

  const answer = async (r: LineRequest) => {
    if ('videoId' in r) return startVideo(r.videoId, r.playlistId, r.folder);
    return run({ materials: [await lessonMaterial(r.leafId)], folder: r.folder, topic: r.topic, next: 0 });
  };
  useEffect(() => {
    if (!request || !user) return;
    setLineState({ request: null });
    answer(request).then(request.onDone, (e) => request.onDone(aiErrorMessage(e)));
  }, [request, user]);

  const progress = video && videoProgress(video.url);
  const carryOn = () =>
    run({ clip: { id: youtubeId(video!.url)!, length: progress!.length }, url: video!.url, video: video!.title, folder: progress!.folder, next: progress!.next });

  const lessons = topic ? [...new Set(topic.lines.flatMap((l) => l.leafId ?? []))] : [];
  const fromBook = () =>
    Promise.all(lessons.map(lessonMaterial))
      .then((materials) => run({ materials, folder, topic: topic!.title, next: 0 }))
      .catch((e) => setError(e.message));

  /** Applies a new name: to a folder or topic about to be started, or to the open one. A topic or video can move to another folder too. */
  const rename = (name: string, inFolder: string) => {
    if (naming === 'new') {
      if (!folder) return go({ folder: settleFolder(name, folders).id, named: true });
      return go({ folder, topic: settleTopic(name, folder, lines), named: true });
    }
    if (video) {
      const named = (x: { url?: string; video?: string }) => (x.url === video.url ? name : x.video);
      if (name !== video.title) saveLines(video.lines.map((l) => ({ ...l, video: named(l), also: l.also?.map((s) => ({ ...s, video: named(s) })) })));
      const to = settleGroup(inFolder, videos);
      if (to !== video.group) putTogether([video], to);
      return setNaming(null);
    }
    if (group) {
      const to = settleGroup(name, videos.filter((v) => v.group !== group.title));
      saveVideos(group.videos.map((v) => ({ ...infoOf(v), group: to })));
      return go({ group: to! });
    }
    if (topic) {
      const title = settleTopic(name, inFolder, lines.filter((l) => !topic.lines.includes(l)));
      saveLines(topic.lines.map((l) => ({ ...l, folder: inFolder, topic: title })));
      return go({ folder: inFolder, topic: title });
    }
    const { id } = settleFolder(name, folders.filter((f) => f !== base));
    saveLines(shown.map((l) => ({ ...l, folder: id })));
    go({ folder: id });
  };
  const above: Open = topic ? { folder: folder! } : video?.group ? { group: video.group } : null;
  const removeOpen = () => {
    go(above);
    if (group) return putTogether(group.videos, undefined);
    if (!video) return remove(shown);
    keepVideoProgress(video.url, undefined);
    // A fact that another video or the ready-made list gives too stays, without this video.
    const left = shown.map((l) => withoutVideo(l, video.url));
    remove(shown.filter((_, i) => !left[i]));
    saveLines(left.filter((l) => l !== null));
    setUndo({ said: `${count(shown.length)} deleted.`, run: () => saveLines(shown) });
  };

  const exportPdf = () => {
    const inside = video ? [video] : group?.videos;
    const place = inside ? { title: current!.title, videos: inside } : folder ? { folder, topic: topic?.title } : null;
    printHtml(placePdfHtml(place, lines, folders, feed));
  };

  // On the main page a video's new lines are found in its folder, so they do not bury the folder list.
  const fresh = shown.filter((l) => justAdded.has(l.id) && (current || !l.video));
  const older = current ? shown.filter((l) => !justAdded.has(l.id)) : [];
  // Where a line belongs, shown when the page itself does not say it.
  const placeOf = (l: OneLiner) => {
    const parts = [!folder && folders.find((f) => f.id === l.folder)?.title, !topic && justAdded.has(l.id) && l.topic, video && l.topic];
    return [...new Set(parts.filter(Boolean))].join(', ');
  };
  const list = (title: string, items: OneLiner[], start: number, action?: React.ReactNode) =>
    items.length > 0 && (
      <section aria-label={title}>
        <div className="flex items-baseline justify-between gap-3 pt-2 pb-2 border-b border-[var(--border-strong)]">
          <h2 className="font-editorial text-lg font-semibold">
            {title} <span className="font-sans-ui text-sm font-normal text-[var(--ink-muted)] tabular-nums">{items.length}</span>
          </h2>
          {action}
        </div>
        <ol>
          {items.map((l, i) => (
            <LineRow
              key={l.id}
              n={start + i}
              line={l}
              place={placeOf(l)}
              lines={lines}
              folders={folders}
              covered={covered}
              onSave={user ? save : undefined}
              onDelete={(x) => remove([x])}
            />
          ))}
        </ol>
      </section>
    );

  return (
    <main className="max-w-4xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-7">
      <div>
        {(current || inHistory) && (
          <button
            type="button"
            onClick={() => go(above)}
            className="-ml-1 mb-2 min-h-9 inline-flex items-center gap-1.5 text-sm font-medium text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
          >
            <ArrowLeft className="w-4 h-4" /> {topic ? base!.title : (video?.group ?? 'All folders')}
          </button>
        )}
        <div className="flex flex-wrap items-end justify-between gap-x-6 gap-y-4">
          <div>
            <h1 className="font-editorial text-[1.75rem] sm:text-4xl leading-tight font-bold break-words">{current?.title ?? (inHistory ? 'History' : 'One-Liners')}</h1>
            <p className="text-sm text-[var(--ink-muted)] mt-1">
              {inHistory ? 'What was added, changed and deleted, and by whom' : `${group ? `${countVideos(group.videos.length)}, ` : ''}${count(shown.length)}`}
              {!current && !inHistory && ' for last-minute reading'}
              {video && (
                <>
                  {', '}
                  <a href={video.url} target="_blank" rel="noreferrer" className="underline underline-offset-2">
                    watch on YouTube
                  </a>
                  {video.channel && ` (${video.channel})`}
                </>
              )}
              {folder === 'icar' && !topic && feed && (
                <>
                  {', '}
                  <a href="#icar-news" className="underline underline-offset-2">
                    ICAR news checked {formatDate(feed.checked)}
                  </a>
                </>
              )}
            </p>
          </div>
          <div className={`flex flex-wrap gap-2 ${inHistory ? 'hidden' : ''}`}>
            {user && !current && (
              <>
                <button type="button" onClick={() => setNaming('new')} className={TOOL}>
                  <FolderPlus className="w-4 h-4" /> New folder
                </button>
                <button type="button" onClick={() => go({ history: true })} className={TOOL}>
                  <History className="w-4 h-4" /> History
                </button>
              </>
            )}
            {current && shown.length > 0 && (
              <button type="button" aria-pressed={covered} onClick={() => setCovered(!covered)} className={`${TOOL} ${covered ? '!bg-[var(--accent-tint)] !text-[var(--accent-default)] !border-[var(--accent-default)]' : ''}`}>
                {covered ? <Eye className="w-4 h-4" /> : <EyeOff className="w-4 h-4" />} {covered ? 'Show answers' : 'Cover answers'}
              </button>
            )}
            {user && (single || group || base?.own) && shown.length > 0 && (
              <button type="button" onClick={() => setNaming('edit')} aria-label={topic ? 'Edit topic' : 'Edit folder'} className={TOOL}>
                <Pencil className="w-4 h-4" /> Edit
              </button>
            )}
            <button type="button" onClick={exportPdf} disabled={!shown.length} aria-label={current ? 'Save as PDF' : 'Save all as PDF'} className={TOOL}>
              <FileDown className="w-4 h-4" />
              <span>
                <span className="max-sm:hidden">{current ? 'Save as ' : 'Save all as '}</span>PDF
              </span>
            </button>
          </div>
        </div>
      </div>

      {naming && (
        <NameForm
          key={naming}
          label={(naming === 'new' ? folder : topic) ? 'Topic name' : 'Folder name'}
          start={naming === 'edit' ? current!.title : ''}
          maxLength={video ? 200 : (naming === 'new' ? folder : topic) ? 60 : 30}
          folder={naming === 'edit' && topic ? folder! : undefined}
          folders={folders}
          group={video && (video.group ?? '')}
          groups={groups}
          removes={naming === 'new' ? '' : group ? 'Take the folder apart' : `Delete all ${count(shown.length)}`}
          onSave={rename}
          onDelete={removeOpen}
          onCancel={() => setNaming(null)}
        />
      )}

      {folder && !topic && (
        <nav aria-label="Topics" className="flex flex-wrap gap-2">
          {topics.map((t) => (
            <button key={t.title} type="button" onClick={() => go({ folder, topic: t.title })} className={CHIP}>
              {t.title} <span className="font-normal text-[var(--ink-muted)] tabular-nums">{t.lines.length}</span>
            </button>
          ))}
          {user && (
            <button type="button" onClick={() => setNaming('new')} className={`${CHIP} border-dashed`}>
              <Plus className="w-4 h-4" /> New topic
            </button>
          )}
        </nav>
      )}

      {group && (
        <nav aria-label="Videos">
          <VideoRows videos={group.videos} onOpen={go} />
        </nav>
      )}

      {user === null && <SignIn />}
      {inHistory && <LineHistory />}
      {user && !inHistory && (
        <AddBox
          key={JSON.stringify(open)}
          folder={folder}
          topic={topic?.title}
          lines={lines}
          folders={folders}
          hint={
            !current
              ? 'Each new line goes into the right folder by itself. A YouTube video also gets a folder of its own.'
              : group
                ? `A YouTube video you add here goes into ${group.title}. Other lines go into the right topic by themselves.`
                : shown.length
                ? `New lines go into ${current.title}.`
                : `${current.title} is saved with its first line.`
          }
          working={working}
          onStop={() => {
            stopRequested.current = true;
            setWorking('Stopping after this part');
          }}
          onMaterials={(materials) => run({ materials, url: video?.url, video: video?.title, folder, topic: topic?.title, next: 0 })}
          onVideo={startVideo}
          onBook={lessons.length ? fromBook : undefined}
          onError={setError}
          onTyped={(l) => addMade([{ ...l, url: video?.url, video: video?.title }])}
        />
      )}
      {error && (
        <Notice>
          {error}
          {failedJob && (
            <button type="button" onClick={() => run(failedJob)} className="ml-2 font-semibold underline cursor-pointer">
              {!failedJob.next ? 'Try again' : `Carry on from ${'clip' in failedJob ? clock(failedJob.next) : `part ${failedJob.next + 1}`}`}
            </button>
          )}
        </Notice>
      )}
      {(done || undo) && !error && (
        <p role="status" className="text-sm rounded-md px-3 py-2 bg-[var(--fact-bg)] text-[var(--fact-ink)]">
          {done || undo!.said}
          {!done && (
            <button
              type="button"
              onClick={() => {
                undo!.run();
                setUndo(null);
              }}
              className="ml-2 font-semibold underline cursor-pointer"
            >
              Undo
            </button>
          )}
        </p>
      )}
      {progress && !progress.done && !working && !error && user && (
        <div className="flex flex-wrap items-center gap-3 rounded-lg border border-[var(--border-strong)] p-3 text-sm">
          <span className="flex-1 min-w-48">
            Done up to {clock(progress.next)}
            {progress.length > 0 && ` of ${clock(progress.length)}`}.
          </span>
          <button type="button" onClick={carryOn} disabled={!state.settings.geminiApiKey} className={PRIMARY}>
            Carry on from {clock(progress.next)}
          </button>
        </div>
      )}

      {suggested.ideas
        .filter((idea) => !working && (video ? idea.videos.includes(video) : !current && !inHistory))
        .map((idea) => (
          <IdeaCard key={idea.folder} idea={idea} onAccept={() => putTogether(idea.videos, idea.folder)} onDrop={() => suggested.drop(idea)} />
        ))}

      {!inHistory && list(
        'Just added',
        fresh,
        1,
        <button
          type="button"
          onClick={() => {
            setLineState({ justAdded: new Set() });
            setDone('');
          }}
          className="text-sm font-medium text-[var(--accent-default)] cursor-pointer"
        >
          Looks good
        </button>
      )}
      {single
        ? list(video ? 'From this video' : `All about ${single.title}`, older, fresh.length + 1)
        : topicsOf(older).map((t, i, all) => (
            <React.Fragment key={t.title}>
              {list(t.title, t.lines, fresh.length + 1 + all.slice(0, i).reduce((n, x) => n + x.lines.length, 0))}
            </React.Fragment>
          ))}

      {!current && !inHistory && (
        <FolderList
          lines={lines}
          folders={folders}
          videos={videos}
          groups={groups}
          sorter={suggested.possible && !working && <AskForFolders asking={suggested.asking} onAsk={suggested.ask} className={TOOL} />}
          answer={suggested.answer}
          onOpen={go}
        />
      )}
      {!current && !inHistory && user && <ShortTopics lines={lines} onOpen={go} />}
      {folder === 'icar' && !topic && feed && (
        <IcarNews
          feed={feed}
          disabled={!user || !!working || !state.settings.geminiApiKey}
          onMaterial={(material, url) => run({ materials: [material], url, folder, next: 0 })}
        />
      )}

      {user && (
        <p className="text-sm text-[var(--ink-muted)]">
          Signed in as {user.name}.{' '}
          <button type="button" onClick={() => loadCloud().then((c) => c.signOut())} className="underline underline-offset-2 cursor-pointer">
            Sign out
          </button>
        </p>
      )}
    </main>
  );
}

/** Names a new folder or topic, or renames, moves and deletes the open one. */
function NameForm(props: {
  label: string;
  start: string;
  maxLength: number;
  /** Of a topic: the folder it is in. */
  folder?: string;
  folders: Folder[];
  /** Of a video: the folder of videos it is in, or empty. */
  group?: string;
  groups: VideoGroup[];
  /** What the button that takes the place away says, or empty. */
  removes: string;
  onSave: (name: string, folder: string) => void;
  onDelete: () => void;
  onCancel: () => void;
}) {
  const [name, setName] = useState(props.start);
  const [folder, setFolder] = useState(props.folder ?? props.group ?? '');
  const known = useId();
  return (
    <form
      className="rounded-[20px] border border-[var(--border-strong)] p-4 space-y-2"
      onSubmit={(e) => {
        e.preventDefault();
        props.onSave(name.trim(), folder);
      }}
    >
      <input className={FIELD} value={name} onChange={(e) => setName(e.target.value)} aria-label={props.label} placeholder={props.label} maxLength={props.maxLength} required pattern=".*\S.*" autoFocus />
      {props.folder && <FolderSelect value={folder} folders={props.folders} onChange={setFolder} />}
      {props.group !== undefined && (
        <>
          <input className={FIELD} value={folder} onChange={(e) => setFolder(e.target.value)} aria-label="Folder for this video" placeholder="Folder for this and similar videos (optional)" maxLength={60} list={known} />
          <datalist id={known}>
            {props.groups.map((g) => (
              <option key={g.title} value={g.title} />
            ))}
          </datalist>
        </>
      )}
      <div className="flex flex-wrap gap-2">
        <button type="submit" className={PRIMARY}>
          {props.start ? 'Save' : 'Create'}
        </button>
        <button type="button" onClick={props.onCancel} className={SECONDARY}>
          Cancel
        </button>
        {props.removes && (
          <button type="button" onClick={props.onDelete} className={`${SECONDARY} ml-auto text-[var(--trap-ink)]`}>
            {props.removes}
          </button>
        )}
      </div>
    </form>
  );
}

const FolderSelect = (props: { value: string; folders: Folder[]; onChange: (id: string) => void }) => (
  <select className={FIELD} value={props.value} onChange={(e) => props.onChange(e.target.value)} aria-label="Folder" required>
    {!props.value && <option value="">Choose a folder</option>}
    {props.folders.map((f) => (
      <option key={f.id} value={f.id}>
        {f.title}
      </option>
    ))}
  </select>
);

/** Topics with the fewest lines that a lesson of the book can fill. */
function ShortTopics({ lines, onOpen }: { lines: OneLiner[]; onOpen: (to: Open) => void }) {
  const short = FOLDERS.flatMap((f) =>
    topicsOf(lines.filter((l) => l.folder === f.id))
      .filter((t) => t.lines.some((l) => l.leafId))
      .map((t) => ({ ...t, folder: f.id }))
  )
    .sort((x, y) => x.lines.length - y.lines.length)
    .slice(0, 6);
  return (
    <nav aria-label="Short topics">
      <h2 className="font-editorial text-lg font-semibold">Fill these next</h2>
      <p className="text-sm text-[var(--ink-muted)] mb-3">Topics with the fewest lines, although the book has more.</p>
      <div className="flex flex-wrap gap-2">
        {short.map((t) => (
          <button key={`${t.folder}/${t.title}`} type="button" onClick={() => onOpen({ folder: t.folder, topic: t.title })} className={CHIP}>
            {t.title} <span className="font-normal text-[var(--ink-muted)] tabular-nums">{t.lines.length}</span>
          </button>
        ))}
      </div>
    </nav>
  );
}

const countVideos = (n: number) => `${n} ${n === 1 ? 'video' : 'videos'}`;

function PlaceRow(props: { sign: React.ReactNode; title: string; hint: string; total: number; own?: number; onOpen: () => void }) {
  const { sign, title, hint, total, own = 0, onOpen } = props;
  return (
    <button type="button" onClick={onOpen} className="w-full flex items-center gap-3.5 py-2.5 px-2 -mx-2 rounded-xl text-left hover:bg-[var(--bg-subtle)] cursor-pointer">
      {sign}
      <span className="flex-1 min-w-0">
        <span className="block font-semibold leading-snug text-[var(--ink-primary)] break-words line-clamp-2">{title}</span>
        <span className="block text-[13px] text-[var(--ink-muted)]">{hint}</span>
      </span>
      <span className="text-sm text-[var(--ink-secondary)] tabular-nums text-right">
        {total}
        {own > 0 && <span className="block text-xs text-[var(--ink-muted)]">{own} yours</span>}
      </span>
    </button>
  );
}

/** Folders of videos first, then single videos. */
function VideoRows({ groups = [], videos, onOpen }: { groups?: VideoGroup[]; videos: VideoFolder[]; onOpen: (to: Open) => void }) {
  return (
    <ul className="grid sm:grid-cols-2 gap-x-10">
      {groups.map((g) => {
        const channels = new Set(g.videos.map((v) => v.channel));
        const by = channels.size === 1 ? g.videos[0].channel : undefined;
        return (
          <li key={g.title}>
            <PlaceRow
              sign={<Thumbnail url={g.videos[0].url} stacked />}
              title={g.title}
              hint={[countVideos(g.videos.length), by].filter(Boolean).join(', ')}
              total={g.lines.length}
              onOpen={() => onOpen({ group: g.title })}
            />
          </li>
        );
      })}
      {videos.map((v) => {
        const progress = videoProgress(v.url);
        const added = `Added ${new Date(v.at).toLocaleDateString('en-IN', { day: 'numeric', month: 'long' })}`;
        return (
          <li key={v.url}>
            <PlaceRow
              sign={<Thumbnail url={v.url} />}
              title={v.title}
              hint={progress && !progress.done ? `${added}, done up to ${clock(progress.next)}` : added}
              total={v.lines.length}
              onOpen={() => onOpen({ video: v.url })}
            />
          </li>
        );
      })}
    </ul>
  );
}

function FolderList(props: {
  lines: OneLiner[];
  folders: Folder[];
  videos: VideoFolder[];
  groups: VideoGroup[];
  /** Button that asks for folders of videos, and what came of it when there is nothing to suggest. */
  sorter: React.ReactNode;
  answer: string;
  onOpen: (to: Open) => void;
}) {
  const { lines, folders, videos, groups, sorter, answer, onOpen } = props;
  return (
    <div className="space-y-7">
      {videos.length > 0 && (
        <section>
          <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 mb-1">
            <h2 className="font-editorial text-lg font-semibold">From YouTube</h2>
            {sorter}
          </div>
          {answer && (
            <p role="status" className="text-sm text-[var(--ink-muted)] mb-1">
              {answer}
            </p>
          )}
          <VideoRows groups={groups} videos={videos.filter((v) => !v.group)} onOpen={onOpen} />
        </section>
      )}
      <section>
        <h2 className="font-editorial text-lg font-semibold mb-1">Folders</h2>
        <ul className="grid sm:grid-cols-2 gap-x-10">
          {folders.map((f) => {
            const inFolder = lines.filter((l) => l.folder === f.id);
            const Icon = FOLDER_ICONS[f.id] ?? FolderIcon;
            return (
              <li key={f.id}>
                <PlaceRow
                  sign={
                    <span className="w-11 h-11 shrink-0 rounded-xl flex items-center justify-center bg-[var(--accent-tint)] text-[var(--accent-default)]">
                      <Icon className="w-5 h-5" strokeWidth={1.75} />
                    </span>
                  }
                  title={f.title}
                  hint={f.hint}
                  total={inFolder.length}
                  own={f.own ? 0 : inFolder.filter((l) => l.at).length}
                  onOpen={() => onOpen({ folder: f.id })}
                />
              </li>
            );
          })}
        </ul>
      </section>
    </div>
  );
}

function LineRow(props: {
  n: number;
  line: OneLiner;
  place: string;
  lines: OneLiner[];
  folders: Folder[];
  /** The answer waits under the marker until it is tapped. */
  covered: boolean;
  onSave?: (l: OneLiner) => void;
  onDelete: (l: OneLiner) => void;
}) {
  const { n, line, place, lines, folders, covered, onSave, onDelete } = props;
  const { navigateToLeaf } = useApp();
  const [editing, setEditing] = useState(false);
  const [details, setDetails] = useState(false);
  const [peeked, setPeeked] = useState(false);
  useEffect(() => setPeeked(false), [covered]);
  const hidden = covered && !peeked;
  const differs = disagrees(line);
  const note = [differs && 'Another video answers differently', noteOn(line)].filter(Boolean).join('. ');

  if (editing && onSave) {
    return (
      <li className="py-3 border-b border-[var(--border-subtle)]">
        <LineEditor
          start={line}
          lines={lines}
          folders={folders}
          onCancel={() => setEditing(false)}
          onSave={(patch) => {
            onSave({ ...line, ...patch });
            setEditing(false);
          }}
          onDelete={() => onDelete(line)}
        />
      </li>
    );
  }
  return (
    <li className="group flex items-start gap-1 py-3 border-b border-[var(--border-subtle)]">
      <span className="w-6 shrink-0 pt-0.5 text-xs text-[var(--ink-muted)] tabular-nums">{n}</span>
      <div className="flex-1 min-w-0 sm:grid sm:grid-cols-2 sm:gap-x-6 text-[15px] leading-relaxed break-words">
        <p>{line.q}</p>
        <div className="mt-0.5 sm:mt-0">
          {covered ? (
            <button type="button" onClick={() => setPeeked(!peeked)} aria-label={hidden ? `Show the answer: ${line.q}` : undefined} className="text-left cursor-pointer">
              <span className="marked-answer" data-covered={hidden || undefined}>
                {line.a}
              </span>
            </button>
          ) : (
            <span className="marked-answer">{line.a}</span>
          )}
          {line.check && !hidden && <span className="block mt-1 text-xs font-medium text-[var(--trap-ink)]">AI filled this answer. Check it once.</span>}
        </div>
        {(place || note) && !hidden && (
          <p className="sm:col-span-2 mt-1 text-xs text-[var(--ink-muted)]">
            {place}
            {note && (
              <button
                type="button"
                aria-expanded={details}
                onClick={() => setDetails(!details)}
                className={`${place ? 'block' : ''} min-h-8 text-left underline underline-offset-2 cursor-pointer ${differs ? 'font-medium text-[var(--trap-ink)]' : ''}`}
              >
                {note}
              </button>
            )}
          </p>
        )}
        {details && !hidden && (
          <div className="sm:col-span-2">
            <LineDetails line={line} onSave={onSave} />
          </div>
        )}
      </div>
      <div className="flex shrink-0 justify-end -my-1 -mr-2 sm:mr-0 sm:w-18 [@media(hover:hover)]:opacity-0 group-hover:opacity-100 focus-within:opacity-100 transition-opacity">
        {line.leafId && (
          <button type="button" onClick={() => navigateToLeaf(line.leafId!)} className={ICON_BUTTON} title="Open the lesson" aria-label="Open the lesson">
            <BookOpen className="w-4 h-4" />
          </button>
        )}
        {line.url && (
          <a href={line.url} target="_blank" rel="noreferrer" className={ICON_BUTTON} title="Open the source" aria-label="Open the source">
            <ExternalLink className="w-4 h-4" />
          </a>
        )}
        {onSave && (
          <button type="button" onClick={() => setEditing(true)} className={ICON_BUTTON} title="Edit" aria-label={`Edit: ${line.q}`}>
            <Pencil className="w-4 h-4" />
          </button>
        )}
      </div>
    </li>
  );
}

function LineEditor(props: {
  start: Partial<Draft>;
  lines: OneLiner[];
  folders: Folder[];
  onSave: (l: Draft) => void;
  onCancel: () => void;
  onDelete?: () => void;
}) {
  const { start, lines, folders } = props;
  const { state } = useApp();
  const [q, setQ] = useState(start.q ?? '');
  const [a, setA] = useState(start.a ?? '');
  const [folder, setFolder] = useState(start.folder ?? '');
  const [topic, setTopic] = useState(start.topic ?? '');
  const [aiAnswer, setAiAnswer] = useState(''); // an answer AI filled in, until the reader changes it
  const [improving, setImproving] = useState(false);
  const [error, setError] = useState('');
  const topicList = useId();
  const suggested = useMemo(
    () => suggestPlaces(`${q} ${a}`, lines).filter((p) => p.folder !== folder || p.topic !== topic),
    [q, a, lines, folder, topic]
  );

  const improve = async () => {
    setImproving(true);
    setError('');
    try {
      const better = await improveLine([q, a].filter(Boolean).join('\n'), { folder: folder || null, topic: topic || undefined }, lines, folders, state.settings);
      setQ(better.q);
      setA(better.a);
      setFolder(better.folder);
      setTopic(better.topic ?? '');
      setAiAnswer(better.check ? better.a : '');
    } catch (e) {
      setError(aiErrorMessage(e));
    } finally {
      setImproving(false);
    }
  };

  return (
    <form
      className="space-y-2"
      onSubmit={(e) => {
        e.preventDefault();
        props.onSave({ folder, topic, q: q.trim(), a: a.trim(), check: aiAnswer && a === aiAnswer ? true : undefined });
      }}
    >
      <input className={FIELD} value={q} onChange={(e) => setQ(e.target.value)} aria-label="Question" placeholder="Question, e.g. Hirakud Dam is on which river" maxLength={500} required pattern=".*\S.*" autoFocus />
      <input className={FIELD} value={a} onChange={(e) => setA(e.target.value)} aria-label="Answer" placeholder="Answer, e.g. Mahanadi, Odisha" maxLength={500} required pattern=".*\S.*" />
      {aiAnswer && a === aiAnswer && <p className="text-xs font-medium text-[var(--trap-ink)]">AI filled this answer. Check it once.</p>}
      <div className="grid sm:grid-cols-2 gap-2">
        <FolderSelect value={folder} folders={folders} onChange={setFolder} />
        <input className={FIELD} value={topic} onChange={(e) => setTopic(e.target.value)} list={topicList} aria-label="Topic" placeholder="Topic, e.g. BRICS" maxLength={60} />
      </div>
      <datalist id={topicList}>
        {topicsOf(lines.filter((l) => l.folder === folder)).map((t) => (
          <option key={t.title} value={t.title} />
        ))}
      </datalist>
      {suggested.length > 0 && (
        <div className="flex flex-wrap items-center gap-2" role="group" aria-label="Suggested places">
          <span className="text-sm text-[var(--ink-muted)]">Fits in:</span>
          {suggested.map((p) => (
            <button
              key={`${p.folder}/${p.topic}`}
              type="button"
              onClick={() => {
                setFolder(p.folder);
                setTopic(p.topic!);
              }}
              className="min-h-9 px-3 rounded-md border border-dashed border-[var(--border-strong)] text-sm text-left hover:bg-[var(--bg-subtle)] cursor-pointer"
            >
              {folders.find((f) => f.id === p.folder)?.title}, {p.topic}
            </button>
          ))}
        </div>
      )}
      {error && <Notice>{error}</Notice>}
      <div className="flex flex-wrap gap-2">
        <button type="submit" disabled={improving} className={PRIMARY}>
          Save
        </button>
        {state.settings.geminiApiKey && (
          <button type="button" onClick={improve} disabled={improving || !(q + a).trim()} className={SECONDARY}>
            {improving ? <Loader2 className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />} Improve
          </button>
        )}
        <button type="button" onClick={props.onCancel} className={SECONDARY}>
          Cancel
        </button>
        {props.onDelete && (
          <button type="button" onClick={props.onDelete} className={`${SECONDARY} ml-auto text-[var(--trap-ink)]`}>
            Delete
          </button>
        )}
      </div>
    </form>
  );
}

function AddBox(props: {
  folder: string | null;
  topic?: string;
  lines: OneLiner[];
  folders: Folder[];
  hint: string;
  working: string;
  onStop: () => void;
  onMaterials: (materials: Material[]) => void;
  onVideo: (id: string, playlist?: string) => void;
  /** Set when the open topic has a lesson in the book. */
  onBook?: () => void;
  onError: (message: string) => void;
  onTyped: (l: Draft) => void;
}) {
  const { folder, topic, lines, folders, hint, working, onStop, onMaterials, onVideo, onBook, onError, onTyped } = props;
  const { state, setSettingsModalOpen } = useApp();
  const [text, setText] = useState('');
  const [reading, setReading] = useState(false);
  const [byHand, setByHand] = useState(false);
  const [recording, setRecording] = useState<{ rec: Recording; since: number } | null>(null);
  const [now, setNow] = useState(0);
  const hasKey = !!state.settings.geminiApiKey;
  const busy = !!working || reading;

  const submitText = () => {
    onError('');
    const id = youtubeId(text);
    if (id) onVideo(id, playlistId(text));
    else onMaterials([{ kind: 'text', parts: [{ text }] }]);
    setText('');
  };

  const record = async () => {
    onError('');
    try {
      const rec = await startRecording();
      setNow(Date.now());
      setRecording({ rec, since: Date.now() });
    } catch (e) {
      onError(micErrorMessage(e));
    }
  };

  const finish = async () => {
    const { rec } = recording!;
    setRecording(null);
    setReading(true);
    try {
      onMaterials([await rec.finish()]);
    } catch (e) {
      onError(`The recording could not be read (${e instanceof Error ? e.message : e}).`);
    } finally {
      setReading(false);
    }
  };

  const elapsed = recording ? Math.max(0, now - recording.since) : 0;
  useEffect(() => {
    if (!recording) return;
    if (elapsed >= MAX_RECORDING_MS) {
      finish();
      return;
    }
    const t = setTimeout(() => setNow(Date.now()), 500);
    return () => clearTimeout(t);
  }, [recording, now]);

  // Leaving the folder mid-recording: let go of the microphone.
  const live = useRef(recording);
  live.current = recording;
  useEffect(() => () => live.current?.rec.cancel(), []);

  if (byHand) {
    return (
      <div className="rounded-[20px] border border-[var(--border-strong)] p-4">
        <LineEditor
          start={{ folder: folder ?? undefined, topic }}
          lines={lines}
          folders={folders}
          onCancel={() => setByHand(false)}
          onSave={(l) => {
            onTyped(l);
            setByHand(false);
          }}
        />
      </div>
    );
  }

  return (
    <div className={recording || busy ? 'rounded-[20px] border border-[var(--border-strong)] p-4' : ''}>
      {recording ? (
        <div className="flex flex-wrap items-center gap-3">
          <span className="w-2.5 h-2.5 rounded-full bg-[var(--trap-border)] animate-pulse" aria-hidden="true" />
          <span className="font-semibold tabular-nums" role="timer">
            {Math.floor(elapsed / 60000)}:{String(Math.floor(elapsed / 1000) % 60).padStart(2, '0')}
          </span>
          <span className="text-sm text-[var(--ink-muted)] flex-1 min-w-40">Speak freely, in Hindi or English. It will be cleaned up.</span>
          <button type="button" onClick={finish} className={PRIMARY}>
            <Square className="w-3.5 h-3.5 fill-current" /> Stop and add
          </button>
          <button
            type="button"
            onClick={() => {
              recording.rec.cancel();
              setRecording(null);
            }}
            className={SECONDARY}
          >
            Cancel
          </button>
        </div>
      ) : busy ? (
        <div className="flex flex-wrap items-center gap-3 min-h-10" role="status">
          <Loader2 className="w-4 h-4 animate-spin text-[var(--accent-default)]" />
          <span className="text-sm flex-1 min-w-48">
            {working || 'Reading'}…
            {working && <span className="block text-[var(--ink-muted)]">Keep this tab open. You can read other folders meanwhile.</span>}
          </span>
          {working && (
            <button type="button" onClick={onStop} className={SECONDARY}>
              Stop
            </button>
          )}
        </div>
      ) : (
        <>
          <div className="chat-card p-2">
            <textarea
              className="chat-scroll field-grow block w-full resize-none max-h-52 px-2.5 pt-2 pb-1 text-base leading-normal bg-transparent outline-none text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)]"
              rows={1}
              value={text}
              onChange={(e) => setText(e.target.value)}
              aria-label="YouTube link or notes"
              placeholder="YouTube link, or facts in rough"
            />
            <div className="flex flex-wrap items-center gap-1">
              <button type="button" onClick={() => setByHand(true)} className={QUIET}>
                <PenLine className="w-4 h-4" /> Write one by hand
              </button>
              {onBook && (
                <button type="button" onClick={onBook} disabled={!hasKey} className={QUIET}>
                  <BookOpen className="w-4 h-4" /> Find more in the book
                </button>
              )}
              <span className="flex-1" />
              {text.trim() ? (
                <button type="button" onClick={submitText} disabled={!hasKey} className={`${PRIMARY} !rounded-full`}>
                  <Sparkles className="w-4 h-4" /> Make one-liners
                </button>
              ) : (
                <button type="button" onClick={record} disabled={!hasKey} className={`${PRIMARY} !rounded-full`}>
                  <Mic className="w-4 h-4" /> Speak
                </button>
              )}
            </div>
          </div>
          <p className="mt-2 px-1 text-[13px] text-[var(--ink-muted)]">
            {hasKey ? (
              hint
            ) : (
              <>
                Speaking and YouTube need your free Gemini key.{' '}
                <button type="button" onClick={() => setSettingsModalOpen(true)} className="font-semibold underline underline-offset-2 text-[var(--accent-default)] cursor-pointer">
                  Add it in Settings
                </button>
              </>
            )}
          </p>
        </>
      )}
    </div>
  );
}

function SignIn() {
  const [name, setName] = useState('');
  const [password, setPassword] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  const go = async (how: 'signIn' | 'signUp') => {
    setBusy(true);
    setError('');
    const cloud = await loadCloud();
    await cloud[how](name, password).catch((e) => setError(cloud.cloudErrorMessage(e)));
    setBusy(false);
  };

  return (
    <form
      className="rounded-[20px] border border-[var(--border-strong)] p-4 space-y-3"
      onSubmit={(e) => {
        e.preventDefault();
        go('signIn');
      }}
    >
      <p className="text-sm text-[var(--ink-secondary)]">
        Sign in once to add your own lines by voice, YouTube or typing. They stay saved and open on any phone or laptop.
      </p>
      <div className="grid sm:grid-cols-2 gap-2">
        <input className={FIELD} value={name} onChange={(e) => setName(e.target.value)} aria-label="Username" placeholder="Username" autoComplete="username" autoCapitalize="none" required />
        <input className={FIELD} type="password" value={password} onChange={(e) => setPassword(e.target.value)} aria-label="Password" placeholder="Password (6 or more characters)" autoComplete="current-password" minLength={6} required />
      </div>
      <div className="flex flex-wrap gap-2">
        <button type="submit" disabled={busy} className={PRIMARY}>
          Sign in
        </button>
        <button
          type="button"
          disabled={busy}
          onClick={(e) => e.currentTarget.form!.reportValidity() && go('signUp')}
          className={SECONDARY}
        >
          Create account
        </button>
      </div>
      {error && <Notice>{error}</Notice>}
    </form>
  );
}

function IcarNews({ feed, disabled, onMaterial }: { feed: IcarFeed; disabled: boolean; onMaterial: (material: Material, url: string) => void }) {
  return (
    <section id="icar-news" className="scroll-mt-16">
      <h2 className="font-editorial text-xl font-bold">Latest from ICAR</h2>
      <p className="text-sm text-[var(--ink-muted)] pb-2 border-b border-[var(--border-strong)]">
        From icar.org.in, checked {formatDate(feed.checked)}
      </p>
      <ul>
        {feed.items.map((i) => (
          <li key={i.url} className="border-b border-[var(--border-subtle)]">
            <details>
              <summary className="py-2.5 cursor-pointer text-[15px] leading-snug">
                <span className="font-medium">{i.title}</span>
                {i.date && <span className="block pl-4 text-sm text-[var(--ink-muted)]">{formatDate(i.date)}</span>}
              </summary>
              <div className="pb-3 pl-4 space-y-2 text-sm text-[var(--ink-secondary)]">
                <p>{i.note}</p>
                <div className="flex flex-wrap gap-2">
                  <a href={i.url} target="_blank" rel="noreferrer" className={SECONDARY}>
                    <ExternalLink className="w-4 h-4" /> Read on icar.org.in
                  </a>
                  <button
                    type="button"
                    disabled={disabled}
                    onClick={() => {
                      onMaterial({ kind: 'article', parts: [{ text: `${i.title}\n${i.date}\n${i.note}` }] }, i.url);
                      window.scrollTo(0, 0);
                    }}
                    className={SECONDARY}
                  >
                    <Sparkles className="w-4 h-4" /> Make one-liners
                  </button>
                </div>
              </div>
            </details>
          </li>
        ))}
      </ul>
    </section>
  );
}
