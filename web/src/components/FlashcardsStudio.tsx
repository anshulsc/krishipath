import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  ArrowLeft,
  BookOpen,
  Brain,
  CheckCircle2,
  Image as ImageIcon,
  Landmark,
  Languages,
  Layers,
  RotateCcw,
  Sigma,
  Zap,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { loadFlashcards } from '../lib/data';
import { formatNextInterval, isCardDue, type ReviewRating } from '../lib/fsrs';
import { RichMarkdown } from '../lib/renderRichText';
import type { FlashcardItem, FlashcardsPayload } from '../types';

const DECK_ICONS: Record<string, React.ReactNode> = {
  zap: <Zap className="w-5 h-5" />,
  alert: <AlertTriangle className="w-5 h-5" />,
  brain: <Brain className="w-5 h-5" />,
  languages: <Languages className="w-5 h-5" />,
  sigma: <Sigma className="w-5 h-5" />,
  landmark: <Landmark className="w-5 h-5" />,
  image: <ImageIcon className="w-5 h-5" />,
};

export function FlashcardsStudio() {
  const { manifest, state, recordFlashcardReview, navigateToLeaf, triggerAiChat } = useApp();
  const [payload, setPayload] = useState<FlashcardsPayload | null>(null);
  const [activeDeckId, setActiveDeckId] = useState<string | null>(null);
  const [unitFilter, setUnitFilter] = useState<string>('all');
  const [flipped, setFlipped] = useState(false);
  const [sessionIdx, setSessionIdx] = useState(0);
  const [reviewedInSession, setReviewedInSession] = useState(0);

  useEffect(() => {
    loadFlashcards().then(setPayload).catch(console.error);
  }, []);

  // Merge built-in cards + custom cards + dynamic Mistake Notebook deck!
  const allCards: FlashcardItem[] = useMemo(() => {
    const base = payload?.cards || [];
    const mistakeCards: FlashcardItem[] = state.mistakes.map((q) => ({
      id: `mistake-${q.id}`,
      deck: 'mistakes',
      unitId: q.unitId || 'GEN',
      bookId: q.bookId || 'mains',
      leafId: q.leafId || '',
      sectionNum: q.chapterTitle || q.unitId || 'Mistake',
      front: `${q.stem}\n\n${q.options.map((o) => `**${o.label}.** ${o.text}`).join('  \n')}`,
      frontImage: q.stemFigure?.url,
      back: `**Answer: ${q.answer}**${q.answerText ? ` — ${q.answerText}` : ''}\n\n${q.explanation}`,
      tag: 'Mistake Notebook',
    }));
    return [...state.customCards, ...mistakeCards, ...base];
  }, [payload, state.customCards, state.mistakes]);

  const hasOwnDeck = state.customCards.some((c) => c.deck === 'my-cards');
  const decks = useMemo(() => {
    const builtIn = payload?.decks || [];
    return [
      {
        id: 'mistakes',
        title: 'Mistake Notebook Deck',
        subtitle: 'Auto-captured wrong answers from Practice Labs & CBT Mocks',
        accent: 'food',
        icon: 'alert',
      },
      ...(hasOwnDeck
        ? [{ id: 'my-cards', title: 'My Cards', subtitle: 'Cards made for you by the Study Assistant', accent: 'plant', icon: 'brain' }]
        : []),
      ...builtIn,
    ];
  }, [payload, hasOwnDeck]);

  const activeQueue = useMemo(() => {
    if (!activeDeckId) return [];
    const inDeck = allCards.filter(
      (c) => c.deck === activeDeckId && (unitFilter === 'all' || c.unitId === unitFilter)
    );
    // Prioritize due cards first, then upcoming
    const due = inDeck.filter((c) => isCardDue(state.fsrs[c.id]));
    return due.length > 0 ? due : inDeck;
  }, [allCards, activeDeckId, unitFilter, state.fsrs]);

  const currentCard = activeQueue[sessionIdx % Math.max(1, activeQueue.length)] || null;

  const handleRate = (rating: ReviewRating) => {
    if (!currentCard) return;
    recordFlashcardReview(currentCard.id, rating);
    setFlipped(false);
    setReviewedInSession((n) => n + 1);
    setSessionIdx((i) => i + 1);
  };

  // Keyboard shortcuts during review
  useEffect(() => {
    if (!activeDeckId || !currentCard) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      if (e.code === 'Space') {
        e.preventDefault();
        setFlipped((f) => !f);
      } else if (flipped && ['1', '2', '3', '4'].includes(e.key)) {
        handleRate(Number(e.key) as ReviewRating);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [activeDeckId, currentCard, flipped]);

  if (!payload) {
    return (
      <div className="p-12 text-center text-sm text-[var(--ink-muted)]">
        Loading revision flashcards…
      </div>
    );
  }

  // ==================== ACTIVE REVIEW SESSION ====================
  if (activeDeckId) {
    const deckMeta = decks.find((d) => d.id === activeDeckId);
    const totalDue = allCards.filter(
      (c) =>
        c.deck === activeDeckId &&
        (unitFilter === 'all' || c.unitId === unitFilter) &&
        isCardDue(state.fsrs[c.id])
    ).length;

    return (
      <div className="max-w-3xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-5">
        <div className="flex items-center justify-between gap-2 flex-wrap">
          <button
            type="button"
            onClick={() => {
              setActiveDeckId(null);
              setFlipped(false);
              setSessionIdx(0);
            }}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] text-xs font-semibold text-[var(--ink-primary)] cursor-pointer"
          >
            <ArrowLeft className="w-4 h-4" /> All Decks
          </button>
          <div className="text-center">
            <div className="font-editorial font-bold text-lg text-[var(--ink-primary)]">
              {deckMeta?.title}
            </div>
            <div className="text-[11px] font-mono-code text-[var(--ink-muted)]">
              {totalDue} due · {reviewedInSession} reviewed this session
            </div>
          </div>
          <div className="text-[11px] text-[var(--ink-muted)] hidden sm:block">
            Keys: <kbd className="px-1 rounded bg-[var(--bg-subtle)]">Space</kbd> flip ·{' '}
            <kbd className="px-1 rounded bg-[var(--bg-subtle)]">1–4</kbd> rate
          </div>
        </div>

        {!currentCard ? (
          <div className="p-12 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-center space-y-3">
            <CheckCircle2 className="w-10 h-10 text-emerald-600 mx-auto" />
            <h3 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              All Caught Up
            </h3>
            <p className="text-sm text-[var(--ink-muted)]">
              No cards left in this filter. Pick another deck or broaden the chapter filter.
            </p>
          </div>
        ) : (
          <div className="rounded-lg border border-[var(--border-strong)] bg-[var(--bg-surface)] overflow-hidden">
            {/* Card top metadata */}
            <div className="px-5 py-3 bg-[var(--bg-subtle)]/60 border-b border-[var(--border-subtle)] flex items-center justify-between text-xs">
              <div className="flex items-center gap-2">
                <span className="font-mono-code font-bold text-[#2E6A3E]">
                  {currentCard.sectionNum || currentCard.unitId}
                </span>
                <span className="px-2 py-0.5 rounded-full bg-[var(--bg-surface)] text-[var(--ink-secondary)] font-semibold text-[11px]">
                  {currentCard.tag}
                </span>
              </div>
              <div className="flex items-center gap-2">
                {currentCard.leafId && (
                  <button
                    type="button"
                    onClick={() => navigateToLeaf(currentCard.leafId, { subTab: 'notes' })}
                    className="text-[11px] font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 cursor-pointer"
                  >
                    <BookOpen className="w-3.5 h-3.5" /> Source Leaf
                  </button>
                )}
                <button
                  type="button"
                  onClick={() =>
                    triggerAiChat(
                      `Give me a quick memory hook or intuition for this flashcard:\nFront: ${currentCard.front}\nBack: ${currentCard.back}`,
                      { mode: 'book' }
                    )
                  }
                  className="text-[11px] font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 cursor-pointer"
                >
                  <Brain className="w-3.5 h-3.5" /> Memory Tip
                </button>
              </div>
            </div>

            {/* Front */}
            <div className="p-6 sm:p-8 min-h-[220px] flex flex-col justify-center space-y-4">
              {currentCard.frontImage && (
                <div className="bg-white p-3 rounded-xl border border-[var(--border-subtle)] flex justify-center">
                  <img
                    src={currentCard.frontImage}
                    alt="Flashcard visual"
                    className="max-h-72 object-contain"
                  />
                </div>
              )}
              <div className="font-editorial text-lg sm:text-xl font-semibold text-[var(--ink-primary)] leading-relaxed">
                <RichMarkdown text={currentCard.front} />
              </div>
            </div>

            {/* Answer Reveal or FSRS Rating Bar */}
            {!flipped ? (
              <div className="p-5 border-t border-[var(--border-subtle)] bg-[var(--bg-subtle)]/35">
                <button
                  type="button"
                  onClick={() => setFlipped(true)}
                  className="w-full py-3 rounded-md bg-[#2E6A3E] hover:opacity-90 text-white font-semibold text-sm cursor-pointer"
                >
                  Reveal Answer (Space)
                </button>
              </div>
            ) : (
              <div className="border-t-2 border-dashed border-[var(--border-strong)] bg-[var(--bg-subtle)]/45 p-6 sm:p-8 space-y-6">
                <div className="text-sm sm:text-base leading-relaxed text-[var(--ink-primary)]">
                  <RichMarkdown text={currentCard.back} />
                </div>

                <div className="grid grid-cols-4 gap-2 pt-2">
                  {(
                    [
                      { r: 1, label: 'Again', cls: 'bg-rose-600 text-white' },
                      { r: 2, label: 'Hard', cls: 'bg-amber-600 text-white' },
                      { r: 3, label: 'Good', cls: 'bg-[#2E6A3E] text-white' },
                      { r: 4, label: 'Easy', cls: 'bg-[#2C5880] text-white' },
                    ] as const
                  ).map((btn) => (
                    <button
                      key={btn.r}
                      type="button"
                      onClick={() => handleRate(btn.r)}
                      className={`py-2.5 px-2 rounded-xl font-bold text-xs flex flex-col items-center gap-0.5 hover:opacity-90 cursor-pointer ${btn.cls}`}
                    >
                      <span>{btn.label}</span>
                      <span className="text-[10px] font-mono-code opacity-85">
                        {formatNextInterval(state.fsrs[currentCard.id], btn.r)}
                      </span>
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    );
  }

  // ==================== DECK BROWSER ====================
  const allUnits = manifest
    ? [
        ...manifest.books.prelims.parts.flatMap((p) => p.chapters),
        ...manifest.books.mains.parts.flatMap((p) => p.chapters),
      ]
    : [];

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-6">
      <div className="flex items-start justify-between gap-4 flex-wrap pb-5 border-b border-[var(--border-subtle)]">
        <div>
          <div className="text-[11px] font-mono-code uppercase tracking-wider text-[var(--ink-muted)]">
            Spaced Repetition Review
          </div>
          <h1 className="font-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)] mt-0.5">
            Flashcards & Active Recall
          </h1>
          <p className="text-sm text-[var(--ink-secondary)] mt-1">
            <strong>{allCards.length} study cards</strong> compiled from all 24 chapters, exam
            cautions, bilingual glossary, scientific names, 304 diagrams, and your Mistake Notebook.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <label className="text-xs font-semibold text-[var(--ink-muted)]">Filter by Chapter:</label>
          <select
            value={unitFilter}
            onChange={(e) => setUnitFilter(e.target.value)}
            className="px-3 py-1.5 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-strong)] text-xs font-semibold text-[var(--ink-primary)]"
          >
            <option value="all">All 24 Chapters</option>
            {allUnits.map((u) => (
              <option key={u.unitId} value={u.unitId}>
                {u.unitId} · {u.title}
              </option>
            ))}
          </select>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {decks.map((d) => {
          const cards = allCards.filter(
            (c) => c.deck === d.id && (unitFilter === 'all' || c.unitId === unitFilter)
          );
          const due = cards.filter((c) => isCardDue(state.fsrs[c.id])).length;
          const mastered = cards.filter((c) => (state.fsrs[c.id]?.interval || 0) >= 7).length;
          const pal = manifest?.palette[d.accent] || { dark: '2E6A3E', tint: 'E8F1EA' };

          return (
            <button
              key={d.id}
              type="button"
              disabled={cards.length === 0}
              onClick={() => {
                setActiveDeckId(d.id);
                setSessionIdx(0);
                setFlipped(false);
                setReviewedInSession(0);
              }}
              className="text-left rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 flex flex-col justify-between gap-4 hover:border-[var(--border-strong)] transition-colors cursor-pointer disabled:opacity-45 disabled:cursor-not-allowed"
            >
              <div className="space-y-2.5">
                <div className="flex items-center justify-between">
                  <div
                    className="w-10 h-10 rounded-xl flex items-center justify-center"
                    style={{
                      backgroundColor: `#${pal.tint}`,
                      color: `#${pal.dark}`,
                    }}
                  >
                    {DECK_ICONS[d.icon] || <Layers className="w-5 h-5" />}
                  </div>
                  <span
                    className="text-xs font-mono-code font-bold px-2.5 py-0.5 rounded-full"
                    style={{
                      backgroundColor: due > 0 ? `#${pal.dark}` : 'var(--bg-subtle)',
                      color: due > 0 ? '#fff' : 'var(--ink-muted)',
                    }}
                  >
                    {due} due
                  </span>
                </div>
                <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)] leading-snug">
                  {d.title}
                </h3>
                <p className="text-xs text-[var(--ink-muted)] leading-relaxed">{d.subtitle}</p>
              </div>

              <div className="space-y-1.5 pt-2 border-t border-[var(--border-subtle)]">
                <div className="flex items-center justify-between text-[11px] font-mono-code text-[var(--ink-muted)]">
                  <span>{cards.length} cards</span>
                  <span>{mastered} solid</span>
                </div>
                <div className="h-1.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
                  <div
                    className="h-full rounded-full"
                    style={{
                      width: `${(mastered / Math.max(1, cards.length)) * 100}%`,
                      backgroundColor: `#${pal.dark}`,
                    }}
                  />
                </div>
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}
