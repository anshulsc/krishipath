import { createElement, type ComponentType, type ReactNode } from 'react';
import { flushSync } from 'react-dom';
import { createRoot } from 'react-dom/client';
import { HelpCircle } from 'lucide-react';
import type { Block, ChapterData, PinnedWebUpdate, QuestionItem, SavedAiNote } from '../types';
import {
  CALLOUT_META,
  CalloutTag,
  renderInline,
  RichMarkdown,
  type RichTextOptions,
} from './renderRichText';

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

/**
 * Static markup from the reader's own React renderer (React's documented client-side way to get HTML),
 * so the PDF carries the same boxes, quotes and highlights as the screen.
 */
function toHtml(node: ReactNode): string {
  const host = document.createElement('div');
  const root = createRoot(host);
  flushSync(() => root.render(node));
  const html = host.innerHTML;
  root.unmount();
  return html;
}

function inlineHtml(text: string, o: RichTextOptions): string {
  return text ? toHtml(renderInline(text, o)) : '';
}

function markdownHtml(text: string, o: RichTextOptions, className = ''): string {
  return text ? toHtml(createElement(RichMarkdown, { text, options: o, className })) : '';
}

/** Practice questions, answers and other non-lesson text: no highlights, no point splitting. */
const plainOpts = (opts: PdfExportOptions): RichTextOptions => ({
  hindiMode: opts.includeHindi ? 'full' : 'off',
});

/** Lesson content, as the reader shows it by default: colour highlights and note points. */
const markedOpts = (opts: PdfExportOptions): RichTextOptions => ({
  ...plainOpts(opts),
  highlightFacts: true,
  pointersMode: true,
});

type Icon = ComponentType<{ className?: string }>;

const tagHtml = (icon: Icon, label: ReactNode): string =>
  toHtml(createElement(CalloutTag, { icon, children: label }));

/** A coloured box with a solid label tab, the same markup as the reader's callouts. */
function boxHtml(tone: string, icon: Icon, label: ReactNode, bodyHtml: string): string {
  return `<div class="study-callout callout-${tone}"><div class="callout-head">${tagHtml(
    icon,
    label
  )}</div>${bodyHtml}</div>`;
}

function renderBlocksHtml(blocks: Block[], opts: PdfExportOptions): string {
  const plain = plainOpts(opts);
  const marked = markedOpts(opts);
  // Numbered as in the reader, which numbers a lesson's sections once it has three or more.
  const headingCount = blocks.filter((b) => b.type === 'heading').length;
  let headingNo = 0;
  return blocks
    .map((b) => {
      if (b.type === 'heading') {
        const text = opts.includeAuditCitations && b.auditText ? b.auditText : b.text;
        const [tag, cls] = b.level === 3 ? ['h4', 'notes-section-heading'] : ['h5', 'notes-subheading'];
        headingNo += 1;
        const num =
          headingCount >= 3 ? `<span class="section-num">${String(headingNo).padStart(2, '0')}</span>` : '';
        return `<${tag} class="subhead ${cls}">${num}<span>${inlineHtml(text, plain)}</span></${tag}>`;
      }
      if (b.type === 'math') {
        return markdownHtml(b.content, marked);
      }
      if (b.type === 'prose') {
        const text = opts.includeAuditCitations && b.auditContent ? b.auditContent : b.content;
        return markdownHtml(text, { ...marked, cueBoxes: true }, 'reader-prose');
      }
      if (b.type === 'table') {
        const rows = opts.includeAuditCitations && b.auditRows ? b.auditRows : b.rows;
        return `
          <table class="book-table">
            <thead><tr>${b.headers.map((h) => `<th>${inlineHtml(h, marked)}</th>`).join('')}</tr></thead>
            <tbody>${rows
              .map((r) => `<tr>${r.map((c) => `<td>${inlineHtml(c, marked)}</td>`).join('')}</tr>`)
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
              ${inlineHtml(cap, marked)}
              ${cred ? `<span class="fig-credit"> — ${inlineHtml(cred, marked)}</span>` : ''}
            </figcaption>
          </figure>`;
      }
      if (b.type === 'callout') {
        const content = opts.includeAuditCitations && b.auditContent ? b.auditContent : b.content;
        const meta = CALLOUT_META[b.kind];
        const name = b.label || meta.label;
        const label = renderInline(b.title ? `${name} — ${b.title}` : name, plain);
        // As in the reader: an empty callout labels the list or table after it.
        if (!content.trim()) {
          return `<div class="callout-label callout-${b.kind}">${tagHtml(meta.icon, label)}</div>`;
        }
        return boxHtml(b.kind, meta.icon, label, markdownHtml(content, marked, 'reader-prose'));
      }
      return '';
    })
    .join('\n');
}

