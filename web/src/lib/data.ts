import type {
  ChapterData,
  CurrentAffairsItem,
  FlashcardsPayload,
  Manifest,
  MockTest,
  SearchDoc,
  VaultsData,
} from '../types';

const cache = new Map<string, Promise<unknown>>();

export function fetchJson<T>(url: string): Promise<T> {
  if (!cache.has(url)) {
    const p = fetch(url).then((res) => {
      if (!res.ok) throw new Error(`Failed to load ${url} (${res.status})`);
      return res.json();
    });
    cache.set(url, p);
    p.catch(() => cache.delete(url)); // so that a lost connection can be tried again
  }
  return cache.get(url) as Promise<T>;
}

export const loadManifest = () => fetchJson<Manifest>('./data/manifest.json');
export const loadChapter = (unitId: string) =>
  fetchJson<ChapterData>(`./data/chapters/${unitId}.json`);
export const loadVaults = () => fetchJson<VaultsData>('./data/vaults.json');
export const loadMocks = () => fetchJson<MockTest[]>('./data/mocks.json');
export const loadFlashcards = () => fetchJson<FlashcardsPayload>('./data/flashcards.json');
export const loadCurrentAffairs = () =>
  fetchJson<CurrentAffairsItem[]>('./data/current_affairs.json');
export const loadSearchIndex = () => fetchJson<SearchDoc[]>('./data/search_index.json');
