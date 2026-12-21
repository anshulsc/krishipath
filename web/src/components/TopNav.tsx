import React from 'react';
import {
  BookOpen,
  ClipboardCheck,
  Globe,
  Home,
  Layers,
  Library,
  ListChecks,
  MessageSquare,
  Mic,
  Search,
  Settings,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import type { ActiveTab } from '../types';

const NAV_ITEMS: { id: ActiveTab; label: string; shortLabel: string; icon: React.ReactNode }[] = [
  { id: 'dashboard', label: 'Home', shortLabel: 'Home', icon: <Home className="w-4 h-4" /> },
  { id: 'study', label: 'Study Book', shortLabel: 'Book', icon: <BookOpen className="w-4 h-4" /> },
  { id: 'mocks', label: 'Practice Tests', shortLabel: 'Tests', icon: <ClipboardCheck className="w-4 h-4" /> },
  { id: 'flashcards', label: 'Revision Cards', shortLabel: 'Cards', icon: <Layers className="w-4 h-4" /> },
  { id: 'one-liners', label: 'One-Liners', shortLabel: 'One-liners', icon: <ListChecks className="w-4 h-4" /> },
  { id: 'vaults', label: 'Quick Reference', shortLabel: 'Reference', icon: <Library className="w-4 h-4" /> },
  { id: 'current-affairs', label: 'Current Affairs', shortLabel: 'News', icon: <Globe className="w-4 h-4" /> },
];

export function TopNav() {
  const {
    activeTab,
    setActiveTab,
    aiOpen,
    setAiOpen,
    triggerAiVoice,
    setSettingsModalOpen,
    setCmdPaletteOpen,
  } = useApp();

  return (
    <>
      <header className="sticky top-0 z-30 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)] no-print">
        <div className={`max-w-[1640px] mx-auto px-3 sm:px-5 h-13 flex items-center justify-between gap-3 ${aiOpen ? 'lg:pr-[422px] xl:pr-[442px]' : ''}`}>
          <button
            type="button"
            onClick={() => setActiveTab('dashboard')}
            className="flex items-center gap-2 text-left shrink-0 cursor-pointer"
            aria-label="KrishiPath home"
          >
            <span className="w-7 h-7 rounded-md bg-[#1B4D3E] flex items-center justify-center text-white">
              <svg viewBox="0 0 24 24" className="w-4 h-4" fill="currentColor" aria-hidden="true">
                <path d="M12 3C7.5 6.8 5 11.2 5 15.8 5 19.2 7.5 21.5 11 21.8V13a1 1 0 1 1 2 0v8.8c3.5-.3 6-2.6 6-6C19 11.2 16.5 6.8 12 3z" />
              </svg>
            </span>
            <span className="font-editorial font-bold text-[1.1rem] tracking-tight text-[var(--ink-primary)]">
              KrishiPath
            </span>
          </button>

          <nav className="hidden lg:flex items-center gap-0.5 h-full" aria-label="Main navigation">
            {NAV_ITEMS.map((item) => {
              const active = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => setActiveTab(item.id)}
                  aria-current={active ? 'page' : undefined}
                  className={`relative h-full px-1.5 xl:px-3 flex items-center text-[13px] whitespace-nowrap transition-colors cursor-pointer ${
                    active
                      ? 'text-[var(--ink-primary)] font-semibold'
                      : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)] font-medium'
                  }`}
                >
                  {aiOpen ? item.shortLabel : item.label}
                  {active && (
                    <span className="absolute bottom-0 left-2 right-2 h-0.5 bg-[var(--accent-default)]" />
                  )}
                </button>
              );
            })}
          </nav>

          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={() => setCmdPaletteOpen(true)}
              title="Search the study guide (⌘K)"
              className="flex items-center gap-1.5 px-2 py-1.5 rounded-md hover:bg-[var(--bg-subtle)] text-xs text-[var(--ink-secondary)] transition-colors cursor-pointer"
            >
              <Search className="w-4 h-4" />
              <span className={aiOpen ? 'hidden' : 'hidden xl:inline'}>Search</span>
            </button>

            <button
              type="button"
              onClick={() => triggerAiVoice()}
              title="Ask Tutor by Voice"
              className="hidden sm:flex items-center gap-1.5 px-2 py-1.5 rounded-md hover:bg-[var(--bg-subtle)] text-xs font-medium text-[var(--ink-secondary)] transition-colors cursor-pointer"
            >
              <Mic className="w-4 h-4" />
              <span className={aiOpen ? 'hidden' : 'lg:hidden xl:inline'}>Voice</span>
            </button>

            <button
              type="button"
              onClick={() => setAiOpen(!aiOpen)}
              title="Ask your tutor"
              aria-pressed={aiOpen}
              className={`flex items-center gap-1.5 px-2 py-1.5 rounded-md text-xs font-medium transition-colors cursor-pointer ${
                aiOpen
                  ? 'bg-[var(--accent-tint)] text-[var(--accent-default)]'
                  : 'text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)]'
              }`}
            >
              <MessageSquare className="w-4 h-4" />
              <span className="hidden sm:inline">Tutor</span>
            </button>

            <button
              type="button"
              onClick={() => setSettingsModalOpen(true)}
              title="Settings"
              aria-label="Settings"
              className="p-2 rounded-md hover:bg-[var(--bg-subtle)] text-[var(--ink-secondary)] transition-colors cursor-pointer"
            >
              <Settings className="w-4 h-4" />
            </button>
          </div>
        </div>
      </header>

      <nav className="lg:hidden fixed bottom-0 left-0 right-0 z-30 border-t border-[var(--border-subtle)] bg-[var(--bg-surface)] px-1 py-1 flex items-center justify-around no-print" aria-label="Mobile navigation">
        {NAV_ITEMS.map((item) => {
          const active = activeTab === item.id;
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => setActiveTab(item.id)}
              aria-current={active ? 'page' : undefined}
              className={`flex flex-col items-center justify-center min-w-0 py-1 px-1.5 rounded-md text-[10px] font-medium transition-colors cursor-pointer ${
                active ? 'text-[var(--accent-default)]' : 'text-[var(--ink-muted)]'
              }`}
            >
              {item.icon}
              <span className="mt-0.5 truncate max-w-full">{item.shortLabel}</span>
            </button>
          );
        })}
      </nav>
    </>
  );
}
