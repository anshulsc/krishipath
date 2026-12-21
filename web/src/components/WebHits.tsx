import React, { useEffect, useState } from 'react';
import { ExternalLink } from 'lucide-react';
import { searchOpen } from '../lib/openSearch';

/** What ICAR's website and Wikipedia say about something. Needs no Gemini. */
export function WebHits({ query, limit = 4 }: { query: string; limit?: number }) {
  const [answer, setAnswer] = useState<(Awaited<ReturnType<typeof searchOpen>> & { query: string }) | null>(null);
  useEffect(() => {
    let current = true;
    const timer = setTimeout(() => searchOpen(query, limit).then((a) => current && setAnswer({ ...a, query })), 350); // not at every letter
    return () => {
      current = false;
      clearTimeout(timer);
    };
  }, [query]);

  const waiting = answer?.query !== query;
  if (!answer) return <p className="px-4 py-3 text-sm text-[var(--ink-muted)]">Searching ICAR's website and Wikipedia…</p>;
  return (
    <div className={`transition-opacity ${waiting ? 'opacity-50' : ''}`}>
      <ul>
        {answer.found.map((f) => (
          <li key={f.url}>
            <a href={f.url} target="_blank" rel="noreferrer" className="flex items-start gap-3 px-4 py-3 rounded-xl hover:bg-[var(--bg-subtle)]">
              <span className="min-w-0 flex-1">
                <span className="block text-sm font-semibold leading-snug text-[var(--ink-primary)]">{f.title}</span>
                <span className="block text-[13px] text-[var(--worked-ink)]">{f.from}</span>
                {f.text && <span className="mt-1 text-[13px] leading-snug text-[var(--ink-secondary)] line-clamp-3">{f.text}</span>}
              </span>
              <ExternalLink className="w-4 h-4 mt-0.5 shrink-0 text-[var(--ink-muted)]" />
            </a>
          </li>
        ))}
      </ul>
      {!answer.found.length && !waiting && !answer.silent.length && <p className="px-4 py-3 text-sm text-[var(--ink-muted)]">Nothing on ICAR's website or Wikipedia. Fewer words find more.</p>}
      {answer.silent.length > 0 && !waiting && <p className="px-4 py-3 text-sm text-[var(--trap-ink)]">{answer.silent.join(' and ')} did not answer. Try again in a moment.</p>}
    </div>
  );
}
