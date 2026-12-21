import React, { useEffect, useRef, useState } from 'react';
import { AudioLines, Check, CircleHelp, Copy, GraduationCap, ListPlus, Loader2, Mic, Pencil, Plus, RotateCcw, Sparkles, StickyNote, Trash2 } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { canDictate, dictate } from '../lib/dictation';
import { tidyNote, type NoteDraft } from '../lib/gemini';
import { useKeys } from '../lib/geminiKeys';
import { aiErrorMessage } from '../lib/oneLinerAi';
import { RichMarkdown } from '../lib/renderRichText';
import type { SavedAiNote } from '../types';
import { day, FIELD, ICON_BUTTON, PRIMARY, SECONDARY, SMALL, time } from './ui';

const HOW: Record<SavedAiNote['mode'], string> = { book: '', hybrid: '', web: ', from the web', voice: ', from a voice call' };

/** Writes or changes a note: typed or spoken in rough, and tidied by the assistant on request. */
export function NoteForm(props: { start?: NoteDraft; lesson?: string; onSave: (note: NoteDraft) => void; onCancel: () => void; children?: React.ReactNode }) {
  const { settings } = useApp().state;
  const hasKey = useKeys().length > 0;
  const [question, setQuestion] = useState(props.start?.question ?? '');
  const [answer, setAnswer] = useState(props.start?.answer ?? '');
  const [busy, setBusy] = useState<'' | 'tidy' | 'listen'>('');
  const [error, setError] = useState('');

  const tidy = async () => {
    setBusy('tidy');
    setError('');
    try {
      const clean = await tidyNote(settings, { question, answer }, props.lesson);
      setQuestion(clean.question);
      setAnswer(clean.answer);
    } catch (e) {
      setError(aiErrorMessage(e));
    } finally {
      setBusy('');
    }
  };
  return (
    <form
      className="space-y-2"
      onSubmit={(e) => {
        e.preventDefault();
        props.onSave({ question: question.trim() || props.lesson || 'Study note', answer: answer.trim() });
      }}
    >
      <input className={FIELD} value={question} onChange={(e) => setQuestion(e.target.value)} aria-label="Heading or question" placeholder="Heading or question" maxLength={220} />
      <textarea className={`${FIELD} resize-y`} rows={5} value={answer} onChange={(e) => setAnswer(e.target.value)} aria-label="Note" placeholder="Write in rough, or speak" required />
      {error && (
        <p role="alert" className="text-sm rounded-md px-3 py-2 bg-[var(--trap-bg)] text-[var(--trap-ink)]">
          {error}
        </p>
      )}
      <div className="flex flex-wrap gap-2">
        <button type="submit" disabled={!!busy || !answer.trim()} className={PRIMARY}>
          Save note
        </button>
        {canDictate && (
          <button
            type="button"
            disabled={!!busy}
            onClick={() => {
              setBusy('listen');
              dictate(
                settings.tutorLang,
                (said) => setAnswer((now) => (now ? `${now}\n${said}` : said)),
                () => setBusy('')
              );
            }}
            className={SECONDARY}
          >
            <Mic className={`w-4 h-4 ${busy === 'listen' ? 'text-[var(--trap-border)] animate-pulse' : ''}`} /> {busy === 'listen' ? 'Listening' : 'Speak'}
          </button>
        )}
        {hasKey && (
          <button type="button" onClick={tidy} disabled={!!busy || !answer.trim()} className={SECONDARY}>
            {busy === 'tidy' ? <Loader2 className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />} Tidy up
          </button>
        )}
        {props.children}
        <button type="button" onClick={props.onCancel} className={SECONDARY}>
          Cancel
        </button>
      </div>
    </form>
  );
}

