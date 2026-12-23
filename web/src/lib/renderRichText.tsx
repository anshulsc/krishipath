import React from 'react';
import katex from 'katex';
import { AlertTriangle, BookmarkCheck, Calculator, Info, Lightbulb, Telescope } from 'lucide-react';
import type { Block } from '../types';

export interface RichTextOptions {
  hindiMode?: 'full' | 'hover' | 'off';
  onLeafClick?: (leafId: string) => void;
  onFigureClick?: (unitId: string, figNum: string) => void;
  auditMode?: boolean;
  highlightFacts?: boolean;
  pointersMode?: boolean;
  /** Lesson prose only: render "**Common mistake to avoid:** …" / "Remember …" paragraphs as callout boxes. */
  cueBoxes?: boolean;
}

const DEVA_RE = /[\u0900-\u097F]/;
const TERM_HINDI_RE = /^(.*?)\s*\(([^()]*[\u0900-\u097F][^()]*)\)$/;

// Semantic yellow-highlight pattern for years (incl. BCE/CE eras and ranges), articles, amendments,
// percentages, quantitative thresholds with units, and genetic/math ratios inside plain text.
const KEY_NUM_RE =
  /(\b(?:Articles?\s+\d+[A-Z]?(?:\s*[–-]\s*\d+[A-Z]?)?|\d+(?:st|nd|rd|th)\s+Amendment(?:\s+Act)?|Schedule\s+\d+)\b|\b\d{1,4}(?:\s*[–-]\s*\d{1,4})?\s*(?:BCE|BC|CE|AD)\b|\b(?:1[5-9]\d{2}|20[0-3]\d)(?:\s*[–-]\s*(?:1[5-9]\d{2}|20[0-3]\d|\d{2}))?\b|\b(?:pH\s*[<>≤≥~]?\s*\d+(?:\.\d+)?(?:\s*[–-]\s*\d+(?:\.\d+)?)?|\d+(?:,\d{3})*(?:\.\d+)?(?:\s*[–-]\s*\d+(?:,\d{3})*(?:\.\d+)?)?\s*(?:%|°C|°F|DAS|DAT|DAP|dS\/m|MPa|bars?|mm\/h|kg\/ha|q\/ha|t\/ha|L\/h|L\/ha|ppm|cmol|HP|kW|rpm|km\/h|m\/s|MT|crore|lakh)(?!\w)|\d+:\d+(?::\d+){0,3}))/g;