function renderQuestionHtml(q: QuestionItem, label: string, plain: RichTextOptions): string {
  const figHtml = q.stemFigure
    ? `<div class="q-fig"><img src="${resolveAssetUrl(q.stemFigure.url)}" alt="Figure" /></div>`
    : '';
  return `
    <div class="mcq-item">
      <div class="mcq-head">
        <span class="mcq-num">${escHtml(label)}</span>
        ${q.topic ? `<span class="mcq-topic">${inlineHtml(q.topic, plain)}</span>` : ''}
      </div>
      <div class="mcq-stem">${markdownHtml(q.stem, plain)}</div>
      ${figHtml}
      <div class="mcq-opts">
        ${q.options
          .map(
            (o) =>
              `<div class="mcq-opt"><span class="opt-lbl">${escHtml(o.label)}.</span> <span>${inlineHtml(
                o.text,
                plain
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
  const plain = plainOpts(opts);

  // The app's own stylesheets (a <link> in a build, <style> tags in dev) carry KaTeX and the shared
  // callout, quote and highlight classes, so the PDF matches the reader.
  const appStyles = Array.from(document.querySelectorAll('link[rel="stylesheet"], style'))
    .map((el) =>
      el instanceof HTMLLinkElement ? `<link rel="stylesheet" href="${el.href}" />` : el.outerHTML
    )
    .join('\n');

  const allLeaves = chapter.topics.flatMap((t) => t.leaves);
  const allExercises = allLeaves.flatMap((lf) =>
    lf.exercises.map((ex, i) => ({ label: `Ex ${lf.sectionNum}.${i + 1}`, q: ex }))
  );

  const sectionsHtml: string[] = [];

  // 1. Cover & Table of Contents
  sectionsHtml.push(`
    <div class="cover-banner">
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
    </div>
  `);

  if (opts.includeOverview) {
    const lead = opts.includeAuditCitations ? chapter.auditLead : chapter.lead;
    sectionsHtml.push(`
      <section class="book-section">
        <div class="lead-box">${markdownHtml(lead, plain)}</div>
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
      <section class="book-section page-break highlights-on">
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
                ${inlineHtml(lf.title, plain)}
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
      <section class="book-section page-break highlights-on">
        <h2 class="section-heading">Key Facts & Memory Aids</h2>
        ${renderBlocksHtml(chapter.keyFacts, opts)}
        ${boxHtml(
          'memo',
          CALLOUT_META.memo.icon,
          'Memory Aids, Mnemonics & Traps',
          renderBlocksHtml(chapter.memoryAids, opts)
        )}
        ${
          chapter.deeper.length > 0
            ? boxHtml(
                'deeper',
                CALLOUT_META.deeper.icon,
                'Go Deeper (Optional T-4 Depth)',
                renderBlocksHtml(chapter.deeper, opts)
              )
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
                ${inlineHtml(f.caption, plain)}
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
      <section class="book-section page-break revision-page highlights-on">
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
                      <td><strong>${inlineHtml(r.focus, plain)}</strong></td>
                      <td>${inlineHtml(r.recall, plain)}</td>
                      <td class="caution-cell">${inlineHtml(r.caution, plain)}</td>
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
      return renderQuestionHtml(q, label, plain);
    });
    const pracItems = chapter.practiceMcqs.map((q) => {
      const label = `Q${q.number}`;
      answerEntries.push({ label, q });
      return renderQuestionHtml(q, label, plain);
    });
    const exItems = allExercises.map(({ label, q }) => {
      answerEntries.push({ label, q });
      return renderQuestionHtml(q, label, plain);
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
              <span class="ans-exp">${inlineHtml(q.explanation, plain)}</span>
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
            (n, idx) =>
              boxHtml(
                'worked',
                HelpCircle,
                `Note ${idx + 1}${n.sectionNum ? ` · §${n.sectionNum}` : ''}${
                  n.lessonTitle ? ` — ${n.lessonTitle}` : ''
                }`,
                `<p><strong>Q:</strong> ${inlineHtml(n.question, plain)}</p>${markdownHtml(n.answer, plain)}`
              )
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
            ? boxHtml(
                'note',
                CALLOUT_META.note.icon,
                `Your Pinned Live Web Updates (${pinnedUpdates.length})`,
                pinnedUpdates
                  .map(
                    (p) =>
                      `<p><strong>${escHtml(p.title)}</strong> (${escHtml(p.verifiedDate)}): ${inlineHtml(
                        p.summary,
                        plain
                      )}</p>`
                  )
                  .join('')
              )
            : ''
        }
        <ul class="source-list">
          ${chapter.sources
            .map(
              (s) =>
                `<li>${s.id ? `<strong>${escHtml(s.id)}</strong> ` : ''}${
                  s.meta ? `<em>(${escHtml(s.meta)})</em> ` : ''
                }${inlineHtml(s.text, plain)}</li>`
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
  ${appStyles}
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
    :root { --chapter-accent: ${accentDark}; }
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
    /* The shared reader classes (study-callout, study-quote, note-lead, hl-*) come from the app's
       stylesheet; these rules only tighten its screen spacing for A4 print. */
    .book-sheet .subhead { margin-top: 14px; padding-top: 7px; }
    .book-sheet .reader-prose { line-height: inherit; }
    .book-sheet .reader-prose p { margin: 0 0 7px; }
    .book-sheet .notes-list { margin: 4px 0 8px; padding-left: 18px; }
    .book-sheet .notes-sublist { margin: 3px 0 2px 2px; padding-left: 14px; }
    .book-sheet .reader-prose li,
    .book-sheet .notes-list > li,
    .book-sheet .notes-sublist > li { margin-bottom: 3px; line-height: 1.55; }
    .book-sheet .notes-pointer-group { margin-bottom: 7px; }
    .book-sheet .study-callout { margin: 10px 0; padding: 8px 12px 9px; font-size: 9.6pt; break-inside: avoid; }
    .book-sheet .callout-head,
    .book-sheet .study-callout > .callout-tag { margin-bottom: 6px; }
    .book-sheet .callout-tag { font-size: 8.2pt; }
    .book-sheet .study-quote { margin: 10px 0; padding: 8px 14px 8px 34px; break-inside: avoid; }
    .book-sheet .study-quote::before { left: 9px; font-size: 26pt; }
    .book-sheet .hl-formula-display { margin: 8px 0; break-inside: avoid; }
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
  printHtml(buildChapterPdfHtml(chapter, opts, pinnedUpdates, savedNotes));
}

/** Open a finished HTML document in its own tab; the document prints itself once loaded. */
export function printHtml(html: string): void {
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
