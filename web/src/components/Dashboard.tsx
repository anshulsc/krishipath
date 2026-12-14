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
        Opening your study guide…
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
    <div className="min-h-[calc(100vh-3.25rem)] desk-surface pb-24">
      <section className="border-b border-[var(--border-subtle)] bg-[var(--bg-surface)]">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 py-8 sm:py-10 grid lg:grid-cols-[1fr_18rem] gap-8 lg:gap-12 lg:items-end">
          <div>
            <p className="text-sm font-medium text-[var(--accent-default)] mb-2">
              ICAR T-3 &amp; T-4 (2026) Complete Study Guide
            </p>
            <h1 className="font-editorial text-3xl sm:text-4xl font-bold text-[var(--ink-primary)] leading-tight tracking-tight">
              Your Study Guide
            </h1>
            <p className="mt-3 max-w-2xl text-sm sm:text-[15px] text-[var(--ink-secondary)] leading-7">
              Read every chapter in simple English, save your own notes, download any chapter as a PDF, and practice exam questions.
            </p>
            <div className="mt-6 flex flex-wrap items-center gap-2.5">
              <button
                type="button"
                onClick={() => navigateToLeaf(state.lastVisited.leafId, { subTab: 'notes' })}
                className="px-4 py-2.5 rounded-md bg-[#1B4D3E] hover:bg-[#163E32] text-white text-sm font-semibold flex items-center gap-2 cursor-pointer transition-colors"
              >
                <BookOpen className="w-4 h-4" />
                Continue Reading
                <ArrowRight className="w-4 h-4" />
              </button>
              <button
                type="button"
                onClick={() => triggerAiVoice('doubt')}
                className="px-4 py-2.5 rounded-md border border-[var(--border-strong)] bg-[var(--bg-surface)] text-[var(--ink-primary)] text-sm font-medium hover:bg-[var(--bg-subtle)] flex items-center gap-2 cursor-pointer transition-colors"
              >
                <Mic className="w-4 h-4 text-[var(--accent-default)]" />
                Ask Tutor by Voice
              </button>
              {state.savedNotes.length > 0 && (
                <button
                  type="button"
                  onClick={() => {
                    setAiDockTab('notes');
                    setAiOpen(true);
                  }}
                  className="px-3.5 py-2.5 rounded-md text-[var(--ink-secondary)] text-sm font-medium hover:bg-[var(--bg-subtle)] flex items-center gap-2 cursor-pointer transition-colors"
                >
                  <StickyNote className="w-4 h-4 text-[var(--accent-default)]" />
                  My Saved Notes ({state.savedNotes.length})
                </button>
              )}
            </div>
            {lastLeafObj && (
              <p className="mt-3 text-xs text-[var(--ink-muted)]">
                Last read: {lastLeafObj.sectionNum} · {lastLeafObj.title}
              </p>
            )}
          </div>

          <div className="lg:border-l lg:border-[var(--border-subtle)] lg:pl-8">
            <div className="flex items-baseline justify-between gap-4 mb-3">
              <span className="text-sm font-medium text-[var(--ink-secondary)]">Your progress</span>
              <span className="font-editorial font-bold text-2xl text-[var(--accent-default)]">
                {stats.pct}%
              </span>
            </div>
            <div
              className="h-1.5 bg-[var(--bg-subtle)] overflow-hidden"
              role="progressbar"
              aria-label="Lessons completed"
              aria-valuemin={0}
              aria-valuemax={100}
              aria-valuenow={stats.pct}
            >
              <div
                className="h-full bg-[var(--accent-default)] transition-[width]"
                style={{ width: `${stats.pct}%` }}
              />
            </div>
            <p className="mt-3 text-xs leading-5 text-[var(--ink-muted)]">
              {stats.pct}% completed · {stats.mastered} of {stats.totalLeaves} lessons
              <span className="block">{stats.daysLeft} days to exam</span>
            </p>
          </div>
        </div>
      </section>

      <main className="max-w-6xl mx-auto px-4 sm:px-6">
        {stats.weakLeaves.length > 0 && (
          <section className="py-5 border-b border-[var(--border-subtle)]" aria-labelledby="revisit-heading">
            <h2 id="revisit-heading" className="text-sm font-semibold text-[var(--ink-primary)] flex items-center gap-2 mb-3">
              <Flag className="w-4 h-4 text-[var(--accent-default)]" />
              Lessons to revisit ({stats.weakLeaves.length})
            </h2>
            <div className="flex gap-2 overflow-x-auto pb-1">
              {stats.weakLeaves.slice(0, 8).map((lf) => (
                <button
                  key={lf.id}
                  type="button"
                  onClick={() => navigateToLeaf(lf.id)}
                  className="shrink-0 px-3 py-1.5 rounded-md bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs font-medium text-[var(--ink-secondary)] hover:border-[var(--border-strong)] hover:text-[var(--ink-primary)] cursor-pointer transition-colors"
                >
                  {lf.sectionNum} · {lf.title}
                </button>
              ))}
            </div>
          </section>
        )}

        <section className="py-10" aria-labelledby="prelims-heading">
          <div className="border-b border-[var(--border-strong)] pb-4 mb-5">
            <h2 id="prelims-heading" className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
              Volume 1 — Paper-I (Preliminary Exam)
            </h2>
            <p className="mt-1.5 text-sm text-[var(--ink-muted)] leading-6">
              General Knowledge, General English, Quantitative Aptitude, and General Agriculture · 100 Questions · 60 Minutes
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {manifest.books.prelims.parts
              .flatMap((p) => p.chapters)
              .map((ch) => {
                const leaves = ch.topics.flatMap((t) => t.leaves);
                const done = leaves.filter((l) => state.leafStatus[l.id] === 'mastered').length;
                const pct = Math.round((done / Math.max(1, leaves.length)) * 100);
                return (
                  <article
                    key={ch.unitId}
                    className="bg-[var(--bg-surface)] border border-[var(--border-subtle)] p-5 sm:p-6 flex flex-col"
                  >
                    <div className="text-xs font-semibold text-[var(--accent-default)]">
                      Chapter {ch.number}
                    </div>
                    <h3 className="mt-2 font-editorial text-xl font-bold text-[var(--ink-primary)] leading-snug">
                      {ch.title}
                    </h3>
                    <p className="mt-2 text-sm text-[var(--ink-secondary)] leading-6 flex-1">
                      {ch.subtitle}
                    </p>
                    <p className="mt-4 text-xs text-[var(--ink-muted)]">
                      {leaves.length} lessons · {ch.stats.practiceMcqs + ch.stats.pyqs} questions · {done} completed
                    </p>
                    <div
                      className="mt-2 h-1 bg-[var(--bg-subtle)] overflow-hidden"
                      role="progressbar"
                      aria-label={`Chapter ${ch.number} progress`}
                      aria-valuemin={0}
                      aria-valuemax={100}
                      aria-valuenow={pct}
                    >
                      <div className="h-full bg-[var(--accent-default)]" style={{ width: `${pct}%` }} />
                    </div>
                    <div className="mt-5 flex items-center justify-between gap-3">
                      <button
                        type="button"
                        onClick={() => navigateToChapter(ch.unitId, 'notes')}
                        className="inline-flex items-center gap-1.5 text-sm font-semibold text-[var(--accent-default)] hover:underline cursor-pointer"
                      >
                        Read chapter <ArrowRight className="w-3.5 h-3.5" />
                      </button>
                      <button
                        type="button"
                        onClick={() => openChapterPdf(ch.unitId)}
                        className="inline-flex items-center gap-1.5 text-xs font-medium text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] hover:underline cursor-pointer"
                      >
                        {loadingPdfId === ch.unitId ? (
                          <Loader2 className="w-3.5 h-3.5 animate-spin" />
                        ) : (
                          <Download className="w-3.5 h-3.5" />
                        )}
                        Save PDF
                      </button>
                    </div>
                  </article>
                );
              })}
          </div>
        </section>

        <section className="pb-10" aria-labelledby="mains-heading">
          <div className="border-b border-[var(--border-strong)] pb-4 mb-7">
            <h2 id="mains-heading" className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
              Volume 2 — Paper-II (Mains Exam — Agriculture)
            </h2>
            <p className="mt-1.5 text-sm text-[var(--ink-muted)] leading-6">
              20 units across six parts · 100 Questions · 300 Marks · 120 Minutes
            </p>
          </div>

          <div className="space-y-9">
            {manifest.books.mains.parts.map((part) => (
              <section key={part.numeral} aria-labelledby={`part-${part.numeral}`}>
                <div className="mb-3">
                  <h3 id={`part-${part.numeral}`} className="font-editorial font-bold text-lg text-[var(--ink-primary)]">
                    Part {part.numeral} — {part.title}
                  </h3>
                  <p className="mt-1 text-sm text-[var(--ink-muted)]">{part.subtitle}</p>
                </div>

                <div className="border-y border-[var(--border-subtle)] divide-y divide-[var(--border-subtle)]">
                  {part.chapters.map((ch) => {
                    const leaves = ch.topics.flatMap((t) => t.leaves);
                    const done = leaves.filter((l) => state.leafStatus[l.id] === 'mastered').length;
                    const pct = Math.round((done / Math.max(1, leaves.length)) * 100);
                    return (
                      <article
                        key={ch.unitId}
                        className="py-4 grid sm:grid-cols-[4.5rem_1fr_auto] gap-2 sm:gap-4 sm:items-center"
                      >
                        <div className="text-xs font-semibold text-[var(--accent-default)]">
                          Unit {ch.number}
                        </div>
                        <div className="min-w-0">
                          <h4 className="font-editorial font-bold text-[1.02rem] text-[var(--ink-primary)] leading-snug">
                            {ch.title}
                          </h4>
                          <p className="mt-1 text-xs text-[var(--ink-muted)] leading-5">
                            {done} of {leaves.length} lessons · {ch.stats.practiceMcqs} MCQs · {ch.stats.figures} diagrams
                          </p>
                          <div
                            className="mt-2 h-0.5 max-w-xs bg-[var(--bg-subtle)] overflow-hidden"
                            role="progressbar"
                            aria-label={`Unit ${ch.number} progress`}
                            aria-valuemin={0}
                            aria-valuemax={100}
                            aria-valuenow={pct}
                          >
                            <div className="h-full bg-[var(--accent-default)]" style={{ width: `${pct}%` }} />
                          </div>
                        </div>
                        <div className="flex items-center gap-4 sm:pl-3">
                          <button
                            type="button"
                            onClick={() => navigateToChapter(ch.unitId, 'notes')}
                            className="inline-flex items-center gap-1 text-xs font-semibold text-[var(--accent-default)] hover:underline cursor-pointer"
                          >
                            Open <ArrowRight className="w-3 h-3" />
                          </button>
                          <button
                            type="button"
                            onClick={() => openChapterPdf(ch.unitId)}
                            title={`Save Unit ${ch.number} as PDF`}
                            className="inline-flex items-center gap-1.5 text-xs font-medium text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] hover:underline cursor-pointer"
                          >
                            {loadingPdfId === ch.unitId ? (
                              <Loader2 className="w-3 h-3 animate-spin" />
                            ) : (
                              <Download className="w-3 h-3" />
                            )}
                            PDF
                          </button>
                        </div>
                      </article>
                    );
                  })}
                </div>
              </section>
            ))}
          </div>
        </section>

        <section className="mb-10 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 border-y border-[var(--border-subtle)] divide-y divide-[var(--border-subtle)] sm:divide-y-0 sm:gap-px sm:bg-[var(--border-subtle)]" aria-label="More study tools">
          {[
            {
              tab: 'mocks' as const,
              icon: <ClipboardCheck className="w-4 h-4" />,
              title: 'Practice Tests',
              sub: `${manifest.stats.mockTests} timed tests with answers`,
            },
            {
              tab: 'flashcards' as const,
              icon: <Layers className="w-4 h-4" />,
              title: 'Revision Cards',
              sub: `${manifest.stats.flashcards} cards for regular revision`,
            },
            {
              tab: 'vaults' as const,
              icon: <Library className="w-4 h-4" />,
              title: 'Quick Reference',
              sub: 'Formulas, glossary, and diagrams',
            },
            {
              tab: 'current-affairs' as const,
              icon: <Globe className="w-4 h-4" />,
              title: 'Current Affairs',
              sub: 'Recent agriculture and India news',
            },
          ].map((tool) => (
            <button
              key={tool.tab}
              type="button"
              onClick={() => setActiveTab(tool.tab)}
              className="text-left px-4 py-5 bg-[var(--bg-surface)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer"
            >
              <span className="text-[var(--accent-default)]">{tool.icon}</span>
              <span className="block mt-2 font-editorial font-bold text-sm text-[var(--ink-primary)]">
                {tool.title}
              </span>
              <span className="block mt-1 text-xs leading-5 text-[var(--ink-muted)]">{tool.sub}</span>
            </button>
          ))}
        </section>
      </main>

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
