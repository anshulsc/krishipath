import React, { useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  ExternalLink,
  Globe,
  Loader2,
  Mic,
  RefreshCw,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { loadCurrentAffairs } from '../lib/data';
import { fetchLiveCurrentAffairs, generateGroundedMcqs } from '../lib/gemini';
import { RichMarkdown } from '../lib/renderRichText';
import type { CurrentAffairsItem, QuestionItem } from '../types';
import { QuestionCard } from './QuestionCard';

const LIVE_CATEGORIES = [
  'Agriculture, MSP & Farm Schemes',
  'ICAR Research, Crops & Agri Science',
  'Union Budget, Economy & RBI Policy',
  'Environment, Climate & Biodiversity',
  'India Polity, Awards, Space & GK',
];

export function CurrentAffairsHub() {
  const {
    state,
    addLiveCurrentAffairs,
    navigateToLeaf,
    recordPracticeAnswer,
    triggerAiVoice,
    setSettingsModalOpen,
  } = useApp();

  const [archived, setArchived] = useState<CurrentAffairsItem[]>([]);
  const [selectedCat, setSelectedCat] = useState<string>('All');
  const [expandedId, setExpandedId] = useState<string | null>(null);
  const [fetchingCat, setFetchingCat] = useState<string | null>(null);
  const [fetchError, setFetchError] = useState('');
  const [quizForId, setQuizForId] = useState<{ id: string; title: string; qs: QuestionItem[] } | null>(null);
  const [makingQuizId, setMakingQuizId] = useState<string | null>(null);

  useEffect(() => {
    loadCurrentAffairs().then(setArchived).catch(console.error);
  }, []);

  const allItems = useMemo(
    () => [...state.liveCurrentAffairs, ...archived],
    [state.liveCurrentAffairs, archived]
  );

  const categories = useMemo(
    () => ['All', ...Array.from(new Set(allItems.map((i) => i.category)))],
    [allItems]
  );

  const handleFetchLive = async (cat: string) => {
    if (!state.settings.geminiApiKey) {
      setSettingsModalOpen(true);
      return;
    }
    setFetchingCat(cat);
    setFetchError('');
    try {
      const fresh = await fetchLiveCurrentAffairs(
        state.settings.geminiApiKey,
        state.settings.chatModel,
        cat,
        state.settings.tokenSaver
      );
      addLiveCurrentAffairs(fresh);
      setSelectedCat('All');
    } catch (e) {
      setFetchError(e instanceof Error ? e.message : 'Live web fetch failed.');
    } finally {
      setFetchingCat(null);
    }
  };

  const handleTurnIntoQuiz = async (item: CurrentAffairsItem) => {
    if (!state.settings.geminiApiKey) {
      setSettingsModalOpen(true);
      return;
    }
    setMakingQuizId(item.id);
    try {
      const qs = await generateGroundedMcqs({
        apiKey: state.settings.geminiApiKey,
        model: state.settings.chatModel,
        topicTitle: `Current Affairs: ${item.title}`,
        sourceText: `${item.title}\n${item.excerpt}\n${item.content}`,
        count: 4,
        unitId: 'P01',
        leafId: item.linkedLeaves[0] || 'P01.T01.S02',
        tokenSaver: state.settings.tokenSaver,
      });
      setQuizForId({ id: item.id, title: item.title, qs });
    } catch (e) {
      setFetchError(e instanceof Error ? e.message : 'Could not generate quiz.');
    } finally {
      setMakingQuizId(null);
    }
  };

  const visibleItems = allItems.filter(
    (i) => selectedCat === 'All' || i.category === selectedCat
  );

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-6">
      {/* Editorial Header */}
      <div className="pb-5 border-b border-[var(--border-subtle)] flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div className="space-y-1.5">
          <div className="text-[11px] font-mono-code uppercase tracking-wider text-[var(--ink-muted)] flex items-center gap-1.5">
            <Globe className="w-3.5 h-3.5 text-[#2E6A3E]" /> Paper-I Current Events & Paper-II Policy Briefs
          </div>
          <h1 className="font-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
            Current Affairs & Live Updates
          </h1>
          <p className="text-sm text-[var(--ink-secondary)] max-w-2xl leading-relaxed">
            Includes <strong>{archived.length} official 2026 PIB and Government briefs</strong> from
            the syllabus archive, with one-click live Google Search updates for recent MSP rates,
            schemes, ICAR news, and national events.
          </p>
        </div>

        <button
          type="button"
          onClick={() => triggerAiVoice('briefing')}
          className="shrink-0 px-4 py-2 rounded-md bg-[#2E6A3E] hover:opacity-90 text-white text-xs font-semibold flex items-center gap-2 cursor-pointer"
        >
          <Mic className="w-4 h-4" /> 5-Min Audio Briefing
        </button>
      </div>

      {/* Live Web Refresh Panel */}
      <div className="p-4 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-3">
        <div className="text-xs font-semibold uppercase tracking-wider text-[var(--ink-muted)] flex items-center gap-1.5">
          <RefreshCw className="w-3.5 h-3.5 text-[#2E6A3E]" /> Check Latest News via Google Search
        </div>
        <div className="flex flex-wrap gap-2">
          {LIVE_CATEGORIES.map((cat) => (
            <button
              key={cat}
              type="button"
              disabled={fetchingCat !== null}
              onClick={() => handleFetchLive(cat)}
              className="px-3 py-1.5 rounded-md bg-[var(--bg-subtle)] border border-[var(--border-subtle)] hover:border-[var(--border-strong)] text-[var(--ink-primary)] text-xs font-medium flex items-center gap-1.5 cursor-pointer disabled:opacity-50"
            >
              {fetchingCat === cat ? (
                <Loader2 className="w-3.5 h-3.5 animate-spin text-[#2E6A3E]" />
              ) : (
                <Globe className="w-3.5 h-3.5 text-[#2E6A3E]" />
              )}
              {cat}
            </button>
          ))}
        </div>
        {fetchError && <p className="text-xs text-rose-600">{fetchError}</p>}
      </div>

      {/* Generated Quiz Drawer if Active */}
      {quizForId && (
        <div className="p-5 rounded-lg bg-[var(--bg-subtle)]/70 border border-[var(--border-strong)] space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <div className="text-[11px] font-semibold uppercase tracking-wider text-[var(--ink-muted)]">
                Practice Questions · Current Affairs
              </div>
              <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)]">
                {quizForId.title}
              </h3>
            </div>
            <button
              type="button"
              onClick={() => setQuizForId(null)}
              className="px-3 py-1 rounded-lg bg-[var(--bg-surface)] text-xs font-semibold cursor-pointer"
            >
              Close Quiz
            </button>
          </div>
          <div className="space-y-3">
            {quizForId.qs.map((q) => (
              <QuestionCard
                key={q.id}
                question={q}
                indexLabel={`CA Q${q.number}`}
                savedAttempt={state.practiceDone[q.id]}
                marksRight={1}
                marksWrong={0.25}
                accentDark="#2C5880"
                onAttempt={(sel, ok) => recordPracticeAnswer(q, sel, ok)}
              />
            ))}
          </div>
        </div>
      )}

      {/* Category Filter Bar */}
      <div className="flex items-center gap-1.5 flex-wrap">
        {categories.map((c) => (
          <button
            key={c}
            type="button"
            onClick={() => setSelectedCat(c)}
            className={`px-3 py-1 rounded-full text-xs font-semibold cursor-pointer ${
              selectedCat === c
                ? 'bg-[var(--ink-primary)] text-[var(--bg-canvas)]'
                : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
            }`}
          >
            {c}
          </button>
        ))}
      </div>

      {/* Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {visibleItems.map((item) => {
          const isOpen = expandedId === item.id;
          return (
            <article
              key={item.id}
              className={`rounded-lg border p-5 bg-[var(--bg-surface)] flex flex-col justify-between gap-3 ${
                item.isLiveWeb ? 'border-[#2E6A3E]/50' : 'border-[var(--border-subtle)]'
              }`}
            >
              <div className="space-y-2">
                <div className="flex items-center justify-between gap-2 flex-wrap">
                  <span
                    className={`text-[11px] font-medium px-2 py-0.5 rounded border ${
                      item.isLiveWeb
                        ? 'border-[#2C5880]/30 text-[#2C5880] dark:text-sky-300 bg-[var(--bg-subtle)]'
                        : 'border-[var(--border-subtle)] text-[var(--ink-secondary)] bg-[var(--bg-subtle)]'
                    }`}
                  >
                    {item.isLiveWeb ? 'Live Web' : '2026 PIB Archive'} · {item.category}
                  </span>
                  <span className="text-[10.5px] font-mono-code text-[var(--ink-muted)]">
                    {item.fetchedDate}
                  </span>
                </div>

                <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)] leading-snug">
                  {item.title}
                </h3>

                <div className="text-xs text-[var(--ink-secondary)] leading-relaxed">
                  {isOpen ? (
                    <div className="max-h-72 overflow-y-auto pr-1">
                      <RichMarkdown text={item.content} />
                    </div>
                  ) : (
                    <p className="line-clamp-4">{item.excerpt}</p>
                  )}
                </div>
              </div>

              <div className="pt-2.5 border-t border-[var(--border-subtle)] flex items-center justify-between gap-2 flex-wrap text-xs">
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={() => setExpandedId(isOpen ? null : item.id)}
                    className="font-semibold text-[var(--ink-primary)] hover:underline cursor-pointer"
                  >
                    {isOpen ? 'Show Less' : 'Read Full Brief'}
                  </button>
                  {item.url && (
                    <a
                      href={item.url}
                      target="_blank"
                      rel="noreferrer"
                      className="text-[#2C5880] hover:underline flex items-center gap-0.5 font-semibold"
                    >
                      Source <ExternalLink className="w-3 h-3" />
                    </a>
                  )}
                </div>

                <div className="flex items-center gap-2">
                  {item.linkedLeaves[0] && (
                    <button
                      type="button"
                      onClick={() => navigateToLeaf(item.linkedLeaves[0])}
                      className="text-[11px] font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 cursor-pointer"
                    >
                      <BookOpen className="w-3 h-3" /> {item.linkedLeaves[0]}
                    </button>
                  )}
                  <button
                    type="button"
                    disabled={makingQuizId === item.id}
                    onClick={() => handleTurnIntoQuiz(item)}
                    className="px-2.5 py-1 rounded-md border border-[var(--border-strong)] bg-[var(--bg-subtle)] hover:bg-[var(--bg-canvas)] text-[var(--ink-primary)] text-[11px] font-semibold flex items-center gap-1 cursor-pointer disabled:opacity-50"
                  >
                    {makingQuizId === item.id ? 'Creating…' : '4-Q Practice'}
                  </button>
                </div>
              </div>
            </article>
          );
        })}
      </div>
    </div>
  );
}
