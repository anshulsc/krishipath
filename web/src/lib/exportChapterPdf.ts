import katex from 'katex';
import type { Block, ChapterData, PinnedWebUpdate, QuestionItem, SavedAiNote } from '../types';

export interface PdfExportOptions {
  includeOverview: boolean;
  includeNotes: boolean;
  includeKeyFacts: boolean;
  includeVisuals: boolean;
  includeRevisionCard: boolean;
  includePracticeLab: boolean;
  includeSavedNotes: boolean;
  includeSources: boolean;
  includeHindi: boolean;
  includeAuditCitations: boolean;
}

export const DEFAULT_PDF_OPTIONS: PdfExportOptions = {
  includeOverview: true,
  includeNotes: true,
  includeKeyFacts: true,
  includeVisuals: false, // figures already appear inline inside Study Notes; enable for extra summary gallery
  includeRevisionCard: true,
  includePracticeLab: true,
  includeSavedNotes: true,
  includeSources: false,
  includeHindi: true,
  includeAuditCitations: false,
};

function escHtml(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function resolveAssetUrl(relUrl: string): string {
  try {
    return new URL(relUrl, window.location.href).href;
  } catch {
    return relUrl;
  }
}

function renderInlineHtml(text: string, includeHindi: boolean): string {
  if (!text) return '';
  const pattern =
    /(\$\$[\s\S]+?\$\$|\$(?!\s)[^$\n]+?(?<!\s)\$|\[[^\]]+\]\([^)]+\)|\*\*[^*\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+`|\[[A-Z][A-Z0-9]*-[A-Z0-9]+:p[^\]]+\])/g;

  let out = '';
  let last = 0;
  let m: RegExpExecArray | null;

  while ((m = pattern.exec(text)) !== null) {
    if (m.index > last) {
      let plain = text.slice(last, m.index);
      if (!includeHindi) {
        plain = plain.replace(/\s*\([^()]*[\u0900-\u097F][^()]*\)/g, '');
      }
      out += escHtml(plain);
    }
    const tok = m[0];

    if (tok.startsWith('$$') && tok.endsWith('$$')) {
      try {
        out += `<div class="math-block">${katex.renderToString(tok.slice(2, -2).trim(), {
          displayMode: true,
          throwOnError: false,
          strict: false,
        })}</div>`;
      } catch {
        out += `<pre>${escHtml(tok)}</pre>`;
      }
    } else if (tok.startsWith('$') && tok.endsWith('$')) {
      try {
        out += katex.renderToString(tok.slice(1, -1).trim(), {
          displayMode: false,
          throwOnError: false,
          strict: false,
        });
      } catch {
        out += `<code>${escHtml(tok)}</code>`;
      }
    } else if (tok.startsWith('**') && tok.endsWith('**')) {
      let inner = tok.slice(2, -2);
      if (!includeHindi) {
        inner = inner.replace(/\s*\([^()]*[\u0900-\u097F][^()]*\)/g, '');
      }
      out += `<strong>${renderInlineHtml(inner, includeHindi)}</strong>`;
    } else if (tok.startsWith('*') && tok.endsWith('*')) {
      out += `<em>${renderInlineHtml(tok.slice(1, -1), includeHindi)}</em>`;
    } else if (tok.startsWith('`') && tok.endsWith('`')) {
      out += `<code>${escHtml(tok.slice(1, -1))}</code>`;
    } else if (tok.startsWith('[') && tok.includes('](') && tok.endsWith(')')) {
      const lm = /^\[([^\]]+)\]\(([^)]+)\)$/.exec(tok);
      if (lm) {
        out += `<span class="xref">${escHtml(lm[1])}</span>`;
      } else {
        out += escHtml(tok);
      }
    } else if (/^\[[A-Z][A-Z0-9]*-[A-Z0-9]+:p/.test(tok)) {
      out += `<span class="cite">${escHtml(tok)}</span>`;
    } else {
      out += escHtml(tok);
    }

    last = pattern.lastIndex;
  }

  if (last < text.length) {
    let tail = text.slice(last);
    if (!includeHindi) {
      tail = tail.replace(/\s*\([^()]*[\u0900-\u097F][^()]*\)/g, '');
    }
    out += escHtml(tail);
  }
  return out;
}

function renderPdfListHtml(lines: string[], includeHindi: boolean): string | null {
  const listRe = /^(\s*)(?:([-*•])|(\d+)[.)])\s+(.*)$/;
  let startIdx = 0;
  let leadHtml = '';
  if (!listRe.test(lines[0])) {
    if (lines.length >= 2 && listRe.test(lines[1])) {
      leadHtml = `<p><strong>${renderInlineHtml(lines[0].trim(), includeHindi)}</strong></p>`;
      startIdx = 1;
    } else {
      return null;
    }
  }
  interface PdfNode {
    text: string;
    ordered: boolean;
    indent: number;
    children: PdfNode[];
  }
  const roots: PdfNode[] = [];
  const stack: PdfNode[] = [];
  for (let i = startIdx; i < lines.length; i++) {
    const m = listRe.exec(lines[i]);
    if (!m) {
      if (stack.length > 0 && lines[i].trim()) {
        stack[stack.length - 1].text += ' ' + lines[i].trim();
        continue;
      }
      return null;
    }
    const indent = m[1].replace(/\t/g, '  ').length;
    const node: PdfNode = { text: m[4].trim(), ordered: Boolean(m[3]), indent, children: [] };
    while (stack.length > 0 && stack[stack.length - 1].indent >= indent) stack.pop();
    if (stack.length === 0) roots.push(node);
    else stack[stack.length - 1].children.push(node);
    stack.push(node);
  }
  const renderNodes = (nodes: PdfNode[]): string => {
    if (!nodes.length) return '';
    const tag = nodes[0].ordered ? 'ol' : 'ul';
    return `<${tag}>${nodes
      .map(
        (n) =>
          `<li>${renderInlineHtml(n.text, includeHindi)}${n.children.length ? renderNodes(n.children) : ''}</li>`
      )
      .join('')}</${tag}>`;
  };
  return leadHtml + renderNodes(roots);
}

function renderMarkdownHtml(text: string, includeHindi: boolean): string {
  if (!text) return '';
  return text
    .split(/\n{2,}/)
    .map((para) => {
      const t = para.trim();
      if (!t) return '';
      if (t.startsWith('$$') && t.endsWith('$$')) {
        return renderInlineHtml(t, includeHindi);
      }
      const lines = t.split('\n');
      const listHtml = renderPdfListHtml(lines, includeHindi);
      if (listHtml) {
        return listHtml;
      }
      if (t.startsWith('### ')) {
        return `<h4>${renderInlineHtml(t.slice(4), includeHindi)}</h4>`;
      }
      if (t.startsWith('## ')) {
        return `<h3>${renderInlineHtml(t.slice(3), includeHindi)}</h3>`;
      }
      return `<p>${lines.map((l) => renderInlineHtml(l, includeHindi)).join('<br/>')}</p>`;
    })
    .join('\n');
}

function renderBlocksHtml(blocks: Block[], opts: PdfExportOptions): string {
  return blocks
    .map((b) => {
      if (b.type === 'heading') {
        const text = opts.includeAuditCitations && b.auditText ? b.auditText : b.text;
        const tag = b.level === 3 ? 'h4' : 'h5';
        return `<${tag} class="subhead">${renderInlineHtml(text, opts.includeHindi)}</${tag}>`;
      }
      if (b.type === 'math') {
        return renderInlineHtml(b.content, opts.includeHindi);
      }
      if (b.type === 'prose') {
        const text = opts.includeAuditCitations && b.auditContent ? b.auditContent : b.content;
        return renderMarkdownHtml(text, opts.includeHindi);
      }
      if (b.type === 'table') {
        const rows = opts.includeAuditCitations && b.auditRows ? b.auditRows : b.rows;
        return `
          <table class="book-table">
            <thead><tr>${b.headers
              .map((h) => `<th>${renderInlineHtml(h, opts.includeHindi)}</th>`)
              .join('')}</tr></thead>
            <tbody>${rows
              .map(
                (r) =>
                  `<tr>${r
                    .map((c) => `<td>${renderInlineHtml(c, opts.includeHindi)}</td>`)
                    .join('')}</tr>`
              )
              .join('')}</tbody>
          </table>`;
      }
      if (b.type === 'figure') {
        const cap = opts.includeAuditCitations && b.auditCaption ? b.auditCaption : b.caption;
        const cred = opts.includeAuditCitations && b.auditCredit ? b.auditCredit : b.credit;
        return `
          <figure class="book-figure">
            <img src="${resolveAssetUrl(b.url)}" alt="${escHtml(cap)}" />
            <figcaption>
              <span class="fig-label">Fig. ${escHtml(b.figNum)}</span>
              ${renderInlineHtml(cap, opts.includeHindi)}
              ${cred ? `<span class="fig-credit"> — ${renderInlineHtml(cred, opts.includeHindi)}</span>` : ''}
            </figcaption>
          </figure>`;
      }
      if (b.type === 'callout') {
        const content = opts.includeAuditCitations && b.auditContent ? b.auditContent : b.content;
        const label = b.label || (b.kind === 'fact' ? 'Key Exam Fact' : '');
        const title = b.title ? `${label} — ${b.title}` : label;
        return `
          <div class="callout callout-${b.kind}">
            <div class="callout-title">${escHtml(title)}</div>
            <div class="callout-body">${renderMarkdownHtml(content, opts.includeHindi)}</div>
          </div>`;
      }
      return '';
    })
    .join('\n');
}

function renderQuestionHtml(q: QuestionItem, label: string, includeHindi: boolean): string {
  const figHtml = q.stemFigure
    ? `<div class="q-fig"><img src="${resolveAssetUrl(q.stemFigure.url)}" alt="Figure" /></div>`
    : '';
  return `
    <div class="mcq-item">
      <div class="mcq-head">
        <span class="mcq-num">${escHtml(label)}</span>
        ${q.topic ? `<span class="mcq-topic">${renderInlineHtml(q.topic, includeHindi)}</span>` : ''}
      </div>
      <div class="mcq-stem">${renderMarkdownHtml(q.stem, includeHindi)}</div>
      ${figHtml}
      <div class="mcq-opts">
        ${q.options
          .map(
            (o) =>
              `<div class="mcq-opt"><span class="opt-lbl">${escHtml(o.label)}.</span> <span>${renderInlineHtml(
                o.text,
                includeHindi
              )}</span></div>`
          )
          .join('')}
      </div>
    </div>`;
}

export function buildChapterPdfHtml(
  chapter: ChapterData,
  opts: PdfExportOptions,
  pinnedUpdates: PinnedWebUpdate[] = [],
  savedNotes: SavedAiNote[] = []
): string {
  const accentDark = `#${chapter.accent.dark}`;
  const accentTint = `#${chapter.accent.tint}`;

  // Collect KaTeX stylesheet from currently loaded styles so PDF math renders identically offline too
  const katexLinks = Array.from(document.querySelectorAll('link[rel="stylesheet"], style'))
    .map((el) => {
      if (el.tagName === 'LINK') {
        const href = (el as HTMLLinkElement).href;
        if (href.includes('fonts.googleapis') || href.includes('katex') || href.includes('assets/index')) {
          return `<link rel="stylesheet" href="${href}" />`;
        }
      }
      return '';
    })
    .join('\n');

  const allLeaves = chapter.topics.flatMap((t) => t.leaves);
  const allExercises = allLeaves.flatMap((lf) =>
    lf.exercises.map((ex, i) => ({ label: `Ex ${lf.sectionNum}.${i + 1}`, q: ex }))
  );

  const sectionsHtml: string[] = [];

  // 1. Cover & Table of Contents
  sectionsHtml.push(`
    <header class="cover-banner">
      <div class="cover-eyebrow">
        ICAR T-3 / T-4 (2026) Complete Study Book · ${
          chapter.bookId === 'prelims'
            ? `Paper-I Preliminary · Section ${chapter.number}`
            : `Paper-II Mains · Part ${chapter.partNumeral || ''} · Unit ${chapter.number}`
        }
      </div>
      <h1>Chapter ${chapter.number}: ${escHtml(chapter.title)}</h1>
      <p class="cover-sub">${escHtml(chapter.subtitle)}</p>
      <div class="stat-row">
        <span>${chapter.stats.leaves} Syllabus Sections</span>
        <span>${chapter.stats.figures} Diagrams</span>
        <span>${chapter.stats.practiceMcqs + chapter.stats.exercises + chapter.stats.pyqs} Questions</span>
        <span>~${chapter.stats.estimatedMinutes} min study time</span>
      </div>
    </header>
  `);

  if (opts.includeOverview) {
    const lead = opts.includeAuditCitations ? chapter.auditLead : chapter.lead;
    sectionsHtml.push(`
      <section class="book-section">
        <div class="lead-box">${renderMarkdownHtml(lead, opts.includeHindi)}</div>
        <h2 class="section-heading">In This Chapter — Syllabus Contents</h2>
        <div class="toc-grid">
          ${chapter.topics
            .map(
              (t) => `
            <div class="toc-topic">
              <div class="toc-topic-head"><span>${escHtml(t.letter)}</span> ${escHtml(t.title)}</div>
              <ul>
                ${t.leaves
                  .map(
                    (lf) =>
                      `<li><span class="sec-num">§${escHtml(lf.sectionNum)}</span> ${escHtml(lf.title)}</li>`
                  )
                  .join('')}
              </ul>
            </div>`
            )
            .join('')}
        </div>
      </section>
    `);
  }

  // 2. Complete Study Notes
  if (opts.includeNotes) {
    sectionsHtml.push(`
      <section class="book-section page-break">
        ${chapter.topics
          .map(
            (t) => `
          <div class="topic-band">
            <span class="topic-letter">${escHtml(t.letter)}</span>
            <span>${escHtml(t.title)}</span>
          </div>
          ${t.leaves
            .map(
              (lf) => `
            <article class="leaf-article">
              <h2 class="leaf-title">
                <span class="sec-num">§${escHtml(lf.sectionNum)}</span>
                ${renderInlineHtml(lf.title, opts.includeHindi)}
              </h2>
              ${
                lf.hindi && opts.includeHindi
                  ? `<div class="leaf-hindi">${escHtml(lf.hindi)}</div>`
                  : ''
              }
              ${renderBlocksHtml(lf.blocks, opts)}
            </article>`
            )
            .join('')}
        `
          )
          .join('')}
      </section>
    `);
  }

  // 3. Key Facts, Memory Aids & Go Deeper
  if (opts.includeKeyFacts) {
    sectionsHtml.push(`
      <section class="book-section page-break">
        <h2 class="section-heading">Key Facts & Memory Aids</h2>
        ${renderBlocksHtml(chapter.keyFacts, opts)}
        <div class="callout callout-memo">
          <div class="callout-title">Memory Aids, Mnemonics & Traps</div>
          <div class="callout-body">${renderBlocksHtml(chapter.memoryAids, opts)}</div>
        </div>
        ${
          chapter.deeper.length > 0
            ? `<div class="callout callout-deeper">
                <div class="callout-title">Go Deeper (Optional T-4 Depth)</div>
                <div class="callout-body">${renderBlocksHtml(chapter.deeper, opts)}</div>
              </div>`
            : ''
        }
      </section>
    `);
  }

  // 4. Optional Dedicated Visuals Gallery
  if (opts.includeVisuals && chapter.figures.length > 0) {
    sectionsHtml.push(`
      <section class="book-section page-break">
        <h2 class="section-heading">Chapter Visuals Gallery (${chapter.figures.length} Figures)</h2>
        <div class="visuals-grid">
          ${chapter.figures
            .map(
              (f) => `
            <figure class="book-figure">
              <img src="${resolveAssetUrl(f.url)}" alt="${escHtml(f.caption)}" />
              <figcaption>
                <span class="fig-label">Fig. ${escHtml(f.figNum)}</span>
                ${renderInlineHtml(f.caption, opts.includeHindi)}
              </figcaption>
            </figure>`
            )
            .join('')}
        </div>
      </section>
    `);
  }

  // 5. Night-Before Rapid Revision Card
  if (opts.includeRevisionCard) {
    sectionsHtml.push(`
      <section class="book-section page-break revision-page">
        <h2 class="section-heading">Night-Before Rapid Revision Card</h2>
        ${
          chapter.revisionCard.length > 0
            ? `<table class="book-table rev-table">
                <thead><tr><th>Exam Focus</th><th>High-Value Recall & Formula</th><th>Critical Caution</th></tr></thead>
                <tbody>
                  ${chapter.revisionCard
                    .map(
                      (r) => `
                    <tr>
                      <td><strong>${renderInlineHtml(r.focus, opts.includeHindi)}</strong></td>
                      <td>${renderInlineHtml(r.recall, opts.includeHindi)}</td>
                      <td class="caution-cell">${renderInlineHtml(r.caution, opts.includeHindi)}</td>
                    </tr>`
                    )
                    .join('')}
                </tbody>
              </table>`
            : renderBlocksHtml(chapter.revisionBlocks, opts)
        }
      </section>
    `);
  }

  // 6. Practice Lab + Separate Answer Key
  if (opts.includePracticeLab) {
    const answerEntries: { label: string; q: QuestionItem }[] = [];
    const pyqItems = chapter.pyqs.map((q) => {
      const label = `2016 Q${q.qno || q.number}`;
      answerEntries.push({ label, q });
      return renderQuestionHtml(q, label, opts.includeHindi);
    });
    const pracItems = chapter.practiceMcqs.map((q) => {
      const label = `Q${q.number}`;
      answerEntries.push({ label, q });
      return renderQuestionHtml(q, label, opts.includeHindi);
    });
    const exItems = allExercises.map(({ label, q }) => {
      answerEntries.push({ label, q });
      return renderQuestionHtml(q, label, opts.includeHindi);
    });

    sectionsHtml.push(`
      <section class="book-section page-break">
        <h2 class="section-heading">Practice Lab — Test Yourself (${answerEntries.length} Questions)</h2>
        <p class="small-note">Attempt all questions honestly first. The complete Answer Key & Explanations begin on the next section.</p>
        ${pyqItems.length ? `<h3 class="sub-banner">Mapped 2016 T-3 Previous-Year Questions</h3>${pyqItems.join('')}` : ''}
        ${pracItems.length ? `<h3 class="sub-banner">Exam-Style Practice MCQs</h3>${pracItems.join('')}` : ''}
        ${exItems.length ? `<h3 class="sub-banner">Section-Wise Quick Exercises</h3>${exItems.join('')}` : ''}
      </section>

      <section class="book-section page-break">
        <h2 class="section-heading">Answer Key & Detailed Explanations</h2>
        <div class="answer-key-grid">
          ${answerEntries
            .map(
              ({ label, q }) => `
            <div class="ans-item">
              <span class="ans-num">${escHtml(label)}</span>
              <strong class="ans-letter">${escHtml(q.answer)}</strong>
              ${q.answerText ? `<span class="ans-text">(${escHtml(q.answerText)})</span>` : ''}
              <span class="ans-exp">${renderInlineHtml(q.explanation, opts.includeHindi)}</span>
            </div>`
            )
            .join('')}
        </div>
      </section>
    `);
  }

  // 6b. Personal Saved Q&A Notes
  if (opts.includeSavedNotes && savedNotes.length > 0) {
    sectionsHtml.push(`
      <section class="book-section page-break">
        <h2 class="section-heading">My Saved Q&amp;A Study Notes (${savedNotes.length})</h2>
        <p class="small-note">Questions and explanations you saved while studying Chapter ${chapter.number}.</p>
        ${savedNotes
          .map(
            (n, idx) => `
          <div class="callout callout-worked">
            <div class="callout-title">Note ${idx + 1}${n.sectionNum ? ` · §${escHtml(n.sectionNum)}` : ''}${
              n.lessonTitle ? ` — ${escHtml(n.lessonTitle)}` : ''
            }</div>
            <p><strong>Q:</strong> ${renderInlineHtml(n.question, opts.includeHindi)}</p>
            <div>${renderMarkdownHtml(n.answer, opts.includeHindi)}</div>
          </div>`
          )
          .join('')}
      </section>
    `);
  }

  // 7. Sources & Pinned Live Updates
  if (opts.includeSources) {
    sectionsHtml.push(`
      <section class="book-section page-break">
        <h2 class="section-heading">Verified Sources & Live Updates</h2>
        ${
          pinnedUpdates.length > 0
            ? `<div class="callout callout-note">
                <div class="callout-title">Your Pinned Live Web Updates (${pinnedUpdates.length})</div>
                ${pinnedUpdates
                  .map(
                    (p) =>
                      `<p><strong>${escHtml(p.title)}</strong> (${escHtml(p.verifiedDate)}): ${renderInlineHtml(
                        p.summary,
                        opts.includeHindi
                      )}</p>`
                  )
                  .join('')}
              </div>`
            : ''
        }
        <ul class="source-list">
          ${chapter.sources
            .map(
              (s) =>
                `<li>${s.id ? `<strong>${escHtml(s.id)}</strong> ` : ''}${
                  s.meta ? `<em>(${escHtml(s.meta)})</em> ` : ''
                }${renderInlineHtml(s.text, opts.includeHindi)}</li>`
            )
            .join('')}
        </ul>
      </section>
    `);
  }

  return `<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Ch. ${chapter.number} — ${escHtml(chapter.title)} · ICAR T-3/T-4 Study Book</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;0,7..72,700;1,7..72,400&family=Noto+Sans+Devanagari:wght@400;600&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet" />
  ${katexLinks}
  <style>
    @page {
      size: A4;
      margin: 15mm 15mm 18mm 15mm;
      @bottom-center {
        content: "KrishiPath · Ch. ${chapter.number} ${escHtml(chapter.title)} · Page " counter(page);
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 8.5pt;
        color: #6b655c;
      }
    }
    * { box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
    body {
      margin: 0;
      padding: 0;
      background: #EFECE5;
      color: #1C1B18;
      font-family: 'Literata', 'Noto Sans Devanagari', Georgia, serif;
      font-size: 10.6pt;
      line-height: 1.62;
    }
    .print-toolbar {
      position: sticky;
      top: 0;
      z-index: 100;
      background: #1C1B18;
      color: #FBFAF7;
      padding: 10px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 13px;
      box-shadow: 0 2px 10px rgba(0,0,0,0.2);
    }
    .print-btn {
      background: ${accentDark};
      color: #fff;
      border: none;
      padding: 8px 18px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 13px;
      cursor: pointer;
    }
    .book-sheet {
      max-width: 210mm;
      margin: 18px auto 40px;
      background: #FBFAF7;
      padding: 16mm;
      box-shadow: 0 8px 32px rgba(28,27,24,0.12);
      border-radius: 6px;
    }
    @media print {
      body { background: #FBFAF7 !important; }
      .print-toolbar { display: none !important; }
      .book-sheet { max-width: none; margin: 0; padding: 0; box-shadow: none; border-radius: 0; }
    }
    .cover-banner {
      background: ${accentTint};
      border-left: 5px solid ${accentDark};
      padding: 16px 20px;
      border-radius: 10px;
      margin-bottom: 18px;
    }
    .cover-eyebrow {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 8.5pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: ${accentDark};
    }
    h1 {
      margin: 5px 0 4px;
      font-size: 22pt;
      line-height: 1.2;
      color: #1C1B18;
    }
    .cover-sub { margin: 0; color: #4A463E; font-size: 11pt; }
    .stat-row {
      margin-top: 10px;
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 8.5pt;
      font-weight: 600;
    }
    .stat-row span {
      background: #fff;
      border: 1px solid #DFD9CC;
      padding: 2px 9px;
      border-radius: 999px;
    }
    .lead-box {
      background: #fff;
      border: 1px solid #E5DFD2;
      padding: 12px 16px;
      border-radius: 8px;
      margin-bottom: 16px;
    }
    .section-heading {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 13pt;
      font-weight: 700;
      color: ${accentDark};
      border-bottom: 2px solid ${accentDark};
      padding-bottom: 4px;
      margin: 18px 0 12px;
      page-break-after: avoid;
    }
    .toc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .toc-topic {
      background: #fff;
      border: 1px solid #E5DFD2;
      border-radius: 8px;
      padding: 8px 11px;
      break-inside: avoid;
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 8.8pt;
    }
    .toc-topic-head { font-weight: 700; color: ${accentDark}; margin-bottom: 4px; }
    .toc-topic ul { margin: 0; padding-left: 14px; }
    .toc-topic li { margin-bottom: 2px; }
    .topic-band {
      background: ${accentTint};
      color: ${accentDark};
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-weight: 700;
      font-size: 10.5pt;
      padding: 6px 12px;
      border-radius: 6px;
      margin: 18px 0 10px;
      display: flex;
      align-items: center;
      gap: 8px;
      page-break-after: avoid;
    }
    .topic-letter {
      background: ${accentDark};
      color: #fff;
      width: 20px;
      height: 20px;
      border-radius: 4px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 9pt;
    }
    .leaf-article { margin-bottom: 16px; }
    .leaf-title {
      font-size: 13.5pt;
      margin: 12px 0 3px;
      color: #1C1B18;
      border-bottom: 1px solid #E6E0D3;
      padding-bottom: 3px;
      page-break-after: avoid;
    }
    .leaf-hindi {
      font-family: 'Noto Sans Devanagari', sans-serif;
      font-size: 9.5pt;
      color: #6B655C;
      margin-bottom: 8px;
    }
    .sec-num {
      font-family: 'JetBrains Mono', monospace;
      color: ${accentDark};
      font-weight: 700;
      margin-right: 4px;
    }
    .subhead {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 10.2pt;
      font-weight: 700;
      color: #2B2823;
      margin: 11px 0 5px;
      page-break-after: avoid;
    }
    p { margin: 0 0 7px; }
    ul, ol { margin: 4px 0 8px; padding-left: 18px; }
    li { margin-bottom: 3px; }
    code { font-family: 'JetBrains Mono', monospace; font-size: 9pt; background: #EFECE5; padding: 1px 4px; border-radius: 3px; }
    .xref { color: ${accentDark}; font-weight: 600; }
    .cite { font-family: 'JetBrains Mono', monospace; font-size: 7.5pt; color: #6B655C; background: #EFECE5; padding: 0 3px; border-radius: 3px; }
    .book-table {
      width: 100%;
      border-collapse: collapse;
      margin: 9px 0 12px;
      font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif;
      font-size: 8.6pt;
      line-height: 1.45;
      background: #fff;
    }
    .book-table th {
      background: ${accentTint};
      color: ${accentDark};
      text-align: left;
      padding: 6px 8px;
      border: 1px solid #DDD6C7;
      font-weight: 700;
    }
    .book-table td {
      padding: 5.5px 8px;
      border: 1px solid #E6E0D3;
      vertical-align: top;
    }
    .book-table tr { break-inside: avoid; }
    .caution-cell { color: #7A271A; font-size: 8.2pt; }
    .book-figure {
      margin: 12px 0;
      padding: 8px;
      background: #fff;
      border: 1px solid #E2DCCE;
      border-radius: 8px;
      text-align: center;
      break-inside: avoid;
    }
    .book-figure img { width: 100%; max-width: 100%; height: auto; max-height: 95mm; object-fit: contain; }
    .book-figure figcaption {
      text-align: left;
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 8.3pt;
      color: #4A463E;
      margin-top: 6px;
      padding-top: 5px;
      border-top: 1px solid #EFECE5;
    }
    .fig-label { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: ${accentDark}; margin-right: 4px; }
    .fig-credit { color: #767065; font-size: 7.8pt; }
    .callout {
      margin: 10px 0;
      padding: 9px 12px;
      border-radius: 7px;
      break-inside: avoid;
      font-size: 9.6pt;
    }
    .callout-title {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 8.5pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 4px;
    }
    .callout-trap { background: #FEF3F2; border-left: 4px solid #B42318; }
    .callout-trap .callout-title { color: #B42318; }
    .callout-worked { background: #EEF4FA; border-left: 3.5px solid #2C5880; }
    .callout-worked .callout-title { color: #1F4466; }
    .callout-fact { background: #EEF5F0; border-left: 3.5px solid #2E6A3E; }
    .callout-fact .callout-title { color: #1F4D2B; }
    .callout-memo { background: #F6F1FB; border-left: 3.5px solid #6E4994; }
    .callout-memo .callout-title { color: #4E316E; }
    .callout-deeper { background: #F3F5FC; border: 1.2px dashed #3A4A9C; }
    .callout-deeper .callout-title { color: #3A4A9C; }
    .callout-note { background: #F5F4F0; border-left: 4px solid #57534E; }
    .callout-note .callout-title { color: #57534E; }
    .page-break { page-break-before: always; break-before: page; }
    .small-note { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 8.5pt; color: #6B655C; margin-bottom: 10px; }
    .sub-banner {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 10pt;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: ${accentDark};
      margin: 14px 0 8px;
    }
    .mcq-item {
      background: #fff;
      border: 1px solid #E5DFD2;
      border-radius: 7px;
      padding: 8px 11px;
      margin-bottom: 9px;
      break-inside: avoid;
      font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif;
      font-size: 9pt;
    }
    .mcq-head { display: flex; align-items: center; gap: 7px; margin-bottom: 4px; }
    .mcq-num { background: ${accentDark}; color: #fff; font-family: 'JetBrains Mono', monospace; font-size: 8pt; font-weight: 700; padding: 1px 6px; border-radius: 4px; }
    .mcq-topic { font-size: 8pt; color: #6B655C; }
    .mcq-stem { font-weight: 600; margin-bottom: 5px; }
    .mcq-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 3px 12px; font-size: 8.7pt; }
    .mcq-opt { display: flex; gap: 4px; }
    .opt-lbl { font-weight: 700; color: ${accentDark}; }
    .q-fig img { max-height: 55mm; max-width: 85%; margin: 6px auto; display: block; }
    .answer-key-grid {
      column-count: 2;
      column-gap: 16px;
      font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif;
      font-size: 8.3pt;
      line-height: 1.45;
    }
    .ans-item {
      break-inside: avoid;
      margin-bottom: 7px;
      padding-bottom: 5px;
      border-bottom: 1px dotted #DDD6C7;
    }
    .ans-num { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: ${accentDark}; margin-right: 4px; }
    .ans-letter { color: #166534; margin-right: 3px; }
    .ans-text { font-weight: 600; margin-right: 3px; }
    .ans-exp { color: #4A463E; }
    .visuals-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .source-list { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 8pt; color: #4A463E; }
    .math-block { overflow-x: auto; padding: 4px 0; }
  </style>
</head>
<body>
  <div class="print-toolbar">
    <div><strong>KrishiPath PDF Book Preview</strong> — Ch. ${chapter.number}: ${escHtml(chapter.title)}</div>
    <button class="print-btn" onclick="window.print()">Save as PDF / Print</button>
  </div>
  <main class="book-sheet">
    ${sectionsHtml.join('\n')}
  </main>
  <script>
    window.addEventListener('load', () => {
      setTimeout(() => { window.print(); }, 450);
    });
  </script>
</body>
</html>`;
}

export function exportChapterAsPdf(
  chapter: ChapterData,
  opts: PdfExportOptions,
  pinnedUpdates: PinnedWebUpdate[] = [],
  savedNotes: SavedAiNote[] = []
): void {
  const html = buildChapterPdfHtml(chapter, opts, pinnedUpdates, savedNotes);
  const win = window.open('', '_blank');
  if (win) {
    win.document.open();
    win.document.write(html);
    win.document.close();
    return;
  }
  // Fallback if popup blocker prevents window.open: hidden iframe print!
  const iframe = document.createElement('iframe');
  iframe.style.position = 'fixed';
  iframe.style.right = '0';
  iframe.style.bottom = '0';
  iframe.style.width = '0';
  iframe.style.height = '0';
  iframe.style.border = '0';
  document.body.appendChild(iframe);
  const doc = iframe.contentWindow?.document;
  if (doc) {
    doc.open();
    doc.write(html);
    doc.close();
    setTimeout(() => {
      iframe.contentWindow?.focus();
      iframe.contentWindow?.print();
      setTimeout(() => document.body.removeChild(iframe), 2000);
    }, 600);
  }
}
