import React, { useEffect, useState } from 'react';
import {
  AlertCircle, BookmarkCheck, BookmarkPlus, BookOpen, ChartColumn, Check, ChevronRight, CircleHelp, Clapperboard, Copy, ExternalLink, FileDown,
  Flag, FolderPen, Globe, Layers, ListChecks, ListPlus, MousePointerClick, Pencil, Pin, RotateCcw, Search, Settings, Sparkles, Square,
  SquareArrowOutUpRight, StickyNote, Trash2, Undo2, Volume2, type LucideIcon,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import type { ChatMessage } from '../lib/agent';
import { openTarget, savePdf, type Step } from '../lib/agentTools';
import { speechLanguage } from '../lib/dictation';
import { RichMarkdown } from '../lib/renderRichText';
import type { UserSettings } from '../types';
import { LeafMark } from './LeafMark';
import { WebHits } from './WebHits';
import { SMALL } from './ui';

const ACTION =
  'w-9 h-9 inline-flex items-center justify-center rounded-lg text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer disabled:cursor-default';

const STEP_ACTION =
  'min-h-9 inline-flex items-center gap-1.5 text-[13px] font-medium text-[var(--accent-default)] hover:underline underline-offset-4 cursor-pointer';

const TOOL_ICONS: Record<string, LucideIcon> = {
  search_site: Search,
  read_source: BookOpen,
  search_web: Globe,
  get_progress: ChartColumn,
  list_one_liners: ListChecks,
  add_one_liners: ListPlus,
  edit_one_liners: Pencil,
  delete_one_liners: Trash2,
  rename_place: FolderPen,
  make_one_liners: Clapperboard,
  notes: StickyNote,
  add_flashcards: Layers,
  practice: CircleHelp,
  mark_lesson: Flag,
  change_settings: Settings,
  make_pdf: FileDown,
  open_page: SquareArrowOutUpRight,
  use_page: MousePointerClick,
  undo_last_change: Undo2,
};

/** Steps that changed something or need the student are shown as a card; looking things up stays in the background. */
const matters = (s: Step) => !!(s.undo || s.undone || s.pdf || s.details || s.moved);

function StepCard({ step }: { step: Step }) {
  const app = useApp();
  const [all, setAll] = useState(false);
  const details = step.details ?? [];
  const failed = step.state === 'failed';
  const Icon = failed ? AlertCircle : (TOOL_ICONS[step.tool ?? ''] ?? Check);
  return (
    <li className="chat-in flex gap-3 px-3.5 py-3 text-sm">
      <Icon className={`w-4 h-4 mt-0.5 shrink-0 ${failed ? 'text-[var(--trap-border)]' : 'text-[var(--fact-border)]'}`} />
      <div className="flex-1 min-w-0">
        <p className={`font-medium leading-snug break-words ${step.undone ? 'line-through text-[var(--ink-muted)]' : ''}`}>{step.label}</p>
        {(all ? details : details.slice(0, 3)).map((d, i) => (
          <p key={i} className={`mt-1 text-[13px] leading-snug break-words ${failed ? 'text-[var(--trap-ink)]' : 'text-[var(--ink-secondary)]'}`}>
            {d}
          </p>
        ))}
        {details.length > 3 && (
          <button type="button" onClick={() => setAll(!all)} className="min-h-8 text-xs font-medium text-[var(--accent-default)] cursor-pointer">
            {all ? 'Show less' : `Show all ${details.length}`}
          </button>
        )}
        {!step.undone && (step.open || step.pdf || step.undo) && (
          <div className="flex flex-wrap items-center gap-x-4 mt-1">
            {step.pdf && (
              <button type="button" onClick={() => savePdf(step.pdf!, app)} className={SMALL}>
                <FileDown className="w-3.5 h-3.5" /> Save as PDF
              </button>
            )}
            {step.open && (
              <button
                type="button"
                onClick={() => {
                  openTarget(step.open!, app);
                  if (innerWidth < 640 && !('panel' in step.open!)) app.setAiOpen(false);
                }}
                className={STEP_ACTION}
              >
                <SquareArrowOutUpRight className="w-3.5 h-3.5" /> Open
              </button>
            )}
            {step.undo && (
              <button type="button" onClick={step.undo} className={STEP_ACTION}>
                <Undo2 className="w-3.5 h-3.5" /> Undo
              </button>
            )}
          </div>
        )}
      </div>
    </li>
  );
}

const QuietStep = ({ step }: { step: Step }) => {
  const Icon = TOOL_ICONS[step.tool ?? ''] ?? Sparkles;
  return (
    <li className="chat-in flex items-center gap-2.5 min-h-7 text-[13px] text-[var(--ink-muted)]">
      <Icon className="w-3.5 h-3.5 shrink-0" />
      <span className="min-w-0 break-words">{step.label}</span>
    </li>
  );
};

/** What the assistant did, above what it says. Look-ups are listed as they happen and fold together at the end. */
function Steps({ steps, working }: { steps: Step[]; working: boolean }) {
  const [open, setOpen] = useState(false);
  const over = steps.filter((s) => s.state !== 'running');
  const quiet = over.filter((s) => !matters(s));
  const cards = over.filter(matters);
  if (!over.length) return null;
  const folds = !working && quiet.length > 1;
  return (
    <div className="mb-3 space-y-2" role="group" aria-label="What the assistant did">
      {folds && (
        <button type="button" onClick={() => setOpen(!open)} aria-expanded={open} className="min-h-8 flex items-center gap-1.5 text-[13px] text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer">
          <ChevronRight className={`w-3.5 h-3.5 transition-transform ${open ? 'rotate-90' : ''}`} /> {quiet.length} smaller steps
        </button>
      )}
      {(!folds || open) && quiet.length > 0 && (
        <ul className={folds ? 'pl-1.5 ml-1.5 border-l border-[var(--border-subtle)] [&>li]:pl-3' : ''}>
          {quiet.map((s) => (
            <QuietStep key={s.id} step={s} />
          ))}
        </ul>
      )}
      {cards.length > 0 && (
        <ul className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-elevated)] divide-y divide-[var(--border-subtle)]">
          {cards.map((s) => (
            <StepCard key={s.id} step={s} />
          ))}
        </ul>
      )}
    </div>
  );
}