function NoteCard({ note, showLesson, onDelete }: { note: SavedAiNote; showLesson: boolean; onDelete: () => void }) {
  const { state, navigateToLeaf, updateSavedNote, triggerAiChat } = useApp();
  const hasKey = useKeys().length > 0;
  const [editing, setEditing] = useState(false);
  const [history, setHistory] = useState(false);
  const [copied, setCopied] = useState(false);
  const words = `${note.question}\n${note.answer}`;

  if (editing) {
    return (
      <li className="rounded-xl border border-[var(--border-strong)] p-3">
        <NoteForm
          start={note}
          lesson={note.lessonTitle}
          onCancel={() => setEditing(false)}
          onSave={(next) => {
            updateSavedNote(note.id, next, 'you');
            setEditing(false);
          }}
        />
      </li>
    );
  }
  return (
    <li className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-elevated)] p-4 text-[15px]">
      <div className="flex items-start gap-2">
        <h3 className="flex-1 min-w-0 font-semibold leading-snug break-words">{note.question}</h3>
        <div className="flex -mt-1.5 -mr-2">
          <button type="button" onClick={() => navigator.clipboard.writeText(`${note.question}\n\n${note.answer}`).then(() => setCopied(true))} title="Copy" aria-label="Copy the note" className={ICON_BUTTON}>
            {copied ? <Check className="w-4 h-4 text-[var(--fact-border)]" /> : <Copy className="w-4 h-4" />}
          </button>
          <button type="button" onClick={() => setEditing(true)} title="Edit" aria-label={`Edit the note: ${note.question}`} className={ICON_BUTTON}>
            <Pencil className="w-4 h-4" />
          </button>
          <button type="button" onClick={onDelete} title="Delete" aria-label={`Delete the note: ${note.question}`} className={ICON_BUTTON}>
            <Trash2 className="w-4 h-4" />
          </button>
        </div>
      </div>
      <RichMarkdown text={note.answer} className="mt-2 leading-relaxed break-words" options={{ hindiMode: state.settings.hindiMode, onLeafClick: (id) => navigateToLeaf(id, { subTab: 'notes' }) }} />
      {!!note.webSources?.length && (
        <p className="mt-2 text-xs flex flex-wrap gap-x-3">
          {note.webSources.slice(0, 3).map((s) => (
            <a key={s.url} href={s.url} target="_blank" rel="noreferrer" className="text-[var(--worked-ink)] underline underline-offset-2">
              {s.domain || s.title}
            </a>
          ))}
        </p>
      )}
      {hasKey && (
        <div className="flex flex-wrap gap-2 mt-3">
          <button type="button" onClick={() => triggerAiChat('Make one-liners from this note.', { selectedText: words, skill: 'add-facts' })} className={SMALL}>
            <ListPlus className="w-3.5 h-3.5" /> Make one-liners
          </button>
          <button type="button" onClick={() => triggerAiChat('Quiz me on this note, one question at a time.', { selectedText: words })} className={SMALL}>
            <CircleHelp className="w-3.5 h-3.5" /> Quiz me
          </button>
        </div>
      )}
      <p className="mt-3 text-xs text-[var(--ink-muted)]">
        {showLesson && note.leafId !== 'GENERAL' && (
          <>
            <button type="button" onClick={() => navigateToLeaf(note.leafId, { subTab: 'notes' })} className="text-left text-[var(--accent-default)] hover:underline cursor-pointer">
              §{note.sectionNum} {note.lessonTitle}
            </button>
            <br />
          </>
        )}
        {day(note.createdAt)}
        {HOW[note.mode]}
        {!!note.past?.length && (
          <button type="button" aria-expanded={history} onClick={() => setHistory(!history)} className="ml-2 min-h-8 underline underline-offset-2 cursor-pointer">
            Edited {note.past.length === 1 ? 'once' : `${note.past.length} times`}
          </button>
        )}
      </p>
      {history && (
        <ol aria-label="Earlier versions" className="mt-1 rounded-lg bg-[var(--bg-subtle)] p-3 space-y-3 text-sm">
          {[...note.past!].reverse().map((p) => (
            <li key={p.at}>
              <p className="text-xs text-[var(--ink-muted)]">
                Until {day(p.at)}, {time(p.at)}, changed by {p.by === 'you' ? 'you' : 'the assistant'}
              </p>
              <p className="font-medium">{p.question}</p>
              <p className="whitespace-pre-wrap break-words text-[var(--ink-secondary)]">{p.answer}</p>
              <button type="button" onClick={() => updateSavedNote(note.id, { question: p.question, answer: p.answer }, 'you')} className={`${SMALL} mt-1.5`}>
                <RotateCcw className="w-3.5 h-3.5" /> Bring back
              </button>
            </li>
          ))}
        </ol>
      )}
    </li>
  );
}

/** Notes as cards. A deleted one can be brought back until the list is left. */
export function NotesList({ notes, showLesson = false }: { notes: SavedAiNote[]; showLesson?: boolean }) {
  const { addSavedNote, removeSavedNote } = useApp();
  const [gone, setGone] = useState<SavedAiNote | null>(null);
  return (
    <>
      {gone && (
        <p role="status" className="text-sm rounded-md px-3 py-2 bg-[var(--fact-bg)] text-[var(--fact-ink)]">
          Note deleted.
          <button
            type="button"
            onClick={() => {
              addSavedNote(gone);
              setGone(null);
            }}
            className="ml-2 font-semibold underline underline-offset-2 cursor-pointer"
          >
            Undo
          </button>
        </p>
      )}
      <ul className="space-y-3">
        {[...notes]
          .sort((x, y) => y.createdAt - x.createdAt)
          .map((n) => (
            <NoteCard
              key={n.id}
              note={n}
              showLesson={showLesson}
              onDelete={() => {
                removeSavedNote(n.id);
                setGone(n);
              }}
            />
          ))}
      </ul>
    </>
  );
}

