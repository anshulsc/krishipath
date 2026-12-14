import React, { useMemo, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  ClipboardCheck,
  Download,
  Flag,
  Globe,
  Layers,
  Library,
  Loader2,
  Mic,
  StickyNote,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { loadChapter } from '../lib/data';
import type { ChapterData } from '../types';
import { ChapterPdfModal } from './ChapterPdfModal';

export function Dashboard() {
  const {
    manifest,
    state,
    setActiveTab,
    navigateToLeaf,
    navigateToChapter,
    triggerAiVoice,
    setAiDockTab,
    setAiOpen,
  } = useApp();

  const [pdfChapter, setPdfChapter] = useState<ChapterData | null>(null);
  const [loadingPdfId, setLoadingPdfId] = useState<string | null>(null);

  const stats = useMemo(() => {
    if (!manifest) return null;
    const pLeaves = manifest.books.prelims.parts.flatMap((p) =>
      p.chapters.flatMap((c) => c.topics.flatMap((t) => t.leaves))
    );
    const mLeaves = manifest.books.mains.parts.flatMap((p) =>
      p.chapters.flatMap((c) => c.topics.flatMap((t) => t.leaves))
    );
    const allLeaves = [...pLeaves, ...mLeaves];
    const mastered = allLeaves.filter((l) => state.leafStatus[l.id] === 'mastered').length;
    const weakLeaves = allLeaves.filter((l) => state.leafStatus[l.id] === 'weak');
    const target = new Date(state.settings.examDate || '2027-03-15');
    const daysLeft = Math.max(
      1,
      Math.ceil((target.getTime() - Date.now()) / (24 * 60 * 60 * 1000))
    );
    return {
      totalLeaves: allLeaves.length,
      mastered,
      pct: Math.round((mastered / Math.max(1, allLeaves.length)) * 100),
      weakLeaves,
      daysLeft,
    };
  }, [manifest, state]);

  if (!manifest || !stats) {
    return (
      <div className="p-12 text-center text-sm text-[var(--ink-muted)]">
        Opening your study bookshelf…
      </div>
    );
  }

  const lastLeafObj = manifest.books[state.lastVisited.bookId].parts
    .flatMap((p) => p.chapters)
    .flatMap((c) => c.topics)
    .flatMap((t) => t.leaves)
    .find((l) => l.id === state.lastVisited.leafId);

  const openChapterPdf = async (unitId: string) => {
    setLoadingPdfId(unitId);
    try {
      const ch = await loadChapter(unitId);
      setPdfChapter(ch);
    } finally {
      setLoadingPdfId(null);
    }
  };

  return (
    <div className="min-h-[calc(100vh-3rem)] desk-surface py-6 sm:py-9 px-4 sm:px-6 pb-24">
      <div className="max-w-5xl mx-auto space-y-9">
        {/* Editorial Open-Book Welcome Card */}
        <section
          className="relative overflow-hidden rounded-2xl bg-[var(--bg-canvas)] border border-[var(--border-subtle)] border-t-[4px] border-t-[#1F6B45] p-6 sm:p-8 flex flex-col md:flex-row md:items-center justify-between gap-6"
          style={{ boxShadow: 'var(--shadow-book)' }}
        >
          <div className="space-y-3 max-w-xl">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="px-2.5 py-0.5 rounded-full bg-[#1F6B45]/12 text-[#1F6B45] dark:text-emerald-300 text-[11px] font-bold uppercase tracking-wider">
                ICAR T-3 &amp; T-4 (2026) · SSC-Style Complete Bookshelf
              </span>
              <span className="text-[11px] font-semibold text-[var(--ink-muted)]">
                Day {state.streakDays} streak
              </span>
            </div>
            <h1 className="font-editorial text-2xl sm:text-[2rem] font-bold text-[var(--ink-primary)] leading-tight tracking-tight">
              Pick Up Right Where You Left Off
            </h1>
            <p className="text-sm text-[var(--ink-secondary)] leading-relaxed">
              Every chapter written in depth from zero to topper — read cleanly like a printed book,
              export any chapter to PDF, save Gemini answers as lesson notes, or practice CBT mocks.
            </p>
            <div className="flex flex-wrap items-center gap-2.5 pt-1">
              <button
                type="button"
                onClick={() => navigateToLeaf(state.lastVisited.leafId, { subTab: 'notes' })}
                className="px-4 py-2.5 rounded-xl bg-[#1F6B45] hover:opacity-95 text-white text-xs sm:text-sm font-bold flex items-center gap-2 cursor-pointer shadow-sm transition-all"
              >
                <BookOpen className="w-4 h-4" />
                {lastLeafObj ? `Continue: ${lastLeafObj.title.slice(0, 34)}` : 'Start Reading Book'}
                <ArrowRight className="w-4 h-4" />
              </button>
              <button
                type="button"
                onClick={() => triggerAiVoice('doubt')}
                className="px-4 py-2.5 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-strong)] text-[var(--ink-primary)] text-xs sm:text-sm font-semibold hover:bg-[var(--bg-subtle)] flex items-center gap-1.5 cursor-pointer transition-colors"
              >
                <Mic className="w-4 h-4 text-[#1F6B45] dark:text-emerald-300" /> Gemini Voice
              </button>
              {state.savedNotes.length > 0 && (
                <button
                  type="button"
                  onClick={() => {
                    setAiDockTab('notes');
                    setAiOpen(true);
                  }}
                  className="px-3.5 py-2.5 rounded-xl bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-[var(--ink-primary)] text-xs sm:text-sm font-semibold flex items-center gap-1.5 cursor-pointer transition-colors"
                >
                  <StickyNote className="w-4 h-4 text-[#1F6B45] dark:text-emerald-300" />
                  Saved Notes ({state.savedNotes.length})
                </button>
              )}
            </div>
          </div>

          {/* Crisp Progress Card */}
          <div className="md:w-64 shrink-0 p-4 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-2.5 shadow-2xs">
            <div className="flex items-baseline justify-between">
              <span className="text-xs font-semibold text-[var(--ink-muted)]">Overall Syllabus</span>
              <span className="font-mono-code font-bold text-xl text-[#1F6B45] dark:text-emerald-300">
                {stats.pct}%
              </span>
            </div>
            <div className="h-2.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
              <div
                className="h-full rounded-full bg-gradient-to-r from-[#1F6B45] to-[#34A853] transition-all"
                style={{ width: `${stats.pct}%` }}
              />
            </div>
            <div className="flex items-center justify-between text-[11px] text-[var(--ink-muted)] font-mono-code">
              <span>
                {stats.mastered} / {stats.totalLeaves} lessons
              </span>
              <span>{stats.daysLeft}d left</span>
            </div>
          </div>
        </section>

        {/* Weak Lessons Reminder (only shown when flagged) */}
        {stats.weakLeaves.length > 0 && (
          <section className="p-4 rounded-2xl bg-[var(--bg-canvas)] border border-rose-500/30 space-y-2">
            <div className="text-xs font-bold text-rose-700 dark:text-rose-400 flex items-center gap-1.5">
              <Flag className="w-3.5 h-3.5" /> Lessons Flagged to Revisit ({stats.weakLeaves.length})
            </div>
            <div className="flex flex-wrap gap-2">
              {stats.weakLeaves.slice(0, 8).map((lf) => (
                <button
                  key={lf.id}
                  type="button"
                  onClick={() => navigateToLeaf(lf.id)}
                  className="px-3 py-1 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs font-medium text-[var(--ink-primary)] hover:border-rose-500 cursor-pointer"
                >
                  {lf.sectionNum} · {lf.title}
                </button>
              ))}
            </div>
          </section>
        )}

        {/* VOLUME 1: PAPER-I PRELIMINARY EXAMINATION */}
        <section className="space-y-3.5">
          <div className="flex items-baseline justify-between gap-2 flex-wrap">
            <div>
              <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
                Volume 1 · Paper-I Preliminary Exam
              </h2>
              <p className="text-xs text-[var(--ink-muted)]">
                Complete SSC-pattern detailed syllabus (GK, English, Quant &amp; Agriculture) — taught from zero at an accessible, lower-than-SSC-CGL level · 100 Qs · 60 min · +1 / −0.25 (Qualifying)
              </p>
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
            {manifest.books.prelims.parts
              .flatMap((p) => p.chapters)
              .map((ch) => {
                const leaves = ch.topics.flatMap((t) => t.leaves);
                const done = leaves.filter((l) => state.leafStatus[l.id] === 'mastered').length;
                const pct = Math.round((done / Math.max(1, leaves.length)) * 100);
                return (
                  <div
                    key={ch.unitId}
                    className="rounded-2xl bg-[var(--bg-canvas)] border border-[var(--border-subtle)] overflow-hidden flex flex-col justify-between shadow-xs hover:shadow-md hover:-translate-y-0.5 hover:border-[var(--border-strong)] transition-all duration-200"
                  >
                    <div className="flex">
                      <div
                        className="w-2 shrink-0"
                        style={{ backgroundColor: `#${ch.accent.dark}` }}
                      />
                      <div className="p-5 flex-1 space-y-2.5">
                        <div className="flex items-center justify-between text-[11px] font-bold">
                          <span
                            className="accent-readable uppercase tracking-wide"
                            style={{ color: `#${ch.accent.dark}` }}
                          >
                            Chapter {ch.number}
                          </span>
                          <span className="font-mono-code text-[var(--ink-muted)]">
                            {done}/{leaves.length} lessons · {ch.stats.practiceMcqs + ch.stats.pyqs} Qs
                          </span>
                        </div>
                        <h3 className="font-editorial text-[1.18rem] font-bold text-[var(--ink-primary)] leading-snug">
                          {ch.title}
                        </h3>
                        <p className="text-xs text-[var(--ink-secondary)] leading-relaxed">
                          {ch.subtitle}
                        </p>
                        <div className="h-1.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
                          <div
                            className="h-full rounded-full"
                            style={{ width: `${pct}%`, backgroundColor: `#${ch.accent.dark}` }}
                          />
                        </div>
                        <div className="flex items-center justify-between gap-2 pt-2">
                          <button
                            type="button"
                            onClick={() => navigateToChapter(ch.unitId, 'notes')}
                            style={{ backgroundColor: `#${ch.accent.dark}` }}
                            className="px-3.5 py-1.5 rounded-lg text-white text-xs font-bold hover:opacity-90 cursor-pointer"
                          >
                            Read Chapter →
                          </button>
                          <button
                            type="button"
                            onClick={() => openChapterPdf(ch.unitId)}
                            className="px-2.5 py-1.5 rounded-lg bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-semibold text-[var(--ink-secondary)] flex items-center gap-1 cursor-pointer"
                          >
                            {loadingPdfId === ch.unitId ? (
                              <Loader2 className="w-3.5 h-3.5 animate-spin" />
                            ) : (
                              <Download className="w-3.5 h-3.5" />
                            )}
                            PDF
                          </button>
                        </div>
                      </div>
                    </div>
                  </div>
                );
              })}
          </div>
        </section>

        {/* VOLUME 2: PAPER-II MAINS EXAMINATION */}
        <section className="space-y-5">
          <div>
            <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
              Volume 2 · Paper-II Mains Exam (Agriculture)
            </h2>
            <p className="text-xs text-[var(--ink-muted)]">
              20 official units in 6 thematic parts · 100 Qs · 300 Marks · 120 min · +3 / −1 (Final Merit, No Interview)
            </p>
          </div>

          {manifest.books.mains.parts.map((part) => (
            <div key={part.numeral} className="space-y-2.5">
              <div className="flex items-center gap-2">
                <span
                  className="px-2 py-0.5 rounded text-[10px] font-bold uppercase text-white"
                  style={{ backgroundColor: `#${part.accent.dark}` }}
                >
                  Part {part.numeral}
                </span>
                <h3 className="font-editorial font-bold text-base text-[var(--ink-primary)]">
                  {part.title}
                </h3>
                <span className="text-xs text-[var(--ink-muted)] hidden sm:inline">
                  — {part.subtitle}
                </span>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
                {part.chapters.map((ch) => {
                  const leaves = ch.topics.flatMap((t) => t.leaves);
                  const done = leaves.filter((l) => state.leafStatus[l.id] === 'mastered').length;
                  const pct = Math.round((done / Math.max(1, leaves.length)) * 100);
                  return (
                    <div
                      key={ch.unitId}
                      className="rounded-xl bg-[var(--bg-canvas)] border border-[var(--border-subtle)] overflow-hidden flex shadow-2xs hover:shadow-md hover:-translate-y-0.5 hover:border-[var(--border-strong)] transition-all duration-200"
                    >
                      <div
                        className="w-1.5 shrink-0"
                        style={{ backgroundColor: `#${ch.accent.dark}` }}
                      />
                      <div className="p-3.5 flex-1 flex flex-col justify-between gap-2.5">
                        <div className="space-y-1">
                          <div className="flex items-center justify-between text-[11px]">
                            <span
                              className="font-bold accent-readable"
                              style={{ color: `#${ch.accent.dark}` }}
                            >
                              Unit {ch.number}
                            </span>
                            <span className="font-mono-code text-[var(--ink-muted)]">
                              {done}/{leaves.length}
                            </span>
                          </div>
                          <div className="font-editorial font-bold text-[1.02rem] text-[var(--ink-primary)] leading-snug">
                            {ch.title}
                          </div>
                          <div className="text-[11px] text-[var(--ink-muted)]">
                            {ch.stats.practiceMcqs} MCQs · {ch.stats.figures} figures
                          </div>
                        </div>

                        <div className="space-y-2">
                          <div className="h-1.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
                            <div
                              className="h-full rounded-full"
                              style={{ width: `${pct}%`, backgroundColor: `#${ch.accent.dark}` }}
                            />
                          </div>
                          <div className="flex items-center justify-between gap-2">
                            <button
                              type="button"
                              onClick={() => navigateToChapter(ch.unitId, 'notes')}
                              className="text-xs font-bold hover:underline cursor-pointer accent-readable"
                              style={{ color: `#${ch.accent.dark}` }}
                            >
                              Open Book →
                            </button>
                            <button
                              type="button"
                              onClick={() => openChapterPdf(ch.unitId)}
                              title="Download Chapter PDF"
                              className="px-2 py-0.5 rounded bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-[11px] font-semibold text-[var(--ink-secondary)] flex items-center gap-1 cursor-pointer"
                            >
                              {loadingPdfId === ch.unitId ? (
                                <Loader2 className="w-3 h-3 animate-spin" />
                              ) : (
                                <Download className="w-3 h-3" />
                              )}
                              PDF
                            </button>
                          </div>
                        </div>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
        </section>

        {/* Quiet 4-Tool Exam Strip */}
        <section className="grid grid-cols-2 md:grid-cols-4 gap-3 pt-2">
          {[
            { tab: 'mocks' as const, icon: <ClipboardCheck className="w-4 h-4 text-[#A02E4E]" />, title: `${manifest.stats.mockTests} Full CBT Mocks`, sub: 'Real exam timer & analysis' },
            { tab: 'flashcards' as const, icon: <Layers className="w-4 h-4 text-[#8A5300]" />, title: `${manifest.stats.flashcards} Flashcards`, sub: 'Daily spaced repetition' },
            { tab: 'vaults' as const, icon: <Library className="w-4 h-4 text-[#6A3E87]" />, title: 'Reference Vaults', sub: '304 Atlas, Formulas, Glossary' },
            { tab: 'current-affairs' as const, icon: <Globe className="w-4 h-4 text-[#2C5880]" />, title: 'Latest News & CA', sub: '2026 PIB + Live Web Search' },
          ].map((tool) => (
            <button
              key={tool.tab}
              type="button"
              onClick={() => setActiveTab(tool.tab)}
              className="text-left p-3.5 rounded-xl bg-[var(--bg-canvas)] border border-[var(--border-subtle)] hover:border-[var(--border-strong)] transition-colors cursor-pointer space-y-1"
            >
              {tool.icon}
              <div className="font-editorial font-bold text-sm text-[var(--ink-primary)]">
                {tool.title}
              </div>
              <div className="text-[11px] text-[var(--ink-muted)]">{tool.sub}</div>
            </button>
          ))}
        </section>
      </div>

      {/* PDF Modal launched directly from Bookshelf */}
      <ChapterPdfModal
        chapter={pdfChapter}
        pinnedUpdates={
          pdfChapter ? state.pinnedUpdates.filter((p) => p.unitId === pdfChapter.unitId) : []
        }
        savedNotes={
          pdfChapter ? state.savedNotes.filter((n) => n.unitId === pdfChapter.unitId) : []
        }
        onClose={() => setPdfChapter(null)}
      />
    </div>
  );
}
