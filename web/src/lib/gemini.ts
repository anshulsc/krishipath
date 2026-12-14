import { GoogleGenAI, ThinkingLevel, type ThinkingConfig } from '@google/genai';
import type {
  CurrentAffairsItem,
  QuestionItem,
  SearchDoc,
  UserSettings,
} from '../types';
import { searchCorpus } from './search';
import { DEFAULT_CHAT_MODEL } from './storage';

export interface WebSourceRef {
  title: string;
  url: string;
  domain: string;
}

export interface BookRef {
  leafId: string;
  sectionNum?: string;
  title: string;
  unitId?: string;
  kind: string;
}

export interface TutorMessage {
  id: string;
  role: 'user' | 'assistant';
  text: string;
  askedQuestion?: string;
  createdAt: number;
  mode: 'book' | 'web' | 'hybrid' | 'voice';
  bookRefs?: BookRef[];
  webSources?: WebSourceRef[];
  verifiedDate?: string;
  tokensUsed?: number;
  suggestedPinLeafId?: string;
  suggestedPinTitle?: string;
}

const LIVE_WEB_TRIGGER =
  /\b(latest|current|recent|today|2026|2027|new|update|updated|msp|budget|economic survey|minister|chairman|notification|exam date|cutoff|cut-off|pib|scheme|award|nobel|padma|ranking|census|gdp|inflation|repo rate|rbi|icar release|who is the current)\b/i;

function buildThinkingConfig(model: string, tokenSaver: boolean): ThinkingConfig {
  const m = (model || DEFAULT_CHAT_MODEL).toLowerCase();
  if (m.includes('flash-lite')) {
    return { thinkingLevel: tokenSaver ? ThinkingLevel.MINIMAL : ThinkingLevel.LOW };
  }
  if (m.startsWith('gemini-3') || m.startsWith('gemini-4')) {
    return { thinkingLevel: tokenSaver ? ThinkingLevel.LOW : ThinkingLevel.MEDIUM };
  }
  return { thinkingBudget: tokenSaver ? 0 : 1024 };
}

function extractTotalTokens(response: unknown): number | undefined {
  try {
    const r = response as { usageMetadata?: { totalTokenCount?: number } };
    return r?.usageMetadata?.totalTokenCount;
  } catch {
    return undefined;
  }
}

function languageDirective(lang: UserSettings['tutorLang']): string {
  if (lang === 'hindi') {
    return 'Reply in clear Hindi (Devanagari) with English technical terms in brackets.';
  }
  if (lang === 'hinglish') {
    return 'Reply in friendly Indian Hinglish (English + Hindi concepts).';
  }
  return 'Reply in clear English with Hindi key terms in brackets.';
}

function extractDomain(url: string): string {
  try {
    return new URL(url).hostname.replace(/^www\./, '');
  } catch {
    return url;
  }
}

function extractGroundingSources(response: unknown): WebSourceRef[] {
  const sources: WebSourceRef[] = [];
  const seen = new Set<string>();
  try {
    const resp = response as {
      candidates?: Array<{
        groundingMetadata?: {
          groundingChunks?: Array<{ web?: { uri?: string; title?: string } }>;
        };
      }>;
    };
    const chunks = resp?.candidates?.[0]?.groundingMetadata?.groundingChunks || [];
    for (const ch of chunks) {
      const uri = ch?.web?.uri;
      if (uri && !seen.has(uri)) {
        seen.add(uri);
        sources.push({
          title: ch.web?.title || extractDomain(uri),
          url: uri,
          domain: extractDomain(uri),
        });
      }
    }
  } catch {
    // Ignore malformed grounding metadata
  }
  return sources;
}

