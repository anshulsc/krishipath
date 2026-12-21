import React, { useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  Eye,
  EyeOff,
  FileSpreadsheet,
  Globe,
  Image as ImageIcon,
  Landmark,
  Languages,
  MessageSquare,
  Search,
  Sigma,
  X,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { loadVaults } from '../lib/data';
import { renderInline } from '../lib/renderRichText';
import type { VaultsData } from '../types';
import { FormulaCalculators } from './FormulaCalculators';
import { IcarMap } from './IcarMap';
import { QuestionCard } from './QuestionCard';

type VaultTab = 'formulas' | 'atlas' | 'glossary' | 'institutions' | 'pyq' | 'icar';

export function VaultsExplorer() {
  const { state, navigateToLeaf, recordPracticeAnswer, triggerAiChat } = useApp();
  const [vaults, setVaults] = useState<VaultsData | null>(null);
  const [tab, setTab] = useState<VaultTab>('formulas');
  const [query, setQuery] = useState('');
  const [atlasCat, setAtlasCat] = useState('All');
  const [atlasQuiz, setAtlasQuiz] = useState(false);
  const [revealedIds, setRevealedIds] = useState<Record<string, boolean>>({});
  const [lightbox, setLightbox] = useState<VaultsData['pictureAtlas'][number] | null>(null);
  const [pyqSec, setPyqSec] = useState('All');

  useEffect(() => {
    loadVaults().then(setVaults).catch(console.error);
  }, []);

  const qLow = query.trim().toLowerCase();

  const atlasCategories = useMemo(() => {
    if (!vaults) return ['All'];
    return ['All', ...Array.from(new Set(vaults.pictureAtlas.map((f) => f.category)))];
  }, [vaults]);

  const pyqSections = useMemo(() => {
    if (!vaults) return ['All'];
    return ['All', ...Array.from(new Set(vaults.pyqBank.map((p) => p.section)))];
  }, [vaults]);

  if (!vaults) {
    return (
      <div className="p-12 text-center text-sm text-[var(--ink-muted)]">
        Loading Reference Library, 304-Figure Atlas & 2016 PYQ Archive…
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 py-6 pb-24 space-y-6">
      {/* Header + Search */}
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 pb-5 border-b border-[var(--border-subtle)]">
        <div>
          <div className="text-[11px] font-mono-code uppercase tracking-wider text-[var(--ink-muted)]">
            Reference Library & Appendices
          </div>
          <h1 className="font-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)] mt-0.5">
            Formulas, Picture Atlas, Bilingual Glossary & 2016 Paper
          </h1>
        </div>

        <div className="relative w-full md:w-80">
          <Search className="w-4 h-4 text-[var(--ink-muted)] absolute left-3 top-2.5" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Filter current reference tab (English or हिंदी)…"
            className="w-full pl-9 pr-3 py-2 rounded-md bg-[var(--bg-surface)] border border-[var(--border-strong)] text-sm text-[var(--ink-primary)] outline-none focus:border-[#2E6A3E]"
          />
        </div>
      </div>

      {/* Sub-Tabs */}
      <div className="flex items-center gap-1.5 overflow-x-auto pb-2 border-b border-[var(--border-subtle)]">
        {(
          [
            { id: 'formulas', label: 'Formulas, Sci Names & Calculators', icon: <Sigma className="w-4 h-4" /> },
            { id: 'atlas', label: `Picture Atlas (${vaults.pictureAtlas.length})`, icon: <ImageIcon className="w-4 h-4" /> },
            { id: 'glossary', label: `Glossary & Abbr (${vaults.glossary.length + vaults.abbreviations.length})`, icon: <Languages className="w-4 h-4" /> },
            { id: 'institutions', label: 'Institutes, Varieties & Schemes', icon: <Landmark className="w-4 h-4" /> },
            { id: 'pyq', label: `2016 Official PYQ Bank (${vaults.pyqBank.length})`, icon: <FileSpreadsheet className="w-4 h-4" /> },
            { id: 'icar', label: 'ICAR Website', icon: <Globe className="w-4 h-4" /> },
          ] as const
        ).map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => setTab(t.id)}
            className={`flex items-center gap-1.5 px-3.5 py-2 rounded-md text-xs font-semibold shrink-0 cursor-pointer transition-colors ${
              tab === t.id
                ? 'bg-[#2E6A3E] text-white'
                : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
            }`}
          >
            {t.icon}
            {t.label}
          </button>
        ))}
      </div>

      {tab === 'icar' && <IcarMap query={query} />}

      {/* ==================== TAB 1: FORMULAS & CALCULATORS ==================== */}
      {tab === 'formulas' && (
        <div className="space-y-8">
          <FormulaCalculators />

          {/* Verified Formula Table */}
          <section className="space-y-3">
            <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              Verified Equations & Measurement Scope
            </h2>
            <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-x-auto">
              <table className="w-full text-left text-xs border-collapse">
                <thead>
                  <tr className="bg-[var(--bg-subtle)] border-b border-[var(--border-subtle)] uppercase text-[var(--ink-muted)]">
                    <th className="py-2.5 px-3">Domain</th>
                    <th className="py-2.5 px-3">Equation</th>
                    <th className="py-2.5 px-3">Formula</th>
                    <th className="py-2.5 px-3">Symbols, Units & Caution</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border-subtle)]">
                  {vaults.formulas
                    .filter(
                      (f) =>
                        !qLow ||
                        `${f.category} ${f.name} ${f.explanation}`.toLowerCase().includes(qLow)
                    )
                    .map((f, idx) => (
                      <tr key={idx} className="hover:bg-[var(--bg-subtle)]/40">
                        <td className="py-3 px-3 font-bold text-[#6A3E87] align-top">{f.category}</td>
                        <td className="py-3 px-3 font-semibold text-[var(--ink-primary)] align-top">{f.name}</td>
                        <td className="py-3 px-3 align-top text-sm">{renderInline(f.formula)}</td>
                        <td className="py-3 px-3 text-[var(--ink-secondary)] align-top leading-relaxed">
                          {renderInline(f.explanation)}
                        </td>
                      </tr>
                    ))}
                </tbody>
              </table>
            </div>
          </section>

          {/* Scientific Names */}
          <section className="space-y-3">
            <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              Crops, Weeds, Pests, Diseases & Fish — Scientific Names ({vaults.scientificNames.length})
            </h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
              {vaults.scientificNames
                .filter(
                  (s) =>
                    !qLow ||
                    `${s.group} ${s.commonName} ${s.scientificName}`.toLowerCase().includes(qLow)
                )
                .map((s, idx) => (
                  <div
                    key={idx}
                    className="p-3 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] flex items-center justify-between gap-2 text-xs"
                  >
                    <div>
                      <span className="text-[10px] font-bold uppercase text-[#2E6A3E] block">
                        {s.group}
                      </span>
                      <span className="font-semibold text-[var(--ink-primary)]">{s.commonName}</span>
                    </div>
                    <span className="italic font-editorial text-sm text-[var(--ink-secondary)] text-right">
                      {s.scientificName}
                    </span>
                  </div>
                ))}
            </div>
          </section>
        </div>
      )}

      {/* ==================== TAB 2: 304-FIGURE PICTURE ATLAS ==================== */}
      {tab === 'atlas' && (
        <div className="space-y-4">
          <div className="flex items-center justify-between gap-3 flex-wrap">
            <div className="flex items-center gap-1.5 flex-wrap">
              {atlasCategories.map((cat) => (
                <button
                  key={cat}
                  type="button"
                  onClick={() => setAtlasCat(cat)}
                  className={`px-3 py-1 rounded-full text-xs font-semibold cursor-pointer ${
                    atlasCat === cat
                      ? 'bg-[#1B6B66] text-white'
                      : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                  }`}
                >
                  {cat}
                </button>
              ))}
            </div>
            <button
              type="button"
              onClick={() => {
                setAtlasQuiz((a) => !a);
                setRevealedIds({});
              }}
              className={`flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-xs font-bold cursor-pointer ${
                atlasQuiz
                  ? 'bg-[#1B6B66] text-white'
                  : 'bg-[var(--bg-surface)] border border-[var(--border-strong)] text-[var(--ink-primary)]'
              }`}
            >
              {atlasQuiz ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              {atlasQuiz ? 'Picture-ID Quiz ON' : 'Picture-ID Quiz Mode'}
            </button>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {vaults.pictureAtlas
              .filter(
                (f) =>
                  (atlasCat === 'All' || f.category === atlasCat) &&
                  (!qLow ||
                    `${f.figId} ${f.caption} ${f.chapterTitle} ${f.leafTitle}`
                      .toLowerCase()
                      .includes(qLow))
              )
              .map((fig) => {
                const hidden = atlasQuiz && !revealedIds[fig.figId];
                return (
                  <div
                    key={fig.figId}
                    className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-hidden flex flex-col"
                  >
                    <div
                      onClick={() => setLightbox(fig)}
                      className="h-52 bg-white p-3 flex items-center justify-center cursor-zoom-in"
                    >
                      <img
                        src={fig.url}
                        alt={fig.caption}
                        loading="lazy"
                        className="max-h-full max-w-full object-contain"
                      />
                    </div>
                    <div className="p-3.5 border-t border-[var(--border-subtle)] text-xs flex-1 flex flex-col justify-between gap-2">
                      {hidden ? (
                        <button
                          type="button"
                          onClick={() =>
                            setRevealedIds((prev) => ({ ...prev, [fig.figId]: true }))
                          }
                          className="py-2 rounded-xl bg-[var(--bg-subtle)] font-bold text-[var(--ink-primary)] cursor-pointer"
                        >
                          Tap to Identify ({fig.category})
                        </button>
                      ) : (
                        <div>
                          <div className="flex items-center justify-between gap-1 mb-1">
                            <span className="font-mono-code font-bold text-[#1B6B66]">
                              {fig.figId}
                            </span>
                            <span className="text-[10px] px-2 py-0.5 rounded-full bg-[var(--bg-subtle)] text-[var(--ink-muted)]">
                              {fig.chapterTitle}
                            </span>
                          </div>
                          <p className="text-[var(--ink-primary)] leading-relaxed line-clamp-3">
                            {fig.caption}
                          </p>
                        </div>
                      )}
                      <div className="flex items-center justify-between pt-1">
                        {fig.leafId && (
                          <button
                            type="button"
                            onClick={() => navigateToLeaf(fig.leafId, { subTab: 'notes' })}
                            className="text-[11px] font-semibold text-[#2E6A3E] hover:underline cursor-pointer"
                          >
                            §{fig.sectionNum || fig.leafId} Notes →
                          </button>
                        )}
                        <button
                          type="button"
                          onClick={() =>
                            triggerAiChat(
                              `Explain diagram ${fig.figId} (${fig.caption}) and tell me what ICAR exam questions test this visual.`,
                              { mode: 'book' }
                            )
                          }
                          className="text-[11px] font-semibold text-[#2E6A3E] hover:underline flex items-center gap-1 ml-auto cursor-pointer"
                        >
                          <MessageSquare className="w-3 h-3" /> Ask Assistant
                        </button>
                      </div>
                    </div>
                  </div>
                );
              })}
          </div>
        </div>
      )}

      {/* ==================== TAB 3: GLOSSARY & ABBREVIATIONS ==================== */}
      {tab === 'glossary' && (
        <div className="space-y-8">
          <section className="space-y-3">
            <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              English–Hindi Exam Glossary ({vaults.glossary.length} Defined Terms)
            </h2>
            <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-x-auto">
              <table className="w-full text-left text-xs border-collapse">
                <thead>
                  <tr className="bg-[var(--bg-subtle)] border-b border-[var(--border-subtle)] uppercase text-[var(--ink-muted)]">
                    <th className="py-2.5 px-3">English Term</th>
                    <th className="py-2.5 px-3">Hindi Equivalent</th>
                    <th className="py-2.5 px-3">Meaning & Exam Scope</th>
                    <th className="py-2.5 px-3">Leaf</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border-subtle)]">
                  {vaults.glossary
                    .filter(
                      (g) =>
                        !qLow ||
                        `${g.term} ${g.hindi} ${g.meaning}`.toLowerCase().includes(qLow)
                    )
                    .map((g, idx) => (
                      <tr key={idx} className="hover:bg-[var(--bg-subtle)]/40">
                        <td className="py-2.5 px-3 font-bold text-[var(--ink-primary)] align-top">
                          {g.term}
                        </td>
                        <td className="py-2.5 px-3 font-hindi text-[#2E6A3E] font-medium align-top">
                          {g.hindi}
                        </td>
                        <td className="py-2.5 px-3 text-[var(--ink-secondary)] leading-relaxed align-top">
                          {renderInline(g.meaning)}
                        </td>
                        <td className="py-2.5 px-3 align-top">
                          {g.leafId && (
                            <button
                              type="button"
                              onClick={() => navigateToLeaf(g.leafId)}
                              className="font-mono-code text-[11px] font-semibold text-[#3A4A9C] hover:underline cursor-pointer"
                            >
                              {g.leafId}
                            </button>
                          )}
                        </td>
                      </tr>
                    ))}
                </tbody>
              </table>
            </div>
          </section>

          <section className="space-y-3">
            <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
              Abbreviations & Measurement Distinctions ({vaults.abbreviations.length})
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {vaults.abbreviations
                .filter(
                  (a) =>
                    !qLow ||
                    `${a.abbr} ${a.expansion} ${a.scope}`.toLowerCase().includes(qLow)
                )
                .map((a, idx) => (
                  <div
                    key={idx}
                    className="p-3.5 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs space-y-1"
                  >
                    <div className="flex items-center gap-2">
                      <span className="font-mono-code font-bold text-sm text-[#3A4A9C]">{a.abbr}</span>
                      <span className="font-semibold text-[var(--ink-primary)]">{a.expansion}</span>
                    </div>
                    <p className="text-[var(--ink-secondary)] leading-relaxed">
                      {renderInline(a.scope)}
                    </p>
                  </div>
                ))}
            </div>
          </section>
        </div>
      )}

      {/* ==================== TAB 4: INSTITUTIONS, VARIETIES & SCHEMES ==================== */}
      {tab === 'institutions' && (
        <div className="space-y-8">
          {[...vaults.institutions, ...vaults.varietiesSchemesDates].map((grp, gIdx) => {
            const rows = grp.rows.filter(
              (r) => !qLow || r.join(' ').toLowerCase().includes(qLow)
            );
            if (rows.length === 0) return null;
            return (
              <section key={gIdx} className="space-y-2.5">
                <h2 className="font-editorial text-xl font-bold text-[var(--ink-primary)]">
                  {grp.title}
                </h2>
                <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-x-auto">
                  <table className="w-full text-left text-xs border-collapse">
                    <thead>
                      <tr className="bg-[var(--bg-subtle)] border-b border-[var(--border-subtle)] uppercase text-[var(--ink-muted)]">
                        {grp.headers.slice(0, 4).map((h, hi) => (
                          <th key={hi} className="py-2.5 px-3">
                            {h}
                          </th>
                        ))}
                        <th className="py-2.5 px-3 w-24">Live Verify</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[var(--border-subtle)]">
                      {rows.map((r, ri) => (
                        <tr key={ri} className="hover:bg-[var(--bg-subtle)]/40">
                          {r.slice(0, 4).map((c, ci) => (
                            <td
                              key={ci}
                              className={`py-2.5 px-3 align-top leading-relaxed ${
                                ci === 0
                                  ? 'font-semibold text-[var(--ink-primary)]'
                                  : 'text-[var(--ink-secondary)]'
                              }`}
                            >
                              {renderInline(c)}
                            </td>
                          ))}
                          <td className="py-2.5 px-3 align-top">
                            <button
                              type="button"
                              onClick={() =>
                                triggerAiChat(
                                  `Verify the latest 2026–2027 official status, numbers, or updates for "${r[0]}" (${r[1] || ''}) and compare with my book note: "${r.slice(1, 3).join(' ')}".`,
                                  { mode: 'web' }
                                )
                              }
                              className="inline-flex items-center gap-1 px-2 py-1 rounded-lg bg-[#E6EEF6] text-[#2C5880] font-semibold text-[10.5px] hover:opacity-85 cursor-pointer"
                            >
                              <Globe className="w-3 h-3" /> Latest
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </section>
            );
          })}
        </div>
      )}

      {/* ==================== TAB 5: 2016 OFFICIAL PYQ ARCHIVE ==================== */}
      {tab === 'pyq' && (
        <div className="space-y-4">
          <div className="p-4 rounded-xl bg-[var(--note-bg)] border-l-4 border-[var(--note-border)] text-xs leading-relaxed text-[var(--ink-secondary)]">
            <strong>Historical Provenance:</strong> 100 original questions from the Combined Technical
            Assistant (T-3) Exam held <strong>17 July 2016</strong> (Code 01 Agriculture), paired with
            ASRB’s official confirmed final key dated <strong>10 January 2017</strong> (preserving
            official <code className="font-mono-code">Open</code> and multiple-answer outcomes).
          </div>

          <div className="flex items-center gap-1.5 flex-wrap">
            {pyqSections.map((s) => (
              <button
                key={s}
                type="button"
                onClick={() => setPyqSec(s)}
                className={`px-3 py-1 rounded-full text-xs font-semibold cursor-pointer ${
                  pyqSec === s
                    ? 'bg-[#A02E4E] text-white'
                    : 'bg-[var(--bg-subtle)] text-[var(--ink-secondary)]'
                }`}
              >
                {s}
              </button>
            ))}
          </div>

          <div className="space-y-4">
            {vaults.pyqBank
              .filter(
                (p) =>
                  (pyqSec === 'All' || p.section === pyqSec) &&
                  (!qLow || `${p.stem} ${p.answerText} ${p.section}`.toLowerCase().includes(qLow))
              )
              .map((pq) => (
                <QuestionCard
                  key={pq.id}
                  question={{
                    ...pq,
                    number: pq.qno,
                    kind: 'pyq',
                    topic: pq.section,
                  }}
                  indexLabel={`2016 Q${pq.qno}`}
                  savedAttempt={state.practiceDone[pq.id]}
                  marksRight={1}
                  marksWrong={0.25}
                  accentDark="#A02E4E"
                  onAttempt={(sel, ok) =>
                    recordPracticeAnswer({ ...pq, number: pq.qno, kind: 'pyq' }, sel, ok)
                  }
                  onJumpToLeaf={(lid) => navigateToLeaf(lid, { subTab: 'notes' })}
                  onAskGemini={(item) =>
                    triggerAiChat(
                      `Explain this 2016 ICAR T-3 PYQ (Q${pq.qno}): "${item.stem}". Key: ${item.answer}. Also check if any fact in this 2016 question has changed in 2026!`,
                      { mode: 'hybrid' }
                    )
                  }
                />
              ))}
          </div>
        </div>
      )}

      {/* Lightbox for Picture Atlas */}
      {lightbox && (
        <div
          className="fixed inset-0 z-50 bg-black/80 flex items-center justify-center p-4"
          onClick={() => setLightbox(null)}
        >
          <div
            className="max-w-4xl w-full max-h-[90vh] rounded-lg bg-[var(--bg-surface)] overflow-hidden flex flex-col shadow-xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="px-4 py-3 border-b border-[var(--border-subtle)] flex items-center justify-between">
              <div className="font-mono-code font-bold text-sm text-[#1B6B66]">
                {lightbox.figId} · {lightbox.chapterTitle}
              </div>
              <div className="flex items-center gap-2">
                {lightbox.leafId && (
                  <button
                    type="button"
                    onClick={() => {
                      const lid = lightbox.leafId;
                      setLightbox(null);
                      navigateToLeaf(lid);
                    }}
                    className="px-2.5 py-1 rounded-lg bg-[#2E6A3E] text-white text-xs font-semibold flex items-center gap-1 cursor-pointer"
                  >
                    <BookOpen className="w-3.5 h-3.5" /> Open §{lightbox.sectionNum}
                  </button>
                )}
                <button
                  type="button"
                  onClick={() => setLightbox(null)}
                  className="p-1.5 rounded-lg hover:bg-[var(--bg-subtle)] cursor-pointer"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>
            </div>
            <div className="flex-1 overflow-auto bg-white p-4 flex items-center justify-center">
              <img src={lightbox.url} alt={lightbox.caption} className="max-h-[68vh] object-contain" />
            </div>
            <div className="px-5 py-3 border-t border-[var(--border-subtle)] text-xs space-y-1">
              <div className="text-[var(--ink-primary)] font-medium">{lightbox.caption}</div>
              <div className="text-[var(--ink-muted)]">{lightbox.credit}</div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
