/**
 * Lets the assistant see and use the page the way the student does: what it says and what can be pressed,
 * numbered. Works for every section without knowing any of them. The assistant's own panel, the main menu
 * and the settings (with the API key) are outside #page, so they are never read or pressed.
 */

/** Gemini asked for something that is not there. It can correct itself, so the student sees only a quiet note. */
export class Slip extends Error {}
/** Only the student can do the next step. `seen` puts it to them; the message is for Gemini. */
export class NeedsStudent extends Error {
  constructor(
    message: string,
    readonly seen: string,
    /** Where the student does it, when that is another page (a Target of agentTools). */
    readonly place?: unknown
  ) {
    super(message);
  }
}

type Control = HTMLElement & { value?: string; disabled?: boolean };

const CONTROLS = 'button, a[href], input, select, textarea, summary';
/** Can not be taken back, or needs a real tap for the browser to allow it. */
const STUDENT_ONLY = /\b(delete|remove|clear|reset|sign out|discard|submit test|pdf|print)\b/i;
const MOST_CONTROLS = 60;
const MOST_TEXT = 3000;

let numbered: Control[] = [];

const root = () => document.getElementById('page')!;
const visible = (el: Element) => el.getClientRects().length > 0;
const isPassword = (el: Control) => el instanceof HTMLInputElement && el.type === 'password';

function nameOf(el: Control): string {
  // The text of a dropdown is all of its choices, so it goes by its label.
  const text = el instanceof HTMLSelectElement ? el.labels[0]?.innerText : el.innerText;
  const label = el.getAttribute('aria-label') || text || el.title || el.getAttribute('placeholder') || '';
  return label.replace(/\s+/g, ' ').trim().slice(0, 90);
}

function describe(el: Control, n: number): string {
  const facts = [nameOf(el) || el.tagName.toLowerCase()];
  if (el instanceof HTMLSelectElement) {
    facts.push(`choose one of: ${[...el.options].map((o) => o.text.trim()).slice(0, 40).join(' | ')}`, `now: ${el.selectedOptions[0]?.text.trim()}`);
  } else if (el instanceof HTMLInputElement || el instanceof HTMLTextAreaElement) {
    facts.push(isPassword(el) ? 'password, only the student types here' : `text field, now: "${el.value.slice(0, 80)}"`);
  } else if (el instanceof HTMLAnchorElement) {
    facts.push('link');
  }
  if (el.getAttribute('aria-current') || el.getAttribute('aria-pressed') === 'true') facts.push('selected');
  if (el.disabled) facts.push('not available now');
  return `${n}. ${facts.join(', ')}`;
}

/** What the page says and what can be pressed on it. `find` keeps only the parts with that word. */
export function viewPage(find = '') {
  const wanted = find.trim().toLowerCase();
  const has = (s: string) => !wanted || s.toLowerCase().includes(wanted);
  const text = root().innerText.replace(/\n{2,}/g, '\n');
  const lines = text.split('\n').filter(has);
  const all = [...root().querySelectorAll<Control>(CONTROLS)].filter(visible);
  numbered = all.filter((el) => has(nameOf(el)) || el instanceof HTMLSelectElement);
  const shown = numbered.slice(0, MOST_CONTROLS);
  const said = lines.join('\n');
  return {
    title: root().querySelector('h1')?.innerText.trim() ?? '',
    text: said.slice(0, MOST_TEXT),
    controls: shown.map((el, i) => describe(el, i + 1)),
    more: said.length > MOST_TEXT || numbered.length > MOST_CONTROLS ? 'Not everything is shown. Use "find" with a word to narrow it down.' : undefined,
  };
}

/** Lets React notice a value that was not typed on a keyboard. */
function setValue(el: Control, value: string) {
  const proto = Object.getPrototypeOf(el);
  Object.getOwnPropertyDescriptor(proto, 'value')!.set!.call(el, value);
  el.dispatchEvent(new Event(el instanceof HTMLSelectElement ? 'change' : 'input', { bubbles: true }));
}

const pointAt = (el: HTMLElement) => {
  el.scrollIntoView({ block: 'center' });
  el.animate([{ outline: '3px solid #D39A24', outlineOffset: '2px' }, { outline: '3px solid transparent', outlineOffset: '6px' }], 1800);
};

/** Presses the numbered control, or fills it with `text`, and returns its name (of a dropdown, the choice). Throws with what to do instead. */
export async function pressControl(number: number, text?: string): Promise<string> {
  const el = numbered[number - 1];
  if (!el?.isConnected || !visible(el)) throw new Slip('The page has changed. Look at it again for the new numbers.');
  const name = nameOf(el);
  if (el.disabled) throw new Slip(`"${name}" is not available now.`);
  pointAt(el);
  if (isPassword(el) || STUDENT_ONLY.test(name)) {
    throw new NeedsStudent(
      `Only the student may use "${name}". It is marked on the page now; ask them to press it.`,
      `"${name}" needs your own tap. It is marked on the page.`
    );
  }
  if (el instanceof HTMLSelectElement) {
    const wanted = (text ?? '').trim().toLowerCase();
    const option = wanted && [...el.options].find((o) => o.value.toLowerCase() === wanted || o.text.toLowerCase().includes(wanted));
    if (!option) throw new Slip(`No such choice. Choices: ${[...el.options].map((o) => o.text.trim()).join(' | ')}`);
    setValue(el, option.value);
    await settled();
    return option.text.trim();
  } else if (el instanceof HTMLTextAreaElement || (el instanceof HTMLInputElement && !['checkbox', 'radio', 'button', 'file'].includes(el.type))) {
    if (text === undefined) throw new Slip(`"${name}" is a text field: give the text to fill in.`);
    setValue(el, text);
  } else if (el instanceof HTMLAnchorElement && el.target === '_blank') {
    throw new Slip(`This link opens another site. Give it to the student instead: ${el.href}`);
  } else {
    el.click();
  }
  await settled();
  return name;
}

/** Gives React and a short load the time to show the new state. */
export const settled = () => new Promise((r) => setTimeout(r, 400));

/** Presses the first control whose name contains the words, for example a tab of a section. */
export async function pressNamed(words: string): Promise<boolean> {
  const wanted = words.trim().toLowerCase();
  const el = [...root().querySelectorAll<Control>('button, summary')].find((x) => visible(x) && !x.disabled && nameOf(x).toLowerCase().includes(wanted));
  if (!el || STUDENT_ONLY.test(nameOf(el))) return false;
  pointAt(el);
  el.click();
  await settled();
  return true;
}
