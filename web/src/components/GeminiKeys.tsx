import React, { useEffect, useState } from 'react';
import { ExternalLink, KeyRound, Loader2, Plus, ShieldCheck } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { addKey, changeKey, checkKey, FREE_HOURS, keyInUse, nextReset, poolOf, refreshKeys, removeKey, restOf, putFirst, useKeys, type GeminiKey, type Use } from '../lib/geminiKeys';
import { clockTime, duration, FIELD, PRIMARY, SMALL } from './ui';

export const keyName = (k: GeminiKey) => k.name || `key …${k.key.slice(-4)}`;

/** Asks Google whether the key works before it goes into the list. */
export function AddKey({ named = false, onDone }: { named?: boolean; onDone?: () => void }) {
  const { chatModel } = useApp().state.settings;
  const [key, setKey] = useState('');
  const [name, setName] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const add = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError('');
    try {
      await addKey(key.trim(), name.trim(), chatModel);
      setKey('');
      setName('');
      onDone?.();
    } catch (problem) {
      setError((problem as Error).message);
    }
    setBusy(false);
  };
  return (
    <form onSubmit={add} className="space-y-2.5">
      <input type="password" autoComplete="off" value={key} onChange={(e) => setKey(e.target.value)} aria-label="Google AI Studio key" placeholder="Paste the key here" required className={FIELD} />
      {named && <input value={name} onChange={(e) => setName(e.target.value)} aria-label="Name of the key" placeholder="Name, such as: my second account" maxLength={40} className={FIELD} />}
      {error && <p role="alert" className="text-sm text-[var(--trap-ink)]">{error}</p>}
      <div className="flex items-center justify-between gap-3">
        <a href="https://aistudio.google.com/apikey" target="_blank" rel="noreferrer" className="inline-flex items-center gap-1.5 min-h-10 text-sm underline underline-offset-2">
          Get a free key <ExternalLink className="w-3.5 h-3.5" />
        </a>
        <button type="submit" disabled={busy} className={PRIMARY}>
          {busy && <Loader2 className="w-4 h-4 animate-spin" />} Add key
        </button>
      </div>
    </form>
  );
}

const USES: { use: Use; label: string }[] = [
  { use: 'text', label: 'Answers and lines' },
  { use: 'video', label: 'YouTube videos' },
  { use: 'search', label: 'Google searches' },
  { use: 'voice', label: 'Voice calls' },
];

/** What one key did today, and what Google refuses it. */
function Usage({ k }: { k: GeminiKey }) {
  const { chatModel, liveVoiceModel } = useApp().state.settings;
  const rows = USES.flatMap(({ use, label }) => {
    const model = use === 'voice' ? liveVoiceModel : chatModel;
    const n = k.requests[poolOf(model, use)] ?? 0;
    const rest = restOf(k, poolOf(model, use));
    if (!n && !rest) return [];
    const most = use === 'video' ? FREE_HOURS * 3600 : use === 'text' ? k.most[model] : 0;
    // Google counts all requests to a model together.
    const used = use === 'video' ? k.video : use === 'text' ? USES.reduce((sum, u) => sum + (k.requests[poolOf(model, u.use)] ?? 0), 0) : n;
    const over = rest?.why === 'day-limit';
    // Used up, but with less counted here: the rest went to another device or app.
    const amount = use === 'video' ? `${duration(k.video)}${over ? '' : ` of about ${FREE_HOURS} h`}` : most ? (over ? `limit ${most} a day` : `${used} of ${most} requests`) : String(n);
    return [{ label: use === 'text' && most ? 'All requests' : label, amount, rest, part: over ? 1 : most ? Math.min(1, used / most) : undefined }];
  });
  if (!rows.length) return <p className="text-[13px] text-[var(--ink-muted)]">Not used today.</p>;
  return (
    <ul className="space-y-2">
      {rows.map(({ label, amount, rest, part }) => (
        <li key={label} className="text-[13px]">
          <div className="flex flex-wrap justify-between gap-x-3">
            <span>{label}</span>
            <span className="text-[var(--ink-muted)] tabular-nums">{amount}</span>
          </div>
          {part !== undefined && (
            <div className="mt-1 h-1.5 rounded-full bg-[var(--border-subtle)] overflow-hidden">
              <div className="h-full rounded-full" style={{ width: `${part * 100}%`, background: rest ? 'var(--ink-muted)' : 'var(--fact-border)' }} />
            </div>
          )}
          {rest && (
            <p className="mt-1 font-medium">
              {rest.why === 'day-limit' ? `Used up, free again ${clockTime(rest.until)}` : 'Used up for this minute'}
            </p>
          )}
        </li>
      ))}
    </ul>
  );
}

