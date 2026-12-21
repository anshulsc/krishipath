import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  Globe,
  Image as ImageIcon,
  MessageSquare,
  Search,
  X,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { searchCorpus } from '../lib/search';
import type { SearchDoc } from '../types';
import { WebHits } from './WebHits';
import { SMALL } from './ui';

const KIND_LABELS: Record<SearchDoc['kind'], string> = {
  leaf: 'Lesson',
  glossary: 'Glossary',
  abbreviation: 'Abbreviation',
  formula: 'Formula',
  sciname: 'Scientific Name',
  institution: 'Institution',
  scheme: 'Scheme',
  figure: 'Diagram',
  pyq: 'Past Question',
  current_affairs: 'Current Affairs',
  icar: 'ICAR website',
};

const FILTER_LABELS = {
  all: 'All',
  leaf: 'Lessons',
  glossary: 'Glossary',
  formula: 'Formulas',
  figure: 'Diagrams',
  pyq: 'Past Questions',
  current_affairs: 'Current Affairs',
  web: 'ICAR website and Wikipedia',
} as const;

export function CommandPalette() {
  const {
    cmdPaletteOpen,
    setCmdPaletteOpen,
    searchIndex,
    navigateToLeaf,
    setActiveTab,
    triggerAiChat,
  } = useApp();

  const [query, setQuery] = useState('');
  const [kindFilter, setKindFilter] = useState<keyof typeof FILTER_LABELS>('all');
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (cmdPaletteOpen) {
      setTimeout(() => inputRef.current?.focus(), 30);
    } else {
      setQuery('');
      setKindFilter('all');
    }
  }, [cmdPaletteOpen]);

  const hits = useMemo(() => {
    if (!query.trim() || kindFilter === 'web') return [];
    return searchCorpus(searchIndex, query, {
      limit: kindFilter === 'all' ? 8 : 16,
      kinds: kindFilter === 'all' ? undefined : [kindFilter],
    });
  }, [searchIndex, query, kindFilter]);

  if (!cmdPaletteOpen) return null;

  const openHit = (doc: SearchDoc) => {
    setCmdPaletteOpen(false);
    if (doc.leafId) {
      navigateToLeaf(doc.leafId, { subTab: doc.kind === 'figure' ? 'visuals' : 'notes' });
    } else if (doc.kind === 'current_affairs') {
      setActiveTab('current-affairs');
    } else {
      setActiveTab('vaults');
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/45 backdrop-blur-xs flex items-start justify-center pt-[10vh] px-4"
      onClick={() => setCmdPaletteOpen(false)}
    >
      <div
        className="w-full max-w-2xl rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-strong)] shadow-2xl overflow-hidden"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Search Input */}
        <div className="flex items-center gap-3 px-4 py-3.5 border-b border-[var(--border-subtle)]">
          <Search className="w-5 h-5 text-[var(--ink-muted)] shrink-0" />
          <input
            ref={inputRef}
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search the book, ICAR's website and Wikipedia"
            aria-label="Search"
            className="w-full bg-transparent text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] text-sm sm:text-base outline-none"
          />
          <button
            type="button"
            onClick={() => setCmdPaletteOpen(false)}
            className="p-1 rounded-lg hover:bg-[var(--bg-subtle)] text-[var(--ink-muted)] cursor-pointer"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Kind Filter Chips */}
        <div className="flex items-center gap-1.5 px-4 py-2 bg-[var(--bg-subtle)]/50 border-b border-[var(--border-subtle)] overflow-x-auto">
          {(['all', 'leaf', 'glossary', 'formula', 'figure', 'pyq', 'current_affairs', 'web'] as const).map(
            (k) => (
              <button
                key={k}
                type="button"
                onClick={() => setKindFilter(k)}
                className={`px-2.5 py-1 rounded-full text-[11px] font-semibold shrink-0 cursor-pointer transition-colors ${
                  kindFilter === k
                    ? 'bg-[#2E6A3E] text-white'
                    : 'bg-[var(--bg-surface)] text-[var(--ink-secondary)] border border-[var(--border-subtle)] hover:bg-[var(--bg-subtle)]'
                }`}
              >
                {FILTER_LABELS[k]}
              </button>
            )
          )}
        </div>

        {/* Results */}
        <div className="max-h-[54vh] overflow-y-auto divide-y divide-[var(--border-subtle)]">
          {query.trim() && (
            <div className="p-2.5 bg-[var(--bg-subtle)]/40 flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={() => {
                  setCmdPaletteOpen(false);
                  triggerAiChat(query, { mode: 'hybrid' });
                }}
                className={`${SMALL} !rounded-full`}
              >
                <MessageSquare className="w-3.5 h-3.5" />
                Ask the Study Assistant
              </button>
              <button
                type="button"
                onClick={() => {
                  setCmdPaletteOpen(false);
                  triggerAiChat(query, { mode: 'web' });
                }}
                className={`${SMALL} !rounded-full`}
              >
                <Globe className="w-3.5 h-3.5" />
                Ask with Google search
              </button>
            </div>
          )}

          {!query.trim() && (
            <div className="p-5 text-xs text-[var(--ink-muted)] space-y-2">
              <p className="font-semibold text-[var(--ink-secondary)]">Try searching:</p>
              <div className="flex flex-wrap gap-1.5">
                {[
                  'Essential plant nutrients',
                  'मृदा बनावट',
                  'Gypsum requirement',
                  'CRISPR',
                  'PPV&FR Act',
                  'MSP CACP',
                  'USLE',
                  'Oryza sativa',
                  'PMFBY',
                ].map((sample) => (
                  <button
                    key={sample}
                    type="button"
                    onClick={() => setQuery(sample)}
                    className="px-2.5 py-1 rounded-lg bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-[var(--ink-primary)] cursor-pointer"
                  >
                    {sample}
                  </button>
                ))}
              </div>
            </div>
          )}

          {query.trim() && hits.length === 0 && kindFilter !== 'web' && (
            <p className="px-4 py-3 text-sm text-[var(--ink-muted)]">Nothing in the book for “{query}”.</p>
          )}

          {hits.map(({ doc, snippet }) => (
            <button
              key={doc.id}
              type="button"
              onClick={() => openHit(doc)}
              className="w-full text-left px-4 py-3 hover:bg-[var(--bg-subtle)]/70 transition-colors flex items-start gap-3 cursor-pointer"
            >
              <div className="mt-0.5 shrink-0">
                {doc.kind === 'figure' ? (
                  <ImageIcon className="w-4 h-4 text-[#1B6B66]" />
                ) : doc.kind === 'current_affairs' ? (
                  <Globe className="w-4 h-4 text-[#2C5880]" />
                ) : (
                  <BookOpen className="w-4 h-4 text-[#2E6A3E]" />
                )}
              </div>
              <div className="min-w-0 flex-1">
                <div className="flex items-center gap-2 flex-wrap">
                  <span className="text-[10px] font-mono-code uppercase font-semibold px-1.5 py-0.5 rounded bg-[var(--bg-subtle)] text-[var(--ink-secondary)]">
                    {KIND_LABELS[doc.kind]}
                  </span>
                  {doc.sectionNum && (
                    <span className="text-[11px] font-mono-code font-semibold text-[#2E6A3E]">
                      §{doc.sectionNum}
                    </span>
                  )}
                  <span className="text-sm font-semibold text-[var(--ink-primary)] truncate">
                    {doc.title}
                  </span>
                  {doc.hindi && (
                    <span className="text-xs font-hindi text-[var(--ink-muted)]">({doc.hindi})</span>
                  )}
                </div>
                {snippet && (
                  <p className="text-xs text-[var(--ink-muted)] line-clamp-2 mt-1">{snippet}</p>
                )}
              </div>
              <ArrowRight className="w-4 h-4 text-[var(--ink-muted)] shrink-0 mt-1" />
            </button>
          ))}
          {query.trim().length > 2 && (kindFilter === 'all' || kindFilter === 'web') && (
            <section aria-label="Beyond the book" className="py-2">
              <h2 className="px-4 pt-2 font-editorial font-semibold">Beyond the book</h2>
              <WebHits query={query.trim()} />
            </section>
          )}
        </div>
      </div>
    </div>
  );
}
