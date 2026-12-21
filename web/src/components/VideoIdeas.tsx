import React, { useEffect, useRef, useState } from 'react';
import { Loader2, Sparkles } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { useKeys } from '../lib/geminiKeys';
import { aiErrorMessage, videoFacts, youtubeId } from '../lib/oneLinerAi';
import { saveVideos, useLineState } from '../lib/lineStore';
import { waitingIn } from '../lib/videoQueue';
import { keepIdeas, keptIdeas, suggestFolders, type VideoIdea } from '../lib/videoIdeas';
import type { VideoFolder } from '../lib/oneLiners';
import { PRIMARY, SECONDARY } from './ui';

export const Thumbnail = ({ url, stacked, className = 'w-20 h-11' }: { url: string; stacked?: boolean; className?: string }) => (
  <img
    src={`https://i.ytimg.com/vi/${youtubeId(url)}/mqdefault.jpg`}
    alt=""
    loading="lazy"
    className={`${className} shrink-0 rounded-lg object-cover bg-[var(--bg-subtle)] ${stacked ? 'shadow-[3px_-3px_0_-1px_var(--bg-canvas),3px_-3px_0_0_var(--border-strong),6px_-6px_0_-2px_var(--bg-canvas),6px_-6px_0_-1px_var(--border-strong)]' : ''}`}
  />
);

/** Which videos Gemini would put together. It is asked once by itself for every new video, else on request. */
export function useVideoIdeas() {
  const { settings } = useApp().state;
  const hasKey = useKeys().length > 0;
  const { videos, videoInfos, user } = useLineState();
  const busy = waitingIn(videoInfos).length > 0; // ask once for all of them, at the end
  const [kept, setKept] = useState(keptIdeas);
  const [asking, setAsking] = useState(false);
  const [answer, setAnswer] = useState('');
  const tried = useRef('');
  const loose = videos.filter((v) => !v.group);
  const possible = !!user && !!videoInfos && hasKey && videos.length > 1 && loose.length > 0;

  const keep = (next: typeof kept) => {
    keepIdeas(next);
    setKept(next);
  };
  const ask = async (byHand: boolean) => {
    setAsking(true);
    setAnswer('');
    try {
      // Videos added before channels were stored.
      const found = await Promise.all(loose.filter((v) => !v.channel).map(async (v) => ({ url: v.url, channel: (await videoFacts(youtubeId(v.url)!)).channel })));
      const news = found.filter((f) => f.channel);
      if (news.length) saveVideos(news);
      const ideas = await suggestFolders(videos.map((v): VideoFolder => ({ ...v, ...news.find((n) => n.url === v.url) })), settings);
      keep({ seen: videos.map((v) => v.url), ideas });
      if (byHand && !ideas.length) setAnswer('These videos have too little in common for a folder.');
    } catch (e) {
      if (byHand) setAnswer(aiErrorMessage(e)); // otherwise the button is still there
    } finally {
      setAsking(false);
    }
  };

  const unseen = loose.map((v) => v.url).filter((url) => !kept.seen.includes(url)).join();
  useEffect(() => {
    if (!possible || busy || asking || !unseen || tried.current === unseen) return;
    tried.current = unseen;
    ask(false);
  }, [possible, busy, asking, unseen]);

  const ideas = kept.ideas
    .map((idea) => ({ ...idea, videos: loose.filter((v) => idea.urls.includes(v.url)), exists: videos.some((v) => v.group === idea.folder) }))
    .filter((idea) => idea.videos.length >= (idea.exists ? 1 : 2));
  const drop = (idea: VideoIdea) => keep({ ...kept, ideas: kept.ideas.filter((i) => i.folder !== idea.folder) });
  return { ideas, drop, possible, asking, answer, ask: () => ask(true) };
}
export type Idea = ReturnType<typeof useVideoIdeas>['ideas'][number];

export function IdeaCard({ idea, onAccept, onDrop }: { idea: Idea; onAccept: () => void; onDrop: () => void }) {
  const { folder, videos, exists, why } = idea;
  return (
    <section aria-label={`Suggestion: ${folder}`} className="rounded-[20px] border border-dashed border-[var(--border-strong)] p-4 space-y-3">
      <div className="flex gap-2.5">
        <Sparkles className="w-4.5 h-4.5 mt-0.5 shrink-0 text-[var(--accent-default)]" />
        <p className="text-[15px] leading-snug">
          {exists ? `Add to your folder ` : `Put these ${videos.length} videos in a folder: `}
          <strong className="font-semibold">{folder}</strong>
          {exists && '?'}
          <span className="block mt-0.5 text-[13px] text-[var(--ink-muted)]">{why}</span>
        </p>
      </div>
      <ul className="space-y-2 sm:pl-7">
        {videos.map((v) => (
          <li key={v.url} className="flex items-center gap-3 text-sm leading-snug">
            <Thumbnail url={v.url} className="w-14 h-8" />
            <span className="line-clamp-2">{v.title}</span>
          </li>
        ))}
      </ul>
      <div className="flex gap-2 sm:pl-7">
        <button type="button" onClick={onAccept} className={PRIMARY}>
          {exists ? 'Add to folder' : 'Make folder'}
        </button>
        <button type="button" onClick={onDrop} className={SECONDARY}>
          Not now
        </button>
      </div>
    </section>
  );
}

export const AskForFolders = ({ asking, onAsk, className }: { asking: boolean; onAsk: () => void; className: string }) => (
  <button type="button" onClick={onAsk} disabled={asking} className={className}>
    {asking ? <Loader2 className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />} {asking ? 'Looking for videos that belong together' : 'Suggest folders'}
  </button>
);
