import React, { useState } from 'react';
import {
  AlertTriangle,
  BookmarkPlus,
  Calculator,
  ChevronDown,
  ChevronRight,
  Eye,
  EyeOff,
  Info,
  Lightbulb,
  Maximize2,
  Sparkles,
  Telescope,
} from 'lucide-react';
import type { Block } from '../types';
import { renderInline, RichMarkdown, type RichTextOptions } from '../lib/renderRichText';

interface BlockRendererProps {
  blocks: Block[];
  auditMode: boolean;
  hindiMode: 'full' | 'hover' | 'off';
  foldDeeper: boolean;
  accentDark: string;
  accentTint: string;
  blurRecallMode?: boolean;
  onLeafClick: (leafId: string) => void;
  onFigureClick: (fig: Extract<Block, { type: 'figure' }>) => void;
  onFigureRefClick?: (unitId: string, figNum: string) => void;
  onSaveTrapCard?: (text: string, leafId?: string | null) => void;
  onAskAboutBlock?: (prompt: string) => void;
}

export function BlockRenderer({
  blocks,
  auditMode,
  hindiMode,
  foldDeeper,
  accentDark,
  accentTint,
  blurRecallMode = false,
  onLeafClick,
  onFigureClick,
  onFigureRefClick,
  onSaveTrapCard,
  onAskAboutBlock,
}: BlockRendererProps) {
  const [revealedWorked, setRevealedWorked] = useState<Record<number, boolean>>({});
  const [expandedDeeper, setExpandedDeeper] = useState<Record<number, boolean>>({});
  const [unblurredCells, setUnblurredCells] = useState<Record<string, boolean>>({});
  const [savedNotice, setSavedNotice] = useState<number | null>(null);

  const richOpts: RichTextOptions = {
    hindiMode,
    auditMode,
    onLeafClick,
    onFigureClick: (uid, figNum) => {
      const match = blocks.find((b) => b.type === 'figure' && b.figNum === figNum);
      if (match && match.type === 'figure') {
        onFigureClick(match);
      } else if (onFigureRefClick) {
        onFigureRefClick(uid, figNum);
      }
    },
  };

  return (
    <div className="space-y-4">
      {blocks.map((block, idx) => {
        if (block.type === 'heading') {
          const text = auditMode && block.auditText ? block.auditText : block.text;
          return block.level === 3 ? (
            <h4
              key={idx}
              style={{ borderLeftColor: accentDark }}
              className="font-editorial text-[1.18rem] font-bold text-[var(--ink-primary)] mt-7 mb-2.5 pl-3 border-l-[3.5px] leading-snug"
            >
              {renderInline(text, richOpts)}
            </h4>
          ) : (
            <h5 key={idx} className="font-sans-ui font-bold text-[0.98rem] text-[var(--ink-primary)] pt-3 tracking-tight">
              {renderInline(text, richOpts)}
            </h5>
          );
        }

        if (block.type === 'math') {
          return (
            <div
              key={idx}
              style={{ borderLeftColor: accentDark }}
              className="my-4 px-5 py-3 rounded-xl bg-[var(--bg-subtle)]/75 border border-[var(--border-subtle)] border-l-[3.5px] overflow-x-auto text-center"
            >
              <RichMarkdown text={block.content} options={richOpts} />
            </div>
          );
        }

        if (block.type === 'prose') {
          const content = auditMode && block.auditContent ? block.auditContent : block.content;
          return <RichMarkdown key={idx} text={content} options={richOpts} className="reader-prose" />;
        }

        if (block.type === 'table') {
          const rows = auditMode && block.auditRows ? block.auditRows : block.rows;
          return (
            <div
              key={idx}
              className="my-5 overflow-x-auto rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] shadow-xs font-sans-ui"
            >
              <table className="book-table w-full text-left border-collapse text-[0.89rem]">
                <thead>
                  <tr className="book-table-head border-b-2 border-[var(--border-subtle)]">
                    {block.headers.map((h, hi) => (
                      <th
                        key={hi}
                        style={{ color: accentDark }}
                        className="accent-readable px-4 py-3 font-bold text-[11.5px] uppercase tracking-wider"
                      >
                        {renderInline(h, richOpts)}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border-subtle)]/80">
                  {rows.map((row, ri) => (
                    <tr key={ri} className="hover:bg-[var(--bg-subtle)]/75 transition-colors">
                      {row.map((cell, ci) => {
                        const cellKey = `${idx}-${ri}-${ci}`;
                        const shouldBlur = blurRecallMode && ci > 0 && !unblurredCells[cellKey];
                        return (
                          <td
                            key={ci}
                            onClick={() => {
                              if (blurRecallMode && ci > 0) {
                                setUnblurredCells((prev) => ({
                                  ...prev,
                                  [cellKey]: !prev[cellKey],
                                }));
                              }
                            }}
                            className={`px-4 py-3 align-top leading-[1.6] ${
                              ci === 0
                                ? 'font-semibold text-[var(--ink-primary)]'
                                : 'text-[var(--ink-primary)]/90'
                            } ${blurRecallMode && ci > 0 ? 'cursor-pointer select-none' : ''}`}
                          >
                            <div
                              className={
                                shouldBlur
                                  ? 'blur-sm hover:blur-[2px] transition-all opacity-65'
                                  : 'transition-all'
                              }
                            >
                              {renderInline(cell, richOpts)}
                            </div>
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          );
        }

        if (block.type === 'figure') {
          const caption = auditMode && block.auditCaption ? block.auditCaption : block.caption;
          const credit = auditMode && block.auditCredit ? block.auditCredit : block.credit;
          return (
            <figure
              key={idx}
              className="my-5 rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-hidden shadow-xs group"
            >
              <div
                onClick={() => onFigureClick(block)}
                className="relative bg-white p-3 flex items-center justify-center cursor-zoom-in"
              >
                <img
                  src={block.url}
                  alt={caption}
                  loading="lazy"
                  className="max-h-[420px] w-auto object-contain rounded-lg transition-transform duration-200 group-hover:scale-[1.01]"
                />
                <div className="absolute top-3 right-3 flex items-center gap-1.5 opacity-85 group-hover:opacity-100">
                  <span className="px-2 py-1 rounded-lg bg-black/70 text-white text-[11px] font-semibold flex items-center gap-1">
                    <Maximize2 className="w-3 h-3" /> Zoom
                  </span>
                </div>
              </div>
              <figcaption className="px-4 py-3 border-t border-[var(--border-subtle)] bg-[var(--bg-subtle)]/40 text-xs leading-relaxed">
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <span
                      style={{ color: accentDark }}
                      className="font-bold mr-1.5 font-mono-code"
                    >
                      Fig. {block.figNum}
                    </span>
                    <span className="text-[var(--ink-primary)]">
                      {renderInline(caption, richOpts)}
                    </span>
                    {credit && (
                      <span className="block text-[11px] text-[var(--ink-muted)] mt-1">
                        {renderInline(credit, richOpts)}
                      </span>
                    )}
                  </div>
                  {onAskAboutBlock && (
                    <button
                      type="button"
                      onClick={() =>
                        onAskAboutBlock(
                          `Explain Fig. ${block.figNum} (${caption}) clearly and tell me what exam questions can be asked from this diagram.`
                        )
                      }
                      className="shrink-0 flex items-center gap-1 px-2 py-1 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[11px] font-semibold text-[#3A4A9C] hover:bg-[var(--bg-subtle)] cursor-pointer"
                    >
                      <Sparkles className="w-3 h-3" /> Explain
                    </button>
                  )}
                </div>
              </figcaption>
            </figure>
          );
        }

        if (block.type === 'callout') {
          const content = auditMode && block.auditContent ? block.auditContent : block.content;

          if (block.kind === 'trap') {
            return (
              <div
                key={idx}
                className="my-4 rounded-xl border-l-4 p-4"
                style={{
                  borderLeftColor: 'var(--trap-border)',
                  backgroundColor: 'var(--trap-bg)',
                }}
              >
                <div className="flex items-center justify-between gap-2 mb-1.5">
                  <div
                    className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider"
                    style={{ color: 'var(--trap-border)' }}
                  >
                    <AlertTriangle className="w-4 h-4" />
                    <span>{block.label}</span>
                  </div>
                  {onSaveTrapCard && (
                    <button
                      type="button"
                      onClick={() => {
                        onSaveTrapCard(block.content, block.leafId);
                        setSavedNotice(idx);
                        setTimeout(() => setSavedNotice(null), 1800);
                      }}
                      className="flex items-center gap-1 text-[11px] font-semibold px-2 py-0.5 rounded-md bg-[var(--bg-surface)]/80 hover:bg-[var(--bg-surface)] text-[var(--trap-ink)] cursor-pointer"
                    >
                      <BookmarkPlus className="w-3 h-3" />
                      {savedNotice === idx ? 'Saved!' : 'Save Trap'}
                    </button>
                  )}
                </div>
                <RichMarkdown
                  text={content}
                  options={richOpts}
                  className="text-sm leading-relaxed text-[var(--ink-primary)]"
                />
              </div>
            );
          }

          if (block.kind === 'worked') {
            const isHidden = revealedWorked[idx] === true;
            return (
              <div
                key={idx}
                className="my-4 rounded-xl border-2 p-4 bg-[var(--bg-surface)]"
                style={{ borderColor: accentDark + '55' }}
              >
                <div className="flex items-center justify-between gap-2 mb-2 flex-wrap">
                  <div
                    className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider"
                    style={{ color: accentDark }}
                  >
                    <Calculator className="w-4 h-4" />
                    <span>
                      {block.label}
                      {block.title ? ` — ${block.title}` : ''}
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() =>
                      setRevealedWorked((prev) => ({ ...prev, [idx]: !prev[idx] }))
                    }
                    className="flex items-center gap-1 text-[11px] font-semibold px-2.5 py-1 rounded-lg bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-[var(--ink-secondary)] cursor-pointer"
                  >
                    {isHidden ? (
                      <>
                        <Eye className="w-3.5 h-3.5" /> Reveal Solution
                      </>
                    ) : (
                      <>
                        <EyeOff className="w-3.5 h-3.5" /> Cover & Try First
                      </>
                    )}
                  </button>
                </div>
                <div className={isHidden ? 'blur-md select-none opacity-40 transition-all' : 'transition-all'}>
                  <RichMarkdown text={content} options={richOpts} className="text-sm leading-relaxed" />
                </div>
              </div>
            );
          }

          if (block.kind === 'memo') {
            return (
              <div
                key={idx}
                className="my-4 rounded-xl border-l-4 p-4"
                style={{
                  borderLeftColor: 'var(--memo-border)',
                  backgroundColor: 'var(--memo-bg)',
                }}
              >
                <div
                  className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider mb-1.5"
                  style={{ color: 'var(--memo-border)' }}
                >
                  <Lightbulb className="w-4 h-4" />
                  <span>{block.label}</span>
                </div>
                <RichMarkdown text={content} options={richOpts} className="text-sm leading-relaxed" />
              </div>
            );
          }

          if (block.kind === 'deeper') {
            const open = !foldDeeper || expandedDeeper[idx];
            return (
              <div
                key={idx}
                className="my-4 rounded-xl border border-dashed p-4"
                style={{
                  borderColor: 'var(--deeper-border)',
                  backgroundColor: 'var(--deeper-bg)',
                }}
              >
                <button
                  type="button"
                  onClick={() =>
                    setExpandedDeeper((prev) => ({ ...prev, [idx]: !open }))
                  }
                  className="w-full flex items-center justify-between text-left cursor-pointer"
                >
                  <div
                    className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider"
                    style={{ color: 'var(--deeper-border)' }}
                  >
                    <Telescope className="w-4 h-4" />
                    <span>Go Deeper (Optional T-4 Depth)</span>
                  </div>
                  {open ? (
                    <ChevronDown className="w-4 h-4 text-[var(--deeper-border)]" />
                  ) : (
                    <ChevronRight className="w-4 h-4 text-[var(--deeper-border)]" />
                  )}
                </button>
                {open && (
                  <div className="mt-2.5">
                    <RichMarkdown text={content} options={richOpts} className="text-sm leading-relaxed" />
                  </div>
                )}
              </div>
            );
          }

          // Default 'note' on evidence
          return (
            <div
              key={idx}
              className="my-4 rounded-xl border-l-4 p-4"
              style={{
                borderLeftColor: 'var(--note-border)',
                backgroundColor: 'var(--note-bg)',
              }}
            >
              <div className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider mb-1.5 text-[var(--ink-secondary)]">
                <Info className="w-4 h-4" />
                <span>{block.label}</span>
              </div>
              <RichMarkdown text={content} options={richOpts} className="text-sm leading-relaxed" />
            </div>
          );
        }

        return null;
      })}
    </div>
  );
}
