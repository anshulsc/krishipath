import React from 'react';
import { AppProvider, useApp } from './context/AppContext';
import { CommandPalette } from './components/CommandPalette';
import { CurrentAffairsHub } from './components/CurrentAffairsHub';
import { Dashboard } from './components/Dashboard';
import { FlashcardsStudio } from './components/FlashcardsStudio';
import { GeminiDock } from './components/GeminiDock';
import { MockArena } from './components/MockArena';
import { SettingsModal } from './components/SettingsModal';
import { SyllabusWorkbench } from './components/SyllabusWorkbench';
import { TopNav } from './components/TopNav';
import { VaultsExplorer } from './components/VaultsExplorer';

function AppShell() {
  const { activeTab, aiOpen } = useApp();

  return (
    <div className="min-h-screen bg-[var(--bg-canvas)] text-[var(--ink-primary)] flex flex-col">
      <TopNav />
      <div
        className={`flex-1 transition-all duration-200 ${
          aiOpen ? 'xl:pr-[430px] sm:pr-[410px]' : ''
        }`}
      >
        {activeTab === 'dashboard' && <Dashboard />}
        {activeTab === 'study' && <SyllabusWorkbench />}
        {activeTab === 'mocks' && <MockArena />}
        {activeTab === 'flashcards' && <FlashcardsStudio />}
        {activeTab === 'vaults' && <VaultsExplorer />}
        {activeTab === 'current-affairs' && <CurrentAffairsHub />}
      </div>
      <GeminiDock />
      <CommandPalette />
      <SettingsModal />
    </div>
  );
}

export default function App() {
  return (
    <AppProvider>
      <AppShell />
    </AppProvider>
  );
}
