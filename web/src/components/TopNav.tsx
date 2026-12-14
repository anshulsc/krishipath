import React from 'react';
import {
  BookOpen,
  ClipboardCheck,
  Globe,
  Home,
  Layers,
  Library,
  Mic,
  Search,
  Settings,
  Sparkles,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import type { ActiveTab } from '../types';

const NAV_ITEMS: { id: ActiveTab; label: string; shortLabel: string; icon: React.ReactNode }[] = [
  { id: 'dashboard', label: 'Bookshelf', shortLabel: 'Home', icon: <Home className="w-4 h-4" /> },
  { id: 'study', label: 'Study Book', shortLabel: 'Book', icon: <BookOpen className="w-4 h-4" /> },
  { id: 'mocks', label: 'Mock Tests', shortLabel: 'Mocks', icon: <ClipboardCheck className="w-4 h-4" /> },
  { id: 'flashcards', label: 'Flashcards', shortLabel: 'Cards', icon: <Layers className="w-4 h-4" /> },
  { id: 'vaults', label: 'Reference', shortLabel: 'Vaults', icon: <Library className="w-4 h-4" /> },
  { id: 'current-affairs', label: 'Latest News', shortLabel: 'News', icon: <Globe className="w-4 h-4" /> },
];

export function TopNav() {
  const {
    activeTab,
    setActiveTab,
    state,
    aiOpen,
    setAiOpen,
    triggerAiVoice,
    setSettingsModalOpen,
    setCmdPaletteOpen,
  } = useApp();

  return (
    <>
      <header className="sticky top-0 z-30 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)]/95 backdrop-blur-md no-print">
        <div className="max-w-[1640px] mx-auto px-3 sm:px-5 h-12 flex items-center justify-between gap-3">
          {/* Calm Brand */}
          <button
            type="button"
            onClick={() => setActiveTab('dashboard')}
            className="flex items-center gap-2 text-left shrink-0 cursor-pointer"
          >
            <div className="w-7 h-7 rounded-lg bg-[#2E6A3E] flex items-center justify-center text-[#FBFAF7]">
              <svg viewBox="0 0 24 24" className="w-4 h-4" fill="currentColor">
                <path d="M12 3C7.5 6.8 5 11.2 5 15.8 5 19.2 7.5 21.5 11 21.8V13a1 1 0 1 1 2 0v8.8c3.5-.3 6-2.6 6-6C19 11.2 16.5 6.8 12 3z" />
              </svg>
            </div>
            <span className="font-editorial font-bold text-[1.05rem] tracking-tight text-[var(--ink-primary)]">
              KrishiPath
            </span>
          </button>

          {/* Clean Quiet Text Nav (Zero Heavy Chrome) */}
          <nav className="hidden lg:flex items-center gap-1 h-full">
            {NAV_ITEMS.map((item) => {
              const active = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => setActiveTab(item.id)}
                  className={`relative h-full px-3 flex items-center gap-1.5 text-[13px] font-medium transition-colors cursor-pointer ${
                    active
                      ? 'text-[var(--ink-primary)] font-semibold'
                      : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
                  }`}
                >
                  {item.label}
                  {active && (
                    <span className="absolute bottom-0 left-3 right-3 h-0.5 rounded-full bg-[#2E6A3E]" />
                  )}
                </button>
              );
            })}
          </nav>

          {/* Minimal Right Controls */}
          <div className="flex items-center gap-1.5">
            <button
              type="button"
              onClick={() => setCmdPaletteOpen(true)}
              title="Search entire book (⌘K)"
              className="flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg hover:bg-[var(--bg-subtle)] text-xs text-[var(--ink-muted)] hover:text-[var(--ink-primary)] transition-colors cursor-pointer"
            >
              <Search className="w-4 h-4" />
              <span className="hidden md:inline">Search</span>
            </button>

            <button
              type="button"
              onClick={() => triggerAiVoice('doubt')}
              title="Talk with Gemini Voice Tutor"
              className="hidden sm:flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg bg-[#2E6A3E]/10 hover:bg-[#2E6A3E]/20 text-[#2E6A3E] dark:text-emerald-300 text-xs font-semibold transition-colors cursor-pointer"
            >
              <Mic className="w-3.5 h-3.5" />
              <span>Voice</span>
            </button>

            <button
              type="button"
              onClick={() => setAiOpen(!aiOpen)}
              title="Open Gemini AI Tutor (Chat & Voice)"
              className={`flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors cursor-pointer ${
                aiOpen
                  ? 'bg-[#3A4A9C] text-white'
                  : 'bg-[var(--bg-subtle)] text-[var(--ink-primary)] hover:bg-[var(--border-subtle)]'
              }`}
            >
              <Sparkles className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">AI Tutor</span>
              {!state.settings.geminiApiKey && (
                <span className="w-1.5 h-1.5 rounded-full bg-amber-500" />
              )}
            </button>

            <button
              type="button"
              onClick={() => setSettingsModalOpen(true)}
              title="Settings & API Key"
              className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)] transition-colors cursor-pointer"
            >
              <Settings className="w-4 h-4" />
            </button>
          </div>
        </div>
      </header>

      {/* Mobile Bottom Tab Bar */}
      <nav className="lg:hidden fixed bottom-0 left-0 right-0 z-30 border-t border-[var(--border-subtle)] bg-[var(--bg-surface)]/95 backdrop-blur-md px-1 py-1 flex items-center justify-around no-print">
        {NAV_ITEMS.map((item) => {
          const active = activeTab === item.id;
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => setActiveTab(item.id)}
              className={`flex flex-col items-center justify-center py-1 px-2 rounded-lg text-[10px] font-semibold transition-colors cursor-pointer ${
                active ? 'text-[#2E6A3E]' : 'text-[var(--ink-muted)]'
              }`}
            >
              {item.icon}
              <span className="mt-0.5">{item.shortLabel}</span>
            </button>
          );
        })}
      </nav>
    </>
  );
}
