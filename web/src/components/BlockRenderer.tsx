import React, { useEffect, useRef, useState } from 'react';
import {
  BookmarkPlus,
  ChevronDown,
  ChevronRight,
  Eye,
  EyeOff,
  HelpCircle,
  Maximize2,
} from 'lucide-react';
import type { Block } from '../types';
import {
  CALLOUT_META,
  CalloutTag,
  renderInline,
  RichMarkdown,
  type RichTextOptions,
} from '../lib/renderRichText';

const highlightLegend = [
  { label: 'Key terms', color: 'var(--fact-border)', ink: 'var(--fact-ink)', bg: 'var(--fact-bg)' },
  { label: 'Years & numbers', color: 'var(--num-ink)', ink: 'var(--num-ink)', bg: 'var(--num-bg)' },
  { label: 'Formulas & steps', color: 'var(--worked-border)', ink: 'var(--worked-ink)', bg: 'var(--worked-bg)' },
  { label: 'Exam traps', color: 'var(--trap-border)', ink: 'var(--trap-ink)', bg: 'var(--trap-bg)' },
  { label: 'Memory aids', color: 'var(--memo-border)', ink: 'var(--memo-ink)', bg: 'var(--memo-bg)' },
];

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
  // Sections carry the same number in the outline and at their heading, so the two match at a glance.
  const sectionNumber = new Map(
    headings.length >= 3 ? headings.map(({ idx }, i) => [idx, String(i + 1).padStart(2, '0')]) : []
  );

  // Key-term strokes sweep in like a marker pen the first time each block scrolls into view.
  // Classes are added here, not in render, so print, PDF and reduced motion keep plain strokes.
  useEffect(() => {
    const root = containerRef.current;
    if (!root || !highlightFacts || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const blocksToInk = root.querySelectorAll<HTMLElement>('.reader-prose');
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add('ink-go');
          observer.unobserve(entry.target);
        }
      },
      { rootMargin: '0px 0px -10% 0px' }
    );
    blocksToInk.forEach((el) => {
      el.classList.remove('ink-go');
      el.classList.add('ink-wait');
      observer.observe(el);
    });
    return () => {
      observer.disconnect();
      blocksToInk.forEach((el) => el.classList.remove('ink-wait', 'ink-go'));
    };
  }, [blocks, highlightFacts, pointersMode, hindiMode, auditMode]);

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
  // Headings and callout labels are already emphasised: no number marks inside them.
  const labelOpts: RichTextOptions = { ...inlineOpts, highlightFacts: false };
  const proseOpts: RichTextOptions = { ...richOpts, cueBoxes: true };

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
              <span className="text-[13px] font-bold text-[var(--ink-primary)]">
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
                    className="shrink-0 text-xs text-[var(--ink-muted)] hover:text-[var(--ink-primary)] underline decoration-dotted underline-offset-4"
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
                    className="shrink-0 text-xs font-semibold text-[var(--fact-ink)] hover:underline underline-offset-4"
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
                      <span className="section-num accent-readable text-[11px]">
                        {String(outlineIdx + 1).padStart(2, '0')}
                      </span>
                      <span>{renderInline(text, labelOpts)}</span>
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
              {highlightLegend.map((item) => (
                <span
                  key={item.label}
                  className="study-color-key"
                  style={{ backgroundColor: item.bg, color: item.ink }}
                >
                  <span
                    aria-hidden="true"
                    className="w-2 h-2 rounded-full shrink-0"
                    style={{ backgroundColor: item.color }}
                  />
                  {item.label}
                </span>
              ))}
            </div>
          )}
        </nav>
      )}
      {blocks.map((block, idx) => {
        if (block.type === 'heading') {
          const text = auditMode && block.auditText ? block.auditText : block.text;
          const num = sectionNumber.get(idx);
          const inner = (
            <>
              {num && (
                <span aria-hidden="true" className="section-num accent-readable">
                  {num}
                </span>
              )}
              <span>{renderInline(text, labelOpts)}</span>
            </>
          );
          return block.level === 3 ? (
            <h4
              key={idx}
              id={`lesson-sec-${idx}`}
              className="notes-section-heading scroll-mt-20 font-editorial text-[1.3em] font-bold text-[var(--ink-primary)] mt-10 mb-3 leading-snug"
            >
              {inner}
            </h4>
          ) : (
            <h5
              key={idx}
              id={`lesson-sec-${idx}`}
              className="notes-subheading scroll-mt-20 font-sans-ui font-bold text-[1.15em] text-[var(--ink-primary)] mt-10 tracking-tight leading-snug"
            >
              {inner}
            </h5>
          );
        }

        if (block.type === 'math') {
          return <RichMarkdown key={idx} text={block.content} options={richOpts} className="text-center" />;
        }

        if (block.type === 'prose') {
          const content = auditMode && block.auditContent ? block.auditContent : block.content;
          return <RichMarkdown key={idx} text={content} options={proseOpts} className="reader-prose" />;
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
          const meta = CALLOUT_META[block.kind];
          const label = renderInline(block.label || meta.label, labelOpts);
          // An empty callout labels the list or table after it: show its tag, not an empty box.
          if (!content.trim()) {
            return (
              <div key={idx} className={`callout-label callout-${block.kind}`}>
                <CalloutTag icon={meta.icon}>{label}</CalloutTag>
              </div>
            );
          }
          const body = (
            <RichMarkdown text={content} options={richOpts} className="reader-prose" />
          );
          const saveButton = onSaveTrapCard && (
            <button
              type="button"
              onClick={() => {
                onSaveTrapCard(block.content, block.leafId);
                setSavedNotice(idx);
                setTimeout(() => setSavedNotice(null), 1800);
              }}
              className="callout-action"
            >
              <BookmarkPlus className="w-3.5 h-3.5" />
              {savedNotice === idx ? 'Saved' : 'Save to revision cards'}
            </button>
          );

          if (block.kind === 'fact' || block.kind === 'trap') {
            return (
              <div key={idx} className={`study-callout callout-${block.kind}`}>
                <div className="callout-head">
                  <CalloutTag icon={meta.icon}>{label}</CalloutTag>
                  {saveButton}
                </div>
                {body}
              </div>
            );
          }

          if (block.kind === 'worked') {
            const isHidden = revealedWorked[idx] === true;
            return (
              <div key={idx} className="study-callout callout-worked">
                <div className="callout-head">
                  <CalloutTag icon={meta.icon}>
                    {label}
                    {block.title ? <> — {renderInline(block.title, labelOpts)}</> : null}
                  </CalloutTag>
                  <button
                    type="button"
                    onClick={() =>
                      setRevealedWorked((prev) => ({ ...prev, [idx]: !prev[idx] }))
                    }
                    className="callout-action"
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
                  {body}
                </div>
              </div>
            );
          }

          if (block.kind === 'deeper') {
            const open = !foldDeeper || expandedDeeper[idx];
            return (
              <div key={idx} className="study-callout callout-deeper">
                <button
                  type="button"
                  onClick={() =>
                    setExpandedDeeper((prev) => ({ ...prev, [idx]: !open }))
                  }
                  aria-expanded={open}
                  className="callout-head w-full text-left cursor-pointer"
                >
                  <CalloutTag icon={meta.icon}>{label}</CalloutTag>
                  {open ? (
                    <ChevronDown className="w-4 h-4 shrink-0 text-[var(--deeper-border)]" />
                  ) : (
                    <ChevronRight className="w-4 h-4 shrink-0 text-[var(--deeper-border)]" />
                  )}
                </button>
                {open && body}
              </div>
            );
          }

          return (
            <div key={idx} className={`study-callout callout-${block.kind}`}>
              <div className="callout-head">
                <CalloutTag icon={meta.icon}>{label}</CalloutTag>
              </div>
              {body}
            </div>
          );
        }

        return null;
      })}
    </div>
  );
}
