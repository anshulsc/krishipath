import React, { useMemo, useState } from 'react';
import { ExternalLink, RotateCcw } from 'lucide-react';
import { forgetDeleted, saveLines, useLineState } from '../lib/lineStore';
import { historyOf, sourcesOf, type Change, type OneLiner, type Source } from '../lib/oneLiners';
import { day, SECONDARY, SMALL, time } from './ui';

const count = (n: number) => `${n} ${n === 1 ? 'line' : 'lines'}`;
const by = (who: 'you' | 'assistant') => (who === 'you' ? 'you' : 'the assistant');

/** What is worth knowing about a line beyond its words, in a few of them. Empty for most lines. */
export function noteOn(line: OneLiner): string {
  const videos = sourcesOf(line).filter((s) => s.video).length;
  return [videos > 1 && `In ${videos} videos`, line.past?.length && `Edited ${line.past.length === 1 ? 'once' : `${line.past.length} times`}`].filter(Boolean).join(', ');
}
export const disagrees = (line: OneLiner) => line.also?.some((s) => s.a) ?? false;

/** Where a line came from, what other videos answer, and its earlier versions. */
export function LineDetails({ line, onSave }: { line: OneLiner; onSave?: (l: OneLiner) => void }) {
  const settle = (from: Source, a: string) => onSave?.({ ...line, a, also: line.also!.map((s) => (s === from ? { ...s, a: undefined } : s)) });
  return (
    <div className="mt-2 rounded-md bg-[var(--bg-subtle)] p-3 space-y-3 text-sm text-[var(--ink-secondary)]">
      <ul className="space-y-2" aria-label="Where it is from">
        {sourcesOf(line).map((s) => (
          <li key={s.url}>
            <a href={s.url} target="_blank" rel="noreferrer" className="inline-flex items-start gap-1.5 underline underline-offset-2 break-words">
              <ExternalLink className="w-3.5 h-3.5 mt-1 shrink-0" /> {s.video ?? new URL(s.url).hostname}
            </a>
            {s.at > 0 && <span className="text-[var(--ink-muted)]"> {day(s.at)}</span>}
            {s.a && (
              <div className="mt-1 pl-5">
                <p>
                  Answers: <strong className="text-[var(--trap-ink)]">{s.a}</strong>
                </p>
                {onSave && (
                  <div className="flex flex-wrap gap-2 mt-1.5">
                    <button type="button" onClick={() => settle(s, s.a!)} className={SMALL}>
                      Use this answer
                    </button>
                    <button type="button" onClick={() => settle(s, line.a)} className={SMALL}>
                      Keep mine
                    </button>
                  </div>
                )}
              </div>
            )}
          </li>
        ))}
      </ul>
      {line.at && !line.url && <p className="text-[var(--ink-muted)]">Added {day(line.at)}</p>}
      {!!line.past?.length && (
        <ol className="space-y-2" aria-label="Earlier versions">
          {[...line.past].reverse().map((p) => (
            <li key={p.at}>
              <p className="text-xs text-[var(--ink-muted)]">
                Until {day(p.at)}, {time(p.at)}, changed by {by(p.by)}
              </p>
              <p>
                {p.q} <strong>{p.a}</strong>
              </p>
              {onSave && (
                <button type="button" onClick={() => onSave({ ...line, q: p.q, a: p.a })} className={`${SMALL} mt-1`}>
                  <RotateCcw className="w-3.5 h-3.5" /> Bring back
                </button>
              )}
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}

const KINDS = { all: 'Everything', added: 'Added', edited: 'Edited', deleted: 'Deleted' };
const PAGE = 60;

/** All changes to the list, newest first, each of them reversible. */
export function LineHistory() {
  const { all, starters } = useLineState();
  const [kind, setKind] = useState<keyof typeof KINDS>('all');
  const [shown, setShown] = useState(PAGE);
  const [sure, setSure] = useState(false);
  const changes = useMemo(() => historyOf(all), [all]);
  const wanted = changes.filter((c) => kind === 'all' || c.kind === kind);
  const ready = useMemo(() => new Set(starters.map((l) => l.id)), [starters]);
  const gone = all.filter((l) => l.deleted && !ready.has(l.id)).length;

  const entry = (c: Change) => {
    const [line] = c.lines;
    if (c.kind === 'edited') {
      const now = line.q === c.before!.q && line.a === c.before!.a;
      return (
        <>
          <p className="text-[var(--ink-muted)] line-through decoration-1">
            {c.before!.q} {c.before!.a}
          </p>
          <p>
            {c.after!.q} <strong className="text-[var(--fact-ink)]">{c.after!.a}</strong>
          </p>
          {!line.deleted && !now && (
            <button type="button" onClick={() => saveLines([{ ...line, q: c.before!.q, a: c.before!.a }], 'you')} className={`${SMALL} mt-1.5`}>
              <RotateCcw className="w-3.5 h-3.5" /> Bring back the old words
            </button>
          )}
        </>
      );
    }
    const list = c.lines.map((l) => (
      <li key={l.id}>
        {l.q} <strong className="text-[var(--fact-ink)]">{l.a}</strong>
      </li>
    ));
    return (
      <>
        {list.length > 3 ? (
          <details>
            <summary className="cursor-pointer text-[var(--ink-secondary)]">Show the lines</summary>
            <ul className="mt-1.5 space-y-1.5">{list}</ul>
          </details>
        ) : (
          <ul className="space-y-1.5">{list}</ul>
        )}
        {c.kind === 'deleted' && (
          <button type="button" onClick={() => saveLines(c.lines.map((l) => ({ ...l, deleted: undefined })))} className={`${SMALL} mt-1.5`}>
            <RotateCcw className="w-3.5 h-3.5" /> Bring back
          </button>
        )}
      </>
    );
  };
  const title = (c: Change) => {
    if (c.kind === 'edited') return `Edited by ${by(c.before!.by)}`;
    if (c.kind === 'deleted') return `${count(c.lines.length)} deleted`;
    return `${count(c.lines.length)} added${c.video ? ` from ${c.video}` : ''}`;
  };

  return (
    <section className="space-y-4">
      <div role="group" aria-label="Show" className="flex flex-wrap gap-2">
        {Object.entries(KINDS).map(([k, name]) => (
          <button
            key={k}
            type="button"
            aria-pressed={kind === k}
            onClick={() => setKind(k as keyof typeof KINDS)}
            className={`${SECONDARY} !px-3 ${kind === k ? '!border-[var(--accent-default)] !text-[var(--accent-default)] !font-semibold' : ''}`}
          >
            {name}
          </button>
        ))}
      </div>
      {wanted.length === 0 && <p className="text-sm text-[var(--ink-muted)]">Nothing here yet. Lines you add, change or delete show up here.</p>}
      <ol>
        {wanted.slice(0, shown).map((c, i) => (
          <li key={`${c.kind}${c.at}${c.lines[0].id}`}>
            {(i === 0 || day(c.at) !== day(wanted[i - 1].at)) && (
              <h2 className="text-sm font-semibold text-[var(--ink-secondary)] pt-4 pb-1.5 border-b border-[var(--border-strong)]">{c.at ? day(c.at) : 'Earlier'}</h2>
            )}
            <div className="flex gap-3 py-3 border-b border-[var(--border-subtle)] text-[15px] leading-snug">
              <span className="w-16 shrink-0 text-xs pt-0.5 text-[var(--ink-muted)] tabular-nums">{c.at ? time(c.at) : ''}</span>
              <div className="flex-1 min-w-0 break-words space-y-1">
                <p className="text-sm font-semibold">{title(c)}</p>
                {entry(c)}
              </div>
            </div>
          </li>
        ))}
      </ol>
      {wanted.length > shown && (
        <button type="button" onClick={() => setShown(shown + PAGE)} className={SECONDARY}>
          Show older changes
        </button>
      )}
      {gone > 0 && (
        <p className="text-sm text-[var(--ink-muted)]">
          {sure ? `Remove ${count(gone)} for good? This can not be undone. ` : `${count(gone)} of your own are kept here after deletion. `}
          <button
            type="button"
            onClick={() => {
              if (sure) forgetDeleted();
              setSure(!sure);
            }}
            className="font-medium underline underline-offset-2 text-[var(--trap-ink)] cursor-pointer"
          >
            {sure ? 'Yes, remove them' : 'Remove for good'}
          </button>
          {sure && (
            <button type="button" onClick={() => setSure(false)} className="ml-3 underline underline-offset-2 cursor-pointer">
              Keep them
            </button>
          )}
        </p>
      )}
    </section>
  );
}
