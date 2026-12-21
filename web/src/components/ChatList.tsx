import React, { useState } from 'react';
import { SquarePen, Trash2 } from 'lucide-react';
import { chatTitle, lastUsed, type Chat } from '../lib/chats';
import { day } from './ui';

const ago = (at: number) => (day(at) === day(Date.now()) ? 'Today' : day(at) === day(Date.now() - 86_400_000) ? 'Yesterday' : day(at));

/** All earlier chats, newest first. */
export function ChatList(props: { chats: Chat[]; current: string; onOpen: (id: string) => void; onNew: () => void; onChange: (chats: Chat[]) => void }) {
  const { chats, current, onOpen, onNew, onChange } = props;
  const [before, setBefore] = useState<Chat[] | null>(null); // the list before the last deletion, for Undo
  const used = chats.filter((c) => c.messages.length).sort((x, y) => lastUsed(y) - lastUsed(x));
  return (
    <nav aria-label="Chats" className="chat-scroll flex-1 min-h-0 overflow-y-auto p-3">
      <button type="button" onClick={onNew} className="w-full min-h-11 flex items-center gap-3 px-3 rounded-xl text-sm font-semibold text-[var(--accent-default)] hover:bg-[var(--bg-subtle)] cursor-pointer">
        <SquarePen className="w-4.5 h-4.5" /> New chat
      </button>
      {before && (
        <p role="status" className="px-3 py-2 text-sm text-[var(--ink-secondary)]">
          Chat deleted.
          <button
            type="button"
            onClick={() => {
              onChange(before);
              setBefore(null);
            }}
            className="ml-2 font-semibold underline underline-offset-2 cursor-pointer"
          >
            Undo
          </button>
        </p>
      )}
      {used.length === 0 && <p className="px-3 py-4 text-sm text-[var(--ink-muted)]">Your chats are kept here, so you can come back to them.</p>}
      <ul className="mt-1">
        {used.map((c, i) => (
          <li key={c.id}>
            {(i === 0 || ago(lastUsed(c)) !== ago(lastUsed(used[i - 1]))) && <h3 className="px-3 pt-4 pb-1 text-xs font-medium text-[var(--ink-muted)]">{ago(lastUsed(c))}</h3>}
            <div className={`group flex items-center rounded-xl ${c.id === current ? 'bg-[var(--accent-tint)]' : 'hover:bg-[var(--bg-subtle)]'}`}>
              <button type="button" onClick={() => onOpen(c.id)} aria-current={c.id === current || undefined} className="flex-1 min-w-0 min-h-11 pl-3 text-left cursor-pointer">
                <span className="block truncate text-sm">{chatTitle(c)}</span>
              </button>
              <button
                type="button"
                onClick={() => {
                  setBefore(chats);
                  onChange(chats.filter((x) => x.id !== c.id));
                }}
                title="Delete this chat"
                aria-label={`Delete the chat: ${chatTitle(c)}`}
                className="w-9 h-9 shrink-0 inline-flex items-center justify-center rounded-lg text-[var(--ink-muted)] hover:text-[var(--trap-ink)] sm:opacity-0 group-hover:opacity-100 focus-visible:opacity-100 cursor-pointer"
              >
                <Trash2 className="w-3.5 h-3.5" />
              </button>
            </div>
          </li>
        ))}
      </ul>
    </nav>
  );
}
