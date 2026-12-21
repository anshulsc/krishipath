import React, { useEffect, useState } from 'react';
import { ChevronRight, ExternalLink } from 'lucide-react';
import { loadIcarSite, type IcarPage } from '../lib/openSearch';
import { day } from './ui';

/** ICAR's website by section, with every institute. `query` narrows it down. */
export function IcarMap({ query }: { query: string }) {
  const [site, setSite] = useState<{ checked: string; pages: IcarPage[] } | null>(null);
  const [error, setError] = useState('');
  useEffect(() => {
    loadIcarSite().then(setSite, (e) => setError(e.message));
  }, []);
  if (error) return <p role="alert" className="text-sm text-[var(--trap-ink)]">{error}</p>;
  if (!site) return null;

  const wanted = query.trim().toLowerCase();
  const pages = site.pages.filter((p) => !wanted || `${p.title} ${p.section} ${p.text}`.toLowerCase().includes(wanted));
  const sections = [...new Set(pages.map((p) => p.section))];
  return (
    <section className="space-y-4">
      <div>
        <h2 className="font-editorial text-xl font-semibold">ICAR website</h2>
        <p className="text-sm text-[var(--ink-muted)]">
          All pages of icar.org.in by section, and all institutes with their own websites. Read on {day(Date.parse(site.checked))}.
        </p>
      </div>
      {!pages.length && <p className="text-sm text-[var(--ink-muted)]">No page of ICAR's website has “{query}” in it.</p>}
      <div className="rounded-[20px] border border-[var(--border-strong)] divide-y divide-[var(--border-subtle)] overflow-hidden">
        {sections.map((section) => {
          const inside = pages.filter((p) => p.section === section);
          return (
            <details key={`${section} ${wanted}`} open={!!wanted && pages.length < 30} className="group">
              <summary className="flex items-center gap-3 min-h-13 px-4 cursor-pointer list-none [&::-webkit-details-marker]:hidden hover:bg-[var(--bg-subtle)]">
                <ChevronRight className="w-4 h-4 shrink-0 text-[var(--ink-muted)] transition-transform group-open:rotate-90" />
                <span className="flex-1 font-medium">{section}</span>
                <span className="text-sm text-[var(--ink-muted)] tabular-nums">{inside.length}</span>
              </summary>
              <ul className="pb-2">
                {inside.map((p) => (
                  <li key={p.section + p.url + p.title}>
                    <a href={p.url} target="_blank" rel="noreferrer" className="flex items-start gap-3 pl-11 pr-4 py-2 hover:bg-[var(--bg-subtle)]">
                      <span className="flex-1 min-w-0">
                        <span className="block text-sm font-medium leading-snug text-[var(--accent-default)]">{p.title}</span>
                        {p.text && <span className="text-[13px] leading-snug text-[var(--ink-muted)] line-clamp-2">{p.text.slice(0, 220)}</span>}
                      </span>
                      <ExternalLink className="w-4 h-4 mt-0.5 shrink-0 text-[var(--ink-muted)]" />
                    </a>
                  </li>
                ))}
              </ul>
            </details>
          );
        })}
      </div>
    </section>
  );
}
