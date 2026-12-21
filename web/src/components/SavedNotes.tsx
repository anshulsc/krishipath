import React, { useState } from 'react';
import { Plus, Search } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { useKeys } from '../lib/geminiKeys';
import { NoteForm, NotesList, useNewNote } from './Notes';
import { FIELD, PRIMARY, SECONDARY } from './ui';

/** The student's saved notes, in the assistant's panel. Works without an API key. */
export function SavedNotes() {
  const { state, activeContext, triggerAiChat } = useApp();
  const hasKey = useKeys().length > 0;
  const [here, setHere] = useState(false);
  const [search, setSearch] = useState('');
  const [writing, setWriting] = useState(false);
  const add = useNewNote();
  const notes = state.savedNotes;
  const onLesson = notes.filter((n) => n.leafId === activeContext?.leafId);
  const wanted = search.trim().toLowerCase();
  const shown = (here ? onLesson : notes).filter((n) => `${n.question} ${n.answer} ${n.lessonTitle ?? ''}`.toLowerCase().includes(wanted));
  const scope = (label: string, on: boolean, pick: () => void) => (
    <button type="button" aria-pressed={on} onClick={pick} className={`${SECONDARY} !px-3 ${on ? '!border-[var(--accent-default)] !text-[var(--accent-default)] !font-semibold' : ''}`}>
      {label}
    </button>
  );
  return (
    <div className="chat-scroll flex-1 min-h-0 overflow-y-auto">
      <div className="max-w-3xl mx-auto px-4 pt-2 pb-6 space-y-4">
        <div className="flex items-center justify-between gap-3">
          <h2 className="font-editorial text-2xl font-semibold">Saved notes</h2>
          {!writing && (
            <button type="button" onClick={() => setWriting(true)} className={PRIMARY}>
              <Plus className="w-4 h-4" /> New note
            </button>
          )}
        </div>
        {writing && (
          <div className="rounded-xl border border-[var(--border-strong)] p-3">
            <NoteForm
              lesson={activeContext?.leafTitle}
              onCancel={() => setWriting(false)}
              onSave={(note) => {
                add(note);
                setWriting(false);
              }}
            />
          </div>
        )}
        {notes.length > 0 && (
          <>
            <div className="relative">
              <Search className="w-4 h-4 text-[var(--ink-muted)] absolute left-3 top-3.5" />
              <input type="search" value={search} onChange={(e) => setSearch(e.target.value)} aria-label="Search the notes" placeholder="Search the notes" className={`${FIELD} !pl-9`} />
            </div>
            {activeContext && (
              <div className="flex flex-wrap gap-2">
                {scope(`All ${notes.length}`, !here, () => setHere(false))}
                {scope(`This lesson ${onLesson.length}`, here, () => setHere(true))}
              </div>
            )}
          </>
        )}
        <NotesList notes={shown} showLesson />
        {shown.length === 0 && (
          <div className="py-6 text-sm text-[var(--ink-secondary)] space-y-3">
            <p>
              {wanted
                ? 'No note has these words.'
                : 'Mark words in a lesson and choose Note, or save any answer of the assistant. Notes show up here, on the lesson page and in the chapter PDF.'}
            </p>
            {!wanted && activeContext && hasKey && (
              <button type="button" onClick={() => triggerAiChat('Write a short revision note of the open lesson and save it to my notes.')} className={SECONDARY}>
                Let the assistant write one on §{activeContext.sectionNum}
              </button>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
