import React, { useRef, useState } from 'react';
import {
  AlertTriangle,
  BookmarkCheck,
  BookmarkPlus,
  Calculator,
  ChevronDown,
  ChevronRight,
  Eye,
  EyeOff,
  HelpCircle,
  Info,
  Lightbulb,
  Maximize2,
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
  highlightFacts?: boolean;
  pointersMode?: boolean;
  practiceCount?: number;
  showSectionJump?: boolean;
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
  highlightFacts = true,
  pointersMode = true,
  practiceCount = 0,
  showSectionJump = true,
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
  const [showAllSections, setShowAllSections] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);
  const headings = blocks.flatMap((block, idx) =>
    block.type === 'heading' ? [{ block, idx }] : []
  );
  const figures = blocks.flatMap((block, idx) =>
    block.type === 'figure' ? [{ block, idx }] : []
  );
  const visibleHeadings = showAllSections ? headings : headings.slice(0, 8);

  const richOpts: RichTextOptions = {
    hindiMode,
    auditMode,
    highlightFacts,
    pointersMode,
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

  // Non-pointer inline options for headings, tables, captions, and compact callout summaries
  const inlineOpts: RichTextOptions = {
    ...richOpts,
    pointersMode: false,
  };

  const jumpTo = (id: string) => {
    const localTarget = containerRef.current?.querySelector<HTMLElement>(`#${id}`);
    const target = localTarget || document.getElementById(id);
    target?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  return (
    <div
      ref={containerRef}
      className={highlightFacts ? 'highlights-on space-y-4' : 'space-y-4'}
      data-highlights={highlightFacts ? 'on' : 'off'}
    >
      {showSectionJump && (headings.length >= 3 || practiceCount > 0 || highlightFacts) && (
        <nav
          aria-label="In this lesson"
          className="bg-[var(--bg-subtle)]/55 border border-[var(--border-subtle)] rounded-md px-4 py-3 mb-6 font-sans-ui space-y-2.5"
        >
          {(headings.length >= 3 || figures.length > 0 || practiceCount > 0) && (
            <div className="flex items-center justify-between gap-3 flex-wrap">
              <span className="text-[11px] font-bold uppercase tracking-[0.09em] text-[var(--ink-secondary)]">
                {headings.length >= 3 ? 'In this lesson' : 'Quick jump'}
              </span>
              <div className="flex items-center gap-3">
                {figures.length > 0 && (
                  <a
                    href={`#lesson-fig-${figures[0].idx}`}
                    onClick={(event) => {
                      event.preventDefault();
                      jumpTo(`lesson-fig-${figures[0].idx}`);
                    }}
                    className="shrink-0 text-[11px] font-mono-code text-[var(--ink-muted)] hover:text-[var(--ink-primary)] underline decoration-dotted underline-offset-4"
                  >
                    {figures.length} diagram{figures.length === 1 ? '' : 's'}
                  </a>
                )}
                {practiceCount > 0 && (
                  <a
                    href="#lesson-practice"
                    onClick={(event) => {
                      event.preventDefault();
                      jumpTo('lesson-practice');
                    }}
                    className="shrink-0 text-[11px] font-mono-code font-semibold text-[var(--fact-ink)] hover:underline underline-offset-4"
                  >
                    Practice ({practiceCount} Q{practiceCount === 1 ? '' : 's'})
                  </a>
                )}
              </div>
            </div>
          )}

          {headings.length >= 3 && (
            <>
              <div className="grid sm:grid-cols-2 gap-x-5 gap-y-1">
                {visibleHeadings.map(({ block, idx }, outlineIdx) => {
                  const text = auditMode && block.auditText ? block.auditText : block.text;
                  return (
                    <a
                      key={idx}
                      href={`#lesson-sec-${idx}`}
                      onClick={(event) => {
                        event.preventDefault();
                        jumpTo(`lesson-sec-${idx}`);
                      }}
                      className="flex items-baseline gap-2.5 py-1 text-xs leading-5 text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]"
                    >
                      <span className="shrink-0 font-mono-code text-[10px] text-[var(--ink-muted)]">
                        {String(outlineIdx + 1).padStart(2, '0')}
                      </span>
                      <span>{renderInline(text, { ...inlineOpts, highlightFacts: false })}</span>
                    </a>
                  );
                })}
              </div>
              {headings.length > 8 && (
                <button
                  type="button"
                  onClick={() => setShowAllSections((open) => !open)}
                  aria-expanded={showAllSections}
                  className="pt-2 border-t border-[var(--border-subtle)] w-full flex items-center justify-center gap-1.5 text-[11px] font-semibold text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
                >
                  {showAllSections ? 'Show fewer sections' : 'Show all sections'}
                  <ChevronDown className={`w-3.5 h-3.5 ${showAllSections ? 'rotate-180' : ''}`} />
                </button>
              )}
            </>
          )}

          {highlightFacts && (
            <div
              className={`flex items-center gap-x-3.5 gap-y-1 flex-wrap text-[11px] text-[var(--ink-muted)] ${
                headings.length >= 3 || figures.length > 0 || practiceCount > 0
                  ? 'pt-2 border-t border-[var(--border-subtle)]'
                  : ''
              }`}
            >
              <span className="inline-flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full" style={{ backgroundColor: 'var(--fact-border)' }} />
                Main Facts
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full" style={{ backgroundColor: '#C58B12' }} />
                Years &amp; Numbers
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full" style={{ backgroundColor: 'var(--worked-border)' }} />
                Worked &amp; Formulas
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full" style={{ backgroundColor: 'var(--trap-border)' }} />
                Exam Traps
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full" style={{ backgroundColor: 'var(--memo-border)' }} />
                Memory Aids
              </span>
            </div>
          )}
        </nav>
      )}
      {blocks.map((block, idx) => {
        if (block.type === 'heading') {
          const text = auditMode && block.auditText ? block.auditText : block.text;
          return block.level === 3 ? (
            <h4
              key={idx}
              id={`lesson-sec-${idx}`}
              className="scroll-mt-20 font-editorial text-[1.22rem] font-bold text-[var(--ink-primary)] mt-8 mb-3 pb-1.5 border-b border-[var(--border-subtle)] leading-snug"
            >
              {renderInline(text, richOpts)}
            </h4>
          ) : (
            <h5
              key={idx}
              id={`lesson-sec-${idx}`}
              className="scroll-mt-20 font-sans-ui font-bold text-[0.98rem] text-[var(--ink-primary)] pt-3 tracking-tight"
            >
              {renderInline(text, richOpts)}
            </h5>
          );
        }

        if (block.type === 'math') {
          return (
            <div
              key={idx}
              className="my-5 px-4 py-3 border-y border-[var(--border-subtle)] bg-[var(--bg-subtle)]/50 overflow-x-auto text-center"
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
              className="my-5 overflow-x-auto rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] font-sans-ui"
            >
              <table className="book-table w-full text-left border-collapse text-[0.9rem]">
                <thead>
                  <tr className="book-table-head border-b border-[var(--border-strong)]">
                    {block.headers.map((h, hi) => (
                      <th
                        key={hi}
                        className="px-3.5 py-2.5 font-semibold text-xs text-[var(--ink-secondary)]"
                      >
                        {renderInline(h, richOpts)}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border-subtle)]">
                  {rows.map((row, ri) => (
                    <tr key={ri}>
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
                            className={`px-3.5 py-2.5 align-top leading-[1.65] ${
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
          const isSvg = block.url.toLowerCase().endsWith('.svg');
          return (
            <figure
              key={idx}
              id={`lesson-fig-${idx}`}
              className="scroll-mt-20 my-6 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-hidden"
            >
              <button
                type="button"
                onClick={() => onFigureClick(block)}
                className={`relative w-full flex items-center justify-center cursor-zoom-in ${
                  isSvg ? 'bg-[#FCFBF7] p-2 sm:p-3' : 'bg-white p-4'
                }`}
                aria-label={`Enlarge Figure ${block.figNum}`}
              >
                <img
                  src={block.url}
                  alt={caption}
                  loading="lazy"
                  className={
                    isSvg
                      ? 'w-full max-w-[820px] h-auto max-h-[540px] object-contain'
                      : 'max-h-[420px] w-auto object-contain'
                  }
                />
                <span className="absolute top-3 right-3 w-7 h-7 rounded-md border border-[var(--border-subtle)] bg-white text-[#374151] flex items-center justify-center">
                  <Maximize2 className="w-3.5 h-3.5" />
                </span>
              </button>
              <figcaption className="px-4 py-3 border-t border-[var(--border-subtle)] text-xs leading-relaxed">
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <span
                      style={{ color: accentDark }}
                      className="accent-readable font-semibold mr-1.5 font-mono-code"
                    >
                      Fig. {block.figNum}
                    </span>
                    {isSvg && (
                      <span className="inline-block mr-1.5 px-1.5 py-0.5 rounded border border-[var(--border-subtle)] bg-[var(--bg-subtle)] text-[9px] font-mono-code font-medium uppercase tracking-wide text-[var(--ink-muted)] align-middle">
                        Visual Diagram
                      </span>
                    )}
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
                      className="shrink-0 flex items-center gap-1.5 px-2 py-1 rounded-md border border-[var(--border-subtle)] text-[11px] font-medium text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                    >
                      <HelpCircle className="w-3.5 h-3.5" /> Explain figure
                    </button>
                  )}
                </div>
              </figcaption>
            </figure>
          );
        }

        if (block.type === 'callout') {
          const content = auditMode && block.auditContent ? block.auditContent : block.content;

          if (block.kind === 'fact') {
            return (
              <div
                key={idx}
                className="my-4 rounded-md border border-[var(--border-subtle)] border-l-[3px] p-4 sm:px-5"
                style={{
                  borderLeftColor: 'var(--fact-border)',
                  backgroundColor: 'var(--fact-bg)',
                }}
              >
                <div className="flex items-center justify-between gap-3 mb-2 flex-wrap">
                  <div
                    className="flex items-center gap-2 text-sm font-semibold"
                    style={{ color: 'var(--fact-ink)' }}
                  >
                    <BookmarkCheck className="w-4 h-4" />
                    <span>{block.label || 'Key Exam Fact'}</span>
                  </div>
                  {onSaveTrapCard && (
                    <button
                      type="button"
                      onClick={() => {
                        onSaveTrapCard(block.content, block.leafId);
                        setSavedNotice(idx);
                        setTimeout(() => setSavedNotice(null), 1800);
                      }}
                      className="flex items-center gap-1.5 text-[11px] font-medium px-2 py-1 rounded-md border border-[var(--fact-border)]/25 bg-[var(--bg-surface)]/70 hover:bg-[var(--bg-surface)] text-[var(--fact-ink)] cursor-pointer"
                    >
                      <BookmarkPlus className="w-3.5 h-3.5" />
                      {savedNotice === idx ? 'Saved' : 'Save to revision cards'}
                    </button>
                  )}
                </div>
                <RichMarkdown
                  text={content}
                  options={richOpts}
                  className="text-sm leading-7 text-[var(--ink-primary)]"
                />
              </div>
            );
          }

          if (block.kind === 'trap') {
            return (
              <div
                key={idx}
                className="my-4 rounded-md border border-[var(--border-subtle)] border-l-[3px] p-4 sm:px-5"
                style={{
                  borderLeftColor: 'var(--trap-border)',
                  backgroundColor: 'var(--trap-bg)',
                }}
              >
                <div className="flex items-center justify-between gap-3 mb-2 flex-wrap">
                  <div
                    className="flex items-center gap-2 text-sm font-semibold"
                    style={{ color: 'var(--trap-ink)' }}
                  >
                    <AlertTriangle className="w-4 h-4" />
                    <span>{block.label || 'Common Mistake to Avoid'}</span>
                  </div>
                  {onSaveTrapCard && (
                    <button
                      type="button"
                      onClick={() => {
                        onSaveTrapCard(block.content, block.leafId);
                        setSavedNotice(idx);
                        setTimeout(() => setSavedNotice(null), 1800);
                      }}
                      className="flex items-center gap-1.5 text-[11px] font-medium px-2 py-1 rounded-md border border-[var(--border-subtle)] bg-[var(--bg-surface)]/70 hover:bg-[var(--bg-surface)] text-[var(--trap-ink)] cursor-pointer"
                    >
                      <BookmarkPlus className="w-3.5 h-3.5" />
                      {savedNotice === idx ? 'Saved' : 'Save to revision cards'}
                    </button>
                  )}
                </div>
                <RichMarkdown
                  text={content}
                  options={richOpts}
                  className="text-sm leading-7 text-[var(--ink-primary)]"
                />
              </div>
            );
          }

          if (block.kind === 'worked') {
            const isHidden = revealedWorked[idx] === true;
            return (
              <div
                key={idx}
                className="my-4 rounded-md border border-[var(--border-subtle)] border-l-[3px] p-4 sm:px-5"
                style={{
                  borderLeftColor: 'var(--worked-border)',
                  backgroundColor: 'var(--worked-bg)',
                }}
              >
                <div className="flex items-center justify-between gap-3 mb-2 flex-wrap">
                  <div
                    className="flex items-center gap-2 text-sm font-semibold"
                    style={{ color: 'var(--worked-ink)' }}
                  >
                    <Calculator className="w-4 h-4" />
                    <span>
                      {block.label || 'Worked Example'}
                      {block.title ? ` — ${block.title}` : ''}
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() =>
                      setRevealedWorked((prev) => ({ ...prev, [idx]: !prev[idx] }))
                    }
                    className="flex items-center gap-1.5 text-[11px] font-medium px-2.5 py-1 rounded-md border border-[var(--border-subtle)] bg-[var(--bg-surface)] hover:bg-[var(--bg-elevated)] text-[var(--ink-secondary)] cursor-pointer"
                  >
                    {isHidden ? (
                      <>
                        <Eye className="w-3.5 h-3.5" /> Show solution
                      </>
                    ) : (
                      <>
                        <EyeOff className="w-3.5 h-3.5" /> Hide and try first
                      </>
                    )}
                  </button>
                </div>
                <div className={isHidden ? 'blur-md select-none opacity-40 transition-all' : 'transition-all'}>
                  <RichMarkdown text={content} options={richOpts} className="text-sm leading-7" />
                </div>
              </div>
            );
          }

          if (block.kind === 'memo') {
            return (
              <div
                key={idx}
                className="my-4 rounded-md border border-[var(--border-subtle)] border-l-[3px] p-4 sm:px-5"
                style={{
                  borderLeftColor: 'var(--memo-border)',
                  backgroundColor: 'var(--memo-bg)',
                }}
              >
                <div
                  className="flex items-center gap-2 text-sm font-semibold mb-2"
                  style={{ color: 'var(--memo-ink)' }}
                >
                  <Lightbulb className="w-4 h-4" />
                  <span>{block.label || 'Memory Tip'}</span>
                </div>
                <RichMarkdown text={content} options={richOpts} className="text-sm leading-7" />
              </div>
            );
          }

          if (block.kind === 'deeper') {
            const open = !foldDeeper || expandedDeeper[idx];
            return (
              <div
                key={idx}
                className="my-4 rounded-md border border-[var(--border-subtle)] border-l-[3px] p-4 sm:px-5"
                style={{
                  borderLeftColor: 'var(--deeper-border)',
                  backgroundColor: 'var(--deeper-bg)',
                }}
              >
                <button
                  type="button"
                  onClick={() =>
                    setExpandedDeeper((prev) => ({ ...prev, [idx]: !open }))
                  }
                  aria-expanded={open}
                  className="w-full flex items-center justify-between gap-3 text-left cursor-pointer"
                >
                  <span
                    className="flex items-center gap-2 text-sm font-semibold"
                    style={{ color: 'var(--deeper-border)' }}
                  >
                    <Telescope className="w-4 h-4" />
                    <span>{block.label || 'Extra Depth'}</span>
                  </span>
                  {open ? (
                    <ChevronDown className="w-4 h-4 shrink-0 text-[var(--deeper-border)]" />
                  ) : (
                    <ChevronRight className="w-4 h-4 shrink-0 text-[var(--deeper-border)]" />
                  )}
                </button>
                {open && (
                  <div className="mt-2.5">
                    <RichMarkdown text={content} options={richOpts} className="text-sm leading-7" />
                  </div>
                )}
              </div>
            );
          }

          return (
            <div
              key={idx}
              className="my-4 rounded-md border border-[var(--border-subtle)] border-l-[3px] p-4 sm:px-5"
              style={{
                borderLeftColor: 'var(--note-border)',
                backgroundColor: 'var(--note-bg)',
              }}
            >
              <div className="flex items-center gap-2 text-sm font-semibold mb-2 text-[var(--ink-secondary)]">
                <Info className="w-4 h-4" />
                <span>{block.label || 'Note'}</span>
              </div>
              <RichMarkdown text={content} options={richOpts} className="text-sm leading-7" />
            </div>
          );
        }

        return null;
      })}
    </div>
  );
}