// Bold warning/exception trigger (muted crimson highlight): shouted keywords anywhere in the bold,
// or a bold that is nothing but a negation ("**not**", "**never**").
const WARN_BOLD_RE = /\b(NEVER|ONLY|EXCEPT|ZERO|NOT|NO GYPSUM|AVOID|FORBIDDEN)\b/;
const NEGATION_BOLD_RE = /^(?:not|never|no|cannot|do not|don't|only|except|avoid)$/i;

// "**Label:** explanation": a bold label closed by a colon (inside or right after the bold) opens a note.
const LEAD_RE = /^\*\*([^*\n]+?)\*\*(\s*:)?(?=\s|$)/;

const TRAP_CUE_RE = /^\*\*(Common mistakes?(?: to avoid)?|Exam trap|Caution|Do not confuse)\s*:?\*\*\s*:?\s*/i;
const MEMO_CUE_RE = /^(?:Also\s+)?Remember\b/;

// Abbreviations that must NEVER trigger a sentence split
const ABBREV_END_RE =
  /(?:\b(?:Dr|Mr|Mrs|Ms|Prof|Fr|St|Sr|Jr|Fig|Figs|No|Nos|Art|Arts|Sec|Vol|Ch|p|pp|e\.g|i\.e|etc|vs|sp|spp|var|cv|subsp|pv|f|et\s+al|Rs|U\.S|U\.K|U\.P|M\.P|A\.P|H\.P|A\.D|B\.C|Ltd|Pvt|Dept|Govt|Approx|Min|Max|Ref|Sq|Est|Co|Inc)|(?:^|[\s(*_])[A-Z](?:\.[A-Z])*)\s*\.$/;

function renderPlainSlice(
  text: string,
  opts: RichTextOptions,
  keyPrefix: string
): React.ReactNode {
  if (!text) return null;
  let cleaned = text;
  if (opts.hindiMode === 'off' && DEVA_RE.test(cleaned)) {
    cleaned = cleaned.replace(/\s*\([^()]*[\u0900-\u097F][^()]*\)/g, '');
  }
  if (!opts.highlightFacts) {
    return cleaned;
  }

  const parts: React.ReactNode[] = [];
  let last = 0;
  let m: RegExpExecArray | null;
  let idx = 0;
  KEY_NUM_RE.lastIndex = 0;

  while ((m = KEY_NUM_RE.exec(cleaned)) !== null) {
    if (m.index > last) {
      parts.push(cleaned.slice(last, m.index));
    }
    parts.push(
      <mark key={`${keyPrefix}-n${idx++}`} className="hl-num">
        {m[0]}
      </mark>
    );
    last = KEY_NUM_RE.lastIndex;
  }

  if (last === 0) return cleaned;
  if (last < cleaned.length) {
    parts.push(cleaned.slice(last));
  }
  return parts;
}

function renderLatex(tex: string, displayMode: boolean, key: string): React.ReactNode {
  try {
    const html = katex.renderToString(tex.trim(), {
      displayMode,
      throwOnError: false,
      strict: false,
    });
    return displayMode ? (
      <div
        key={key}
        className="hl-formula-display"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    ) : (
      <span
        key={key}
        className="hl-formula inline-block align-baseline"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    );
  } catch {
    return (
      <code key={key} className="font-mono-code text-xs px-1 rounded bg-[var(--bg-subtle)] hl-code">
        {tex}
      </code>
    );
  }
}

export function renderInline(text: string, opts: RichTextOptions = {}): React.ReactNode[] {
  if (!text) return [];
  const { hindiMode = 'full', onLeafClick, onFigureClick, highlightFacts = false } = opts;

  // Tokenize: $$display$$ | $inline$ | [label](href) | **bold** | *italic* | `code` | [CITE:pN]
  const pattern =
    /(\$\$[\s\S]+?\$\$|\$(?!\s)[^$\n]+?(?<!\s)\$|\[[^\]]+\]\([^)]+\)|\*\*[^*\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+`|\[[A-Z][A-Z0-9]*-[A-Z0-9]+:p[^\]]+\])/g;

  const nodes: React.ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let k = 0;

  while ((match = pattern.exec(text)) !== null) {
    if (match.index > lastIndex) {
      nodes.push(renderPlainSlice(text.slice(lastIndex, match.index), opts, `s-${k++}`));
    }
    const token = match[0];
    const key = `t-${k++}`;

    if (token.startsWith('$$') && token.endsWith('$$')) {
      nodes.push(renderLatex(token.slice(2, -2), true, key));
    } else if (token.startsWith('$') && token.endsWith('$')) {
      nodes.push(renderLatex(token.slice(1, -1), false, key));
    } else if (token.startsWith('**') && token.endsWith('**')) {
      const inner = token.slice(2, -2);
      const hm = TERM_HINDI_RE.exec(inner);
      if (hm) {
        const eng = hm[1].trim();
        const hindi = hm[2].trim();
        if (hindiMode === 'off') {
          nodes.push(<strong key={key}>{eng}</strong>);
        } else if (hindiMode === 'hover') {
          nodes.push(
            <span key={key} className="hindi-hover-chip" tabIndex={0}>
              <strong>{eng}</strong>
              <span className="hindi-tooltip font-hindi">{hindi}</span>
            </span>
          );
        } else {
          nodes.push(
            <strong key={key}>
              {eng}{' '}
              <span className="font-hindi font-normal text-[0.92em] text-[var(--ink-secondary)]">
                ({hindi})
              </span>
            </strong>
          );
        }
      } else {
        const isWarn =
          highlightFacts && (WARN_BOLD_RE.test(inner) || NEGATION_BOLD_RE.test(inner.trim()));
        nodes.push(
          <strong key={key} className={isWarn ? 'hl-warn' : undefined}>
            {renderInline(inner, { ...opts, highlightFacts: isWarn ? false : highlightFacts })}
          </strong>
        );
      }
    } else if (token.startsWith('*') && token.endsWith('*')) {
      nodes.push(<em key={key}>{renderInline(token.slice(1, -1), opts)}</em>);
    } else if (token.startsWith('`') && token.endsWith('`')) {
      nodes.push(
        <code
          key={key}
          className="font-mono-code text-[0.86em] px-1.5 py-0.5 rounded bg-[var(--bg-subtle)] text-[var(--ink-primary)] hl-code"
        >
          {token.slice(1, -1)}
        </code>
      );
    } else if (token.startsWith('[') && token.includes('](') && token.endsWith(')')) {
      const lm = /^\[([^\]]+)\]\(([^)]+)\)$/.exec(token);
      if (lm) {
        const [, label, href] = lm;
        if (href.startsWith('leaf://')) {
          const leafId = href.slice(7);
          nodes.push(
            <button
              key={key}
              type="button"
              onClick={() => onLeafClick?.(leafId)}
              className="inline font-semibold text-[var(--chapter-accent,var(--accent-default))] underline decoration-dotted underline-offset-2 hover:opacity-80 cursor-pointer"
            >
              {label}
            </button>
          );
        } else if (href.startsWith('fig://')) {
          const [uid, figNum] = href.slice(6).split('/');
          nodes.push(
            <button
              key={key}
              type="button"
              onClick={() => onFigureClick?.(uid, figNum)}
              className="inline font-semibold text-[var(--chapter-accent,var(--accent-default))] underline decoration-dotted underline-offset-2 hover:opacity-80 cursor-pointer"
            >
              {label}
            </button>
          );
        } else {
          nodes.push(
            <a
              key={key}
              href={href}
              target="_blank"
              rel="noreferrer"
              className="text-[var(--chapter-accent,var(--accent-default))] underline underline-offset-2 hover:opacity-80"
            >
              {label}
            </a>
          );
        }
      } else {
        nodes.push(token);
      }
    } else if (/^\[[A-Z][A-Z0-9]*-[A-Z0-9]+:p/.test(token)) {
      nodes.push(
        <span
          key={key}
          title="Verified source locator"
          className="font-mono-code text-[0.72em] px-1 py-0.5 ml-0.5 rounded bg-[var(--bg-subtle)] text-[var(--ink-muted)] border border-[var(--border-subtle)] align-middle"
        >
          {token}
        </span>
      );
    } else {
      nodes.push(token);
    }

    lastIndex = pattern.lastIndex;
  }

  if (lastIndex < text.length) {
    nodes.push(renderPlainSlice(text.slice(lastIndex), opts, `tail-${k++}`));
  }

  return nodes;
}

/** One note point: a leading "**Label:**" becomes a lead chip, the rest renders inline. */
export function renderPoint(text: string, opts: RichTextOptions = {}): React.ReactNode {
  const m = LEAD_RE.exec(text);
  if (!m || !(m[2] || m[1].trimEnd().endsWith(':'))) return renderInline(text, opts);
  return (
    <>
      <span className="note-lead">
        {renderInline(`**${m[1]}**${m[2] ? ':' : ''}`, { ...opts, highlightFacts: false })}
      </span>
      {renderInline(text.slice(m[0].length), opts)}
    </>
  );
}

/** Icon and fallback label of each callout kind, shared by the reader, cue boxes and the PDF export. */
export const CALLOUT_META: Record<
  Extract<Block, { type: 'callout' }>['kind'],
  { icon: React.ComponentType<{ className?: string }>; label: string }
> = {
  fact: { icon: BookmarkCheck, label: 'Key Exam Fact' },
  trap: { icon: AlertTriangle, label: 'Common Mistake to Avoid' },
  worked: { icon: Calculator, label: 'Worked Example' },
  deeper: { icon: Telescope, label: 'Extra Depth' },
  memo: { icon: Lightbulb, label: 'Memory Tip' },
  note: { icon: Info, label: 'Note' },
};

/** Solid label tab shared by data callouts and prose-detected cue boxes. */
export function CalloutTag({
  icon: Icon,
  children,
}: {
  icon: React.ComponentType<{ className?: string }>;
  children: React.ReactNode;
}) {
  return (
    <span className="callout-tag">
      <Icon className="w-3.5 h-3.5 shrink-0" />
      <span>{children}</span>
    </span>
  );
}

/**
 * Splits a multi-sentence study paragraph into crisp points without breaking
 * LaTeX math, markdown links, decimal numbers, section refs, or abbreviations.
 */
export function splitIntoNotePoints(text: string): string[] {
  const placeholders: string[] = [];
  const protect = (raw: string): string => {
    const id = `@@PROT${placeholders.length}@@`;
    placeholders.push(raw);
    return id;
  };

  // Protect display math, inline math, markdown links, code spans, and decimals
  let masked = text
    .replace(/\$\$[\s\S]+?\$\$/g, protect)
    .replace(/\$(?!\s)[^$\n]+?(?<!\s)\$/g, protect)
    .replace(/\[[^\]]+\]\([^)]+\)/g, protect)
    .replace(/`[^`\n]+`/g, protect)
    .replace(/\d+\.\d+/g, protect)
    .replace(/§\d+(?:\.\d+)*/g, protect);

  const sentences: string[] = [];
  let buf = '';
  let i = 0;

  while (i < masked.length) {
    const ch = masked[i];
    buf += ch;

    const isEndPunct = ch === '.' || ch === '!' || ch === '?';
    if (isEndPunct) {
      // Absorb closing quote/paren/bold right after punctuation
      while (i + 1 < masked.length && /["')\]*]/.test(masked[i + 1])) {
        i++;
        buf += masked[i];
      }

      const rest = masked.slice(i + 1);
      const nextSpaceAndStart = /^\s+(?:[*_(“"‘'\u0900-\u097F]|[A-Z0-9]|@@PROT)/.test(rest);
      const plainBefore = buf.replace(/[*_"')\]—–-]+$/g, '');
      const isAbbrev = ch === '.' && ABBREV_END_RE.test(plainBefore);

      if (nextSpaceAndStart && !isAbbrev && buf.trim().length >= 24) {
        sentences.push(buf.trim());
        buf = '';
        while (i + 1 < masked.length && /\s/.test(masked[i + 1])) {
          i++;
        }
      }
    }
    i++;
  }

  if (buf.trim()) {
    sentences.push(buf.trim());
  }

  const restored = sentences.map((s) =>
    s.replace(/@@PROT(\d+)@@/g, (_, idx) => placeholders[Number(idx)] ?? '')
  );

  // If still 1 long sentence with 3+ semicolon-separated clauses, split neatly on semicolons
  if (restored.length === 1 && text.length > 200) {
    const semiProtected = masked.split(/;\s+/);
    if (semiProtected.length >= 3 && semiProtected.every((part) => part.trim().length >= 18)) {
      return semiProtected.map((s) =>
        s
          .trim()
          .replace(/@@PROT(\d+)@@/g, (_, idx) => placeholders[Number(idx)] ?? '')
      );
    }
  }

  return restored;
}

interface ListNode {
  text: string;
  ordered: boolean;
  indent: number;
  children: ListNode[];
}

function parseIndentedList(lines: string[]): { lead?: string; items: ListNode[] } | null {
  const listLineRe = /^(\s*)(?:([-*•])|(\d+)[.)])\s+(.*)$/;
  let startIdx = 0;
  let lead: string | undefined;

  if (!listLineRe.test(lines[0])) {
    // Allow a bold heading/intro line directly followed by bullet items
    if (lines.length >= 2 && listLineRe.test(lines[1])) {
      lead = lines[0].trim();
      startIdx = 1;
    } else {
      return null;
    }
  }

  const roots: ListNode[] = [];
  const stack: ListNode[] = [];

  for (let i = startIdx; i < lines.length; i++) {
    const ln = lines[i];
    const m = listLineRe.exec(ln);
    if (!m) {
      // Continuation text for previous bullet
      if (stack.length > 0 && ln.trim()) {
        stack[stack.length - 1].text += ' ' + ln.trim();
        continue;
      }
      return null;
    }
    const indent = m[1].replace(/\t/g, '  ').length;
    const ordered = Boolean(m[3]);
    const node: ListNode = {
      text: m[4].trim(),
      ordered,
      indent,
      children: [],
    };

    while (stack.length > 0 && stack[stack.length - 1].indent >= indent) {
      stack.pop();
    }
    if (stack.length === 0) {
      roots.push(node);
    } else {
      stack[stack.length - 1].children.push(node);
    }
    stack.push(node);
  }

  return roots.length > 0 ? { lead, items: roots } : null;
}

function renderListTree(
  items: ListNode[],
  options: RichTextOptions | undefined,
  depth: number,
  keyPrefix: string
): React.ReactNode {
  if (items.length === 0) return null;
  const isOrdered = items[0].ordered;
  const listCls =
    depth === 0
      ? isOrdered
        ? 'notes-list list-decimal'
        : 'notes-list list-disc'
      : depth === 1
        ? isOrdered
          ? 'notes-sublist list-decimal'
          : 'notes-sublist'
        : 'notes-sublist-deep';

  const Tag = isOrdered ? 'ol' : 'ul';
  return (
    <Tag key={keyPrefix} className={listCls}>
      {items.map((item, idx) => {
        // In Pointers mode, also break long multi-sentence top-level bullets into a main point + sub-points
        if (
          options?.pointersMode &&
          depth === 0 &&
          item.children.length === 0 &&
          item.text.length >= 175
        ) {
          const pts = splitIntoNotePoints(item.text);
          if (pts.length >= 2 && pts[0].length >= 28) {
            return (
              <li key={`${keyPrefix}-${idx}`}>
                <span>{renderPoint(pts[0], options)}</span>
                <ul className="notes-sublist">
                  {pts.slice(1).map((sub, si) => (
                    <li key={si}>{renderPoint(sub, options)}</li>
                  ))}
                </ul>
              </li>
            );
          }
        }
        return (
          <li key={`${keyPrefix}-${idx}`}>
            <span>{renderPoint(item.text, options)}</span>
            {item.children.length > 0 &&
              renderListTree(item.children, options, depth + 1, `${keyPrefix}-${idx}-c`)}
          </li>
        );
      })}
    </Tag>
  );
}

/** A markdown `>` quotation, kept whole: passages are read as written, never split into points. */
function renderQuote(lines: string[], options: RichTextOptions | undefined, key: string): React.ReactNode {
  const quoteOpts = { ...options, highlightFacts: false };
  const paras = lines
    .map((line) => line.replace(/^\s*>\s?/, '').trimEnd())
    .join('\n')
    .split(/\n\s*\n/);
  return (
    <blockquote key={key} className="study-quote">
      {paras.map((para, pi) => (
        <p key={pi}>
          {para.split('\n').map((line, li) => (
            <React.Fragment key={li}>
              {li > 0 && <br />}
              {renderInline(line, quoteOpts)}
            </React.Fragment>
          ))}
        </p>
      ))}
    </blockquote>
  );
}

function detectCue(text: string): { tone: 'trap' | 'memo'; label: string; body: string } | null {
  const trap = TRAP_CUE_RE.exec(text);
  if (trap) return { tone: 'trap', label: trap[1], body: text.slice(trap[0].length) };
  // A "Remember …:" line only introduces what follows, so it stays an ordinary paragraph.
  if (MEMO_CUE_RE.test(text) && !text.endsWith(':')) return { tone: 'memo', label: 'Remember', body: text };
  return null;
}

/** An ordinary paragraph: scan-friendly points in Pointers mode, otherwise lines with breaks. */
function renderProseParagraph(
  text: string,
  options: RichTextOptions | undefined,
  key: string
): React.ReactNode {
  const lines = text.split('\n');
  if (options?.pointersMode && !lines.some((line) => line.trim().startsWith('$$'))) {
    const lead = lines.length > 1 ? lines[0].trim() : '';
    const points = (lead ? lines.slice(1) : lines).flatMap((line) =>
      splitIntoNotePoints(line.trim())
    );

    // "**Name of the method.** Step. Step." keeps its steps nested under the name
    if (!lead && points.length > 2 && /^\*\*[^*]+\*\*$/.test(points[0])) {
      return (
        <div key={key} className="notes-pointer-group">
          <ul className="notes-list list-disc">
            <li>
              <span>{renderPoint(points[0], options)}</span>
              <ul className="notes-sublist">
                {points.slice(1).map((point, pointIdx) => (
                  <li key={pointIdx}>{renderPoint(point, options)}</li>
                ))}
              </ul>
            </li>
          </ul>
        </div>
      );
    }

    if (points.length > 0 && (points.length > 1 || !text.endsWith(':'))) {
      return (
        <div key={key} className="notes-pointer-group">
          {lead && <p className="notes-pointer-lead">{renderInline(lead, options)}</p>}
          <ul className="notes-list list-disc">
            {points.map((point, pointIdx) => (
              <li key={pointIdx}>{renderPoint(point, options)}</li>
            ))}
          </ul>
        </div>
      );
    }
  }

  return (
    <p key={key} className="mb-3 last:mb-0">
      {lines.map((line, li) => (
        <React.Fragment key={li}>
          {li > 0 && <br />}
          {renderPoint(line, options)}
        </React.Fragment>
      ))}
    </p>
  );
}

function renderTable(lines: string[], options: RichTextOptions | undefined, key: string): React.ReactNode {
  const cells = (line: string) => line.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim());
  const [head, , ...rows] = lines;
  return (
    <div key={key} className="my-4 overflow-x-auto rounded-lg border border-[var(--border-subtle)] font-sans-ui">
      <table className="book-table w-full text-left border-collapse text-sm">
        <thead>
          <tr className="book-table-head border-b border-[var(--border-strong)]">
            {cells(head).map((c, i) => (
              <th key={i} className="px-3 py-2 font-semibold text-xs text-[var(--ink-secondary)]">
                {renderInline(c, options)}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-[var(--border-subtle)]">
          {rows.map((row, r) => (
            <tr key={r}>
              {cells(row).map((c, i) => (
                <td key={i} className="px-3 py-2 align-top leading-snug">
                  {renderInline(c, options)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function RichMarkdown({
  text,
  options,
  className = '',
}: {
  text: string;
  options?: RichTextOptions;
  className?: string;
}) {
  if (!text) return null;
  const paragraphs = text
    // Gemini often leaves out the blank line around headings and tables.
    .replace(/^(#{1,6} .*)\n(?!\n)/gm, '$1\n\n')
    .replace(/^(?![ \t]*\|)(.*\S.*)\n(?=[ \t]*\|)/gm, '$1\n\n')
    .replace(/^([ \t]*\|.*)\n(?![ \t]*\||\n)/gm, '$1\n\n')
    .split(/\n{2,}/);

  return (
    <div className={className}>
      {paragraphs.map((para, idx) => {
        const trimmed = para.trim();
        if (!trimmed) return null;

        if (trimmed.startsWith('$$') && trimmed.endsWith('$$')) {
          return renderLatex(trimmed.slice(2, -2), true, `p-${idx}`);
        }

        const lines = trimmed.split('\n');

        if (lines.every((line) => /^\s*>/.test(line))) {
          return renderQuote(lines, options, `p-${idx}`);
        }

        if (/^-{3,}$/.test(trimmed)) return <hr key={`p-${idx}`} className="my-5 border-[var(--border-subtle)]" />;

        if (lines.length > 1 && /^\s*\|?[\s:|-]+$/.test(lines[1]) && lines.every((line) => line.includes('|'))) {
          return renderTable(lines, options, `p-${idx}`);
        }

        // True nested bullet / numbered list (including bold-lead + list)
        const parsedList = parseIndentedList(lines);
        if (parsedList) {
          return (
            <div key={`p-${idx}`} className="my-2">
              {parsedList.lead && (
                <p className="mb-1.5 font-medium text-[var(--ink-primary)]">
                  {renderPoint(parsedList.lead, options)}
                </p>
              )}
              {renderListTree(parsedList.items, options, 0, `list-${idx}`)}
            </div>
          );
        }

        // Heading inside markdown
        const heading = /^(#{1,6}) (.*)$/.exec(trimmed);
        if (heading) {
          const content = renderInline(heading[2], options);
          return heading[1].length > 2 ? (
            <h4 key={`p-${idx}`} className="font-semibold text-base mt-3 mb-1.5">
              {content}
            </h4>
          ) : (
            <h3 key={`p-${idx}`} className="font-semibold text-lg mt-4 mb-2">
              {content}
            </h3>
          );
        }

        const cue = options?.cueBoxes ? detectCue(trimmed) : null;
        if (cue) {
          return (
            // A div, not <aside>: the app's print stylesheet hides every aside as page chrome.
            <div key={`p-${idx}`} role="note" className={`study-callout callout-${cue.tone}`}>
              <CalloutTag icon={CALLOUT_META[cue.tone].icon}>{cue.label}</CalloutTag>
              {renderProseParagraph(cue.body, { ...options, cueBoxes: false }, `cue-${idx}`)}
            </div>
          );
        }

        return renderProseParagraph(trimmed, options, `p-${idx}`);
      })}
    </div>
  );
}
