import React, { useState } from 'react';
import {
  BookOpen,
  CheckCircle2,
  Eye,
  HelpCircle,
  MessageSquare,
  XCircle,
} from 'lucide-react';
import type { QuestionItem } from '../types';
import { renderInline, RichMarkdown } from '../lib/renderRichText';

interface QuestionCardProps {
  question: QuestionItem;
  indexLabel: string;
  savedAttempt?: { selected: string; correct: boolean };
  marksRight: number;
  marksWrong: number;
  accentDark?: string;
  onAttempt: (selected: string, isCorrect: boolean) => void;
  onJumpToLeaf?: (leafId: string) => void;
  onAskGemini?: (q: QuestionItem, selected?: string) => void;
}

export function isOptionCorrect(selected: string, answer: string): boolean {
  if (!answer) return false;
  if (answer.toLowerCase() === 'open') return true;
  const accepted = answer
    .split(/[&,\s]+/)
    .map((s) => s.trim().toUpperCase())
    .filter(Boolean);
  return accepted.includes(selected.toUpperCase());
}

export function QuestionCard({
  question,
  indexLabel,
  savedAttempt,
  marksRight,
  marksWrong,
  accentDark = '#2E6A3E',
  onAttempt,
  onJumpToLeaf,
  onAskGemini,
}: QuestionCardProps) {
  const [selected, setSelected] = useState<string | null>(savedAttempt?.selected || null);
  const [revealed, setRevealed] = useState<boolean>(Boolean(savedAttempt));

  const handleSelect = (lbl: string) => {
    if (revealed) return;
    setSelected(lbl);
    setRevealed(true);
    onAttempt(lbl, isOptionCorrect(lbl, question.answer));
  };

  const correctNow = selected ? isOptionCorrect(selected, question.answer) : false;

  const badgeStyle =
    question.kind === 'pyq'
      ? 'border border-[#A02E4E] text-[#A02E4E] bg-transparent'
      : question.kind === 'ai'
        ? 'bg-amber-500/15 text-amber-800 dark:text-amber-300 border border-amber-500/40'
        : question.kind === 'exercise'
          ? 'bg-[var(--bg-subtle)] text-[var(--ink-primary)] border border-[var(--border-strong)]'
          : 'text-white';

  return (
    <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 sm:p-5 space-y-3.5">
      {/* Header row */}
      <div className="flex items-center justify-between gap-2 flex-wrap">
        <div className="flex items-center gap-2 flex-wrap">
          <span
            style={
              question.kind !== 'pyq' && question.kind !== 'ai' && question.kind !== 'exercise'
                ? { backgroundColor: accentDark }
                : undefined
            }
            className={`px-2.5 py-0.5 rounded-lg text-xs font-mono-code font-bold ${badgeStyle}`}
          >
            {indexLabel}
          </span>
          {question.kind === 'pyq' && (
            <span className="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-[#F9E7ED] text-[#A02E4E]">
              2016 T-3 PYQ (Old Pattern)
            </span>
          )}
          {question.kind === 'ai' && (
            <span className="text-[11px] font-medium px-2 py-0.5 rounded bg-[var(--bg-subtle)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]">
              Extra Practice
            </span>
          )}
          {question.topic && (
            <span className="text-xs font-medium text-[var(--ink-muted)]">
              {renderInline(question.topic)}
            </span>
          )}
        </div>
        {revealed && selected && (
          <span
            className={`text-xs font-mono-code font-bold px-2 py-0.5 rounded-full ${
              correctNow
                ? 'bg-emerald-100 text-emerald-800'
                : 'bg-rose-100 text-rose-800'
            }`}
          >
            {correctNow ? `+${marksRight}` : `−${marksWrong}`}
          </span>
        )}
      </div>

      {/* Stem */}
      <div className="text-[0.98rem] leading-relaxed font-medium text-[var(--ink-primary)]">
        <RichMarkdown text={question.stem} />
      </div>

      {question.stemFigure && (
        <div className="rounded-xl border border-[var(--border-subtle)] bg-white p-3 flex justify-center">
          <img
            src={question.stemFigure.url}
            alt="Question figure"
            loading="lazy"
            className="max-h-72 object-contain rounded"
          />
        </div>
      )}

      {/* Options */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
        {question.options.map((opt) => {
          const isPicked = selected === opt.label;
          const isAns = isOptionCorrect(opt.label, question.answer);
          let cls =
            'border-[var(--border-subtle)] bg-[var(--bg-canvas)] hover:border-[var(--border-strong)] hover:bg-[var(--bg-subtle)]/70';

          if (revealed) {
            if (isAns) {
              cls = 'border-emerald-600 bg-emerald-500/12 text-[var(--ink-primary)]';
            } else if (isPicked && !isAns) {
              cls = 'border-rose-600 bg-rose-500/12 text-[var(--ink-primary)]';
            } else {
              cls = 'border-[var(--border-subtle)] opacity-70';
            }
          }

          return (
            <button
              key={opt.label}
              type="button"
              onClick={() => handleSelect(opt.label)}
              disabled={revealed}
              className={`text-left px-3.5 py-2.5 rounded-xl border transition-all flex items-start gap-2.5 text-sm ${
                revealed ? 'cursor-default' : 'cursor-pointer'
              } ${cls}`}
            >
              <span className="w-6 h-6 rounded-full border border-current/25 flex items-center justify-center font-mono-code text-xs font-bold shrink-0 mt-0.5">
                {opt.label}
              </span>
              <span className="flex-1 leading-snug">{renderInline(opt.text)}</span>
              {revealed && isAns && (
                <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
              )}
              {revealed && isPicked && !isAns && (
                <XCircle className="w-4 h-4 text-rose-600 shrink-0 mt-0.5" />
              )}
            </button>
          );
        })}
      </div>

      {/* Reveal without picking OR Post-Answer Explanation */}
      {!revealed ? (
        <div className="flex items-center justify-end pt-1">
          <button
            type="button"
            onClick={() => setRevealed(true)}
            className="text-xs font-semibold text-[var(--ink-muted)] hover:text-[var(--ink-primary)] flex items-center gap-1 cursor-pointer"
          >
            <Eye className="w-3.5 h-3.5" /> Reveal Answer
          </button>
        </div>
      ) : (
        <div className="rounded-xl bg-[var(--bg-subtle)]/70 border border-[var(--border-subtle)] p-3.5 text-sm space-y-2">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="font-semibold text-[var(--ink-primary)] flex items-center gap-1.5">
              <HelpCircle className="w-4 h-4 text-[#2E6A3E]" />
              <span>
                Answer:{' '}
                <span className="font-mono-code text-[#2E6A3E]">{question.answer}</span>
                {question.answerText ? ` — ${question.answerText}` : ''}
              </span>
            </div>
            <div className="flex items-center gap-2">
              {question.leafId && onJumpToLeaf && (
                <button
                  type="button"
                  onClick={() => onJumpToLeaf(question.leafId!)}
                  className="text-xs font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 cursor-pointer"
                >
                  <BookOpen className="w-3.5 h-3.5" /> Revise Section
                </button>
              )}
              {onAskGemini && (
                <button
                  type="button"
                  onClick={() => onAskGemini(question, selected || undefined)}
                  className="text-xs font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 cursor-pointer"
                >
                  <MessageSquare className="w-3.5 h-3.5" /> Explain this answer
                </button>
              )}
            </div>
          </div>
          {question.explanation && (
            <div className="text-[var(--ink-secondary)] text-[0.9rem] leading-relaxed">
              <RichMarkdown text={question.explanation} />
            </div>
          )}
        </div>
      )}
    </div>
  );
}