export async function runLiveWebSearch(
  apiKey: string,
  model: string,
  query: string,
  bookBaseline?: string,
  tokenSaver = true
): Promise<{ text: string; sources: WebSourceRef[]; verifiedDate: string; tokensUsed?: number }> {
  const ai = new GoogleGenAI({ apiKey });
  const today = new Date().toISOString().slice(0, 10);
  const resolvedModel = model || DEFAULT_CHAT_MODEL;

  const prompt = [
    `ICAR T-3/T-4 Exam Fact-Check (${today}). Prefer official Indian sources (pib.gov.in, icar.org.in, agricoop.nic.in, rbi.org.in).`,
    `Query: "${query}"`,
    bookBaseline ? `Book baseline (note any updates):\n${bookBaseline.slice(0, 650)}` : '',
    `Give 4–6 crisp exam bullet points with exact dates/figures. Never fabricate numbers.`,
  ]
    .filter(Boolean)
    .join('\n\n');

  const response = await ai.models.generateContent({
    model: resolvedModel,
    contents: prompt,
    config: {
      tools: [{ googleSearch: {} }],
      temperature: 0.2,
      maxOutputTokens: tokenSaver ? 450 : 850,
      thinkingConfig: buildThinkingConfig(resolvedModel, tokenSaver),
    },
  });

  return {
    text: response.text || 'No live web result returned.',
    sources: extractGroundingSources(response),
    verifiedDate: today,
    tokensUsed: extractTotalTokens(response),
  };
}