function KeyCard({ k, place, inUse, onRemove }: { k: GeminiKey; place: number; inUse: boolean; onRemove: () => void }) {
  const { chatModel } = useApp().state.settings;
  const [shown, setShown] = useState(false);
  const [name, setName] = useState<string | null>(null);
  const [said, setSaid] = useState('');
  const broken = restOf(k, 'all');
  const again = () => {
    setSaid('Asking Google');
    checkKey(k.key, chatModel).then(
      () => {
        changeKey(k.key, () => ({ rests: {} }));
        setSaid('');
      },
      (e: Error) => setSaid(e.message)
    );
  };
  return (
    <li className="rounded-2xl border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-4 space-y-3">
      <div className="flex items-start gap-3">
        <span aria-label={`Number ${place}`} className="w-6 h-6 shrink-0 rounded-full bg-[var(--bg-subtle)] text-[13px] font-semibold flex items-center justify-center tabular-nums">
          {place}
        </span>
        <div className="flex-1 min-w-0">
          {name === null ? (
            <p className="text-[15px] font-semibold leading-6 break-words">{k.name || `Key ${place}`}</p>
          ) : (
            <form
              className="flex gap-2"
              onSubmit={(e) => {
                e.preventDefault();
                changeKey(k.key, () => ({ name: name.trim() }));
                setName(null);
              }}
            >
              <input autoFocus value={name} onChange={(e) => setName(e.target.value)} aria-label="Name of the key" maxLength={40} className={FIELD} />
              <button type="submit" className={PRIMARY}>Save</button>
            </form>
          )}
          <button type="button" onClick={() => setShown(!shown)} aria-label={shown ? 'Hide the key' : 'Show the key'} className="min-h-7 text-left text-xs font-mono-code text-[var(--ink-muted)] break-all cursor-pointer">
            {shown ? k.key : `•••• ${k.key.slice(-4)}`}
          </button>
        </div>
        {broken ? (
          <span className="shrink-0 rounded-full px-2.5 py-1 text-xs font-semibold bg-[var(--trap-bg)] text-[var(--trap-ink)]">Does not work</span>
        ) : (
          inUse && <span className="shrink-0 rounded-full px-2.5 py-1 text-xs font-semibold bg-[var(--fact-bg)] text-[var(--fact-ink)]">In use</span>
        )}
      </div>
      {broken ? <p className="text-[13px]">{said || 'Google refuses this key. Check it again, or replace it with a new one.'}</p> : <Usage k={k} />}
      <div className="flex flex-wrap gap-2">
        {broken && <button type="button" onClick={again} className={SMALL}>Check again</button>}
        {place > 1 && <button type="button" onClick={() => putFirst(k.key)} className={SMALL}>Use first</button>}
        <button type="button" onClick={() => setName(name === null ? k.name : null)} className={SMALL}>Rename</button>
        <button type="button" onClick={onRemove} className={SMALL}>Remove</button>
      </div>
    </li>
  );
}

/** All keys with what they did today. */
export function GeminiKeys() {
  const keys = useKeys();
  const { chatModel } = useApp().state.settings;
  const [adding, setAdding] = useState(false);
  const [undo, setUndo] = useState<(() => void) | null>(null);
  const [, tick] = useState(0);
  // A limit for a minute ends by itself, and a page that stayed open overnight has yesterday's numbers.
  useEffect(() => {
    refreshKeys();
    const timer = setInterval(() => tick((n) => n + 1), 5000);
    return () => clearInterval(timer);
  }, []);
  const remove = (key: string) => {
    const back = removeKey(key);
    setUndo(() => back);
  };
  const inUse = keyInUse(keys, poolOf(chatModel, 'text'));

  return (
    <div className="space-y-3">
      <div>
        <h3 className="flex items-center gap-2 text-base font-semibold">
          <KeyRound className="w-4.5 h-4.5 text-[var(--accent-default)]" /> Gemini keys
        </h3>
        <p className="mt-1 text-[13px] leading-snug text-[var(--ink-muted)]">
          {keys.length > 1
            ? 'Used from the top. When one is used up, the next takes over by itself.'
            : keys.length
              ? 'Add a second key, and it takes over when this one is used up.'
              : 'The assistant needs a key from Google AI Studio. It is free.'}
        </p>
      </div>
      {keys.length > 0 && (
        <ul className="space-y-3">
          {keys.map((k, i) => (
            <KeyCard key={k.key} k={k} place={i + 1} inUse={k === inUse} onRemove={() => remove(k.key)} />
          ))}
        </ul>
      )}
      {undo && (
        <p role="status" className="text-sm rounded-md px-3 py-2 bg-[var(--fact-bg)] text-[var(--fact-ink)]">
          Key removed.
          <button
            type="button"
            onClick={() => {
              undo();
              setUndo(null);
            }}
            className="ml-2 font-semibold underline cursor-pointer"
          >
            Undo
          </button>
        </p>
      )}
      {adding || !keys.length ? (
        <AddKey named onDone={() => setAdding(false)} />
      ) : (
        <button type="button" onClick={() => setAdding(true)} className={SMALL}>
          <Plus className="w-4 h-4" /> Add a key
        </button>
      )}
      {keys.length > 0 && (
        <p className="text-xs leading-relaxed text-[var(--ink-muted)]">
          Google does not tell how much is left. These are the numbers of this device today, and the 8 hours are for free keys. Daily limits start again {clockTime(nextReset())}. Google shows{' '}
          <a href="https://aistudio.google.com/rate-limit" target="_blank" rel="noreferrer" className="underline underline-offset-2">
            the exact limits
          </a>{' '}
          of each account. Keys of the same Google project share one limit.
        </p>
      )}
      <p className="text-xs leading-relaxed text-[var(--ink-muted)] flex items-start gap-1.5">
        <ShieldCheck className="w-4 h-4 text-[var(--fact-border)] shrink-0" />
        Keys stay in this browser and go only to Google. They are not in backups, so add them on each device.
      </p>
    </div>
  );
}
