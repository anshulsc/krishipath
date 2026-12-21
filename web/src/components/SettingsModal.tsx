import React, { useRef, useState } from 'react';
import {
  Check,
  Download,
  ExternalLink,
  Eye,
  EyeOff,
  KeyRound,
  ShieldCheck,
  Upload,
  X,
} from 'lucide-react';
import { useApp } from '../context/AppContext';

export function SettingsModal() {
  const {
    settingsModalOpen,
    setSettingsModalOpen,
    state,
    updateSettings,
    exportProgress,
    importProgress,
  } = useApp();

  const [showKey, setShowKey] = useState(false);
  const [statusMsg, setStatusMsg] = useState('');
  const fileRef = useRef<HTMLInputElement>(null);

  if (!settingsModalOpen) return null;

  const { settings } = state;

  const handleDownloadBackup = () => {
    const json = exportProgress();
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `krishipath-progress-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    setStatusMsg('Progress backup exported (API key excluded for security).');
  };

  const handleImportFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        importProgress(String(reader.result || ''));
        setStatusMsg('Progress restored successfully!');
      } catch {
        setStatusMsg('Invalid backup JSON file.');
      }
    };
    reader.readAsText(file);
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/50 backdrop-blur-xs flex items-center justify-center p-4"
      onClick={() => setSettingsModalOpen(false)}
    >
      <div
        className="w-full max-w-xl max-h-[88vh] overflow-y-auto rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-strong)] shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="sticky top-0 z-10 flex items-center justify-between px-5 py-4 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)]">
          <div>
            <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              Settings &amp; Study Assistant
            </h2>
            <p className="text-xs text-[var(--ink-muted)]">Saved privately in your browser</p>
          </div>
          <button
            type="button"
            onClick={() => setSettingsModalOpen(false)}
            aria-label="Close settings"
            className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] text-[var(--ink-muted)] cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-6">
          {/* Gemini API Key Section */}
          <section className="p-4 rounded-xl bg-[var(--bg-subtle)]/70 border border-[var(--border-subtle)] space-y-3">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2 font-semibold text-sm text-[var(--ink-primary)]">
                <KeyRound className="w-4 h-4 text-[#3A4A9C]" />
                <span>Study Assistant API Key</span>
              </div>
              <a
                href="https://aistudio.google.com/apikey"
                target="_blank"
                rel="noreferrer"
                className="text-xs font-semibold text-[#3A4A9C] flex items-center gap-1 hover:underline"
              >
                Get Free Key <ExternalLink className="w-3 h-3" />
              </a>
            </div>

            <div className="relative">
              <input
                type={showKey ? 'text' : 'password'}
                value={settings.geminiApiKey}
                onChange={(e) => updateSettings({ geminiApiKey: e.target.value.trim() })}
                placeholder="AIzaSy…"
                className="w-full pr-10 pl-3 py-2 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-strong)] text-sm font-mono-code text-[var(--ink-primary)] outline-none focus:border-[#3A4A9C]"
              />
              <button
                type="button"
                onClick={() => setShowKey((s) => !s)}
                className="absolute right-2.5 top-2.5 text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer"
              >
                {showKey ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
              </button>
            </div>

            <p className="text-[11px] text-[var(--ink-muted)] flex items-start gap-1.5 leading-relaxed">
              <ShieldCheck className="w-4 h-4 text-[#2E6A3E] shrink-0 mt-0.5" />
              <span>
                Your key stays in this browser and is sent only to Google when you use the Study Assistant.
                It is not included in progress backups.
              </span>
            </p>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
              <div>
                <label className="block text-[11px] font-semibold uppercase tracking-wide text-[var(--ink-muted)] mb-1">
                  Chat &amp; Search Model
                </label>
                <select
                  value={settings.chatModel}
                  onChange={(e) => updateSettings({ chatModel: e.target.value })}
                  className="w-full px-2.5 py-2 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs text-[var(--ink-primary)]"
                >
                  <option value="gemini-3.5-flash-lite">gemini-3.5-flash-lite (Lowest Tokens · Recommended)</option>
                  <option value="gemini-3.8-flash">gemini-3.8-flash (Latest Fast Flash)</option>
                  <option value="gemini-4-hydrogen">gemini-4-hydrogen (Gemini 4 Fast · Free Tier)</option>
                  <option value="gemini-4-neon">gemini-4-neon (Gemini 4 Balanced Reasoning)</option>
                  <option value="gemini-4-carbon">gemini-4-carbon (Gemini 4 Deepest Reasoning)</option>
                </select>
              </div>
              <div>
                <label className="block text-[11px] font-semibold uppercase tracking-wide text-[var(--ink-muted)] mb-1">
                  Assistant Voice
                </label>
                <select
                  value={settings.voiceName}
                  onChange={(e) => updateSettings({ voiceName: e.target.value })}
                  className="w-full px-2.5 py-2 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs text-[var(--ink-primary)]"
                >
                  <option value="Kore">Kore (Warm & Clear)</option>
                  <option value="Puck">Puck (Energetic Coach)</option>
                  <option value="Aoede">Aoede (Calm Scholar)</option>
                  <option value="Fenrir">Fenrir (Deep & Steady)</option>
                  <option value="Charon">Charon (Formal)</option>
                </select>
              </div>
              <div className="sm:col-span-2 space-y-1.5">
                <label className="block text-[11px] font-semibold uppercase tracking-wide text-[var(--ink-muted)]">
                  Voice Model
                </label>
                <input
                  type="text"
                  value={settings.liveVoiceModel}
                  onChange={(e) => updateSettings({ liveVoiceModel: e.target.value.trim() })}
                  className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs font-mono-code text-[var(--ink-primary)]"
                />
                <div className="flex flex-wrap gap-1.5">
                  {(['gemini-4-live', 'gemini-live-1', 'gemini-3.8-live', 'gemini-3.1-flash-live-preview'] as const).map((m) => (
                    <button
                      key={m}
                      type="button"
                      onClick={() => updateSettings({ liveVoiceModel: m })}
                      className={`px-2 py-0.5 rounded-md text-[10.5px] font-mono-code cursor-pointer border ${
                        settings.liveVoiceModel === m
                          ? 'bg-[#2E6A3E] text-white border-[#2E6A3E]'
                          : 'bg-[var(--bg-surface)] text-[var(--ink-secondary)] border-[var(--border-subtle)] hover:border-[var(--border-strong)]'
                      }`}
                    >
                      {m}
                    </button>
                  ))}
                </div>
              </div>
              <div className="sm:col-span-2 flex items-center justify-between gap-3 p-2.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)]">
                <div>
                  <div className="text-xs font-semibold text-[var(--ink-primary)]">
                    Short Answers (Uses Fewer Tokens)
                  </div>
                  <div className="text-[11px] text-[var(--ink-muted)]">
                    Keeps explanations concise and saves around 60% of API tokens.
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => updateSettings({ tokenSaver: !settings.tokenSaver })}
                  className={`px-3 py-1 rounded-lg text-xs font-bold shrink-0 cursor-pointer transition-colors ${
                    settings.tokenSaver
                      ? 'bg-[#2E6A3E] text-white'
                      : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                  }`}
                >
                  {settings.tokenSaver ? 'Short' : 'Detailed'}
                </button>
              </div>
            </div>
          </section>

          <section>
            <label htmlFor="about-me" className="block text-sm font-semibold text-[var(--ink-primary)]">
              What the assistant remembers about you
            </label>
            <p id="about-me-help" className="text-xs text-[var(--ink-muted)] mt-0.5 mb-2">
              One thing per line. Say &ldquo;remember that…&rdquo; in the chat and it is added here. It goes to Google with every question.
            </p>
            <textarea
              id="about-me"
              aria-describedby="about-me-help"
              rows={3}
              value={settings.aboutMe}
              onChange={(e) => updateSettings({ aboutMe: e.target.value })}
              placeholder="My subject is soil science. Give me examples from daily life."
              className="w-full px-3 py-2 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-strong)] text-base text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)]"
            />
          </section>

          {/* Language & Exam Preferences */}
          <section className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-[var(--ink-secondary)] mb-1.5">
                Assistant Language
              </label>
              <select
                value={settings.tutorLang}
                onChange={(e) =>
                  updateSettings({ tutorLang: e.target.value as typeof settings.tutorLang })
                }
                className="w-full px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-sm text-[var(--ink-primary)]"
              >
                <option value="english-hindi">English + Hindi</option>
                <option value="hinglish">Hinglish</option>
                <option value="hindi">Hindi</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-[var(--ink-secondary)] mb-1.5">
                Exam Category
              </label>
              <select
                value={settings.category}
                onChange={(e) =>
                  updateSettings({ category: e.target.value as typeof settings.category })
                }
                className="w-full px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-sm text-[var(--ink-primary)]"
              >
                <option value="UR">UR (30% min qualifying)</option>
                <option value="EWS/OBC">EWS / OBC (25% min qualifying)</option>
                <option value="SC/ST/PwBD">SC / ST / PwBD (20% min qualifying)</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-[var(--ink-secondary)] mb-1.5">
                Exam Date
              </label>
              <input
                type="date"
                value={settings.examDate}
                onChange={(e) => updateSettings({ examDate: e.target.value })}
                className="w-full px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-sm text-[var(--ink-primary)]"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-[var(--ink-secondary)] mb-1.5">
                Reading Font
              </label>
              <div className="flex gap-2">
                {(['serif', 'sans'] as const).map((f) => (
                  <button
                    key={f}
                    type="button"
                    onClick={() => updateSettings({ fontFamily: f })}
                    className={`flex-1 py-2 rounded-xl text-xs font-semibold border cursor-pointer ${
                      settings.fontFamily === f
                        ? 'bg-[#2E6A3E] text-white border-[#2E6A3E]'
                        : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)] border-[var(--border-subtle)]'
                    }`}
                  >
                    {f === 'serif' ? 'Book Serif' : 'Clean Sans'}
                  </button>
                ))}
              </div>
            </div>
          </section>

          {/* Reading Theme */}
          <section>
            <label className="block text-xs font-semibold text-[var(--ink-secondary)] mb-2">
              Paper Colour
            </label>
            <div className="grid grid-cols-3 gap-2.5">
              {(
                [
                  { id: 'paper', label: 'White Paper', bg: '#FBFAF7', ink: '#1C1B18' },
                  { id: 'sepia', label: 'Warm Cream', bg: '#F4ECD8', ink: '#2B2318' },
                  { id: 'slate', label: 'Dark Mode', bg: '#131619', ink: '#ECEEEB' },
                ] as const
              ).map((t) => (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => updateSettings({ theme: t.id })}
                  style={{ backgroundColor: t.bg, color: t.ink }}
                  className={`py-3 px-3 rounded-xl border-2 text-xs font-semibold flex items-center justify-center gap-1.5 cursor-pointer ${
                    settings.theme === t.id ? 'border-[#2E6A3E]' : 'border-[var(--border-subtle)]'
                  }`}
                >
                  {settings.theme === t.id && <Check className="w-3.5 h-3.5" />}
                  {t.label}
                </button>
              ))}
            </div>
          </section>

          {/* Cross-Device JSON Sync Backup */}
          <section className="pt-3 border-t border-[var(--border-subtle)] space-y-2.5">
            <div className="text-xs font-semibold text-[var(--ink-secondary)]">
              Back Up or Move Your Study Progress
            </div>
            <div className="flex flex-wrap gap-2">
              <button
                type="button"
                onClick={handleDownloadBackup}
                className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-semibold text-[var(--ink-primary)] cursor-pointer"
              >
                <Download className="w-3.5 h-3.5" /> Download Backup
              </button>
              <button
                type="button"
                onClick={() => fileRef.current?.click()}
                className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-semibold text-[var(--ink-primary)] cursor-pointer"
              >
                <Upload className="w-3.5 h-3.5" /> Restore Backup
              </button>
              <input
                ref={fileRef}
                type="file"
                accept="application/json"
                onChange={handleImportFile}
                className="hidden"
              />
            </div>
            {statusMsg && <p className="text-xs font-medium text-[#2E6A3E]">{statusMsg}</p>}
          </section>
        </div>
      </div>
    </div>
  );
}
