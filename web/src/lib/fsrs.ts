import type { FSRSCardState } from '../types';

export type ReviewRating = 1 | 2 | 3 | 4; // 1=Again, 2=Hard, 3=Good, 4=Easy

const DAY_MS = 24 * 60 * 60 * 1000;

export function initialCardState(): FSRSCardState {
  return {
    due: 0,
    interval: 0,
    ease: 2.5,
    reps: 0,
    lapses: 0,
  };
}

export function reviewCard(prev: FSRSCardState | undefined, rating: ReviewRating): FSRSCardState {
  const now = Date.now();
  const s = prev ? { ...prev } : initialCardState();

  if (rating === 1) {
    // Again: reset short learning step (10 minutes)
    return {
      due: now + 10 * 60 * 1000,
      interval: 0.01,
      ease: Math.max(1.3, s.ease - 0.2),
      reps: 0,
      lapses: s.lapses + 1,
    };
  }

  let nextInterval: number;
  let nextEase = s.ease;

  if (s.reps === 0) {
    if (rating === 2) nextInterval = 0.5; // 12h
    else if (rating === 3) nextInterval = 1; // 1 day
    else nextInterval = 4; // 4 days
  } else if (s.reps === 1) {
    if (rating === 2) nextInterval = Math.max(1, s.interval * 1.2);
    else if (rating === 3) nextInterval = 5;
    else nextInterval = 9;
  } else {
    if (rating === 2) {
      nextInterval = Math.max(1, s.interval * 1.25);
      nextEase = Math.max(1.3, s.ease - 0.15);
    } else if (rating === 3) {
      nextInterval = Math.max(1, s.interval * s.ease);
    } else {
      nextInterval = Math.max(2, s.interval * s.ease * 1.35);
      nextEase = Math.min(3.1, s.ease + 0.15);
    }
  }

  nextInterval = Math.min(180, Math.round(nextInterval * 10) / 10);

  return {
    due: now + Math.round(nextInterval * DAY_MS),
    interval: nextInterval,
    ease: Math.round(nextEase * 100) / 100,
    reps: s.reps + 1,
    lapses: s.lapses,
  };
}

export function formatNextInterval(prev: FSRSCardState | undefined, rating: ReviewRating): string {
  const next = reviewCard(prev, rating);
  if (next.interval < 0.05) return '10m';
  if (next.interval < 1) return `${Math.round(next.interval * 24)}h`;
  if (next.interval < 30) return `${Math.round(next.interval)}d`;
  return `${(next.interval / 30).toFixed(1)}mo`;
}

export function isCardDue(state: FSRSCardState | undefined): boolean {
  if (!state) return true;
  return state.due <= Date.now();
}
