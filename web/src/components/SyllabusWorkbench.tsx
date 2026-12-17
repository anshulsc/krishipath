import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  AlertCircle,
  BookmarkPlus,
  BookOpen,
  Check,
  CheckCircle2,
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  Circle,
  Download,
  Eye,
  EyeOff,
  Flag,
  Globe,
  Highlighter,
  ListTree,
  Menu,
  Mic,
  Pencil,
  Pin,
  Plus,
  Search,
  SlidersHorizontal,
  MessageSquare,
  StickyNote,
  Trash2,
  X,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { loadChapter } from '../lib/data';
import { generateGroundedMcqs } from '../lib/gemini';
import { renderInline, RichMarkdown } from '../lib/renderRichText';
import type { Block, ChapterData, LeafData, LeafStatus, QuestionItem } from '../types';
import { BlockRenderer } from './BlockRenderer';
import { ChapterPdfModal } from './ChapterPdfModal';
import { QuestionCard } from './QuestionCard';

type SubTab = 'notes' | 'overview' | 'facts' | 'visuals' | 'revision' | 'practice' | 'sources';

export function SyllabusWorkbench() {
  const {
    manifest,
    state,
    selectedBook,
    selectedUnitId,
    selectedLeafId,
    chapterSubTab,
    setChapterSubTab,
    openFigureModal,
    setOpenFigureModal,
    navigateToLeaf,
    navigateToChapter,
    setActiveContext,
    updateSettings,
    setLeafStatus,
    recordPracticeAnswer,
    addCustomCard,
    addHighlight,
    removeHighlight,
    addSavedNote,
    updateSavedNote,
    removeSavedNote,
    removePinnedUpdate,
    triggerAiChat,
    triggerAiVoice,
    setSettingsModalOpen,
  } = useApp();

  const [railBook, setRailBook] = useState<'prelims' | 'mains'>(selectedBook);
  const [railQuery, setRailQuery] = useState('');
  const [railOpenMobile, setRailOpenMobile] = useState(false);
  const [focusMode, setFocusMode] = useState(false);
  const [displayMenuOpen, setDisplayMenuOpen] = useState(false);
  const [pdfModalOpen, setPdfModalOpen] = useState(false);
  const [expandedUnits, setExpandedUnits] = useState<Record<string, boolean>>({
    [selectedUnitId]: true,
  });

  const [chapter, setChapter] = useState<ChapterData | null>(null);
  const [loading, setLoading] = useState(true);

  const [lightboxFig, setLightboxFig] = useState<Extract<Block, { type: 'figure' }> | null>(null);
  const [pictureQuizMode, setPictureQuizMode] = useState(false);
  const [revealedPics, setRevealedPics] = useState<Record<string, boolean>>({});
  const [blurRecall, setBlurRecall] = useState(false);
  const [highlightFacts, setHighlightFacts] = useState<boolean>(() => {
    const stored = localStorage.getItem('krishipath_highlights');
    return stored === null ? true : stored === 'true';
  });
  const [pointersMode, setPointersMode] = useState<boolean>(() => {
    const stored = localStorage.getItem('krishipath_pointers_mode');
    return stored === null ? true : stored === 'true';
  });
  const [showAllLessonPractice, setShowAllLessonPractice] = useState(false);

  const [practiceFilter, setPracticeFilter] = useState<'all' | 'practice' | 'pyq' | 'unattempted'>('all');
  const [aiExtraMcqs, setAiExtraMcqs] = useState<QuestionItem[]>([]);
  const [generatingMcqs, setGeneratingMcqs] = useState(false);
  const [mcqGenError, setMcqGenError] = useState('');

  const [selectionBar, setSelectionBar] = useState<{ text: string; x: number; y: number } | null>(null);
  const [noteDraft, setNoteDraft] = useState<{ quote: string; note: string } | null>(null);
  const [editingSavedId, setEditingSavedId] = useState<string | null>(null);
  const [editSavedDraft, setEditSavedDraft] = useState<{ question: string; answer: string }>({
    question: '',
    answer: '',
  });
  const [quickNoteOpen, setQuickNoteOpen] = useState(false);
  const [quickNoteDraft, setQuickNoteDraft] = useState({ question: '', answer: '' });
  const [readProgress, setReadProgress] = useState(0);
  const readerRef = useRef<HTMLDivElement>(null);

  const subTab = (chapterSubTab as SubTab) || 'notes';

  useEffect(() => {
    setReadProgress(0);
    setShowAllLessonPractice(false);
    readerRef.current?.scrollTo({ top: 0 });
  }, [selectedLeafId, selectedUnitId, subTab]);

  useEffect(() => {
    localStorage.setItem('krishipath_highlights', String(highlightFacts));
  }, [highlightFacts]);

  useEffect(() => {
    localStorage.setItem('krishipath_pointers_mode', String(pointersMode));
  }, [pointersMode]);

  useEffect(() => {
    setRailBook(selectedBook);
    setExpandedUnits((prev) => ({ ...prev, [selectedUnitId]: true }));
  }, [selectedBook, selectedUnitId]);

  useEffect(() => {
    let alive = true;
    setLoading(true);
    setAiExtraMcqs([]);
    setMcqGenError('');
    loadChapter(selectedUnitId)
      .then((data) => {
        if (!alive) return;
        setChapter(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error(err);
        if (alive) setLoading(false);
      });
    return () => {
      alive = false;
    };
  }, [selectedUnitId]);

  useEffect(() => {
    if (openFigureModal && chapter && openFigureModal.unitId === chapter.unitId) {
      const fig = chapter.figures.find((f) => f.figNum === openFigureModal.figNum);
      if (fig) setLightboxFig(fig);
      setOpenFigureModal(null);
    }
  }, [openFigureModal, chapter, setOpenFigureModal]);

  const flatLeaves: LeafData[] = useMemo(
    () => (chapter ? chapter.topics.flatMap((t) => t.leaves) : []),
    [chapter]
  );

  const activeLeafIdx = useMemo(() => {
    const idx = flatLeaves.findIndex((l) => l.id === selectedLeafId);
    return idx >= 0 ? idx : 0;
  }, [flatLeaves, selectedLeafId]);

  const activeLeaf = flatLeaves[activeLeafIdx] || null;
  const masteredInChapter = flatLeaves.filter((lf) => state.leafStatus[lf.id] === 'mastered').length;
  const flaggedInChapter = flatLeaves.filter((lf) => state.leafStatus[lf.id] === 'weak').length;
  const prevLeaf = activeLeafIdx > 0 ? flatLeaves[activeLeafIdx - 1] : null;
  const nextLeaf = activeLeafIdx < flatLeaves.length - 1 ? flatLeaves[activeLeafIdx + 1] : null;

  useEffect(() => {
    if (!chapter || !activeLeaf) return;
    const excerpt = activeLeaf.blocks
      .map((b) =>
        b.type === 'prose' || b.type === 'callout'
          ? b.content
          : b.type === 'table'
            ? b.rows.map((r) => r.join(' | ')).join('\n')
            : ''
      )
      .join('\n')
      .slice(0, 1800);
    setActiveContext({
      bookId: chapter.bookId,
      unitId: chapter.unitId,
      chapterTitle: chapter.title,
      leafId: activeLeaf.id,
      sectionNum: activeLeaf.sectionNum,
      leafTitle: activeLeaf.title,
      leafExcerpt: excerpt,
    });
  }, [chapter, activeLeaf, setActiveContext]);

  const handleReaderMouseUp = () => {
    const sel = window.getSelection();
    const txt = sel?.toString().trim() || '';
    if (txt.length >= 6 && txt.length <= 450 && sel && sel.rangeCount > 0) {
      const rect = sel.getRangeAt(0).getBoundingClientRect();
      setSelectionBar({
        text: txt,
        x: Math.min(window.innerWidth - 260, Math.max(16, rect.left + rect.width / 2 - 140)),
        y: Math.max(58, rect.top - 48),
      });
    } else {
      setSelectionBar(null);
    }
  };

  if (!manifest) {
    return (
      <div className="p-12 text-center text-sm text-[var(--ink-muted)]">
        Opening study book…
      </div>
    );
  }

  const { settings } = state;
  const currentBookManifest = manifest.books[railBook];
  const rq = railQuery.trim().toLowerCase();

  const getLeafDot = (status: LeafStatus | undefined) => {
    if (status === 'mastered') return <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0" />;
    if (status === 'weak') return <Flag className="w-3.5 h-3.5 text-rose-600 shrink-0" />;
    if (status === 'reading') return <Circle className="w-3.5 h-3.5 text-amber-600 fill-amber-500/30 shrink-0" />;
    return <Circle className="w-3.5 h-3.5 text-[var(--border-strong)] shrink-0" />;
  };

  const chapterPinnedUpdates = state.pinnedUpdates.filter(
    (p) => p.unitId === selectedUnitId || (activeLeaf && p.leafId === activeLeaf.id)
  );
  const leafPinnedUpdates = activeLeaf
    ? state.pinnedUpdates.filter((p) => p.leafId === activeLeaf.id)
    : [];
  const leafHighlights = activeLeaf
    ? state.highlights.filter((h) => h.leafId === activeLeaf.id)
    : [];
  const leafSavedNotes = activeLeaf
    ? state.savedNotes.filter((n) => n.leafId === activeLeaf.id)
    : [];
  const chapterSavedNotes = state.savedNotes.filter(
    (n) => n.unitId === selectedUnitId || (activeLeaf && n.leafId === activeLeaf.id)
  );

  const allChapterQuestions: QuestionItem[] = chapter
    ? [...aiExtraMcqs, ...chapter.pyqs, ...chapter.practiceMcqs]
    : [];

  const lessonPracticeQuestions: QuestionItem[] = useMemo(() => {
    if (!activeLeaf || !chapter) return [];
    const seen = new Set<string>();
    const out: QuestionItem[] = [];
    for (const q of [
      ...activeLeaf.exercises,
      ...chapter.pyqs.filter((p) => p.leafId === activeLeaf.id),
      ...chapter.practiceMcqs.filter((p) => p.leafId === activeLeaf.id),
    ]) {
      if (!seen.has(q.id)) {
        seen.add(q.id);
        out.push(q);
      }
    }
    return out;
  }, [activeLeaf, chapter]);

  const filteredQuestions = allChapterQuestions.filter((q) => {
    if (practiceFilter === 'practice') return q.kind === 'practice' || q.kind === 'ai';
    if (practiceFilter === 'pyq') return q.kind === 'pyq';
    if (practiceFilter === 'unattempted') return !state.practiceDone[q.id];
    return true;
  });

  const marksRight = chapter?.bookId === 'prelims' ? 1 : 3;
  const marksWrong = chapter?.bookId === 'prelims' ? 0.25 : 1;

  const chapterScoreStats = useMemo(() => {
    let attempted = 0;
    let correct = 0;
    let wrong = 0;
    for (const q of allChapterQuestions) {
      const done = state.practiceDone[q.id];
      if (done) {
        attempted++;
        if (done.correct) correct++;
        else wrong++;
      }
    }
    const net = Math.round((correct * marksRight - wrong * marksWrong) * 100) / 100;
    return { attempted, correct, wrong, net };
  }, [allChapterQuestions, state.practiceDone, marksRight, marksWrong]);

  const handleGenerateFreshMcqs = async () => {
    if (!chapter) return;
    if (!settings.geminiApiKey) {
      setSettingsModalOpen(true);
      return;
    }
    setGeneratingMcqs(true);
    setMcqGenError('');
    try {
      const srcText = activeLeaf
        ? activeLeaf.blocks.map((b) => ('content' in b ? b.content : '')).join('\n')
        : chapter.revisionCard.map((r) => `${r.focus}: ${r.recall} (${r.caution})`).join('\n');
      const qs = await generateGroundedMcqs({
        apiKey: settings.geminiApiKey,
        model: settings.chatModel,
        topicTitle: activeLeaf ? `${chapter.title} — ${activeLeaf.title}` : chapter.title,
        sourceText: srcText,
        count: 5,
        unitId: chapter.unitId,
        leafId: activeLeaf?.id,
        tokenSaver: settings.tokenSaver,
      });
      setAiExtraMcqs((prev) => [...qs, ...prev]);
    } catch (e) {
      setMcqGenError(e instanceof Error ? e.message : 'Failed to generate MCQs');
    } finally {
      setGeneratingMcqs(false);
    }
  };

  const accentDark = chapter ? `#${chapter.accent.dark}` : '#2E6A3E';
  const accentTint = chapter ? `#${chapter.accent.tint}` : '#E8F1EA';
  const fontSizeCls = `reader-size-${settings.fontSize}`;
  const fontFamilyCls = settings.fontFamily === 'serif' ? 'font-editorial' : 'font-sans-ui';

  // ==================== CLEAN BOOK TABLE-OF-CONTENTS SIDEBAR ====================
  const renderTableOfContents = () => (
    <div className="h-full flex flex-col bg-[var(--bg-subtle)]/55 border-r border-[var(--border-subtle)]">
      {/* Volume Switcher + Instant Search */}
      <div className="p-3 border-b border-[var(--border-subtle)] space-y-2.5">
        <div className="grid grid-cols-2 gap-1 p-1 rounded-xl bg-[var(--bg-subtle)]">
          <button
            type="button"
            onClick={() => setRailBook('prelims')}
            className={`py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
              railBook === 'prelims'
                ? 'bg-[var(--bg-surface)] text-[#3A4A9C] shadow-2xs'
                : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
            }`}
          >
            Paper-I Prelims
          </button>
          <button
            type="button"
            onClick={() => setRailBook('mains')}
            className={`py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
              railBook === 'mains'
                ? 'bg-[var(--bg-surface)] text-[#2E6A3E] shadow-2xs'
                : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
            }`}
          >
            Paper-II Mains
          </button>
        </div>

        <div className="relative">
          <Search className="w-3.5 h-3.5 text-[var(--ink-muted)] absolute left-2.5 top-2.5" />
          <input
            type="text"
            value={railQuery}
            onChange={(e) => setRailQuery(e.target.value)}
            placeholder="Find chapter or topic…"
            className="w-full pl-8 pr-2.5 py-1.5 rounded-lg bg-[var(--bg-subtle)]/75 text-xs text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] outline-none focus:ring-1 focus:ring-[#2E6A3E]"
          />
        </div>
      </div>

      {/* Chapters & Clean Plain-English Lesson List */}
      <div className="flex-1 overflow-y-auto p-2.5 space-y-4">
        {currentBookManifest.parts.map((part, pIdx) => (
          <div key={pIdx} className="space-y-1.5">
            {part.numeral && (
              <div className="px-2 pt-1 flex items-center gap-1.5">
                <span
                  className="w-2 h-2 rounded-full shrink-0"
                  style={{ backgroundColor: `#${part.accent.dark}` }}
                />
                <span className="text-[10.5px] font-bold uppercase tracking-wider text-[var(--ink-muted)] truncate">
                  Part {part.numeral} · {part.title}
                </span>
              </div>
            )}

            {part.chapters.map((ch) => {
              const allChLeaves = ch.topics.flatMap((t) => t.leaves);
              const matchedLeaves = rq
                ? allChLeaves.filter(
                    (l) =>
                      l.title.toLowerCase().includes(rq) ||
                      l.hindi.toLowerCase().includes(rq) ||
                      ch.title.toLowerCase().includes(rq)
                  )
                : allChLeaves;

              if (rq && matchedLeaves.length === 0) return null;

              const masteredCount = allChLeaves.filter(
                (l) => state.leafStatus[l.id] === 'mastered'
              ).length;
              const isExpanded = Boolean(rq || expandedUnits[ch.unitId]);
              const isCurrentCh = ch.unitId === selectedUnitId;

              return (
                <div
                  key={ch.unitId}
                  className={`rounded-xl transition-colors ${
                    isCurrentCh
                      ? 'bg-[var(--bg-subtle)]/80 border border-[var(--border-subtle)]'
                      : 'hover:bg-[var(--bg-subtle)]/40'
                  }`}
                >
                  <div className="flex items-center gap-1 px-2 py-2">
                    <button
                      type="button"
                      onClick={() =>
                        setExpandedUnits((prev) => ({ ...prev, [ch.unitId]: !prev[ch.unitId] }))
                      }
                      className="p-0.5 text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer"
                    >
                      {isExpanded ? (
                        <ChevronDown className="w-3.5 h-3.5" />
                      ) : (
                        <ChevronRight className="w-3.5 h-3.5" />
                      )}
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        navigateToChapter(ch.unitId, 'notes');
                        setExpandedUnits((prev) => ({ ...prev, [ch.unitId]: true }));
                        setRailOpenMobile(false);
                      }}
                      className="flex-1 text-left min-w-0 cursor-pointer"
                    >
                      <div className="flex items-center justify-between gap-2">
                        <span className="text-[13px] font-semibold text-[var(--ink-primary)] truncate">
                          <span
                            className="font-mono-code text-xs font-bold mr-1.5"
                            style={{ color: `#${ch.accent.dark}` }}
                          >
                            {ch.number}.
                          </span>
                          {ch.title}
                        </span>
                        <span className="text-[10.5px] font-mono-code text-[var(--ink-muted)] shrink-0">
                          {masteredCount}/{allChLeaves.length}
                        </span>
                      </div>
                      <div className="mt-1.5 h-1 rounded-full bg-[var(--border-subtle)] overflow-hidden">
                        <div
                          className="h-full rounded-full"
                          style={{
                            width: `${(masteredCount / Math.max(1, allChLeaves.length)) * 100}%`,
                            backgroundColor: `#${ch.accent.dark}`,
                          }}
                        />
                      </div>
                    </button>
                  </div>

                  {isExpanded && (
                    <div className="px-2 pb-2 pt-0.5 space-y-0.5">
                      {matchedLeaves.map((lf) => {
                        const isSel = lf.id === selectedLeafId && subTab === 'notes';
                        return (
                          <button
                            key={lf.id}
                            type="button"
                            onClick={() => {
                              navigateToLeaf(lf.id, { subTab: 'notes' });
                              setRailOpenMobile(false);
                              readerRef.current?.scrollTo({ top: 0, behavior: 'smooth' });
                            }}
                            className={`w-full text-left px-2.5 py-1.5 rounded-lg flex items-start gap-2 text-[12px] leading-snug transition-colors cursor-pointer ${
                              isSel
                                ? 'bg-[var(--bg-surface)] font-semibold text-[var(--ink-primary)] shadow-2xs'
                                : 'text-[var(--ink-secondary)] hover:bg-[var(--bg-surface)]/70'
                            }`}
                          >
                            <span className="mt-0.5">{getLeafDot(state.leafStatus[lf.id])}</span>
                            <span className="flex-1 min-w-0">
                              <span className="font-mono-code text-[10.5px] text-[var(--ink-muted)] mr-1">
                                {lf.sectionNum}
                              </span>
                              <span className="line-clamp-2">{lf.title}</span>
                            </span>
                          </button>
                        );
                      })}
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        ))}
      </div>
    </div>
  );

  const chapterTabs: { id: SubTab; label: string }[] = [
    { id: 'notes', label: 'Lesson' },
    { id: 'overview', label: 'Chapter Index' },
    { id: 'facts', label: 'Key Facts' },
    { id: 'visuals', label: `Diagrams (${chapter?.stats.figures || 0})` },
    { id: 'revision', label: 'Quick Revision' },
    {
      id: 'practice',
      label: `Practice (${chapter ? chapter.stats.practiceMcqs + chapter.stats.pyqs : 0})`,
    },
    { id: 'sources', label: 'References' },
  ];

  return (
    <div
      className="flex h-[calc(100vh-3rem)] overflow-hidden relative bg-[var(--bg-canvas)]"
      style={{ ['--chapter-accent' as string]: accentDark }}
    >
      {/* Left Book Table of Contents Rail */}
      {!focusMode && (
        <aside className="hidden md:block w-[280px] xl:w-[300px] shrink-0 h-full overflow-hidden no-print">
          {renderTableOfContents()}
        </aside>
      )}

      {/* Mobile Contents Drawer */}
      {railOpenMobile && (
        <div
          className="fixed inset-0 z-40 bg-black/45 md:hidden flex"
          onClick={() => setRailOpenMobile(false)}
        >
          <div className="w-[84vw] max-w-[320px] h-full" onClick={(e) => e.stopPropagation()}>
            {renderTableOfContents()}
          </div>
        </div>
      )}

      {/* Center Book Desk & Single Minimal Strip */}
      <div className="flex-1 flex flex-col min-w-0 h-full overflow-hidden">
        {/* ONE Ultra-Clean Minimal Utility Strip (Zero Clutter!) */}
        <div className="shrink-0 h-11 px-3 sm:px-6 bg-[var(--bg-surface)]/90 border-b border-[var(--border-subtle)] flex items-center justify-between gap-2 no-print relative">
          {/* Left: Contents drawer button + Clean Section Switcher */}
          <div className="flex items-center gap-1 overflow-x-auto min-w-0">
            <button
              type="button"
              onClick={() => (focusMode ? setFocusMode(false) : setRailOpenMobile(true))}
              title="Toggle Chapter Contents"
              className="p-1.5 rounded-lg text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] cursor-pointer shrink-0 md:hidden"
            >
              <Menu className="w-4 h-4" />
            </button>
            {focusMode && (
              <button
                type="button"
                onClick={() => setFocusMode(false)}
                className="hidden md:flex items-center gap-1 px-2 py-1 rounded-lg text-xs font-semibold text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)] cursor-pointer shrink-0 mr-1"
              >
                <BookOpen className="w-3.5 h-3.5" /> Contents
              </button>
            )}

            {chapterTabs.map((t) => {
              const active = subTab === t.id;
              return (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => {
                    setChapterSubTab(t.id);
                    readerRef.current?.scrollTo({ top: 0, behavior: 'smooth' });
                  }}
                  style={active ? { color: accentDark } : undefined}
                  className={`relative px-2.5 py-2.5 text-xs shrink-0 transition-colors cursor-pointer ${
                    active
                      ? 'font-bold accent-readable'
                      : 'font-medium text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
                  }`}
                >
                  {t.label}
                  {active && (
                    <span
                      className="absolute bottom-0 left-2 right-2 h-0.5 rounded-full"
                      style={{ backgroundColor: accentDark }}
                    />
                  )}
                </button>
              );
            })}
          </div>

          {/* Right: Reading controls, PDF export, and display options */}
          <div className="flex items-center gap-1.5 shrink-0">
            {subTab === 'notes' && (
              <>
                <button
                  type="button"
                  onClick={() => setPointersMode((enabled) => !enabled)}
                  aria-pressed={pointersMode}
                  title={
                    pointersMode
                      ? 'Switch from bullet-point notes to continuous book paragraphs'
                      : 'Format the lesson as easy-to-scan bullet-point notes'
                  }
                  className={`flex items-center gap-1.5 px-2.5 py-1 rounded-lg border text-xs font-semibold cursor-pointer ${
                    pointersMode
                      ? 'border-[var(--worked-border)]/30 bg-[var(--worked-bg)] text-[var(--worked-ink)]'
                      : 'border-transparent text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)]'
                  }`}
                >
                  <ListTree className="w-3.5 h-3.5" />
                  <span className="hidden sm:inline">{pointersMode ? 'Notes' : 'Prose'}</span>
                </button>
                <button
                  type="button"
                  onClick={() => setHighlightFacts((enabled) => !enabled)}
                  aria-pressed={highlightFacts}
                  title={highlightFacts ? 'Hide color-coded highlights' : 'Show 5-color exam highlights'}
                  className={`flex items-center gap-1.5 px-2.5 py-1 rounded-lg border text-xs font-semibold cursor-pointer ${
                    highlightFacts
                      ? 'border-[var(--fact-border)]/25 bg-[var(--fact-bg)] text-[var(--fact-ink)]'
                      : 'border-transparent text-[var(--ink-secondary)] hover:bg-[var(--bg-subtle)]'
                  }`}
                >
                  <Highlighter className="w-3.5 h-3.5" />
                  <span className="hidden sm:inline">Highlights</span>
                </button>
              </>
            )}
            <button
              type="button"
              disabled={!chapter}
              onClick={() => setPdfModalOpen(true)}
              title="Download this complete chapter as a clean readable PDF book"
              style={{ color: accentDark }}
              className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-bold cursor-pointer disabled:opacity-40"
            >
              <Download className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">PDF</span>
            </button>

            <div className="relative">
              <button
                type="button"
                onClick={() => setDisplayMenuOpen((o) => !o)}
                title="Reading & display options (Theme, Font, Hindi, Focus Mode)"
                className="flex items-center gap-1 px-2.5 py-1 rounded-lg hover:bg-[var(--bg-subtle)] text-xs font-semibold text-[var(--ink-secondary)] cursor-pointer"
              >
                <SlidersHorizontal className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Aa</span>
              </button>

              {displayMenuOpen && (
                <>
                  <div
                    className="fixed inset-0 z-30"
                    onClick={() => setDisplayMenuOpen(false)}
                  />
                  <div className="absolute right-0 mt-2 w-64 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-strong)] shadow-xl p-4 z-40 space-y-3.5 text-xs">
                    {/* Theme */}
                    <div className="space-y-1.5">
                      <div className="text-[10.5px] font-bold uppercase tracking-wider text-[var(--ink-muted)]">
                        Paper Colour
                      </div>
                      <div className="grid grid-cols-3 gap-1.5">
                        {(
                          [
                            { id: 'paper', label: 'White', bg: '#FBFAF7', ink: '#1C1B18' },
                            { id: 'sepia', label: 'Warm Cream', bg: '#F4ECD8', ink: '#2B2318' },
                            { id: 'slate', label: 'Dark', bg: '#14181E', ink: '#ECEEEB' },
                          ] as const
                        ).map((t) => (
                          <button
                            key={t.id}
                            type="button"
                            onClick={() => updateSettings({ theme: t.id })}
                            style={{ backgroundColor: t.bg, color: t.ink }}
                            className={`py-1.5 rounded-lg border-2 font-semibold cursor-pointer ${
                              settings.theme === t.id
                                ? 'border-[#2E6A3E]'
                                : 'border-[var(--border-subtle)]'
                            }`}
                          >
                            {t.label}
                          </button>
                        ))}
                      </div>
                    </div>

                    {/* Font Size & Family */}
                    <div className="space-y-1.5">
                      <div className="text-[10.5px] font-bold uppercase tracking-wider text-[var(--ink-muted)]">
                        Text Size
                      </div>
                      <div className="grid grid-cols-4 gap-1">
                        {(['sm', 'md', 'lg', 'xl'] as const).map((sz) => (
                          <button
                            key={sz}
                            type="button"
                            onClick={() => updateSettings({ fontSize: sz })}
                            className={`py-1 rounded-lg font-semibold uppercase cursor-pointer ${
                              settings.fontSize === sz
                                ? 'bg-[#2E6A3E] text-white'
                                : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                            }`}
                          >
                            {sz}
                          </button>
                        ))}
                      </div>
                      <div className="pt-1 text-[10.5px] font-bold uppercase tracking-wider text-[var(--ink-muted)]">
                        Font Style
                      </div>
                      <div className="grid grid-cols-2 gap-1">
                        {(['serif', 'sans'] as const).map((f) => (
                          <button
                            key={f}
                            type="button"
                            onClick={() => updateSettings({ fontFamily: f })}
                            className={`py-1 rounded-lg font-semibold cursor-pointer ${
                              settings.fontFamily === f
                                ? 'bg-[var(--ink-primary)] text-[var(--bg-canvas)]'
                                : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                            }`}
                          >
                            {f === 'serif' ? 'Book Serif' : 'Clean Sans'}
                          </button>
                        ))}
                      </div>
                    </div>

                    {/* Hindi & Reading Mode */}
                    <div className="space-y-1.5 pt-1 border-t border-[var(--border-subtle)]">
                      <div className="flex items-center justify-between">
                        <span className="font-semibold text-[var(--ink-secondary)]">Hindi Terms</span>
                        <button
                          type="button"
                          onClick={() => {
                            const next =
                              settings.hindiMode === 'full'
                                ? 'hover'
                                : settings.hindiMode === 'hover'
                                  ? 'off'
                                  : 'full';
                            updateSettings({ hindiMode: next });
                          }}
                          className="px-2 py-0.5 rounded bg-[var(--bg-subtle)] font-bold text-[var(--ink-primary)] cursor-pointer"
                        >
                          {settings.hindiMode === 'full'
                            ? 'Shown'
                            : settings.hindiMode === 'hover'
                              ? 'Hover'
                              : 'Hidden'}
                        </button>
                      </div>

                      <div className="flex items-center justify-between">
                        <span className="font-semibold text-[var(--ink-secondary)]">View Mode</span>
                        <button
                          type="button"
                          onClick={() =>
                            updateSettings({
                              readingMode: settings.readingMode === 'leaf' ? 'scroll' : 'leaf',
                            })
                          }
                          className="px-2 py-0.5 rounded bg-[var(--bg-subtle)] font-bold text-[var(--ink-primary)] cursor-pointer"
                        >
                          {settings.readingMode === 'leaf' ? 'Single Lesson' : 'Full Chapter'}
                        </button>
                      </div>

                      <div className="flex items-center justify-between">
                        <span className="font-semibold text-[var(--ink-secondary)]">Source Notes</span>
                        <button
                          type="button"
                          onClick={() => updateSettings({ auditMode: !settings.auditMode })}
                          className="px-2 py-0.5 rounded bg-[var(--bg-subtle)] font-bold text-[var(--ink-primary)] cursor-pointer"
                        >
                          {settings.auditMode ? 'On' : 'Off'}
                        </button>
                      </div>

                      <div className="flex items-center justify-between">
                        <span className="font-semibold text-[var(--ink-secondary)]">Full-Screen Reading</span>
                        <button
                          type="button"
                          onClick={() => {
                            setFocusMode((f) => !f);
                            setDisplayMenuOpen(false);
                          }}
                          className="px-2 py-0.5 rounded bg-[var(--bg-subtle)] font-bold text-[var(--ink-primary)] cursor-pointer"
                        >
                          {focusMode ? 'Exit' : 'Enter'}
                        </button>
                      </div>
                    </div>
                  </div>
                </>
              )}
            </div>
          </div>
          <div
            className="absolute bottom-0 left-0 h-[2px] bg-[#1B4D3E] transition-all duration-150 pointer-events-none"
            style={{ width: `${readProgress}%` }}
          />
        </div>

        {/* Scrollable Book Desk */}
        <main
          ref={readerRef}
          onMouseUp={handleReaderMouseUp}
          onScroll={(e) => {
            const el = e.currentTarget;
            const max = el.scrollHeight - el.clientHeight;
            setReadProgress(max > 20 ? Math.min(100, Math.round((el.scrollTop / max) * 100)) : 0);
          }}
          className="flex-1 overflow-y-auto bg-[var(--bg-canvas)]"
        >
          {loading || !chapter ? (
            <div className="p-16 text-center text-sm text-[var(--ink-muted)]">
              Opening Chapter…
            </div>
          ) : (
            <div className="mx-auto max-w-[760px] min-h-full bg-[var(--bg-canvas)] px-5 sm:px-10 py-8 sm:py-10">
              {/* Subtle Running Book Header (Like a Real Printed Page!) */}
              <div className="flex items-center justify-between gap-2 pb-3.5 mb-7 border-b border-[var(--border-subtle)] text-[11.5px] font-sans-ui text-[var(--ink-muted)]">
                <div className="truncate">
                  <span className="font-bold accent-readable" style={{ color: accentDark }}>
                    Chapter {chapter.number}
                  </span>
                  <span className="mx-1.5">·</span>
                  <span className="text-[var(--ink-secondary)] font-medium">{chapter.title}</span>
                </div>
                <div className="shrink-0">
                  {subTab === 'notes' && activeLeaf
                    ? `about ${activeLeaf.estimatedMinutes} min`
                    : chapter.bookId === 'prelims'
                      ? 'Paper-I Prelims'
                      : `Paper-II · Part ${chapter.partNumeral}`}
                </div>
              </div>

              {/* ==================== TAB: STUDY BOOK (NOTES) ==================== */}
              {subTab === 'notes' && (
                <div className={`${fontFamilyCls} ${fontSizeCls}`}>
                  {settings.readingMode === 'leaf' && activeLeaf ? (
                    <article className="space-y-5">
                      {/* Lesson opener: the section number set large in the chapter's colour */}
                      <header className="pb-6 border-b border-[var(--border-subtle)]/80">
                        <div
                          aria-hidden="true"
                          className="lesson-hero-num accent-readable"
                          style={{ color: accentDark }}
                        >
                          {activeLeaf.sectionNum}
                        </div>
                        <h1 className="font-editorial text-[1.8rem] sm:text-[2.3rem] font-bold text-[var(--ink-primary)] leading-[1.18] tracking-tight">
                          <span className="sr-only">Section {activeLeaf.sectionNum}: </span>
                          {renderInline(activeLeaf.title)}
                        </h1>
                        <p className="mt-2 font-sans-ui text-sm text-[var(--ink-secondary)]">
                          {activeLeaf.topicTitle}
                          {activeLeaf.hindi && settings.hindiMode !== 'off' && (
                            <span className="font-hindi block mt-1 text-[0.94rem]">{activeLeaf.hindi}</span>
                          )}
                        </p>
                        {flatLeaves.length > 1 && (
                          <nav aria-label={`Lessons in chapter ${chapter.number}`} className="mt-5 font-sans-ui">
                            <ol className="lesson-track" style={{ ['--track' as string]: accentDark }}>
                              {flatLeaves.map((lf, i) => {
                                const status = state.leafStatus[lf.id];
                                const mark =
                                  status === 'mastered' ? ' (mastered)' : status === 'weak' ? ' (flagged)' : '';
                                return (
                                  <li key={lf.id}>
                                    <button
                                      type="button"
                                      onClick={() => navigateToLeaf(lf.id, { subTab: 'notes' })}
                                      aria-current={i === activeLeafIdx ? 'page' : undefined}
                                      aria-label={`${lf.sectionNum} ${lf.title}${mark}`}
                                      title={`${lf.sectionNum} ${lf.title}${mark}`}
                                      className={`lesson-tick${status === 'mastered' ? ' is-mastered' : ''}${
                                        status === 'weak' ? ' is-weak' : ''
                                      }`}
                                    />
                                  </li>
                                );
                              })}
                            </ol>
                            <p className="mt-2 text-xs text-[var(--ink-muted)]">
                              Lesson {activeLeafIdx + 1} of {flatLeaves.length}
                              {masteredInChapter > 0 && `, ${masteredInChapter} mastered`}
                              {flaggedInChapter > 0 && `, ${flaggedInChapter} flagged to revisit`}
                            </p>
                          </nav>
                        )}
                      </header>

                      {/* Pinned Live Web Updates on this Lesson */}
                      {leafPinnedUpdates.length > 0 && (
                        <div className="space-y-2.5 font-sans-ui">
                          {leafPinnedUpdates.map((pin) => (
                            <div
                              key={pin.id}
                              className="rounded-xl border border-[#2C5880]/30 bg-[#E6EEF6]/55 dark:bg-[#2C5880]/15 p-3.5 text-xs space-y-1"
                            >
                              <div className="flex items-center justify-between">
                                <span className="font-bold text-[#2C5880] flex items-center gap-1">
                                  <Pin className="w-3.5 h-3.5" /> Latest Web Update ({pin.verifiedDate})
                                </span>
                                <button
                                  type="button"
                                  onClick={() => removePinnedUpdate(pin.id)}
                                  className="text-[var(--ink-muted)] hover:text-rose-600 cursor-pointer"
                                >
                                  <Trash2 className="w-3.5 h-3.5" />
                                </button>
                              </div>
                              <div className="font-semibold text-sm text-[var(--ink-primary)]">{pin.title}</div>
                              <RichMarkdown text={pin.summary} />
                            </div>
                          ))}
                        </div>
                      )}

                      {/* Pure Book Body */}
                      <BlockRenderer
                        blocks={activeLeaf.blocks}
                        auditMode={settings.auditMode}
                        hindiMode={settings.hindiMode}
                        foldDeeper={settings.foldDeeper}
                        highlightFacts={highlightFacts}
                        pointersMode={pointersMode}
                        practiceCount={lessonPracticeQuestions.length}
                        accentDark={accentDark}
                        accentTint={accentTint}
                        onLeafClick={(lid) => navigateToLeaf(lid, { subTab: 'notes' })}
                        onFigureClick={(fig) => setLightboxFig(fig)}
                        onFigureRefClick={(uid, figNum) => {
                          if (uid === chapter.unitId) {
                            const found = chapter.figures.find((f) => f.figNum === figNum);
                            if (found) setLightboxFig(found);
                          } else {
                            setOpenFigureModal({ unitId: uid, figNum });
                            navigateToChapter(uid, 'visuals');
                          }
                        }}
                        onSaveTrapCard={(txt, lid) =>
                          addCustomCard({
                            deck: 'exam-traps',
                            unitId: chapter.unitId,
                            bookId: chapter.bookId,
                            leafId: lid || activeLeaf.id,
                            sectionNum: activeLeaf.sectionNum,
                            front: `Exam Trap — ${activeLeaf.title}`,
                            back: txt,
                            tag: chapter.title,
                          })
                        }
                        onAskAboutBlock={(prompt) => triggerAiChat(prompt, { mode: 'book' })}
                      />

                      {/* Saved Q&A Study Notes for This Lesson */}
                      {(leafSavedNotes.length > 0 || quickNoteOpen) && (
                        <div className="pt-5 border-t border-[var(--border-subtle)] font-sans-ui space-y-2.5">
                          <div className="flex items-center justify-between gap-2">
                            <div className="text-[11px] font-bold uppercase tracking-wider text-[#2E6A3E] flex items-center gap-1.5">
                              <BookmarkPlus className="w-3.5 h-3.5" /> Your Saved Q&amp;A Notes ({leafSavedNotes.length})
                            </div>
                            <button
                              type="button"
                              onClick={() => setQuickNoteOpen((v) => !v)}
                              className="text-[11px] font-semibold text-[var(--ink-secondary)] hover:text-[#2E6A3E] flex items-center gap-1 cursor-pointer"
                            >
                              <Plus className="w-3 h-3" /> {quickNoteOpen ? 'Close' : 'Add Note'}
                            </button>
                          </div>

                          {quickNoteOpen && (
                            <div className="p-3 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-strong)] space-y-2 text-xs">
                              <input
                                type="text"
                                value={quickNoteDraft.question}
                                onChange={(e) =>
                                  setQuickNoteDraft((d) => ({ ...d, question: e.target.value }))
                                }
                                placeholder="Topic / Question (e.g. Difference between Hygrometer & Hydrometer)"
                                className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-subtle)] text-[var(--ink-primary)] outline-none"
                              />
                              <textarea
                                rows={3}
                                value={quickNoteDraft.answer}
                                onChange={(e) =>
                                  setQuickNoteDraft((d) => ({ ...d, answer: e.target.value }))
                                }
                                placeholder="Write your study note…"
                                className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-subtle)] text-[var(--ink-primary)] outline-none resize-y"
                              />
                              <div className="flex justify-end gap-2">
                                <button
                                  type="button"
                                  onClick={() => {
                                    setQuickNoteOpen(false);
                                    setQuickNoteDraft({ question: '', answer: '' });
                                  }}
                                  className="px-2.5 py-1 rounded-lg text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                                >
                                  Cancel
                                </button>
                                <button
                                  type="button"
                                  disabled={!quickNoteDraft.answer.trim()}
                                  onClick={() => {
                                    addSavedNote({
                                      leafId: activeLeaf.id,
                                      unitId: chapter.unitId,
                                      sectionNum: activeLeaf.sectionNum,
                                      lessonTitle: activeLeaf.title,
                                      question: quickNoteDraft.question.trim() || activeLeaf.title,
                                      answer: quickNoteDraft.answer.trim(),
                                      mode: 'book',
                                    });
                                    setQuickNoteDraft({ question: '', answer: '' });
                                    setQuickNoteOpen(false);
                                  }}
                                  className="px-3 py-1 rounded-lg bg-[#2E6A3E] text-white font-bold disabled:opacity-40 cursor-pointer"
                                >
                                  Save Note
                                </button>
                              </div>
                            </div>
                          )}

                          {leafSavedNotes.map((sn) => {
                            const isEditing = editingSavedId === sn.id;
                            return (
                              <div
                                key={sn.id}
                                className="p-3.5 rounded-xl bg-[#E8F1EA]/55 dark:bg-[#2E6A3E]/15 border border-[#2E6A3E]/30 text-xs space-y-2"
                              >
                                {isEditing ? (
                                  <div className="space-y-2">
                                    <input
                                      type="text"
                                      value={editSavedDraft.question}
                                      onChange={(e) =>
                                        setEditSavedDraft((d) => ({ ...d, question: e.target.value }))
                                      }
                                      className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-primary)] outline-none"
                                    />
                                    <textarea
                                      rows={4}
                                      value={editSavedDraft.answer}
                                      onChange={(e) =>
                                        setEditSavedDraft((d) => ({ ...d, answer: e.target.value }))
                                      }
                                      className="w-full px-2.5 py-1.5 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-primary)] outline-none resize-y"
                                    />
                                    <div className="flex justify-end gap-2">
                                      <button
                                        type="button"
                                        onClick={() => setEditingSavedId(null)}
                                        className="px-2.5 py-1 rounded-lg text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                                      >
                                        Cancel
                                      </button>
                                      <button
                                        type="button"
                                        onClick={() => {
                                          updateSavedNote(sn.id, {
                                            question: editSavedDraft.question.trim() || sn.question,
                                            answer: editSavedDraft.answer.trim() || sn.answer,
                                          });
                                          setEditingSavedId(null);
                                        }}
                                        className="px-3 py-1 rounded-lg bg-[#2E6A3E] text-white font-bold cursor-pointer"
                                      >
                                        Save Changes
                                      </button>
                                    </div>
                                  </div>
                                ) : (
                                  <>
                                    <div className="flex items-start justify-between gap-2">
                                      <div className="font-bold text-[var(--ink-primary)] leading-snug">
                                        Q: {sn.question}
                                      </div>
                                      <div className="flex items-center gap-1 shrink-0">
                                        <button
                                          type="button"
                                          title="Edit saved note"
                                          onClick={() => {
                                            setEditingSavedId(sn.id);
                                            setEditSavedDraft({ question: sn.question, answer: sn.answer });
                                          }}
                                          className="p-1 rounded text-[var(--ink-muted)] hover:text-[#2E6A3E] cursor-pointer"
                                        >
                                          <Pencil className="w-3.5 h-3.5" />
                                        </button>
                                        <button
                                          type="button"
                                          title="Delete saved note"
                                          onClick={() => removeSavedNote(sn.id)}
                                          className="p-1 rounded text-[var(--ink-muted)] hover:text-rose-600 cursor-pointer"
                                        >
                                          <Trash2 className="w-3.5 h-3.5" />
                                        </button>
                                      </div>
                                    </div>
                                    <div className="text-[var(--ink-primary)] leading-relaxed">
                                      <RichMarkdown
                                        text={sn.answer}
                                        options={{
                                          hindiMode: settings.hindiMode,
                                          onLeafClick: (lid) => navigateToLeaf(lid, { subTab: 'notes' }),
                                        }}
                                      />
                                    </div>
                                    <div className="flex items-center justify-between gap-2 text-[10.5px] text-[var(--ink-muted)] pt-1">
                                      <span>
                                        Saved {new Date(sn.createdAt).toLocaleDateString()} ·{' '}
                                        {sn.mode === 'voice' ? 'Voice' : sn.mode === 'web' ? 'Web Search' : 'Study Assistant'}
                                      </span>
                                      {sn.webSources && sn.webSources.length > 0 && (
                                        <div className="flex flex-wrap gap-1.5">
                                          {sn.webSources.slice(0, 2).map((ws, i) => (
                                            <a
                                              key={i}
                                              href={ws.url}
                                              target="_blank"
                                              rel="noreferrer"
                                              className="text-[#2C5880] underline"
                                            >
                                              {ws.domain}
                                            </a>
                                          ))}
                                        </div>
                                      )}
                                    </div>
                                  </>
                                )}
                              </div>
                            );
                          })}
                        </div>
                      )}

                      {/* Margin Notes */}
                      {leafHighlights.length > 0 && (
                        <div className="pt-4 border-t border-[var(--border-subtle)] font-sans-ui space-y-2">
                          <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--ink-muted)] flex items-center gap-1.5">
                            <StickyNote className="w-3.5 h-3.5 text-amber-600" /> Your Margin Notes
                          </div>
                          {leafHighlights.map((hl) => (
                            <div
                              key={hl.id}
                              className="p-3 rounded-xl bg-amber-500/10 border border-amber-500/25 text-xs flex items-start justify-between gap-2"
                            >
                              <div>
                                <p className="italic text-[var(--ink-secondary)]">“{hl.quote}”</p>
                                {hl.note && <p className="font-medium text-[var(--ink-primary)] mt-1">{hl.note}</p>}
                              </div>
                              <button
                                type="button"
                                onClick={() => removeHighlight(hl.id)}
                                className="text-[var(--ink-muted)] hover:text-rose-600 cursor-pointer"
                              >
                                <Trash2 className="w-3.5 h-3.5" />
                              </button>
                            </div>
                          ))}
                        </div>
                      )}

                      {/* Section-Wise Inline Practice Q&A (Every Lesson Across All 24 Chapters!) */}
                      {lessonPracticeQuestions.length > 0 && (
                        <section
                          id="lesson-practice"
                          className="scroll-mt-20 pt-6 mt-6 border-t-2 border-dashed border-[var(--border-strong)] font-sans-ui space-y-4"
                        >
                          <div className="flex items-start justify-between gap-3 flex-wrap">
                            <div>
                              <h3 className="font-editorial text-lg font-bold text-[var(--ink-primary)]">
                                Section Practice — Check Your Understanding ({lessonPracticeQuestions.length}{' '}
                                {lessonPracticeQuestions.length === 1 ? 'Question' : 'Questions'})
                              </h3>
                              <p className="text-xs text-[var(--ink-muted)]">
                                Test yourself on §{activeLeaf.sectionNum} right now before moving to the next topic.
                              </p>
                            </div>
                          </div>
                          {(showAllLessonPractice
                            ? lessonPracticeQuestions
                            : lessonPracticeQuestions.slice(0, 5)
                          ).map((qItem, i) => (
                            <QuestionCard
                              key={qItem.id}
                              question={qItem}
                              indexLabel={
                                qItem.kind === 'pyq'
                                  ? `2016 Q${qItem.qno || qItem.number}`
                                  : `Q${activeLeaf.sectionNum}.${i + 1}`
                              }
                              savedAttempt={state.practiceDone[qItem.id]}
                              marksRight={marksRight}
                              marksWrong={marksWrong}
                              accentDark={accentDark}
                              onAttempt={(sel, ok) => recordPracticeAnswer(qItem, sel, ok)}
                              onAskGemini={(q, sel) =>
                                triggerAiChat(
                                  `Explain step-by-step: "${q.stem}". ${sel ? `I picked ${sel}, answer is ${q.answer}.` : ''} Give the clearest exam explanation.`,
                                  { mode: 'book' }
                                )
                              }
                            />
                          ))}
                          {lessonPracticeQuestions.length > 5 && (
                            <button
                              type="button"
                              onClick={() => setShowAllLessonPractice((open) => !open)}
                              className="w-full py-2.5 rounded-md border border-[var(--border-strong)] bg-[var(--bg-subtle)] hover:bg-[var(--bg-surface)] text-xs font-semibold text-[var(--ink-primary)] cursor-pointer"
                            >
                              {showAllLessonPractice
                                ? 'Show fewer questions'
                                : `Show all ${lessonPracticeQuestions.length} section questions`}
                            </button>
                          )}
                        </section>
                      )}

                      {/* Clean Book Page Footer: Progress + AI Help + Full-Title Page Turn */}
                      <footer className="mt-10 pt-5 border-t border-[var(--border-subtle)] font-sans-ui space-y-4 no-print">
                        <div className="flex items-center justify-between gap-2 flex-wrap">
                          <div className="flex items-center gap-2">
                            <button
                              type="button"
                              onClick={() =>
                                setLeafStatus(
                                  activeLeaf.id,
                                  state.leafStatus[activeLeaf.id] === 'mastered' ? 'reading' : 'mastered'
                                )
                              }
                              className={`flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-xs font-bold cursor-pointer transition-colors ${
                                state.leafStatus[activeLeaf.id] === 'mastered'
                                  ? 'bg-emerald-600 text-white'
                                  : 'bg-[var(--bg-subtle)] hover:bg-emerald-600 hover:text-white text-[var(--ink-primary)]'
                              }`}
                            >
                              <Check className="w-3.5 h-3.5" />
                              {state.leafStatus[activeLeaf.id] === 'mastered'
                                ? 'Lesson Mastered ✓'
                                : 'Mark Lesson Studied'}
                            </button>

                            <button
                              type="button"
                              onClick={() =>
                                setLeafStatus(
                                  activeLeaf.id,
                                  state.leafStatus[activeLeaf.id] === 'weak' ? 'reading' : 'weak'
                                )
                              }
                              className={`flex items-center gap-1 px-3 py-1.5 rounded-xl text-xs font-semibold cursor-pointer ${
                                state.leafStatus[activeLeaf.id] === 'weak'
                                  ? 'bg-rose-600 text-white'
                                  : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)] hover:text-rose-600'
                              }`}
                            >
                              <Flag className="w-3.5 h-3.5" />
                              {state.leafStatus[activeLeaf.id] === 'weak' ? 'Flagged' : 'Revisit Later'}
                            </button>
                          </div>

                          <div className="flex items-center gap-2">
                            <button
                              type="button"
                              onClick={() => setQuickNoteOpen((v) => !v)}
                              className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-semibold text-[var(--ink-secondary)] cursor-pointer"
                            >
                              <StickyNote className="w-3.5 h-3.5" /> Add Note
                            </button>
                            <button
                              type="button"
                              onClick={() => triggerAiVoice('explain')}
                              className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-semibold text-[#2E6A3E] cursor-pointer"
                            >
                              <Mic className="w-3.5 h-3.5" /> Explain Aloud
                            </button>
                            <button
                              type="button"
                              onClick={() =>
                                triggerAiChat(
                                  `Quiz me with 3 easy-to-tricky questions on "${activeLeaf.title}" assuming I just read this lesson.`,
                                  { mode: 'book' }
                                )
                              }
                              className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] hover:bg-[var(--border-subtle)] text-xs font-semibold text-[#3A4A9C] cursor-pointer"
                            >
                              <MessageSquare className="w-3.5 h-3.5" /> Ask Tutor
                            </button>
                          </div>
                        </div>

                        {/* Clear Human-Readable Prev / Next Book Pages */}
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
                          {prevLeaf ? (
                            <button
                              type="button"
                              onClick={() => {
                                navigateToLeaf(prevLeaf.id);
                                readerRef.current?.scrollTo({ top: 0, behavior: 'smooth' });
                              }}
                              className="text-left p-3.5 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] hover:border-[var(--border-strong)] transition-colors cursor-pointer"
                            >
                              <div className="text-[10.5px] font-semibold uppercase text-[var(--ink-muted)] flex items-center gap-1">
                                <ChevronLeft className="w-3.5 h-3.5" /> Previous Lesson
                              </div>
                              <div className="text-xs font-bold text-[var(--ink-primary)] mt-0.5 line-clamp-1">
                                {prevLeaf.sectionNum} · {prevLeaf.title}
                              </div>
                            </button>
                          ) : (
                            <div />
                          )}

                          {nextLeaf ? (
                            <button
                              type="button"
                              onClick={() => {
                                navigateToLeaf(nextLeaf.id);
                                readerRef.current?.scrollTo({ top: 0, behavior: 'smooth' });
                              }}
                              className="text-right p-3.5 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] hover:border-[var(--border-strong)] transition-colors cursor-pointer"
                            >
                              <div
                                className="text-[10.5px] font-bold uppercase flex items-center justify-end gap-1"
                                style={{ color: accentDark }}
                              >
                                Next Lesson <ChevronRight className="w-3.5 h-3.5" />
                              </div>
                              <div className="text-xs font-bold text-[var(--ink-primary)] mt-0.5 line-clamp-1">
                                {nextLeaf.sectionNum} · {nextLeaf.title}
                              </div>
                            </button>
                          ) : (
                            <button
                              type="button"
                              onClick={() => {
                                setChapterSubTab('revision');
                                readerRef.current?.scrollTo({ top: 0, behavior: 'smooth' });
                              }}
                              style={{ backgroundColor: accentDark }}
                              className="text-right p-3.5 rounded-xl text-white hover:opacity-95 transition-opacity cursor-pointer"
                            >
                              <div className="text-[10.5px] font-bold uppercase opacity-90 flex items-center justify-end gap-1">
                                Chapter Notes Complete! <ChevronRight className="w-3.5 h-3.5" />
                              </div>
                              <div className="text-xs font-bold mt-0.5">
                                Open Night-Before Revision Card & Practice Lab
                              </div>
                            </button>
                          )}
                        </div>
                      </footer>
                    </article>
                  ) : (
                    /* Whole-Chapter Continuous Book Scroll Mode */
                    <div className="space-y-10">
                      {chapter.topics.map((topic) => (
                        <section key={topic.id} className="space-y-6">
                          <div
                            className="px-4 py-2 rounded-xl font-sans-ui flex items-center gap-2"
                            style={{
                              backgroundColor:
                                settings.theme === 'slate' ? `${accentDark}25` : accentTint,
                            }}
                          >
                            <span
                              className="w-5 h-5 rounded text-white font-mono-code text-xs font-bold flex items-center justify-center"
                              style={{ backgroundColor: accentDark }}
                            >
                              {topic.letter}
                            </span>
                            <span className="font-bold text-sm text-[var(--ink-primary)]">
                              {topic.title}
                            </span>
                          </div>

                          {topic.leaves.map((lf) => (
                            <div key={lf.id} className="space-y-4 pb-6 border-b border-[var(--border-subtle)]">
                              <div>
                                <h2 className="font-editorial text-xl sm:text-2xl font-bold text-[var(--ink-primary)]">
                                  <span
                                    className="font-mono-code text-base mr-2"
                                    style={{ color: accentDark }}
                                  >
                                    {lf.sectionNum}
                                  </span>
                                  {renderInline(lf.title)}
                                </h2>
                                {lf.hindi && settings.hindiMode !== 'off' && (
                                  <p className="font-hindi text-sm text-[var(--ink-muted)] mt-0.5">
                                    {lf.hindi}
                                  </p>
                                )}
                              </div>
                              <BlockRenderer
                                blocks={lf.blocks}
                                auditMode={settings.auditMode}
                                hindiMode={settings.hindiMode}
                                pointersMode={pointersMode}
                                foldDeeper={settings.foldDeeper}
                                highlightFacts={highlightFacts}
                                accentDark={accentDark}
                                accentTint={accentTint}
                                onLeafClick={(lid) => navigateToLeaf(lid, { subTab: 'notes' })}
                                onFigureClick={(fig) => setLightboxFig(fig)}
                                onAskAboutBlock={(p) => triggerAiChat(p, { mode: 'book' })}
                              />
                            </div>
                          ))}
                        </section>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {/* ==================== TAB: CHAPTER OVERVIEW & CONTENTS ==================== */}
              {subTab === 'overview' && (
                <div className="space-y-6">
                  <div className="space-y-2">
                    {chapter.bookId === 'prelims' && (
                      <p className="text-xs text-[var(--ink-muted)]">
                        Paper-I Preliminary Exam · Detailed SSC-Level Coverage
                      </p>
                    )}
                    <h1 className="font-editorial text-3xl font-bold text-[var(--ink-primary)]">
                      Chapter {chapter.number}: {chapter.title}
                    </h1>
                    <p className="text-sm text-[var(--ink-secondary)]">{chapter.subtitle}</p>
                    <div className="flex flex-wrap gap-2 pt-2">
                      <button
                        type="button"
                        onClick={() => setChapterSubTab('notes')}
                        style={{ backgroundColor: accentDark }}
                        className="px-4 py-2 rounded-xl text-white text-xs font-bold cursor-pointer"
                      >
                        Start Reading Lesson 1 →
                      </button>
                      <button
                        type="button"
                        onClick={() => setPdfModalOpen(true)}
                        className="px-4 py-2 rounded-xl bg-[var(--bg-subtle)] text-[var(--ink-primary)] text-xs font-bold flex items-center gap-1.5 cursor-pointer"
                      >
                        <Download className="w-3.5 h-3.5" /> Download Complete Chapter PDF
                      </button>
                    </div>
                  </div>

                  <div className={`p-4 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] ${fontFamilyCls} ${fontSizeCls}`}>
                    <RichMarkdown
                      text={settings.auditMode ? chapter.auditLead : chapter.lead}
                      options={{ hindiMode: settings.hindiMode, onLeafClick: (id) => navigateToLeaf(id) }}
                      className="reader-prose"
                    />
                  </div>

                  <div className="space-y-4">
                    {chapter.topics.map((topic) => (
                      <div
                        key={topic.id}
                        className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-hidden"
                      >
                        <div
                          className="px-4 py-2.5 border-b border-[var(--border-subtle)] flex items-center gap-2"
                          style={{
                            backgroundColor:
                              settings.theme === 'slate' ? `${accentDark}22` : accentTint,
                          }}
                        >
                          <span
                            className="w-5 h-5 rounded text-white font-mono-code text-xs font-bold flex items-center justify-center"
                            style={{ backgroundColor: accentDark }}
                          >
                            {topic.letter}
                          </span>
                          <span className="font-bold text-sm text-[var(--ink-primary)]">
                            {topic.title}
                          </span>
                        </div>
                        <div className="divide-y divide-[var(--border-subtle)]">
                          {topic.leaves.map((lf) => (
                            <button
                              key={lf.id}
                              type="button"
                              onClick={() => navigateToLeaf(lf.id, { subTab: 'notes' })}
                              className="w-full text-left px-4 py-3 hover:bg-[var(--bg-subtle)]/50 transition-colors flex items-center justify-between gap-3 cursor-pointer"
                            >
                              <div className="flex items-start gap-2.5 min-w-0">
                                <span className="mt-1">{getLeafDot(state.leafStatus[lf.id])}</span>
                                <div className="min-w-0">
                                  <div className="text-sm font-semibold text-[var(--ink-primary)]">
                                    <span
                                      className="font-mono-code text-xs mr-1.5"
                                      style={{ color: accentDark }}
                                    >
                                      {lf.sectionNum}
                                    </span>
                                    {lf.title}
                                  </div>
                                  {lf.hindi && (
                                    <div className="text-xs font-hindi text-[var(--ink-muted)] mt-0.5">
                                      {lf.hindi}
                                    </div>
                                  )}
                                </div>
                              </div>
                              <span className="text-xs font-mono-code text-[var(--ink-muted)] shrink-0">
                                {lf.estimatedMinutes}m
                              </span>
                            </button>
                          ))}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* ==================== TAB: KEY FACTS & MEMORY AIDS ==================== */}
              {subTab === 'facts' && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
                      Key Facts & Memory Aids
                    </h2>
                    <button
                      type="button"
                      onClick={() => setBlurRecall((b) => !b)}
                      className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold cursor-pointer ${
                        blurRecall
                          ? 'bg-[#2E6A3E] text-white'
                          : 'bg-[var(--bg-subtle)] text-[var(--ink-primary)]'
                      }`}
                    >
                      {blurRecall ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                      {blurRecall ? 'Blur Test ON' : 'Blur to Test Recall'}
                    </button>
                  </div>

                  <BlockRenderer
                    blocks={chapter.keyFacts}
                    auditMode={settings.auditMode}
                    hindiMode={settings.hindiMode}
                    foldDeeper={false}
                    showSectionJump={false}
                    accentDark={accentDark}
                    accentTint={accentTint}
                    blurRecallMode={blurRecall}
                    onLeafClick={(lid) => navigateToLeaf(lid)}
                    onFigureClick={(fig) => setLightboxFig(fig)}
                  />

                  <div className="study-callout callout-memo p-5 space-y-3">
                    <h3 className="font-editorial text-xl font-bold" style={{ color: 'var(--memo-ink)' }}>
                      Mnemonics & Exam Traps
                    </h3>
                    <BlockRenderer
                      blocks={chapter.memoryAids}
                      auditMode={settings.auditMode}
                      hindiMode={settings.hindiMode}
                      foldDeeper={false}
                      showSectionJump={false}
                      accentDark={accentDark}
                      accentTint={accentTint}
                      onLeafClick={(lid) => navigateToLeaf(lid)}
                      onFigureClick={(fig) => setLightboxFig(fig)}
                    />
                  </div>

                  {chapter.deeper.length > 0 && (
                    <div
                      className="p-5 rounded-xl border border-dashed space-y-3"
                      style={{
                        borderColor: 'var(--deeper-border)',
                        backgroundColor: 'var(--deeper-bg)',
                      }}
                    >
                      <h3 className="font-editorial text-xl font-bold" style={{ color: 'var(--deeper-border)' }}>
                        Go Deeper (Optional T-4 Depth)
                      </h3>
                      <BlockRenderer
                        blocks={chapter.deeper}
                        auditMode={settings.auditMode}
                        hindiMode={settings.hindiMode}
                        foldDeeper={false}
                        showSectionJump={false}
                        accentDark={accentDark}
                        accentTint={accentTint}
                        onLeafClick={(lid) => navigateToLeaf(lid)}
                        onFigureClick={(fig) => setLightboxFig(fig)}
                      />
                    </div>
                  )}
                </div>
              )}

              {/* ==================== TAB: VISUALS ==================== */}
              {subTab === 'visuals' && (
                <div className="space-y-5">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
                      Diagrams ({chapter.figures.length})
                    </h2>
                    <button
                      type="button"
                      onClick={() => {
                        setPictureQuizMode((p) => !p);
                        setRevealedPics({});
                      }}
                      className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold cursor-pointer ${
                        pictureQuizMode
                          ? 'bg-[#1B6B66] text-white'
                          : 'bg-[var(--bg-subtle)] text-[var(--ink-primary)]'
                      }`}
                    >
                      {pictureQuizMode ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                      {pictureQuizMode ? 'Picture Quiz ON' : 'Picture-ID Quiz'}
                    </button>
                  </div>

                  {chapter.figures.length === 0 ? (
                    <p className="text-sm text-[var(--ink-muted)] py-8 text-center">
                      No diagrams in this chapter.
                    </p>
                  ) : (
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      {chapter.figures.map((fig) => {
                        const hidden = pictureQuizMode && !revealedPics[fig.figId];
                        return (
                          <div
                            key={fig.figId + fig.figNum}
                            className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-hidden flex flex-col"
                          >
                            <div
                              onClick={() => setLightboxFig(fig)}
                              className="bg-white p-3 h-52 flex items-center justify-center cursor-zoom-in"
                            >
                              <img
                                src={fig.url}
                                alt={fig.caption}
                                loading="lazy"
                                className="max-h-full max-w-full object-contain"
                              />
                            </div>
                            <div className="p-3 border-t border-[var(--border-subtle)] text-xs flex-1 flex flex-col justify-between gap-2">
                              {hidden ? (
                                <button
                                  type="button"
                                  onClick={() =>
                                    setRevealedPics((prev) => ({ ...prev, [fig.figId]: true }))
                                  }
                                  className="py-2 rounded-lg bg-[var(--bg-subtle)] font-bold text-[var(--ink-primary)] cursor-pointer"
                                >
                                  Tap to Reveal Identity
                                </button>
                              ) : (
                                <div>
                                  <span style={{ color: accentDark }} className="font-mono-code font-bold mr-1">
                                    Fig. {fig.figNum}
                                  </span>
                                  <span>{renderInline(fig.caption)}</span>
                                </div>
                              )}
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  )}
                </div>
              )}

              {/* ==================== TAB: RAPID REVISION CARD ==================== */}
              {subTab === 'revision' && (
                <div className="space-y-4">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <div>
                      <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
                        Night-Before Revision Card
                      </h2>
                      <p className="text-xs text-[var(--ink-muted)]">
                        Every high-value fact and caution in Chapter {chapter.number}, side by side.
                      </p>
                    </div>
                    <div className="flex items-center gap-2">
                      <button
                        type="button"
                        onClick={() => setBlurRecall((b) => !b)}
                        className="px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] text-xs font-semibold cursor-pointer"
                      >
                        {blurRecall ? 'Show Answers' : 'Blur Test'}
                      </button>
                      <button
                        type="button"
                        onClick={() => setPdfModalOpen(true)}
                        style={{ backgroundColor: accentDark }}
                        className="px-3 py-1.5 rounded-xl text-white text-xs font-bold flex items-center gap-1 cursor-pointer"
                      >
                        <Download className="w-3.5 h-3.5" /> Save PDF
                      </button>
                    </div>
                  </div>

                  <div
                    className="rounded-xl border p-4"
                    style={{
                      backgroundColor: settings.theme === 'slate' ? 'var(--bg-surface)' : accentTint + '70',
                      borderColor: accentDark + '45',
                    }}
                  >
                    {chapter.revisionCard.length > 0 ? (
                      <div className="overflow-x-auto">
                        <table className="w-full text-left border-collapse text-sm">
                          <thead>
                            <tr className="border-b-2" style={{ borderColor: accentDark + '45' }}>
                              <th className="py-2 px-2.5 text-xs uppercase font-bold" style={{ color: accentDark }}>
                                Topic
                              </th>
                              <th className="py-2 px-2.5 text-xs uppercase font-bold" style={{ color: accentDark }}>
                                Key Recall & Formula
                              </th>
                              <th className="py-2 px-2.5 text-xs uppercase font-bold" style={{ color: accentDark }}>
                                Watch Out For
                              </th>
                              <th className="w-8" />
                            </tr>
                          </thead>
                          <tbody className="divide-y divide-[var(--border-subtle)]">
                            {chapter.revisionCard.map((row, rIdx) => (
                              <tr key={rIdx}>
                                <td className="py-2.5 px-2.5 font-semibold align-top">
                                  {renderInline(row.focus)}
                                </td>
                                <td
                                  className={`py-2.5 px-2.5 align-top transition-all ${
                                    blurRecall ? 'blur-sm hover:blur-none cursor-pointer' : ''
                                  }`}
                                >
                                  {renderInline(row.recall)}
                                </td>
                                <td className="py-2.5 px-2.5 text-xs text-[var(--trap-ink)] align-top">
                                  {renderInline(row.caution)}
                                </td>
                                <td className="py-2.5 px-1 align-top">
                                  <button
                                    type="button"
                                    title="Save as Flashcard"
                                    onClick={() =>
                                      addCustomCard({
                                        deck: 'rapid-revision',
                                        unitId: chapter.unitId,
                                        bookId: chapter.bookId,
                                        leafId: flatLeaves[0]?.id || '',
                                        sectionNum: `Ch.${chapter.number}`,
                                        front: `${chapter.title}: ${row.focus}`,
                                        back: `${row.recall}\n\nCaution: ${row.caution}`,
                                        tag: chapter.title,
                                      })
                                    }
                                    className="p-1 text-[var(--ink-muted)] hover:text-[#2E6A3E] cursor-pointer"
                                  >
                                    <BookmarkPlus className="w-3.5 h-3.5" />
                                  </button>
                                </td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    ) : (
                      <BlockRenderer
                        blocks={chapter.revisionBlocks}
                        auditMode={settings.auditMode}
                        hindiMode={settings.hindiMode}
                        foldDeeper={false}
                        showSectionJump={false}
                        accentDark={accentDark}
                        accentTint={accentTint}
                        blurRecallMode={blurRecall}
                        onLeafClick={(lid) => navigateToLeaf(lid)}
                        onFigureClick={(fig) => setLightboxFig(fig)}
                      />
                    )}
                  </div>
                </div>
              )}

              {/* ==================== TAB: PRACTICE LAB ==================== */}
              {subTab === 'practice' && (
                <div className="space-y-5">
                  <div className="flex items-center justify-between gap-3 flex-wrap pb-3 border-b border-[var(--border-subtle)]">
                    <div>
                      <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
                        Practice Lab ({allChapterQuestions.length} Questions)
                      </h2>
                      <div className="text-xs text-[var(--ink-muted)] font-mono-code mt-0.5">
                        Score: {chapterScoreStats.net} marks ({chapterScoreStats.correct}✓ ·{' '}
                        {chapterScoreStats.wrong}✗ · +{marksRight}/−{marksWrong})
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={handleGenerateFreshMcqs}
                      disabled={generatingMcqs}
                      className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[#3A4A9C] text-white text-xs font-bold cursor-pointer disabled:opacity-60"
                    >
                      <Plus className="w-3.5 h-3.5" />
                      {generatingMcqs ? 'Creating…' : 'Add 5 Practice Questions'}
                    </button>
                  </div>

                  {mcqGenError && (
                    <div className="p-3 rounded-xl bg-rose-500/10 text-xs text-rose-700 flex items-center gap-2">
                      <AlertCircle className="w-4 h-4" /> {mcqGenError}
                    </div>
                  )}

                  <div className="flex items-center gap-1.5 flex-wrap">
                    {(
                      [
                        { id: 'all', label: `All (${allChapterQuestions.length})` },
                        { id: 'practice', label: `Practice (${chapter.practiceMcqs.length + aiExtraMcqs.length})` },
                        { id: 'pyq', label: `2016 PYQs (${chapter.pyqs.length})` },
                        { id: 'unattempted', label: 'Unattempted' },
                      ] as const
                    ).map((f) => (
                      <button
                        key={f.id}
                        type="button"
                        onClick={() => setPracticeFilter(f.id)}
                        className={`px-3 py-1 rounded-full text-xs font-semibold cursor-pointer ${
                          practiceFilter === f.id
                            ? 'bg-[var(--ink-primary)] text-[var(--bg-canvas)]'
                            : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                        }`}
                      >
                        {f.label}
                      </button>
                    ))}
                  </div>

                  <div className="space-y-4">
                    {filteredQuestions.map((q) => (
                      <QuestionCard
                        key={q.id}
                        question={q}
                        indexLabel={
                          q.kind === 'pyq'
                            ? `2016 Q${q.qno}`
                            : q.kind === 'ai'
                              ? `Extra ${q.number}`
                              : `Q${q.number}`
                        }
                        savedAttempt={state.practiceDone[q.id]}
                        marksRight={marksRight}
                        marksWrong={marksWrong}
                        accentDark={accentDark}
                        onAttempt={(sel, ok) => recordPracticeAnswer(q, sel, ok)}
                        onJumpToLeaf={(lid) => navigateToLeaf(lid, { subTab: 'notes' })}
                        onAskGemini={(item, sel) =>
                          triggerAiChat(
                            `Explain this MCQ: "${item.stem}". ${sel ? `I picked ${sel}, key is ${item.answer}.` : `Key: ${item.answer}.`} Explain clearly why each wrong option is ruled out.`,
                            { mode: 'book' }
                          )
                        }
                      />
                    ))}
                  </div>
                </div>
              )}

              {/* ==================== TAB: SOURCES & LIVE UPDATES ==================== */}
              {subTab === 'sources' && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <h2 className="font-editorial text-2xl font-bold text-[var(--ink-primary)]">
                      Sources & Pinned Live Updates
                    </h2>
                    <button
                      type="button"
                      onClick={() =>
                        triggerAiChat(
                          `Search the latest 2026–2027 official Indian government / ICAR updates relevant to "${chapter.title}" and compare with my study book.`,
                          { mode: 'web' }
                        )
                      }
                      className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[#2C5880] text-white text-xs font-bold cursor-pointer"
                    >
                      <Globe className="w-3.5 h-3.5" /> Check Latest Web Updates
                    </button>
                  </div>

                  {chapterPinnedUpdates.length > 0 && (
                    <div className="space-y-2.5">
                      {chapterPinnedUpdates.map((pin) => (
                        <div
                          key={pin.id}
                          className="p-3.5 rounded-xl bg-[#E6EEF6]/50 dark:bg-[#2C5880]/15 border border-[#2C5880]/30 text-xs space-y-1"
                        >
                          <div className="flex items-center justify-between">
                            <span className="font-bold text-[#2C5880]">Verified {pin.verifiedDate}</span>
                            <button
                              type="button"
                              onClick={() => removePinnedUpdate(pin.id)}
                              className="text-[var(--ink-muted)] hover:text-rose-600 cursor-pointer"
                            >
                              <Trash2 className="w-3.5 h-3.5" />
                            </button>
                          </div>
                          <div className="font-semibold text-sm">{pin.title}</div>
                          <RichMarkdown text={pin.summary} />
                        </div>
                      ))}
                    </div>
                  )}

                  {chapter.evidenceBoundary && (
                    <div className="p-4 rounded-xl bg-[var(--note-bg)] border-l-4 border-[var(--note-border)] text-xs leading-relaxed">
                      <RichMarkdown text={chapter.evidenceBoundary} />
                    </div>
                  )}

                  <ul className="space-y-2 text-xs text-[var(--ink-secondary)] leading-relaxed">
                    {chapter.sources.map((src, i) => (
                      <li key={i} className="pb-2 border-b border-[var(--border-subtle)]/60">
                        {src.id && (
                          <strong className="font-mono-code text-[#2E6A3E] mr-1.5">{src.id}</strong>
                        )}
                        {src.meta && <em className="mr-1.5">({src.meta})</em>}
                        {renderInline(src.text)}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}
        </main>
      </div>

      {/* Floating Selection Micro-Toolbar */}
      {selectionBar && (
        <div
          style={{ left: selectionBar.x, top: selectionBar.y }}
          className="fixed z-40 flex items-center gap-1 px-2 py-1.5 rounded-xl bg-[#1C1B18] text-[#FBFAF7] shadow-xl text-[11px] font-semibold"
          onMouseDown={(e) => e.preventDefault()}
        >
          <button
            type="button"
            onClick={() => {
              const t = selectionBar.text;
              setSelectionBar(null);
              triggerAiChat(`Explain this simply from zero with an example: "${t}"`, {
                mode: 'book',
                selectedText: t,
              });
            }}
            className="px-2 py-1 rounded-lg hover:bg-white/15 cursor-pointer flex items-center gap-1"
          >
            <MessageSquare className="w-3 h-3 text-emerald-400" /> Explain
          </button>
          <button
            type="button"
            onClick={() => {
              const t = selectionBar.text;
              setSelectionBar(null);
              triggerAiChat(`Explain in Hinglish & give a trick to remember: "${t}"`, {
                mode: 'book',
                selectedText: t,
              });
            }}
            className="px-2 py-1 rounded-lg hover:bg-white/15 cursor-pointer"
          >
            Hinglish
          </button>
          <button
            type="button"
            onClick={() => {
              const t = selectionBar.text;
              setSelectionBar(null);
              triggerAiChat(`Verify the latest 2026–2027 web update for: "${t}"`, {
                mode: 'web',
                selectedText: t,
              });
            }}
            className="px-2 py-1 rounded-lg hover:bg-white/15 cursor-pointer flex items-center gap-1"
          >
            <Globe className="w-3 h-3 text-sky-400" /> Latest
          </button>
          <button
            type="button"
            onClick={() => {
              const t = selectionBar.text;
              setSelectionBar(null);
              setNoteDraft({ quote: t, note: '' });
            }}
            className="px-2 py-1 rounded-lg hover:bg-white/15 cursor-pointer"
          >
            Note
          </button>
        </div>
      )}

      {/* Save Margin Note / Flashcard Modal */}
      {noteDraft && activeLeaf && chapter && (
        <div
          className="fixed inset-0 z-50 bg-black/45 flex items-center justify-center p-4"
          onClick={() => setNoteDraft(null)}
        >
          <div
            className="w-full max-w-md rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-strong)] p-5 space-y-3 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <h3 className="font-editorial text-lg font-bold">Save Note or Flashcard</h3>
            <blockquote className="text-xs italic p-2.5 rounded-lg bg-[var(--bg-subtle)] border-l-2 border-amber-500">
              “{noteDraft.quote}”
            </blockquote>
            <textarea
              rows={3}
              value={noteDraft.note}
              onChange={(e) => setNoteDraft({ ...noteDraft, note: e.target.value })}
              placeholder="Write your note or memory hint…"
              className="w-full p-2.5 rounded-xl bg-[var(--bg-canvas)] border border-[var(--border-subtle)] text-sm outline-none"
            />
            <div className="flex justify-end gap-2">
              <button
                type="button"
                onClick={() => {
                  addCustomCard({
                    deck: 'rapid-revision',
                    unitId: chapter.unitId,
                    bookId: chapter.bookId,
                    leafId: activeLeaf.id,
                    sectionNum: activeLeaf.sectionNum,
                    front: noteDraft.note || `Recall from ${activeLeaf.title}`,
                    back: noteDraft.quote,
                    tag: chapter.title,
                  });
                  setNoteDraft(null);
                }}
                className="px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] text-xs font-semibold cursor-pointer"
              >
                Save Flashcard
              </button>
              <button
                type="button"
                onClick={() => {
                  addHighlight({
                    leafId: activeLeaf.id,
                    unitId: chapter.unitId,
                    quote: noteDraft.quote,
                    note: noteDraft.note,
                  });
                  setNoteDraft(null);
                }}
                className="px-3.5 py-1.5 rounded-xl bg-[#2E6A3E] text-white text-xs font-bold cursor-pointer"
              >
                Save Note
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Zoomable Figure Lightbox */}
      {lightboxFig && (
        <div
          className="fixed inset-0 z-50 bg-black/80 flex items-center justify-center p-4"
          onClick={() => setLightboxFig(null)}
        >
          <div
            className="max-w-5xl w-full max-h-[92vh] rounded-2xl bg-[var(--bg-surface)] overflow-hidden flex flex-col shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="px-4 py-3 border-b border-[var(--border-subtle)] flex items-center justify-between">
              <span className="font-mono-code font-bold text-sm">Fig. {lightboxFig.figNum}</span>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() => {
                    const f = lightboxFig;
                    setLightboxFig(null);
                    triggerAiChat(`Explain Fig. ${f.figNum} (${f.caption}) simply for ICAR.`, {
                      mode: 'book',
                    });
                  }}
                  className="px-2.5 py-1 rounded-lg bg-[#3A4A9C] text-white text-xs font-semibold cursor-pointer"
                >
                  Ask Study Assistant
                </button>
                <button
                  type="button"
                  onClick={() => setLightboxFig(null)}
                  className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] cursor-pointer"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>
            </div>
            <div className="flex-1 overflow-auto bg-white p-4 flex items-center justify-center">
              <img
                src={lightboxFig.url}
                alt={lightboxFig.caption}
                className="max-w-full max-h-[70vh] object-contain"
              />
            </div>
            <div className="px-5 py-3 border-t border-[var(--border-subtle)] text-xs space-y-1">
              <div>{renderInline(lightboxFig.caption)}</div>
              {lightboxFig.credit && (
                <div className="text-[var(--ink-muted)]">{renderInline(lightboxFig.credit)}</div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Textbook-Grade Chapter PDF Export Modal */}
      {pdfModalOpen && (
        <ChapterPdfModal
          chapter={chapter}
          pinnedUpdates={chapterPinnedUpdates}
          savedNotes={chapterSavedNotes}
          onClose={() => setPdfModalOpen(false)}
        />
      )}
    </div>
  );
}
