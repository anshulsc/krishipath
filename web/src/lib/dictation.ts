import type { UserSettings } from '../types';

interface SpeechRec {
  lang: string;
  onresult: (e: { results: { [i: number]: { [j: number]: { transcript: string } } } }) => void;
  onend: () => void;
  onerror: () => void;
  start: () => void;
}
type SpeechWindow = { SpeechRecognition?: new () => SpeechRec; webkitSpeechRecognition?: new () => SpeechRec };
const { SpeechRecognition, webkitSpeechRecognition } = window as unknown as SpeechWindow;
const Recognition = SpeechRecognition ?? webkitSpeechRecognition;

export const canDictate = !!Recognition;
export const speechLanguage = (lang: UserSettings['tutorLang']) => (lang === 'english-hindi' ? 'en-IN' : 'hi-IN');

/** The browser writes down one spoken passage. */
export function dictate(lang: UserSettings['tutorLang'], onText: (text: string) => void, onEnd: () => void) {
  const rec = new Recognition!();
  rec.lang = speechLanguage(lang);
  rec.onresult = (e) => onText(e.results[0][0].transcript);
  rec.onend = rec.onerror = onEnd;
  rec.start();
}