/** The line that tells what is happening right now, with the seconds since the question. */
export function Working({ stage, since }: { stage: string; since: number }) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 500);
    return () => clearInterval(timer);
  }, []);
  const seconds = Math.floor((now - since) / 1000);
  return (
    <div className="flex items-center gap-2.5 min-h-8 text-sm text-[var(--ink-secondary)]">
      <LeafMark working />
      <span role="status">{stage}</span>
      {seconds > 1 && (
        <span aria-hidden="true" className="text-xs text-[var(--ink-muted)] tabular-nums">
          {seconds} s
        </span>
      )}
    </div>
  );
}

/** Gemini sends its text in lumps; this lets it flow in evenly. */
function useFlow(text: string, live: boolean): string {
  const still = !live || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const [shown, setShown] = useState(still ? text.length : 0);
  const behind = shown < text.length;
  useEffect(() => {
    if (!behind) return;
    const timer = setTimeout(() => setShown((n) => n + Math.max(3, Math.ceil((text.length - n) / 7))), 30);
    return () => clearTimeout(timer);
  }, [shown, behind, text]);
  // A new start (after a tool, or trying again) begins from nothing.
  useEffect(() => {
    if (!text) setShown(0);
  }, [text]);
  return text.slice(0, shown);
}

/** Spoken text without Markdown signs. */
export const plainText = (text: string) => text.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[*_`#$>|]/g, '');

export function speak(text: string, lang: UserSettings['tutorLang'], onEnd?: () => void) {
  speechSynthesis.cancel();
  const said = new SpeechSynthesisUtterance(plainText(text).slice(0, 3000));
  said.lang = speechLanguage(lang);
  if (onEnd) said.onend = said.onerror = onEnd;
  speechSynthesis.speak(said);
}

export function MessageView(props: {
  message: ChatMessage;
  question: string;
  working: boolean;
  last: boolean;
  onRetry?: () => void;
  onEdit: (text: string) => void;
  onLeave: () => void;
}) {
  const { message: m, question, working, last, onRetry, onEdit, onLeave } = props;
  const { state, searchIndex, activeContext, navigateToLeaf, addSavedNote, pinWebUpdate, setSettingsModalOpen } = useApp();
  const [copied, setCopied] = useState(false);
  const [saved, setSaved] = useState(false);
  const [pinned, setPinned] = useState(false);
  const [speaking, setSpeaking] = useState(false);
  const text = useFlow(m.failed ? '' : m.text, working);
  // Older messages keep their buttons out of the way until the pointer is there. Touch has no pointer, so they stay.
  const quiet = last ? '' : 'sm:opacity-0 group-hover:opacity-100 focus-within:opacity-100 transition-opacity';

  const copy = () => navigator.clipboard.writeText(plainText(m.text)).then(() => setCopied(true));

  if (m.role === 'user') {
    return (
      <div className="group chat-in flex items-center justify-end gap-1">
        {!m.voice && (
          <button type="button" onClick={() => onEdit(m.text)} title="Edit and ask again" aria-label="Edit and ask again" className={`${ACTION} shrink-0 sm:opacity-0 group-hover:opacity-100 focus-visible:opacity-100 transition-opacity`}>
            <Pencil className="w-3.5 h-3.5" />
          </button>
        )}
        <div className="max-w-[86%] rounded-2xl rounded-br-md px-4 py-2.5 text-[15px] leading-relaxed bg-[var(--accent-tint)] text-[var(--ink-primary)]">
          {m.quote && <p className="mb-2 pl-3 border-l-2 border-[var(--fact-border)] text-[13px] leading-snug text-[var(--ink-secondary)] line-clamp-4">{m.quote}</p>}
          <p className="whitespace-pre-wrap break-words">{m.text}</p>
        </div>
      </div>
    );
  }

  const openLesson = (id: string) => {
    navigateToLeaf(id);
    if (innerWidth < 640) onLeave();
  };
  const lessonOf = (id: string) => searchIndex.find((d) => d.kind === 'leaf' && d.leafId === id);
  const lessonId = activeContext?.leafId ?? m.lessons?.[0];
  const save = () => {
    const doc = lessonId ? lessonOf(lessonId) : undefined;
    addSavedNote({
      leafId: doc?.leafId ?? 'GENERAL',
      unitId: doc?.unitId ?? 'GENERAL',
      sectionNum: doc?.sectionNum,
      lessonTitle: doc?.title,
      question: (question || doc?.title || 'Study note').slice(0, 220),
      answer: m.text,
      mode: m.voice ? 'voice' : m.sources?.length ? 'web' : 'book',
      webSources: m.sources,
    });
    setSaved(true);
  };
  const action = (label: string, Icon: LucideIcon, onClick: () => void, off = false) => (
    <button key={label} type="button" onClick={onClick} disabled={off} title={label} aria-label={label} className={ACTION}>
      <Icon className={`w-4 h-4 ${off ? 'text-[var(--fact-border)]' : ''}`} />
    </button>
  );

  return (
    <div className="group min-w-0 text-[var(--ink-primary)]">
      {!!m.steps?.length && <Steps steps={m.steps} working={working} />}
      {m.failed ? (
        <>
        <div role="alert" className="chat-in flex gap-3 text-sm rounded-xl px-3 py-3 bg-[var(--trap-bg)] text-[var(--trap-ink)]">
          <AlertCircle className="w-4 h-4 mt-0.5 shrink-0" />
          <div className="min-w-0 break-words">
            {m.text}
            {onRetry && (
              <button type="button" onClick={onRetry} className="block min-h-8 font-semibold underline underline-offset-2 cursor-pointer">
                Try again
              </button>
            )}
            {last && m.limited && (
              <button type="button" onClick={() => setSettingsModalOpen(true)} className="block min-h-8 font-semibold underline underline-offset-2 cursor-pointer">
                Keys and limits
              </button>
            )}
          </div>
        </div>
        {last && question && (
          <section aria-label="Found without AI" className="chat-in mt-4 -mx-4">
            <h3 className="px-4 text-sm font-semibold">Found without AI</h3>
            <WebHits query={question.slice(0, 150)} limit={3} />
          </section>
        )}
        </>
      ) : (
        text && (
          <div className="chat-prose font-editorial text-base leading-[1.65]">
            <RichMarkdown text={text} className="break-words" options={{ hindiMode: state.settings.hindiMode, onLeafClick: openLesson }} />
          </div>
        )
      )}
      {!working && !m.failed && m.text && (
        <>
          {!!(m.lessons?.length || m.sources?.length) && (
            <div className="flex flex-wrap gap-2 mt-3">
              {m.lessons?.map((id) => (
                <button key={id} type="button" onClick={() => openLesson(id)} className={`${SMALL} max-w-full !rounded-full text-left`}>
                  <BookOpen className="w-3.5 h-3.5 shrink-0 text-[var(--accent-default)]" />
                  <span className="truncate">
                    §{lessonOf(id)?.sectionNum} {lessonOf(id)?.title}
                  </span>
                </button>
              ))}
              {m.sources?.slice(0, 6).map((s) => (
                <a key={s.url} href={s.url} target="_blank" rel="noreferrer" className={`${SMALL} max-w-full !rounded-full`}>
                  <ExternalLink className="w-3.5 h-3.5 shrink-0 text-[var(--worked-ink)]" /> <span className="truncate">{s.title}</span>
                </a>
              ))}
            </div>
          )}
          <div className={`flex items-center -ml-2.5 mt-1.5 ${quiet}`}>
            {action(copied ? 'Copied' : 'Copy', copied ? Check : Copy, copy, copied)}
            {action(saved ? 'Saved' : 'Save note', saved ? BookmarkCheck : BookmarkPlus, save, saved)}
            {'speechSynthesis' in window &&
              action(speaking ? 'Stop reading' : 'Read aloud', speaking ? Square : Volume2, () => {
                if (speaking) speechSynthesis.cancel();
                else speak(m.text, state.settings.tutorLang, () => setSpeaking(false));
                setSpeaking(!speaking);
              })}
            {!!m.sources?.length &&
              lessonId &&
              action(
                pinned ? 'Pinned to the lesson' : 'Pin to the lesson',
                Pin,
                () => {
                  pinWebUpdate({
                    leafId: lessonId,
                    unitId: lessonId.slice(0, 3),
                    title: (question || 'Web update').slice(0, 80),
                    summary: m.text.slice(0, 900),
                    sources: m.sources!,
                    verifiedDate: new Date(m.createdAt).toISOString().slice(0, 10),
                  });
                  setPinned(true);
                },
                pinned
              )}
            {/* Asking again would repeat a change, so only plain answers offer it. */}
            {onRetry && !m.steps?.some(matters) && action('Answer again', RotateCcw, onRetry)}
            {m.took !== undefined && <span className="ml-1.5 text-xs text-[var(--ink-muted)] tabular-nums">{m.took} s</span>}
          </div>
        </>
      )}
    </div>
  );
}
