import React, { useEffect, useState } from 'react';
import { Globe, GraduationCap, ListPlus, MessageSquareText, StickyNote } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { NoteDialog } from './Notes';

/** Pages to read. Not the tests, where the assistant would give the answers away. */
const PAGES = ['study', 'one-liners', 'vaults', 'current-affairs'];
const BUTTON = 'min-h-10 px-3 inline-flex items-center gap-1.5 rounded-lg text-[13px] font-medium whitespace-nowrap hover:bg-white/15 cursor-pointer max-sm:flex-1 max-sm:flex-col max-sm:gap-0.5 max-sm:px-1 max-sm:py-1.5 max-sm:text-[11px]';

/**
 * What can be done with words marked on the page. Follows the browser's own selection, so it also works
 * with a long press on a phone; there it sits at the bottom, clear of the phone's own menu.
 */
export function AskSelection() {
  const { activeTab, aiOpen, triggerAiChat } = useApp();
  const [marked, setMarked] = useState<{ text: string; x: number; y: number } | null>(null);
  const [noting, setNoting] = useState('');

  useEffect(() => {
    let timer = 0;
    const read = () => {
      const selection = getSelection();
      const text = selection?.toString().trim() ?? '';
      const at = selection?.anchorNode?.parentElement;
      if (!PAGES.includes(activeTab) || text.length < 4 || !at?.closest('#page') || at.closest('form')) return setMarked(null);
      const box = selection!.getRangeAt(0).getBoundingClientRect();
      setMarked({ text: text.slice(0, 1500), x: box.left + box.width / 2, y: box.top });
    };
    const soon = () => {
      clearTimeout(timer);
      timer = window.setTimeout(read, 200);
    };
    document.addEventListener('selectionchange', soon);
    window.addEventListener('scroll', soon, { passive: true, capture: true });
    return () => {
      clearTimeout(timer);
      document.removeEventListener('selectionchange', soon);
      window.removeEventListener('scroll', soon, { capture: true });
    };
  }, [activeTab]);

  if (noting) return <NoteDialog quote={noting} onClose={() => setNoting('')} />;
  if (!marked) return null;
  const phone = innerWidth < 640;
  if (phone && aiOpen) return null;
  const { text } = marked;
  const done = (act: () => void) => () => {
    getSelection()?.removeAllRanges();
    setMarked(null);
    act();
  };
  return (
    <div
      role="toolbar"
      aria-label="Marked words"
      onPointerDown={(e) => e.preventDefault()}
      style={phone ? undefined : { left: Math.min(innerWidth - 270, Math.max(270, marked.x)), top: Math.max(64, marked.y - 56) }}
      className="chat-in fixed z-45 p-1 flex rounded-xl bg-[#17211D] text-white shadow-[var(--shadow-float)] no-print max-sm:inset-x-3 max-sm:bottom-18 sm:-translate-x-1/2"
    >
      <button type="button" onClick={done(() => triggerAiChat('Explain this in simple words, with an example and a way to remember it.', { selectedText: text }))} className={BUTTON}>
        <GraduationCap className="w-4 h-4" /> Explain
      </button>
      <button type="button" onClick={done(() => triggerAiChat('Make one-liners from this.', { selectedText: text, skill: 'add-facts' }))} className={BUTTON}>
        <ListPlus className="w-4 h-4" /> One-liner
      </button>
      <button type="button" onClick={done(() => setNoting(text))} className={BUTTON}>
        <StickyNote className="w-4 h-4" /> Note
      </button>
      <button type="button" onClick={done(() => triggerAiChat('', { selectedText: text }))} className={BUTTON}>
        <MessageSquareText className="w-4 h-4" /> Ask
      </button>
      <button type="button" onClick={done(() => triggerAiChat('is this still up to date? Give the current facts.', { mode: 'web', selectedText: text }))} className={BUTTON}>
        <Globe className="w-4 h-4" /> Latest
      </button>
    </div>
  );
}
