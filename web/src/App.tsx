import React, { lazy, Suspense, useRef } from 'react';
import { AppProvider, useApp } from './context/AppContext';
import { CommandPalette } from './components/CommandPalette';
import { CurrentAffairsHub } from './components/CurrentAffairsHub';
import { Dashboard } from './components/Dashboard';
import { FlashcardsStudio } from './components/FlashcardsStudio';
import { AskSelection } from './components/AskSelection';
import { GeminiDock } from './components/GeminiDock';
import { MockArena } from './components/MockArena';
import { SettingsModal } from './components/SettingsModal';
import { SyllabusWorkbench } from './components/SyllabusWorkbench';
import { TopNav } from './components/TopNav';
import { QueueRunner } from './components/VideoQueue';
import { VaultsExplorer } from './components/VaultsExplorer';

const OneLiners = lazy(() => import('./components/OneLiners'));

function AppShell() {
  const { activeTab, aiOpen } = useApp();
  const oneLinersOpened = useRef(false);
  oneLinersOpened.current ||= activeTab === 'one-liners';

  return (
    <div className="min-h-screen bg-[var(--bg-canvas)] text-[var(--ink-primary)] flex flex-col">
      <TopNav />
      <div
        id="page"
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
        {/* Stays mounted once opened, so a long YouTube video keeps going while another tab is read. */}
        {oneLinersOpened.current && (
          <div hidden={activeTab !== 'one-liners'}>
            <Suspense fallback={<p className="p-6 text-sm text-[var(--ink-muted)]">Loading…</p>}>
              <OneLiners />
            </Suspense>
          </div>
        )}
      </div>
      <AskSelection />
      <QueueRunner />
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
