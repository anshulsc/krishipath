/** The conversations with the assistant, kept in this browser. */
import type { ChatMessage } from './agent';

export interface Chat {
  id: string;
  messages: ChatMessage[];
}

const KEY = 'krishipath_chats_v1';
const OLD_KEY = 'krishipath_chat_v1'; // one single chat, before there was a history
const MOST_CHATS = 30;
const MOST_MESSAGES = 60;

export const newChat = (): Chat => ({ id: crypto.randomUUID(), messages: [] });
export const chatTitle = (chat: Chat) => chat.messages.find((m) => m.role === 'user')?.text ?? 'New chat';
export const lastUsed = (chat: Chat) => chat.messages.at(-1)?.createdAt ?? 0;

/** Newest first; always at least one, which may be empty. */
export function loadChats(): Chat[] {
  const single: ChatMessage[] = JSON.parse(localStorage.getItem(OLD_KEY) ?? '[]');
  const chats: Chat[] = JSON.parse(localStorage.getItem(KEY) ?? 'null') ?? [{ ...newChat(), messages: single }];
  return chats.map((chat) => ({
    ...chat,
    // A step cut off by a reload never finished.
    messages: chat.messages.map((m) => ({
      ...m,
      steps: m.steps?.map((s) => (s.state === 'running' ? { ...s, state: 'failed' as const, details: ['Interrupted'] } : s)),
    })),
  }));
}

export function saveChats(chats: Chat[]) {
  const kept = chats.filter((c, i) => i === 0 || c.messages.length).slice(0, MOST_CHATS).map((c) => ({ ...c, messages: c.messages.slice(-MOST_MESSAGES) }));
  // The browser gives a site about 5 MB: let the oldest chats go before anything else fails to save.
  for (;;) {
    try {
      localStorage.setItem(KEY, JSON.stringify(kept));
      localStorage.removeItem(OLD_KEY);
      return;
    } catch (e) {
      if (kept.length === 1) throw e;
      kept.pop();
    }
  }
}
