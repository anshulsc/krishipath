import React, { useState } from 'react';
import { Check, Download, FileText, X } from 'lucide-react';
import type { ChapterData, PinnedWebUpdate, SavedAiNote } from '../types';
import {
  DEFAULT_PDF_OPTIONS,
  exportChapterAsPdf,
  type PdfExportOptions,
} from '../lib/exportChapterPdf';

interface ChapterPdfModalProps {
  chapter: ChapterData | null;
  pinnedUpdates: PinnedWebUpdate[];
  savedNotes?: SavedAiNote[];
  onClose: () => void;
}

export function ChapterPdfModal({
  chapter,
  pinnedUpdates,
  savedNotes = [],
  onClose,
}: ChapterPdfModalProps) {
  const [opts, setOpts] = useState<PdfExportOptions>(DEFAULT_PDF_OPTIONS);

  if (!chapter) return null;

  const toggle = (key: keyof PdfExportOptions) =>
    setOpts((prev) => ({ ...prev, [key]: !prev[key] }));

  const items: { key: keyof PdfExportOptions; label: string; desc: string }[] = [
    { key: 'includeOverview', label: 'Chapter Overview & Table of Contents', desc: 'Introductory lead + full syllabus roadmap' },
    {
      key: 'includeNotes',
      label: `Complete Study Notes (${chapter.stats.leaves} Sections)`,
      desc: 'All prose, formulas, tables, inline diagrams & callout boxes',
    },
    { key: 'includeKeyFacts', label: 'Key Facts, Memory Aids & T-4 Depth', desc: 'High-yield tables & mnemonics' },
    {
      key: 'includeVisuals',
      label: `Dedicated Visuals Gallery (${chapter.stats.figures} Figures)`,
      desc: 'Extra picture summary at the end of notes',
    },
    { key: 'includeRevisionCard', label: 'Night-Before Rapid Revision Card', desc: 'Tinted quick-revision cheat table' },
    {
      key: 'includePracticeLab',
      label: `Practice Lab & 2-Column Answer Key (${chapter.stats.practiceMcqs + chapter.stats.exercises + chapter.stats.pyqs} Qs)`,
      desc: 'All MCQs + 2016 PYQs with separate answer key & explanations',
    },
    ...(savedNotes.length > 0
      ? [
          {
            key: 'includeSavedNotes' as const,
            label: `My Saved Q&A Notes (${savedNotes.length})`,
            desc: 'All Gemini Q&A & personal notes saved for this chapter',
          },
        ]
      : []),
    { key: 'includeSources', label: 'Sources & Pinned Live Updates', desc: 'Textbook bibliography & saved web updates' },
  ];

  return (
    <div
      className="fixed inset-0 z-50 bg-black/50 backdrop-blur-xs flex items-center justify-center p-4"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-strong)] shadow-2xl overflow-hidden"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="px-5 py-4 border-b border-[var(--border-subtle)] flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div
              className="w-9 h-9 rounded-xl flex items-center justify-center text-white"
              style={{ backgroundColor: `#${chapter.accent.dark}` }}
            >
              <FileText className="w-5 h-5" />
            </div>
            <div>
              <h2 className="font-editorial text-lg font-bold text-[var(--ink-primary)] leading-tight">
                Download Book-Quality Chapter PDF
              </h2>
              <p className="text-xs text-[var(--ink-muted)]">
                Chapter {chapter.number} · {chapter.title}
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] text-[var(--ink-muted)] cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-4">
          <div className="space-y-1.5">
            {items.map((it) => {
              const checked = opts[it.key];
              return (
                <button
                  key={it.key}
                  type="button"
                  onClick={() => toggle(it.key)}
                  className={`w-full text-left px-3.5 py-2.5 rounded-xl border transition-colors flex items-start gap-3 cursor-pointer ${
                    checked
                      ? 'border-[#2E6A3E]/50 bg-[#E8F1EA]/40 dark:bg-[#2E6A3E]/15'
                      : 'border-[var(--border-subtle)] bg-[var(--bg-canvas)] opacity-75'
                  }`}
                >
                  <span
                    className={`w-4.5 h-4.5 rounded-md border flex items-center justify-center shrink-0 mt-0.5 ${
                      checked
                        ? 'bg-[#2E6A3E] border-[#2E6A3E] text-white'
                        : 'border-[var(--border-strong)]'
                    }`}
                  >
                    {checked && <Check className="w-3 h-3" />}
                  </span>
                  <div>
                    <div className="text-xs font-bold text-[var(--ink-primary)]">{it.label}</div>
                    <div className="text-[11px] text-[var(--ink-muted)]">{it.desc}</div>
                  </div>
                </button>
              );
            })}
          </div>

          <div className="flex items-center gap-4 pt-1 text-xs">
            <label className="flex items-center gap-2 cursor-pointer text-[var(--ink-secondary)]">
              <input
                type="checkbox"
                checked={opts.includeHindi}
                onChange={() => toggle('includeHindi')}
                className="accent-[#2E6A3E]"
              />
              Include Hindi terms (हिंदी)
            </label>
            <label className="flex items-center gap-2 cursor-pointer text-[var(--ink-secondary)]">
              <input
                type="checkbox"
                checked={opts.includeAuditCitations}
                onChange={() => toggle('includeAuditCitations')}
                className="accent-[#2E6A3E]"
              />
              Show inline source tags
            </label>
          </div>

          <div className="pt-3 border-t border-[var(--border-subtle)] flex items-center justify-between gap-3">
            <p className="text-[11px] text-[var(--ink-muted)]">
              Opens print-ready A4 book layout — pick <strong>Save as PDF</strong> in your print dialog.
            </p>
            <button
              type="button"
              onClick={() => {
                exportChapterAsPdf(chapter, opts, pinnedUpdates, savedNotes);
                onClose();
              }}
              style={{ backgroundColor: `#${chapter.accent.dark}` }}
              className="shrink-0 px-4 py-2.5 rounded-xl text-white text-xs font-bold flex items-center gap-1.5 hover:opacity-90 cursor-pointer shadow-xs"
            >
              <Download className="w-4 h-4" /> Generate PDF
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