export async function askGeminiTutor(params: {
  apiKey: string;
  model: string;
  tutorLang: UserSettings['tutorLang'];
  tokenSaver?: boolean;
  query: string;
  mode: 'book' | 'web' | 'hybrid';
  history: TutorMessage[];
  searchIndex: SearchDoc[];
  activeContext?: {
    unitId?: string;
    chapterTitle?: string;
    leafId?: string;
    sectionNum?: string;
    leafTitle?: string;
    leafExcerpt?: string;
    selectedText?: string;
  };
  weakLeafTitles?: string[];
}): Promise<TutorMessage> {
  const {
    apiKey,
    model,
    tutorLang,
    tokenSaver = true,
    query,
    mode,
    history,
    searchIndex,
    activeContext,
    weakLeafTitles,
  } = params;

  const ai = new GoogleGenAI({ apiKey });
  const today = new Date().toISOString().slice(0, 10);
  const resolvedModel = model || DEFAULT_CHAT_MODEL;

  // 1. Compact Local Book RAG retrieval (saves ~65% input tokens in Token-Saver mode)
  const ragLimit = tokenSaver ? 3 : 5;
  const ragChars = tokenSaver ? 360 : 620;
  const hits = searchCorpus(searchIndex, query, { limit: ragLimit });
  const bookRefs: BookRef[] = [];
  const seenRef = new Set<string>();
  const ragSnippets = hits.map((h, i) => {
    const d = h.doc;
    if (d.leafId && !seenRef.has(d.leafId)) {
      seenRef.add(d.leafId);
      bookRefs.push({
        leafId: d.leafId,
        sectionNum: d.sectionNum,
        title: d.title,
        unitId: d.unitId,
        kind: d.kind,
      });
    }
    const loc = d.leafId
      ? `[${d.leafId}${d.sectionNum ? ` §${d.sectionNum}` : ''}]`
      : `[${d.kind.toUpperCase()}]`;
    return `${i + 1}. ${loc} ${d.title}\n${d.body.slice(0, ragChars)}`;
  });

  const activeAlreadyInRag = Boolean(activeContext?.leafId && seenRef.has(activeContext.leafId));
  if (activeContext?.leafId && !activeAlreadyInRag) {
    bookRefs.unshift({
      leafId: activeContext.leafId,
      sectionNum: activeContext.sectionNum,
      title: activeContext.leafTitle || activeContext.chapterTitle || activeContext.leafId,
      unitId: activeContext.unitId,
      kind: 'leaf',
    });
  }

  // Pure Web Mode (single fast grounded call)
  if (mode === 'web') {
    const webRes = await runLiveWebSearch(
      apiKey,
      resolvedModel,
      query,
      ragSnippets.slice(0, 2).join('\n'),
      tokenSaver
    );
    return {
      id: `msg-${Date.now()}`,
      role: 'assistant',
      text: webRes.text,
      askedQuestion: query,
      createdAt: Date.now(),
      mode: 'web',
      bookRefs: bookRefs.slice(0, 3),
      webSources: webRes.sources,
      verifiedDate: today,
      tokensUsed: webRes.tokensUsed,
      suggestedPinLeafId: activeContext?.leafId || bookRefs[0]?.leafId,
      suggestedPinTitle: query.slice(0, 80),
    };
  }

  // Decide if Google Search grounding is needed (executed in ONE single API call — never 2!)
  const wantsWeb = mode === 'hybrid' && (LIVE_WEB_TRIGGER.test(query) || hits.length === 0);

  const systemInstruction = [
    `You are KrishiPath AI, an ICAR T-3/T-4 (2026) & SSC-style exam tutor.`,
    languageDirective(tutorLang),
    tokenSaver
      ? `Be crisp and exam-focused (~110–170 words, clean bullets/short table unless user asks for full detail).`
      : `Give clear, structured textbook explanations with formulas ($...$) and exam traps.`,
    `Cite book leaves as [§x.y](leaf://LEAF_ID).`,
    wantsWeb
      ? `Google Search is enabled (${today}). Put live web updates under "**Live Web Update (${today})**" separate from book facts.`
      : '',
    weakLeafTitles && weakLeafTitles.length > 0 && !tokenSaver
      ? `Weak topics: ${weakLeafTitles.slice(0, 4).join(', ')}.`
      : '',
  ]
    .filter(Boolean)
    .join(' ');

  const recentHistory = history
    .slice(tokenSaver ? -4 : -6)
    .map((m) => `${m.role === 'user' ? 'Q' : 'A'}: ${m.text.slice(0, tokenSaver ? 220 : 420)}`)
    .join('\n');

  const leafExcerptBudget = tokenSaver ? 520 : 1100;
  const screenCtx = activeContext?.leafId
    ? activeAlreadyInRag
      ? `OPEN LESSON: §${activeContext.sectionNum} ${activeContext.leafTitle} (${activeContext.leafId})`
      : `OPEN LESSON: §${activeContext.sectionNum} ${activeContext.leafTitle} (${activeContext.leafId})\n${(activeContext.leafExcerpt || '').slice(0, leafExcerptBudget)}`
    : '';

  const userPrompt = [
    screenCtx,
    activeContext?.selectedText ? `SELECTED: "${activeContext.selectedText.slice(0, 320)}"` : '',
    ragSnippets.length > 0 ? `BOOK NOTES:\n${ragSnippets.join('\n\n')}` : '',
    recentHistory ? `HISTORY:\n${recentHistory}` : '',
    `QUESTION:\n${query}`,
  ]
    .filter(Boolean)
    .join('\n\n');

  const response = await ai.models.generateContent({
    model: resolvedModel,
    contents: userPrompt,
    config: {
      systemInstruction,
      temperature: 0.3,
      maxOutputTokens: tokenSaver ? 560 : 1150,
      thinkingConfig: buildThinkingConfig(resolvedModel, tokenSaver),
      ...(wantsWeb ? { tools: [{ googleSearch: {} }] } : {}),
    },
  });

  const webSources = wantsWeb ? extractGroundingSources(response) : [];

  return {
    id: `msg-${Date.now()}`,
    role: 'assistant',
    text: response.text || 'I could not generate a response. Please try again.',
    askedQuestion: query,
    createdAt: Date.now(),
    mode: webSources.length > 0 ? 'hybrid' : 'book',
    bookRefs: bookRefs.slice(0, 4),
    webSources,
    verifiedDate: webSources.length > 0 ? today : undefined,
    tokensUsed: extractTotalTokens(response),
    suggestedPinLeafId: webSources.length > 0 ? (activeContext?.leafId || bookRefs[0]?.leafId) : undefined,
    suggestedPinTitle: webSources.length > 0 ? query.slice(0, 75) : undefined,
  };
}

