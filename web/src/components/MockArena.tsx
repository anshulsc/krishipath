import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  Award,
  BookOpen,
  CheckCircle2,
  ClipboardCheck,
  Clock,
  Eraser,
  Flag,
  Mic,
  PenTool,
  Play,
  RotateCcw,
  TrendingUp,
  XCircle,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { loadChapter, loadMocks } from '../lib/data';
import { generateGroundedMcqs } from '../lib/gemini';
import { useKeys } from '../lib/geminiKeys';
import { renderInline, RichMarkdown } from '../lib/renderRichText';
import type { MockAttemptRecord, MockTest, QuestionItem } from '../types';
import { isOptionCorrect } from './QuestionCard';

interface ActiveExamState {
  mock: MockTest;
  startedAt: number;
  remainingSec: number;
  currentSecIdx: number;
  currentQIdx: number; // global index across flat questions
  answers: Record<string, string>;
  marked: Record<string, boolean>;
  visited: Record<string, boolean>;
  qTimeSec: Record<string, number>;
  submitted: boolean;
}

function formatTimer(sec: number): string {
  const s = Math.max(0, sec);
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const r = s % 60;
  if (h > 0) return `${h}:${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
  return `${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
}

export function MockArena() {
  const {
    manifest,
    state,
    addMockAttempt,
    navigateToLeaf,
    triggerAiChat,
    triggerAiVoice,
    setSettingsModalOpen,
  } = useApp();
  const hasKey = useKeys().length > 0;

  const [mocks, setMocks] = useState<MockTest[]>([]);
  const [loading, setLoading] = useState(true);
  const [activeExam, setActiveExam] = useState<ActiveExamState | null>(null);
  const [scratchpadOpen, setScratchpadOpen] = useState(false);
  const [scratchText, setScratchText] = useState('');
  const [reviewFilter, setReviewFilter] = useState<'all' | 'wrong' | 'unanswered' | 'correct'>('all');

  // Custom Drill / AI Mock builder state
  const [drillUnit, setDrillUnit] = useState<string>('U05');
  const [drillCount, setDrillCount] = useState<number>(15);
  const [buildingDrill, setBuildingDrill] = useState(false);
  const [aiMockErr, setAiMockErr] = useState('');

  useEffect(() => {
    loadMocks()
      .then((m) => {
        setMocks(m);
        setLoading(false);
      })
      .catch((e) => {
        console.error(e);
        setLoading(false);
      });
  }, []);

  const flatExamQs: (QuestionItem & { sectionIdx: number; sectionTitle: string })[] = useMemo(() => {
    if (!activeExam) return [];
    const list: (QuestionItem & { sectionIdx: number; sectionTitle: string })[] = [];
    activeExam.mock.sections.forEach((sec, sIdx) => {
      sec.questions.forEach((q) => {
        list.push({ ...q, sectionIdx: sIdx, sectionTitle: sec.title });
      });
    });
    return list;
  }, [activeExam]);

  // Countdown timer & per-question time tracker
  useEffect(() => {
    if (!activeExam || activeExam.submitted) return;
    const id = window.setInterval(() => {
      setActiveExam((prev) => {
        if (!prev || prev.submitted) return prev;
        const curQ = flatExamQs[prev.currentQIdx];
        const nextRemaining = prev.remainingSec - 1;
        const nextQTime = curQ
          ? { ...prev.qTimeSec, [curQ.id]: (prev.qTimeSec[curQ.id] || 0) + 1 }
          : prev.qTimeSec;
        if (nextRemaining <= 0) {
          return { ...prev, remainingSec: 0, qTimeSec: nextQTime, submitted: true };
        }
        return { ...prev, remainingSec: nextRemaining, qTimeSec: nextQTime };
      });
    }, 1000);
    return () => window.clearInterval(id);
  }, [activeExam?.submitted, activeExam?.currentQIdx, flatExamQs]);

  const startMock = (mock: MockTest) => {
    const firstQ = mock.sections[0]?.questions[0];
    setActiveExam({
      mock,
      startedAt: Date.now(),
      remainingSec: mock.minutes * 60,
      currentSecIdx: 0,
      currentQIdx: 0,
      answers: {},
      marked: {},
      visited: firstQ ? { [firstQ.id]: true } : {},
      qTimeSec: {},
      submitted: false,
    });
    setScratchText('');
    setReviewFilter('all');
  };

  const startUnitDrill = async (mode: 'book' | 'ai') => {
    if (mode === 'ai' && !hasKey) {
      setSettingsModalOpen(true);
      return;
    }
    setBuildingDrill(true);
    setAiMockErr('');
    try {
      const ch = await loadChapter(drillUnit);
      let qs: QuestionItem[];
      if (mode === 'ai') {
        const src = ch.topics
          .flatMap((t) => t.leaves)
          .slice(0, 6)
          .map((l) => `${l.title}: ${l.blocks.map((b) => ('content' in b ? b.content : '')).join(' ')}`)
          .join('\n');
        qs = await generateGroundedMcqs({
          model: state.settings.chatModel,
          topicTitle: ch.title,
          sourceText: src,
          count: Math.min(10, drillCount),
          unitId: ch.unitId,
          tokenSaver: state.settings.tokenSaver,
        });
      } else {
        const pool = [...ch.practiceMcqs, ...ch.pyqs];
        const shuffled = [...pool].sort(() => Math.random() - 0.5).slice(0, drillCount);
        qs = shuffled.map((q, idx) => ({ ...q, number: idx + 1 }));
      }
      const isPrelims = ch.bookId === 'prelims';
      startMock({
        id: `custom-${mode}-${ch.unitId}-${Date.now()}`,
        paper: ch.bookId,
        title:
          mode === 'ai'
            ? `AI-Grounded Fresh Drill: ${ch.title}`
            : `Focused Unit CBT Drill: ${ch.title}`,
        subtitle: `${qs.length} questions · ${isPrelims ? '+1 / −0.25' : '+3 / −1'} ICAR marking`,
        badge: mode === 'ai' ? '🟡 AI Practice' : 'Book-Verified',
        questionsCount: qs.length,
        minutes: Math.max(8, Math.round(qs.length * (isPrelims ? 0.8 : 1.2))),
        right: isPrelims ? 1 : 3,
        wrong: isPrelims ? 0.25 : 1,
        passages: {},
        sections: [{ title: ch.title, chapter: ch.number, questions: qs }],
      });
    } catch (e) {
      setAiMockErr(e instanceof Error ? e.message : 'Failed to build drill');
    } finally {
      setBuildingDrill(false);
    }
  };

  const startMistakeDrill = () => {
    if (state.mistakes.length === 0) return;
    const qs = state.mistakes.slice(0, 30).map((q, i) => ({ ...q, number: i + 1 }));
    startMock({
      id: `mistakes-drill-${Date.now()}`,
      paper: 'mains',
      title: 'Mistake Notebook Redemption Test',
      subtitle: `${qs.length} previously missed questions — master them to clear from Mistakes!`,
      badge: 'Error Notebook',
      questionsCount: qs.length,
      minutes: Math.max(10, Math.round(qs.length * 1.1)),
      right: 3,
      wrong: 1,
      passages: {},
      sections: [{ title: 'My Past Mistakes', chapter: 1, questions: qs }],
    });
  };

  const finalizeSubmit = () => {
    if (!activeExam || activeExam.submitted) return;
    let correct = 0;
    let wrong = 0;
    let unanswered = 0;
    const wrongQs: QuestionItem[] = [];
    const unitTallies: Record<string, { wrong: number; total: number }> = {};

    for (const q of flatExamQs) {
      const uid = q.unitId || q.leafId?.slice(0, 3) || 'GEN';
      unitTallies[uid] = unitTallies[uid] || { wrong: 0, total: 0 };
      unitTallies[uid].total++;
      const picked = activeExam.answers[q.id];
      if (!picked) {
        unanswered++;
      } else if (isOptionCorrect(picked, q.answer)) {
        correct++;
      } else {
        wrong++;
        wrongQs.push(q);
        unitTallies[uid].wrong++;
      }
    }

    const score =
      Math.round((correct * activeExam.mock.right - wrong * activeExam.mock.wrong) * 100) / 100;
    const maxMarks = flatExamQs.length * activeExam.mock.right;
    const timeSpentSec = activeExam.mock.minutes * 60 - activeExam.remainingSec;

    const record: MockAttemptRecord = {
      id: `att-${Date.now()}`,
      mockId: activeExam.mock.id,
      title: activeExam.mock.title,
      paper: activeExam.mock.paper,
      completedAt: Date.now(),
      score,
      maxMarks,
      correct,
      wrong,
      unanswered,
      timeSpentSec,
      guessStats: {
        marksLostToNeg: Math.round(wrong * activeExam.mock.wrong * 100) / 100,
        avgSecPerQ: Math.round(timeSpentSec / Math.max(1, correct + wrong)),
        weakUnits: Object.entries(unitTallies)
          .filter(([, v]) => v.wrong > 0)
          .map(([unitId, v]) => ({ unitId, ...v }))
          .sort((a, b) => b.wrong - a.wrong),
      },
    };

    addMockAttempt(record, wrongQs);
    setActiveExam((prev) => (prev ? { ...prev, submitted: true } : null));
  };

  // ==================== ACTIVE CBT TEST SCREEN ====================
  if (activeExam && !activeExam.submitted) {
    const curQ = flatExamQs[activeExam.currentQIdx];
    const passageText = curQ?.passageId ? activeExam.mock.passages?.[curQ.passageId] : null;
    const answeredCount = Object.keys(activeExam.answers).length;
    const markedCount = Object.values(activeExam.marked).filter(Boolean).length;

    const goToQ = (idx: number) => {
      const clamped = Math.max(0, Math.min(flatExamQs.length - 1, idx));
      const target = flatExamQs[clamped];
      setActiveExam((prev) =>
        prev
          ? {
              ...prev,
              currentQIdx: clamped,
              currentSecIdx: target.sectionIdx,
              visited: { ...prev.visited, [target.id]: true },
            }
          : null
      );
    };

    const pickOption = (lbl: string) => {
      if (!curQ) return;
      setActiveExam((prev) =>
        prev ? { ...prev, answers: { ...prev.answers, [curQ.id]: lbl } } : null
      );
    };

    return (
      <div className="min-h-[calc(100vh-3.5rem)] flex flex-col bg-[var(--bg-canvas)] pb-16 lg:pb-0">
        {/* Crimson CBT Header */}
        <div className="bg-[#A02E4E] text-white px-4 py-2.5 flex items-center justify-between gap-3 flex-wrap shadow-sm">
          <div>
            <div className="text-[10px] uppercase tracking-wider font-bold opacity-85">
              ICAR CBT EXAM MODE · +{activeExam.mock.right} / −{activeExam.mock.wrong}
            </div>
            <div className="font-editorial font-bold text-base sm:text-lg leading-tight">
              {activeExam.mock.title}
            </div>
          </div>

          <div className="flex items-center gap-2.5">
            <button
              type="button"
              onClick={() => setScratchpadOpen((s) => !s)}
              className="flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg bg-white/15 hover:bg-white/25 text-xs font-semibold cursor-pointer"
            >
              <PenTool className="w-3.5 h-3.5" /> Rough Pad
            </button>
            <div
              className={`px-3 py-1.5 rounded-lg font-mono-code font-bold text-sm flex items-center gap-1.5 ${
                activeExam.remainingSec < 300 ? 'bg-amber-400 text-black animate-pulse' : 'bg-black/25'
              }`}
            >
              <Clock className="w-4 h-4" />
              {formatTimer(activeExam.remainingSec)}
            </div>
            <button
              type="button"
              onClick={finalizeSubmit}
              className="px-3.5 py-1.5 rounded-lg bg-white text-[#A02E4E] font-bold text-xs hover:bg-white/90 cursor-pointer"
            >
              Submit Test
            </button>
          </div>
        </div>

        {/* Section Tabs */}
        <div className="px-4 py-2 bg-[var(--bg-surface)] border-b border-[var(--border-subtle)] flex items-center gap-1.5 overflow-x-auto">
          {activeExam.mock.sections.map((sec, sIdx) => {
            const firstIdxInSec = flatExamQs.findIndex((q) => q.sectionIdx === sIdx);
            const isCur = curQ?.sectionIdx === sIdx;
            return (
              <button
                key={sIdx}
                type="button"
                onClick={() => firstIdxInSec >= 0 && goToQ(firstIdxInSec)}
                className={`px-3 py-1 rounded-lg text-xs font-semibold shrink-0 cursor-pointer transition-colors ${
                  isCur
                    ? 'bg-[#A02E4E] text-white'
                    : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)] hover:bg-[var(--border-subtle)]'
                }`}
              >
                {sec.title} ({sec.questions.length})
              </button>
            );
          })}
        </div>

        {/* Main Split CBT Area */}
        <div className="flex-1 grid grid-cols-1 lg:grid-cols-12 max-w-[1600px] w-full mx-auto">
          {/* Question Stage */}
          <div className="lg:col-span-8 xl:col-span-9 p-4 sm:p-6 flex flex-col justify-between gap-6 border-r border-[var(--border-subtle)]">
            {curQ && (
              <div className="space-y-5">
                <div className="flex items-center justify-between gap-2 pb-2 border-b border-[var(--border-subtle)]">
                  <div className="flex items-center gap-2">
                    <span className="font-mono-code font-bold text-sm px-2.5 py-0.5 rounded-lg bg-[#F9E7ED] text-[#A02E4E]">
                      Question {activeExam.currentQIdx + 1} of {flatExamQs.length}
                    </span>
                    {curQ.topic && (
                      <span className="text-xs text-[var(--ink-muted)]">{curQ.topic}</span>
                    )}
                  </div>
                  <span className="text-xs font-mono-code text-[var(--ink-muted)]">
                    Time on Q: {activeExam.qTimeSec[curQ.id] || 0}s
                  </span>
                </div>

                {/* Split Passage if Reading Comprehension */}
                <div className={passageText ? 'grid grid-cols-1 md:grid-cols-2 gap-5' : ''}>
                  {passageText && (
                    <div className="p-4 rounded-xl bg-[var(--bg-subtle)]/70 border border-[var(--border-subtle)] text-sm leading-relaxed max-h-[55vh] overflow-y-auto font-editorial">
                      <div className="text-[10px] font-sans-ui font-bold uppercase tracking-wider text-[var(--ink-muted)] mb-2">
                        Reading Comprehension Passage
                      </div>
                      <RichMarkdown text={passageText} />
                    </div>
                  )}

                  <div className="space-y-4">
                    <div className="text-base leading-relaxed font-medium text-[var(--ink-primary)]">
                      <RichMarkdown text={curQ.stem} />
                    </div>

                    {curQ.stemFigure && (
                      <div className="p-3 rounded-xl bg-white border border-[var(--border-subtle)] flex justify-center">
                        <img
                          src={curQ.stemFigure.url}
                          alt="Question figure"
                          className="max-h-64 object-contain"
                        />
                      </div>
                    )}

                    <div className="space-y-2.5">
                      {curQ.options.map((opt) => {
                        const chosen = activeExam.answers[curQ.id] === opt.label;
                        return (
                          <button
                            key={opt.label}
                            type="button"
                            onClick={() => pickOption(opt.label)}
                            className={`w-full text-left px-4 py-3 rounded-xl border-2 transition-all flex items-start gap-3 text-sm cursor-pointer ${
                              chosen
                                ? 'border-[#A02E4E] bg-[#F9E7ED]/65 dark:bg-[#A02E4E]/20 font-semibold text-[var(--ink-primary)]'
                                : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] hover:border-[var(--border-strong)] text-[var(--ink-primary)]'
                            }`}
                          >
                            <span
                              className={`w-6 h-6 rounded-full flex items-center justify-center font-mono-code text-xs font-bold shrink-0 ${
                                chosen
                                  ? 'bg-[#A02E4E] text-white'
                                  : 'border border-[var(--border-strong)] text-[var(--ink-secondary)]'
                              }`}
                            >
                              {opt.label}
                            </span>
                            <span className="flex-1">{renderInline(opt.text)}</span>
                          </button>
                        );
                      })}
                    </div>
                  </div>
                </div>

                {/* Scratchpad Drawer */}
                {scratchpadOpen && (
                  <div className="p-3.5 rounded-xl bg-amber-500/10 border border-amber-500/35 space-y-2">
                    <div className="flex items-center justify-between text-xs font-bold text-amber-800 dark:text-amber-300">
                      <span>Rough Calculation Scratchpad (Calculator Disabled as in Real CBT)</span>
                      <button
                        type="button"
                        onClick={() => setScratchText('')}
                        className="underline cursor-pointer"
                      >
                        Clear Pad
                      </button>
                    </div>
                    <textarea
                      rows={4}
                      value={scratchText}
                      onChange={(e) => setScratchText(e.target.value)}
                      placeholder="Work out Quant ratios, USLE, gypsum eq., or elimination logic here…"
                      className="w-full p-2.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] font-mono-code text-xs text-[var(--ink-primary)] outline-none"
                    />
                  </div>
                )}
              </div>
            )}

            {/* Bottom Action Controls */}
            {curQ && (
              <div className="pt-4 border-t border-[var(--border-subtle)] flex items-center justify-between gap-2 flex-wrap">
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={() =>
                      setActiveExam((prev) =>
                        prev
                          ? {
                              ...prev,
                              marked: { ...prev.marked, [curQ.id]: !prev.marked[curQ.id] },
                            }
                          : null
                      )
                    }
                    className={`flex items-center gap-1.5 px-3 py-2 rounded-xl text-xs font-semibold border cursor-pointer ${
                      activeExam.marked[curQ.id]
                        ? 'bg-purple-600 text-white border-purple-600'
                        : 'bg-[var(--bg-surface)] border-[var(--border-strong)] text-[var(--ink-primary)]'
                    }`}
                  >
                    <Flag className="w-3.5 h-3.5" />
                    {activeExam.marked[curQ.id] ? 'Marked for Review' : 'Mark for Review'}
                  </button>

                  <button
                    type="button"
                    onClick={() =>
                      setActiveExam((prev) => {
                        if (!prev) return null;
                        const next = { ...prev.answers };
                        delete next[curQ.id];
                        return { ...prev, answers: next };
                      })
                    }
                    className="flex items-center gap-1.5 px-3 py-2 rounded-xl bg-[var(--bg-subtle)] text-xs font-semibold text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
                  >
                    <Eraser className="w-3.5 h-3.5" /> Clear
                  </button>
                </div>

                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    disabled={activeExam.currentQIdx === 0}
                    onClick={() => goToQ(activeExam.currentQIdx - 1)}
                    className="px-3.5 py-2 rounded-xl bg-[var(--bg-subtle)] text-xs font-semibold text-[var(--ink-primary)] disabled:opacity-40 cursor-pointer"
                  >
                    ← Previous
                  </button>
                  {activeExam.currentQIdx < flatExamQs.length - 1 ? (
                    <button
                      type="button"
                      onClick={() => goToQ(activeExam.currentQIdx + 1)}
                      className="px-4 py-2 rounded-xl bg-[#2E6A3E] text-white text-xs font-bold hover:opacity-90 cursor-pointer"
                    >
                      Save & Next →
                    </button>
                  ) : (
                    <button
                      type="button"
                      onClick={finalizeSubmit}
                      className="px-4 py-2 rounded-xl bg-[#A02E4E] text-white text-xs font-bold hover:opacity-90 cursor-pointer"
                    >
                      Finish & Submit
                    </button>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* Right CBT Question Palette */}
          <aside className="lg:col-span-4 xl:col-span-3 p-4 bg-[var(--bg-surface)] flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-2 text-[11px] font-semibold">
              <div className="flex items-center gap-1.5">
                <span className="w-4 h-4 rounded bg-emerald-600 inline-block" /> Answered ({answeredCount})
              </div>
              <div className="flex items-center gap-1.5">
                <span className="w-4 h-4 rounded bg-purple-600 inline-block" /> Marked ({markedCount})
              </div>
              <div className="flex items-center gap-1.5">
                <span className="w-4 h-4 rounded bg-rose-500/80 inline-block" /> Skipped
              </div>
              <div className="flex items-center gap-1.5">
                <span className="w-4 h-4 rounded bg-[var(--bg-subtle)] border border-[var(--border-strong)] inline-block" /> Not Visited
              </div>
            </div>

            <div className="grid grid-cols-5 sm:grid-cols-8 lg:grid-cols-5 gap-1.5 max-h-[54vh] overflow-y-auto pr-1">
              {flatExamQs.map((q, idx) => {
                const isAns = Boolean(activeExam.answers[q.id]);
                const isMark = Boolean(activeExam.marked[q.id]);
                const isVis = Boolean(activeExam.visited[q.id]);
                const isCur = idx === activeExam.currentQIdx;

                let cls = 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)] border-[var(--border-subtle)]';
                if (isMark && isAns) cls = 'bg-purple-600 text-white border-emerald-400 border-2';
                else if (isMark) cls = 'bg-purple-600 text-white border-purple-600';
                else if (isAns) cls = 'bg-emerald-600 text-white border-emerald-600';
                else if (isVis) cls = 'bg-rose-500/80 text-white border-rose-500';

                return (
                  <button
                    key={q.id}
                    type="button"
                    onClick={() => goToQ(idx)}
                    className={`h-8 rounded-lg font-mono-code text-xs font-bold border transition-transform cursor-pointer ${cls} ${
                      isCur ? 'ring-2 ring-[#1C1B18] dark:ring-white scale-105' : ''
                    }`}
                  >
                    {idx + 1}
                  </button>
                );
              })}
            </div>
          </aside>
        </div>
      </div>
    );
  }

  // ==================== POST-MOCK DIAGNOSTIC REPORT ====================
  if (activeExam && activeExam.submitted) {
    let correct = 0;
    let wrong = 0;
    let unanswered = 0;
    const wrongList: (QuestionItem & { picked: string; sec: number })[] = [];

    flatExamQs.forEach((q) => {
      const picked = activeExam.answers[q.id];
      if (!picked) unanswered++;
      else if (isOptionCorrect(picked, q.answer)) correct++;
      else {
        wrong++;
        wrongList.push({ ...q, picked, sec: activeExam.qTimeSec[q.id] || 0 });
      }
    });

    const netScore =
      Math.round((correct * activeExam.mock.right - wrong * activeExam.mock.wrong) * 100) / 100;
    const maxMarks = flatExamQs.length * activeExam.mock.right;
    const pct = Math.round((netScore / Math.max(1, maxMarks)) * 1000) / 10;
    const qualPct = manifest?.exam.prelims.qualifyingPct[state.settings.category] ?? 30;
    const qualified = pct >= qualPct;
    const marksLostNeg = Math.round(wrong * activeExam.mock.wrong * 100) / 100;
    const accuracy = correct + wrong > 0 ? Math.round((correct / (correct + wrong)) * 100) : 0;

    const visibleReview = flatExamQs.filter((q) => {
      const p = activeExam.answers[q.id];
      if (reviewFilter === 'wrong') return Boolean(p) && !isOptionCorrect(p, q.answer);
      if (reviewFilter === 'correct') return Boolean(p) && isOptionCorrect(p, q.answer);
      if (reviewFilter === 'unanswered') return !p;
      return true;
    });

    return (
      <div className="max-w-5xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-6">
        <div className="flex items-center justify-between gap-3 flex-wrap">
          <div>
            <div className="text-xs font-bold uppercase tracking-wider text-[#A02E4E]">
              CBT Diagnostic Report · {activeExam.mock.title}
            </div>
            <h1 className="font-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
              Score: {netScore} / {maxMarks} ({pct}%)
            </h1>
          </div>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() =>
                triggerAiChat(
                  `I just finished "${activeExam.mock.title}" scoring ${netScore}/${maxMarks} (${correct} right, ${wrong} wrong, ${unanswered} blank). Here are my top missed questions:\n` +
                    wrongList
                      .slice(0, 6)
                      .map((w, i) => `${i + 1}. "${w.stem}" — I picked ${w.picked}, right answer is ${w.answer}.`)
                      .join('\n') +
                    `\nDiagnose my pattern of mistakes and give me a targeted 3-step revision plan!`,
                  { mode: 'book' }
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 rounded-md border border-[var(--border-strong)] bg-[var(--bg-surface)] hover:bg-[var(--bg-subtle)] text-[var(--ink-primary)] text-xs font-semibold cursor-pointer"
            >
              <BookOpen className="w-3.5 h-3.5 text-[#2E6A3E]" /> Review Mistakes
            </button>
            <button
              type="button"
              onClick={() => triggerAiVoice('fix-weak')}
              className="flex items-center gap-1.5 px-3.5 py-2 rounded-md bg-[#2E6A3E] text-white text-xs font-semibold cursor-pointer"
            >
              <Mic className="w-3.5 h-3.5" /> Voice Review
            </button>
            <button
              type="button"
              onClick={() => setActiveExam(null)}
              className="px-3.5 py-2 rounded-md bg-[var(--bg-subtle)] text-xs font-semibold text-[var(--ink-primary)] cursor-pointer"
            >
              Back to Tests
            </button>
          </div>
        </div>

        {/* Metrics Grid */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
          <div className="p-4 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)]">
            <div className="text-[11px] font-semibold uppercase text-[var(--ink-muted)]">
              Qualifying Check ({state.settings.category} {qualPct}%)
            </div>
            <div
              className={`text-lg font-bold mt-1 flex items-center gap-1.5 ${
                qualified ? 'text-emerald-600' : 'text-rose-600'
              }`}
            >
              {qualified ? <Award className="w-5 h-5" /> : <AlertTriangle className="w-5 h-5" />}
              {qualified ? 'Cleared Cutoff' : 'Below Cutoff'}
            </div>
          </div>

          <div className="p-4 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)]">
            <div className="text-[11px] font-semibold uppercase text-[var(--ink-muted)]">
              Accuracy
            </div>
            <div className="text-lg font-mono-code font-bold text-[var(--ink-primary)] mt-1">
              {accuracy}% ({correct}✓ / {wrong}✗)
            </div>
          </div>

          <div className="p-4 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)]">
            <div className="text-[11px] font-semibold uppercase text-[var(--ink-muted)]">
              Lost to Negative Marking
            </div>
            <div className="text-lg font-mono-code font-bold text-rose-600 mt-1">
              −{marksLostNeg} marks
            </div>
          </div>

          <div className="p-4 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)]">
            <div className="text-[11px] font-semibold uppercase text-[var(--ink-muted)]">
              Unattempted
            </div>
            <div className="text-lg font-mono-code font-bold text-[var(--ink-primary)] mt-1">
              {unanswered} Qs
            </div>
          </div>
        </div>

        {/* Guessing Expected-Value Insight Card */}
        <div className="p-4 rounded-lg bg-[var(--memo-bg)] border-l-4 border-[var(--memo-border)] text-xs leading-relaxed text-[var(--ink-primary)]">
          <strong>Negative-Marking & Guess-EV Coach:</strong> In{' '}
          {activeExam.mock.paper === 'prelims'
            ? 'Paper-I (+1 / −0.25), eliminating 1 option gives EV = +0.17 marks and eliminating 2 gives EV = +0.375 marks.'
            : 'Paper-II (+3 / −1), a blind 4-option guess has EV = 0.00, eliminating 1 option raises EV to +0.33, and eliminating 2 raises EV to +1.00.'}{' '}
          {wrong > 0
            ? `All ${wrong} missed questions have been automatically saved to your Mistake Notebook and their syllabus leaves flagged for quick revision.`
            : 'Zero negative marks lost — outstanding precision!'}
        </div>

        {/* Full Answer Review */}
        <div className="space-y-3">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              Detailed Solutions & Section Links
            </h2>
            <div className="flex items-center gap-1.5">
              {(['all', 'wrong', 'unanswered', 'correct'] as const).map((f) => (
                <button
                  key={f}
                  type="button"
                  onClick={() => setReviewFilter(f)}
                  className={`px-3 py-1 rounded-xl text-xs font-semibold capitalize cursor-pointer ${
                    reviewFilter === f
                      ? 'bg-[var(--ink-primary)] text-[var(--bg-canvas)]'
                      : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                  }`}
                >
                  {f}
                </button>
              ))}
            </div>
          </div>

          {visibleReview.map((q) => {
            const picked = activeExam.answers[q.id];
            const ok = picked ? isOptionCorrect(picked, q.answer) : false;
            return (
              <div
                key={q.id}
                className="p-4 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] space-y-2.5 text-sm"
              >
                <div className="flex items-center justify-between gap-2 flex-wrap">
                  <div className="flex items-center gap-2">
                    <span className="font-mono-code font-bold text-xs px-2 py-0.5 rounded bg-[var(--bg-subtle)]">
                      Q{q.number}
                    </span>
                    <span className="text-xs text-[var(--ink-muted)]">{q.sectionTitle}</span>
                    <span className="text-[11px] font-mono-code text-[var(--ink-muted)]">
                      ({activeExam.qTimeSec[q.id] || 0}s)
                    </span>
                  </div>
                  {!picked ? (
                    <span className="text-xs font-semibold text-[var(--ink-muted)]">Skipped (0)</span>
                  ) : ok ? (
                    <span className="text-xs font-bold text-emerald-600 flex items-center gap-1">
                      <CheckCircle2 className="w-4 h-4" /> Correct (+{activeExam.mock.right})
                    </span>
                  ) : (
                    <span className="text-xs font-bold text-rose-600 flex items-center gap-1">
                      <XCircle className="w-4 h-4" /> Picked {picked} · Key {q.answer} (−{activeExam.mock.wrong})
                    </span>
                  )}
                </div>

                <div className="font-medium text-[var(--ink-primary)]">
                  <RichMarkdown text={q.stem} />
                </div>

                <div className="p-3 rounded-xl bg-[var(--bg-subtle)]/70 text-xs leading-relaxed space-y-1.5">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <span className="font-bold text-[#2E6A3E]">
                      Answer: {q.answer} {q.answerText ? `— ${q.answerText}` : ''}
                    </span>
                    {q.leafId && (
                      <button
                        type="button"
                        onClick={() => {
                          setActiveExam(null);
                          navigateToLeaf(q.leafId!, { subTab: 'notes' });
                        }}
                        className="font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 cursor-pointer"
                      >
                        <BookOpen className="w-3.5 h-3.5" /> Revise Section
                      </button>
                    )}
                  </div>
                  <RichMarkdown text={q.explanation} className="text-[var(--ink-secondary)]" />
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  // ==================== MOCK ARENA LOBBY ====================
  const allUnits = manifest
    ? [
        ...manifest.books.prelims.parts.flatMap((p) => p.chapters),
        ...manifest.books.mains.parts.flatMap((p) => p.chapters),
      ]
    : [];

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-8">
      {/* Header */}
      <div className="pb-5 border-b border-[var(--border-subtle)]">
        <div className="text-[11px] font-mono-code uppercase tracking-wider text-[var(--ink-muted)]">
          ICAR 2026 Computer-Based Test Practice
        </div>
        <h1 className="font-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)] mt-1">
          Mock Tests & Timed Practice
        </h1>
        <p className="text-sm text-[var(--ink-secondary)] mt-1.5 max-w-2xl leading-relaxed">
          Full exam timer, section navigation, question status palette, official negative marking
          (<strong className="font-mono-code">+1/−0.25</strong> Paper-I ·{' '}
          <strong className="font-mono-code">+3/−1</strong> Paper-II), and complete answer review.
        </p>
      </div>

      {/* Full-Length Verified CBT Papers */}
      <section className="space-y-3">
        <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)] flex items-center gap-2">
          <ClipboardCheck className="w-5 h-5 text-[#2E6A3E]" /> Full-Length Practice Papers ({mocks.length})
        </h2>
        {loading ? (
          <p className="text-sm text-[var(--ink-muted)]">Loading mock tests…</p>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {mocks.map((mk) => {
              const best = state.mockAttempts
                .filter((a) => a.mockId === mk.id)
                .sort((a, b) => b.score - a.score)[0];
              return (
                <div
                  key={mk.id}
                  className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 flex flex-col justify-between gap-4 hover:border-[var(--border-strong)] transition-colors"
                >
                  <div className="space-y-2">
                    <div className="flex items-center justify-between gap-2">
                      <span
                        className={`text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full ${
                          mk.paper === 'prelims'
                            ? 'bg-[#E8EAF7] text-[#3A4A9C]'
                            : 'bg-[#E8F1EA] text-[#2E6A3E]'
                        }`}
                      >
                        {mk.paper === 'prelims' ? 'Paper-I Prelims' : 'Paper-II Mains'}
                      </span>
                      <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[var(--bg-subtle)] text-[var(--ink-secondary)]">
                        {mk.badge}
                      </span>
                    </div>
                    <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)]">
                      {mk.title}
                    </h3>
                    <p className="text-xs text-[var(--ink-muted)] leading-relaxed">{mk.subtitle}</p>
                    <div className="flex items-center gap-3 text-xs font-mono-code text-[var(--ink-secondary)] pt-1">
                      <span>{mk.questionsCount} Qs</span>
                      <span>·</span>
                      <span>{mk.minutes} min</span>
                      <span>·</span>
                      <span>+{mk.right}/−{mk.wrong}</span>
                    </div>
                  </div>

                  <div className="space-y-2 pt-2 border-t border-[var(--border-subtle)]">
                    {best && (
                      <div className="text-[11px] font-semibold text-emerald-700 dark:text-emerald-400">
                        Best Score: {best.score}/{best.maxMarks} ({best.correct}✓ · {best.wrong}✗)
                      </div>
                    )}
                    <button
                      type="button"
                      onClick={() => startMock(mk)}
                      className="w-full py-2.5 rounded-xl bg-[#A02E4E] hover:opacity-90 text-white text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer"
                    >
                      <Play className="w-3.5 h-3.5 fill-current" /> Start CBT Exam
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </section>

      {/* Custom Unit CBT Drill + Fresh Practice Generator + Mistake Review */}
      <section className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="lg:col-span-2 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-4">
          <div>
            <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)]">
              Chapter-Wise Timed Practice
            </h3>
            <p className="text-xs text-[var(--ink-secondary)] mt-0.5">
              Pick any of the 24 syllabus chapters for an instant timed practice set from the book,
              or generate fresh chapter-based questions with the Study Assistant.
            </p>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
            <div className="sm:col-span-2">
              <label className="block text-[11px] font-semibold uppercase text-[var(--ink-muted)] mb-1">
                Syllabus Chapter
              </label>
              <select
                value={drillUnit}
                onChange={(e) => setDrillUnit(e.target.value)}
                className="w-full px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-sm text-[var(--ink-primary)]"
              >
                {allUnits.map((u) => (
                  <option key={u.unitId} value={u.unitId}>
                    {u.unitId} · {u.title} ({u.stats.practiceMcqs + u.stats.pyqs} Qs)
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-[11px] font-semibold uppercase text-[var(--ink-muted)] mb-1">
                Questions
              </label>
              <select
                value={drillCount}
                onChange={(e) => setDrillCount(Number(e.target.value))}
                className="w-full px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-sm text-[var(--ink-primary)]"
              >
                <option value={10}>10 Questions</option>
                <option value={15}>15 Questions</option>
                <option value={25}>25 Questions</option>
              </select>
            </div>
          </div>
          {aiMockErr && <p className="text-xs text-rose-600">{aiMockErr}</p>}
          <div className="flex flex-wrap gap-2.5">
            <button
              type="button"
              disabled={buildingDrill}
              onClick={() => startUnitDrill('book')}
              className="px-4 py-2 rounded-md bg-[#2E6A3E] text-white text-xs font-semibold flex items-center gap-1.5 hover:opacity-90 cursor-pointer disabled:opacity-60"
            >
              <Play className="w-3.5 h-3.5" /> Start Chapter Practice
            </button>
            <button
              type="button"
              disabled={buildingDrill}
              onClick={() => startUnitDrill('ai')}
              className="px-4 py-2 rounded-md border border-[var(--border-strong)] bg-[var(--bg-subtle)] hover:bg-[var(--bg-canvas)] text-[var(--ink-primary)] text-xs font-semibold flex items-center gap-1.5 cursor-pointer disabled:opacity-60"
            >
              <PenTool className="w-3.5 h-3.5 text-[#2E6A3E]" />
              {buildingDrill ? 'Creating Practice Set…' : 'Create Fresh Chapter Quiz'}
            </button>
          </div>
        </div>

        {/* Mistake Review Card */}
        <div className="rounded-lg border border-rose-500/30 bg-rose-500/5 p-5 flex flex-col justify-between gap-3">
          <div>
            <div className="text-[11px] font-semibold uppercase tracking-wider text-rose-700 dark:text-rose-400">
              Mistake Notebook
            </div>
            <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)] mt-1">
              {state.mistakes.length} Past Mistakes to Review
            </h3>
            <p className="text-xs text-[var(--ink-secondary)] mt-1 leading-relaxed">
              Every wrong answer from Chapter Practice or Mock Tests is saved here automatically so
              you can retest them until you get them right.
            </p>
          </div>
          <button
            type="button"
            disabled={state.mistakes.length === 0}
            onClick={startMistakeDrill}
            className="w-full py-2.5 rounded-md bg-rose-700 hover:bg-rose-800 text-white text-xs font-semibold flex items-center justify-center gap-1.5 disabled:opacity-40 cursor-pointer"
          >
            <RotateCcw className="w-3.5 h-3.5" /> Retest My Mistakes
          </button>
        </div>
      </section>

      {/* Attempt History */}
      {state.mockAttempts.length > 0 && (
        <section className="space-y-3">
          <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)] flex items-center gap-2">
            <TrendingUp className="w-5 h-5 text-[#2E6A3E]" /> Recent Test History
          </h2>
          <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="bg-[var(--bg-subtle)]/70 border-b border-[var(--border-subtle)] text-[var(--ink-muted)] uppercase">
                  <th className="py-2.5 px-4">Test</th>
                  <th className="py-2.5 px-3">Date</th>
                  <th className="py-2.5 px-3">Score</th>
                  <th className="py-2.5 px-3">Right / Wrong / Blank</th>
                  <th className="py-2.5 px-3">Neg Marks Lost</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--border-subtle)]">
                {state.mockAttempts.map((att) => (
                  <tr key={att.id}>
                    <td className="py-2.5 px-4 font-semibold text-[var(--ink-primary)]">{att.title}</td>
                    <td className="py-2.5 px-3 text-[var(--ink-muted)]">
                      {new Date(att.completedAt).toLocaleDateString()}
                    </td>
                    <td className="py-2.5 px-3 font-mono-code font-bold text-[#2E6A3E]">
                      {att.score} / {att.maxMarks}
                    </td>
                    <td className="py-2.5 px-3 font-mono-code">
                      {att.correct}✓ · {att.wrong}✗ · {att.unanswered}–
                    </td>
                    <td className="py-2.5 px-3 font-mono-code text-rose-600">
                      −{att.guessStats.marksLostToNeg}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}
    </div>
  );
}
