/** Turns material into saved one-liners, piece by piece. The page uses it for notes and lessons, the queue for videos. */
import {
  aiErrorMessage, clock, failureOf, LONGEST_VIDEO, makeLines, PART_SECONDS, SHORTEST_PART, videoPart,
  type Failure, type Material,
} from './oneLinerAi';
import { addLines, lineState, stored } from './lineStore';
import { ownFolder } from './oneLiners';
import type { UserSettings } from '../types';

/** Something to make lines from. A video is given by its id and length (0 when unknown) and cut into parts on the way. */
type Source = { materials: Material[] } | { clip: { id: string; length: number } };

/** `next` is where to go on: the material's number, or the second of the video. */
export type Job = Source & { next: number; folder: string | null; topic?: string; url?: string; video?: string };

interface Watch {
  /** What is happening right now. */
  say: (what: string) => void;
  stopped: () => boolean;
  /** After every piece whose lines are safely stored. */
  reached?: (next: number, length: number, done: boolean) => void;
}

export interface Outcome {
  /** What came of it, or empty. */
  report: string;
  next: number;
  failure?: { kind: Failure; message: string };
}

const count = (n: number) => `${n} ${n === 1 ? 'line' : 'lines'}`;

export async function runJob(job: Job, settings: UserSettings, { say, stopped, reached }: Watch): Promise<Outcome> {
  // A phone that goes to sleep halfway would cut the work off.
  const awake = await navigator.wakeLock?.request('screen').catch(() => undefined);
  const clip = 'clip' in job ? { ...job.clip } : null;
  const end = 'clip' in job ? job.clip.length || LONGEST_VIDEO : job.materials.length;
  const unread: string[] = [];
  let { next } = job;
  let limit = clip ? PART_SECONDS : 1; // longest part Gemini has not found too much
  let size = limit;
  let added = 0;
  let known = 0; // facts that were in the list already
  let differ = 0; // of those, the ones with another answer
  let tries = 0;
  let failure: Outcome['failure'];

  /** Counts down; ends early when the reader presses Stop. */
  const wait = async (seconds: number, why: string) => {
    for (let left = seconds; left > 0 && !stopped(); left--) {
      say(`${why}. Trying again in ${left} s`);
      await new Promise((r) => setTimeout(r, 1000));
    }
  };
  const finishPiece = (to: number) => {
    next = to;
    tries = 0;
    size = limit;
    reached?.(next, clip?.length ?? 0, next >= end);
  };

  while (next < end && !stopped()) {
    const to = Math.min(next + size, end);
    const piece = clip ? `${clock(next)} to ${clock(to)}${clip.length ? ` of ${clock(end)}` : ''}` : end > 1 ? `Part ${to} of ${end}` : 'Making one-liners';
    say(added ? `${piece}, ${count(added)} so far` : piece);
    try {
      const material = 'clip' in job ? videoPart(job.clip.id, next, to) : job.materials[next];
      const { lines, folders } = lineState();
      const all = job.folder && !folders.some((f) => f.id === job.folder) ? [...folders, ownFolder(job.folder)] : folders;
      const made = await makeLines(material, job, lines, all, settings);
      const { fresh, known: joined } = addLines(made.map((l) => ({ ...l, url: job.url, video: job.video, leafId: material.leafId })));
      added += fresh.length;
      known += joined.length;
      differ += joined.filter((l) => l.also!.at(-1)!.a).length;
      // Only then count the piece as done: a tab closed in between must not skip it.
      await stored(fresh);
      finishPiece(to);
    } catch (e) {
      const kind = failureOf(e);
      const smaller = clip && size > SHORTEST_PART;
      if (clip && !clip.length && next > 0 && kind === 'other' && (e as { status?: number }).status === 400) {
        // The length was unknown, and Gemini refuses a part that starts after the end.
        reached?.(next, next, true);
        break;
      }
      if (kind === 'too-much' && smaller) {
        size = limit = Math.max(SHORTEST_PART, size / 2);
      } else if (clip && (kind === 'too-much' || kind === 'refused')) {
        unread.push(`${clock(next)} to ${clock(to)}`);
        finishPiece(to);
      } else if (kind === 'minute-limit' && tries < 3) {
        tries++;
        await wait(62, "Gemini's free limit for this minute is used up");
      } else if (kind === 'busy' && tries < 3) {
        if (smaller) size = Math.max(SHORTEST_PART, size / 2);
        await wait([5, 20, 60][tries++], 'No answer from Gemini');
      } else {
        failure = { kind, message: aiErrorMessage(e) };
        break;
      }
    }
  }
  awake?.release();
  const report = [
    added && `${count(added)} added.`,
    known && `${count(known)} you had already now ${known === 1 ? 'shows' : 'show'} this ${clip ? 'video' : 'source'} too.`,
    differ && `${differ === 1 ? 'One has' : `${differ} have`} a different answer here: see the red note on the line.`,
    unread.length && `Gemini could not read ${unread.join(', ')}.`,
    clip && stopped() && next < end && `Stopped at ${clock(next)}.`,
  ]
    .filter(Boolean)
    .join(' ');
  return { report: report || (failure || stopped() ? '' : 'No new exam facts were found in this.'), next, failure };
}
