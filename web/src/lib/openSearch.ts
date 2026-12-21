/**
 * Search beyond this site without Gemini, so that it also works when the free limit is used up:
 * ICAR's website and news, read into two files every night, and Wikipedia.
 */
import type { SearchDoc } from '../types';
import { fetchJson } from './data';
import { loadIcarFeed } from './oneLiners';
import { searchCorpus, tokenize } from './search';

export interface IcarPage {
  title: string;
  section: string;
  url: string;
  text: string;
}
/** Written by compiler/fetch_icar_site.py. */
export const loadIcarSite = () => fetchJson<{ checked: string; pages: IcarPage[] }>('./data/icar_site.json');

export interface Found {
  title: string;
  /** Where it stands, such as "ICAR website, Crop Science". */
  from: string;
  url: string;
  text: string;
}

export async function searchIcar(query: string, limit: number, snippet = 420): Promise<Found[]> {
  const [{ pages }, { items }] = await Promise.all([loadIcarSite(), loadIcarFeed()]);
  const doc = (title: string, from: string, url: string, body: string): SearchDoc => ({ id: url, kind: 'icar', title, keywords: from, url, body });
  const docs = [...pages.map((p) => doc(p.title, `ICAR website, ${p.section}`, p.url, p.text)), ...items.map((i) => doc(i.title, `ICAR news, ${i.date}`, i.url, i.note))];
  const terms = tokenize(query);
  // Most of the words must be there: one that is everywhere, such as "research", says nothing.
  const about = docs.filter((d) => {
    const all = `${d.title} ${d.keywords} ${d.body}`.toLowerCase();
    return terms.length > 0 && terms.filter((t) => all.includes(t)).length >= terms.length * 0.7;
  });
  return searchCorpus(about, terms.join(' '), { limit, snippet }).map(({ doc: d, snippet: text }) => ({ title: d.title, from: d.keywords!, url: d.url!, text }));
}

interface WikiPage {
  title: string;
  index: number;
  extract?: string;
  fullurl: string;
}
async function askWikipedia(language: string, options: Record<string, string>): Promise<WikiPage[]> {
  const ask = new URLSearchParams({ action: 'query', format: 'json', origin: '*', prop: 'extracts|info', inprop: 'url', explaintext: '1', redirects: '1', ...options });
  const answer = await (await fetch(`https://${language}.wikipedia.org/w/api.php?${ask}`)).json();
  if (answer.error) throw new Error(answer.error.info);
  return Object.values<WikiPage>(answer.query?.pages ?? {}).sort((x, y) => x.index - y.index);
}

async function searchWikipedia(query: string, limit: number): Promise<Found[]> {
  const terms = tokenize(query).join(' ');
  if (!terms) return [];
  const language = /[\u0900-\u097f]/.test(query) ? 'hi' : 'en';
  const pages = await askWikipedia(language, { generator: 'search', gsrsearch: terms, gsrlimit: String(limit), exintro: '1', exchars: '700', exlimit: 'max' });
  return pages.map((p) => ({ title: p.title, from: 'Wikipedia', url: p.fullurl, text: (p.extract ?? '').trim() }));
}

/** `silent` names what could not be reached, so that "nothing found" is never said of a source that was not asked. */
export async function searchOpen(query: string, limit: number): Promise<{ found: Found[]; silent: string[] }> {
  const asked = { "ICAR's website": searchIcar(query, limit), Wikipedia: searchWikipedia(query, limit) };
  const answers = await Promise.allSettled(Object.values(asked));
  const lists = answers.map((a) => (a.status === 'fulfilled' ? a.value : []));
  return {
    found: Array.from({ length: limit }, (_, i) => lists.flatMap((l) => l[i] ?? [])).flat(), // the best of each first
    silent: Object.keys(asked).filter((_, i) => answers[i].status === 'rejected'),
  };
}

/** The text of a page of ICAR's website or Wikipedia, or null for any other page. */
export async function readOpen(url: URL): Promise<string | null> {
  const wiki = /^(en|hi)\.(?:m\.)?wikipedia\.org$/.exec(url.hostname);
  if (wiki && url.pathname.startsWith('/wiki/')) {
    const [page] = await askWikipedia(wiki[1], { titles: decodeURIComponent(url.pathname.slice(6)), exlimit: '1' });
    return page.extract || null;
  }
  if (!/(^|\.)icar\.org\.in$/.test(url.hostname)) return null;
  const { pages } = await loadIcarSite();
  return pages.find((p) => new URL(p.url).pathname === url.pathname.replace(/\/$/, ''))?.text || null;
}
