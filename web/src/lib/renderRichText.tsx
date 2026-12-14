import React from 'react';
import katex from 'katex';

export interface RichTextOptions {
  hindiMode?: 'full' | 'hover' | 'off';
  onLeafClick?: (leafId: string) => void;
  onFigureClick?: (unitId: string, figNum: string) => void;
  auditMode?: boolean;
}

const DEVA_RE = /[\u0900-\u097F]/;
const TERM_HINDI_RE = /^(.*?)\s*\(([^()]*[\u0900-\u097F][^()]*)\)$/;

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
        className="my-3 overflow-x-auto py-1"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    ) : (
      <span
        key={key}
        className="inline-block align-baseline"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    );
  } catch {
    return (
      <code key={key} className="font-mono-code text-xs px-1 rounded bg-[var(--bg-subtle)]">
        {tex}
      </code>
    );
  }
}

export function renderInline(text: string, opts: RichTextOptions = {}): React.ReactNode[] {
  if (!text) return [];
  const { hindiMode = 'full', onLeafClick, onFigureClick } = opts;

  // Tokenize: $$display$$ | $inline$ | [label](href) | **bold** | *italic* | `code` | [CITE:pN]
  const pattern =
    /(\$\$[\s\S]+?\$\$|\$(?!\s)[^$\n]+?(?<!\s)\$|\[[^\]]+\]\([^)]+\)|\*\*[^*\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+`|\[[A-Z][A-Z0-9]*-[A-Z0-9]+:p[^\]]+\])/g;

  const nodes: React.ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let k = 0;

  while ((match = pattern.exec(text)) !== null) {
    if (match.index > lastIndex) {
      nodes.push(text.slice(lastIndex, match.index));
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
        nodes.push(<strong key={key}>{renderInline(inner, opts)}</strong>);
      }
    } else if (token.startsWith('*') && token.endsWith('*')) {
      nodes.push(<em key={key}>{renderInline(token.slice(1, -1), opts)}</em>);
    } else if (token.startsWith('`') && token.endsWith('`')) {
      nodes.push(
        <code
          key={key}
          className="font-mono-code text-[0.86em] px-1.5 py-0.5 rounded bg-[var(--bg-subtle)] text-[var(--ink-primary)]"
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
    const tail = text.slice(lastIndex);
    if (hindiMode === 'off' && DEVA_RE.test(tail)) {
      nodes.push(tail.replace(/\s*\([^()]*[\u0900-\u097F][^()]*\)/g, ''));
    } else {
      nodes.push(tail);
    }
  }

  return nodes;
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
  const paragraphs = text.split(/\n{2,}/);

  return (
    <div className={className}>
      {paragraphs.map((para, idx) => {
        const trimmed = para.trim();
        if (!trimmed) return null;

        if (trimmed.startsWith('$$') && trimmed.endsWith('$$')) {
          return renderLatex(trimmed.slice(2, -2), true, `p-${idx}`);
        }

        const lines = trimmed.split('\n');
        // Unordered list
        if (lines.every((l) => /^\s*[-*•]\s+/.test(l))) {
          return (
            <ul key={`p-${idx}`} className="list-disc pl-5 space-y-1.5 my-2">
              {lines.map((l, li) => (
                <li key={li}>{renderInline(l.replace(/^\s*[-*•]\s+/, ''), options)}</li>
              ))}
            </ul>
          );
        }
        // Ordered list
        if (lines.every((l) => /^\s*\d+[.)]\s+/.test(l))) {
          return (
            <ol key={`p-${idx}`} className="list-decimal pl-5 space-y-1.5 my-2">
              {lines.map((l, li) => (
                <li key={li}>{renderInline(l.replace(/^\s*\d+[.)]\s+/, ''), options)}</li>
              ))}
            </ol>
          );
        }

        // Heading inside markdown
        if (trimmed.startsWith('### ')) {
          return (
            <h4 key={`p-${idx}`} className="font-semibold text-base mt-3 mb-1.5">
              {renderInline(trimmed.slice(4), options)}
            </h4>
          );
        }
        if (trimmed.startsWith('## ')) {
          return (
            <h3 key={`p-${idx}`} className="font-semibold text-lg mt-4 mb-2">
              {renderInline(trimmed.slice(3), options)}
            </h3>
          );
        }

        return (
          <p key={`p-${idx}`} className="mb-3 last:mb-0">
            {lines.map((line, li) => (
              <React.Fragment key={li}>
                {li > 0 && <br />}
                {renderInline(line, options)}
              </React.Fragment>
            ))}
          </p>
        );
      })}
    </div>
  );
}
