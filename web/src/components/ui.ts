/** Class names shared by the forms and lists of the reader's own content. */
export const PRIMARY =
  'inline-flex items-center justify-center gap-2 min-h-10 px-4 rounded-md bg-[#2E6A3E] text-white text-sm font-semibold cursor-pointer disabled:opacity-60 disabled:cursor-default';
export const SECONDARY =
  'inline-flex items-center justify-center gap-2 min-h-10 px-4 rounded-md border border-[var(--border-strong)] text-sm font-medium text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer disabled:opacity-60 disabled:cursor-default';
export const SMALL =
  'min-h-8 inline-flex items-center gap-1.5 px-2.5 rounded-md text-xs font-medium border border-[var(--border-strong)] text-[var(--ink-primary)] bg-[var(--bg-elevated)] hover:bg-[var(--bg-subtle)] cursor-pointer disabled:opacity-60 disabled:cursor-default';
export const FIELD =
  'w-full rounded-md border border-[var(--border-strong)] bg-[var(--bg-elevated)] px-3 py-2 text-base text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)]';
export const ICON_BUTTON =
  'w-9 h-9 inline-flex items-center justify-center rounded-md text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer';

export const day = (at: number) => new Date(at).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
/** With the day when it is not today. */
export const clockTime = (at: number) => `${new Date(at).toDateString() === new Date().toDateString() ? 'at' : 'tomorrow at'} ${time(at)}`;
export const duration = (seconds: number) => {
  const minutes = Math.ceil(seconds / 60);
  return minutes < 60 ? `${minutes} min` : `${Math.floor(minutes / 60)} h${minutes % 60 ? ` ${minutes % 60} min` : ''}`;
};
export const time = (at: number) => new Date(at).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit' });