/** Saves a note on a lesson, or in the general notebook when none is open. */
export function useNewNote() {
  const { activeContext: open, addSavedNote } = useApp();
  return (note: NoteDraft) =>
    addSavedNote({
      ...note,
      leafId: open?.leafId ?? 'GENERAL',
      unitId: open?.unitId ?? 'GENERAL',
      sectionNum: open?.sectionNum,
      lessonTitle: open?.leafTitle,
      mode: 'book',
    });
}

/** A form over the page, for a note on marked words. */
export function NoteDialog({ quote, onClose }: { quote: string; onClose: () => void }) {
  const { activeContext, addCustomCards } = useApp();
  const add = useNewNote();
  const box = useRef<HTMLDialogElement>(null);
  useEffect(() => box.current!.showModal(), []);
  return (
    <dialog ref={box} onClose={onClose} aria-label="Note on the marked words" className="m-auto w-[min(32rem,calc(100vw-2rem))] rounded-2xl border border-[var(--border-strong)] bg-[var(--bg-surface)] text-[var(--ink-primary)] p-4 backdrop:bg-black/45">
      <NoteForm start={{ question: '', answer: quote }} lesson={activeContext?.leafTitle} onSave={(note) => (add(note), onClose())} onCancel={onClose}>
        <button
          type="button"
          onClick={() => {
            addCustomCards([
              {
                deck: 'my-cards',
                unitId: activeContext?.unitId ?? 'GEN',
                bookId: activeContext?.bookId ?? 'prelims',
                leafId: activeContext?.leafId ?? '',
                sectionNum: activeContext?.sectionNum ?? '',
                front: `Recall from ${activeContext?.leafTitle ?? 'your notes'}`,
                back: quote,
                tag: 'My Cards',
              },
            ]);
            onClose();
          }}
          className={SECONDARY}
        >
          Save as card
        </button>
      </NoteForm>
    </dialog>
  );
}

/** What the assistant can do with the open lesson. */
export function LessonHelp({ onNote }: { onNote: () => void }) {
  const { triggerAiChat, triggerAiVoice } = useApp();
  const help: [string, React.ReactNode, () => void][] = [
    ['Explain', <GraduationCap className="w-4 h-4" />, () => triggerAiChat('Explain the open lesson.', { skill: 'explain-lesson' })],
    ['Talk it through', <AudioLines className="w-4 h-4" />, () => triggerAiVoice('explain-lesson')],
    ['Quiz me', <CircleHelp className="w-4 h-4" />, () => triggerAiChat('Quiz me on the open lesson, one question at a time.', { skill: 'quiz' })],
    ['Make one-liners', <ListPlus className="w-4 h-4" />, () => triggerAiChat('Make one-liners from the open lesson.')],
    ['Write a note', <StickyNote className="w-4 h-4" />, onNote],
  ];
  return (
    <div className="flex flex-wrap gap-x-5 gap-y-1 mt-4 font-sans-ui no-print">
      {help.map(([label, icon, act]) => (
        <button key={label} type="button" onClick={act} className="min-h-10 inline-flex items-center gap-1.5 text-[13px] font-medium text-[var(--accent-default)] hover:underline underline-offset-4 cursor-pointer">
          {icon} {label}
        </button>
      ))}
    </div>
  );
}

/** The student's notes at the end of a lesson. */
export function LessonNotes({ notes, writing, onWriting }: { notes: SavedAiNote[]; writing: boolean; onWriting: (on: boolean) => void }) {
  const { activeContext } = useApp();
  const add = useNewNote();
  const section = useRef<HTMLElement>(null);
  useEffect(() => {
    if (writing) section.current?.scrollIntoView({ block: 'center' });
  }, [writing]);
  // Stays after the last note is deleted, for its Undo.
  const used = useRef(false);
  used.current ||= notes.length > 0;
  if (!used.current && !writing) return null;
  return (
    <section ref={section} aria-label="Your notes on this lesson" className="pt-6 border-t border-[var(--border-subtle)] font-sans-ui space-y-3">
      <div className="flex items-center justify-between gap-2">
        <h2 className="font-editorial text-xl font-semibold">Your notes on this lesson</h2>
        {!writing && (
          <button type="button" onClick={() => onWriting(true)} className={SECONDARY}>
            <Plus className="w-4 h-4" /> New note
          </button>
        )}
      </div>
      {writing && (
        <div className="rounded-xl border border-[var(--border-strong)] p-3">
          <NoteForm lesson={activeContext?.leafTitle} onCancel={() => onWriting(false)} onSave={(note) => (add(note), onWriting(false))} />
        </div>
      )}
      <NotesList notes={notes} />
    </section>
  );
}