export async function fetchLiveCurrentAffairs(
  apiKey: string,
  model: string,
  category: string,
  tokenSaver = true
): Promise<CurrentAffairsItem[]> {
  const ai = new GoogleGenAI({ apiKey });
  const today = new Date().toISOString().slice(0, 10);
  const resolvedModel = model || DEFAULT_CHAT_MODEL;

  const prompt = `Search official Indian sources (PIB, ICAR, Agri Ministry, RBI) for 4 recent 2026–2027 exam developments in "${category}".
Return ONLY a compact JSON array (no fences):
[{"title":"...","excerpt":"1-2 sentence summary with dates/numbers","content":"3-4 short exam bullets","linkedLeaves":["P01.T01.S02"]}]`;

  const response = await ai.models.generateContent({
    model: resolvedModel,
    contents: prompt,
    config: {
      tools: [{ googleSearch: {} }],
      temperature: 0.2,
      maxOutputTokens: tokenSaver ? 900 : 1400,
      thinkingConfig: buildThinkingConfig(resolvedModel, tokenSaver),
    },
  });

  const sources = extractGroundingSources(response);
  const raw = (response.text || '').trim();
  const jsonMatch = raw.match(/\[[\s\S]*\]/);
  if (!jsonMatch) {
    return [
      {
        id: `live-ca-${Date.now()}`,
        category,
        title: `Live Web Briefing: ${category} (${today})`,
        url: sources[0]?.url || '',
        fetchedDate: today,
        excerpt: raw.slice(0, 280),
        content: raw,
        linkedLeaves: ['P01.T01.S02'],
        sourceType: `Live Gemini Web Search · ${today}`,
        isLiveWeb: true,
      },
    ];
  }

  const parsed = JSON.parse(jsonMatch[0]) as Array<{
    title: string;
    excerpt: string;
    content: string;
    linkedLeaves?: string[];
  }>;

  return parsed.map((item, idx) => ({
    id: `live-ca-${Date.now()}-${idx}`,
    category,
    title: item.title,
    url: sources[idx]?.url || sources[0]?.url || '',
    fetchedDate: today,
    excerpt: item.excerpt,
    content: Array.isArray(item.content) ? item.content.join('\n') : String(item.content || item.excerpt),
    linkedLeaves: item.linkedLeaves?.length ? item.linkedLeaves : ['P01.T01.S02'],
    sourceType: `Live Gemini Web Search · ${today}`,
    isLiveWeb: true,
  }));
}

export async function generateGroundedMcqs(params: {
  apiKey: string;
  model: string;
  topicTitle: string;
  sourceText: string;
  count?: number;
  unitId?: string;
  leafId?: string;
  tokenSaver?: boolean;
}): Promise<QuestionItem[]> {
  const {
    apiKey,
    model,
    topicTitle,
    sourceText,
    count = 5,
    unitId,
    leafId,
    tokenSaver = true,
  } = params;
  const ai = new GoogleGenAI({ apiKey });
  const resolvedModel = model || DEFAULT_CHAT_MODEL;

  const prompt = `Create ${count} ICAR/SSC-style accessible MCQs strictly from the source.
Topic: ${topicTitle}
Return ONLY JSON array (no fences):
[{"stem":"...","options":[{"label":"A","text":"..."},{"label":"B","text":"..."},{"label":"C","text":"..."},{"label":"D","text":"..."}],"answer":"A","explanation":"1-sentence explanation"}]

SOURCE:
${sourceText.slice(0, tokenSaver ? 3200 : 5200)}`;

  const response = await ai.models.generateContent({
    model: resolvedModel,
    contents: prompt,
    config: {
      temperature: 0.3,
      maxOutputTokens: tokenSaver ? 1150 : 1800,
      thinkingConfig: buildThinkingConfig(resolvedModel, tokenSaver),
    },
  });

  const raw = (response.text || '').trim();
  const match = raw.match(/\[[\s\S]*\]/);
  if (!match) throw new Error('Could not parse generated MCQs.');
  const arr = JSON.parse(match[0]) as Array<{
    stem: string;
    options: { label: string; text: string }[];
    answer: string;
    explanation: string;
  }>;

  return arr.map((q, idx) => ({
    id: `ai-mcq-${Date.now()}-${idx}`,
    number: idx + 1,
    kind: 'ai',
    topic: topicTitle,
    stem: q.stem,
    options: q.options,
    answer: q.answer,
    answerText: q.options.find((o) => o.label === q.answer)?.text || '',
    explanation: q.explanation,
    unitId,
    leafId,
  }));
}
