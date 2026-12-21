import type { SearchDoc } from '../types';

export interface SearchHit {
  doc: SearchDoc;
  score: number;
  snippet: string;
}

const STOP_WORDS = new Set([
  'the', 'is', 'in', 'of', 'and', 'to', 'a', 'for', 'on', 'with', 'as', 'by', 'at', 'an',
  'be', 'or', 'are', 'from', 'that', 'this', 'it', 'what', 'which', 'how', 'why', 'about',
  'tell', 'me', 'explain', 'give', 'can', 'you', 'please', 'does', 'do', 'into', 'their',
  'did', 'has', 'was', 'were', 'when', 'where', 'who',
  // Hindi written with English letters
  'hai', 'hain', 'hua', 'hui', 'hue', 'kab', 'kaha', 'kahan', 'kaun', 'kya', 'kis', 'kisne', 'ka', 'ke', 'ki', 'ko', 'mein', 'se', 'tha', 'thi', 'batao',
]);

/** The words that say what a query is about. */
export function tokenize(str: string): string[] {
  return str
    .toLowerCase()
    .replace(/[^a-z0-9\u0900-\u097f._-]+/g, ' ')
    .split(/\s+/)
    .map((t) => t.replace(/^[._-]+|[._-]+$/g, ''))
    .filter((t) => t.length >= 2 && !STOP_WORDS.has(t));
}

function makeSnippet(body: string, tokens: string[], maxLen = 220): string {
  if (!body) return '';
  const lower = body.toLowerCase();
  let bestPos = 0;
  for (const t of tokens) {
    const idx = lower.indexOf(t);
    if (idx !== -1) {
      bestPos = Math.max(0, idx - 60);
      break;
    }
  }
  const slice = body.slice(bestPos, bestPos + maxLen).trim();
  return (bestPos > 0 ? '…' : '') + slice + (bestPos + maxLen < body.length ? '…' : '');
}

export function searchCorpus(
  docs: SearchDoc[],
  query: string,
  options?: {
    limit?: number;
    kinds?: SearchDoc['kind'][];
    unitId?: string;
    bookId?: string;
    /** Length of the snippets, in characters. */
    snippet?: number;
  }
): SearchHit[] {
  const qClean = query.trim();
  if (!qClean) return [];

  const qLower = qClean.toLowerCase();
  const tokens = tokenize(qClean);
  if (tokens.length === 0) return [];

  const limit = options?.limit ?? 15;
  const kindSet = options?.kinds ? new Set(options.kinds) : null;
  const results: SearchHit[] = [];

  for (const doc of docs) {
    if (kindSet && !kindSet.has(doc.kind)) continue;
    if (options?.unitId && doc.unitId && doc.unitId !== options.unitId) continue;
    if (options?.bookId && doc.bookId && doc.bookId !== options.bookId) continue;

    const titleLow = (doc.title || '').toLowerCase();
    const hindiLow = (doc.hindi || '').toLowerCase();
    const kwLow = (doc.keywords || '').toLowerCase();
    const bodyLow = (doc.body || '').toLowerCase();
    const idLow = (doc.leafId || doc.id || '').toLowerCase();

    let score = 0;
    let matchedTokens = 0;

    // Exact phrase & ID boosts
    if (idLow === qLower || (doc.sectionNum && `§${doc.sectionNum}` === qLower)) {
      score += 50;
    }
    if (titleLow.includes(qLower)) score += 28;
    if (hindiLow.includes(qLower)) score += 26;
    if (kwLow.includes(qLower)) score += 16;
    if (bodyLow.includes(qLower)) score += 14;

    for (const tok of tokens) {
      let tokenHit = false;
      if (titleLow.includes(tok)) {
        score += 10;
        tokenHit = true;
      }
      if (hindiLow.includes(tok)) {
        score += 9;
        tokenHit = true;
      }
      if (kwLow.includes(tok)) {
        score += 7;
        tokenHit = true;
      }
      // Count occurrences in body with BM25-like saturation
      let pos = bodyLow.indexOf(tok);
      let count = 0;
      while (pos !== -1 && count < 6) {
        count++;
        pos = bodyLow.indexOf(tok, pos + tok.length);
      }
      if (count > 0) {
        score += 3.5 * (count / (count + 1.2));
        tokenHit = true;
      }
      if (tokenHit) matchedTokens++;
    }

    if (score > 0) {
      // Coverage multiplier: reward docs matching more distinct query words
      const coverage = matchedTokens / tokens.length;
      score *= 0.55 + 0.75 * coverage;
      // Slight preference for core leaves & glossary when searching broadly
      if (doc.kind === 'leaf') score *= 1.15;
      else if (doc.kind === 'glossary' || doc.kind === 'formula') score *= 1.08;

      results.push({
        doc,
        score,
        snippet: makeSnippet(doc.body, tokens, options?.snippet),
      });
    }
  }

  results.sort((a, b) => b.score - a.score);
  return results.slice(0, limit);
}
