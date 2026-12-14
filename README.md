# KrishiPath — ICAR T-3 / T-4 (2026) Exam Preparation Book

**Live Site:** https://anshulsc.github.io/krishipath/

An all-in-one, clean textbook-style exam preparation site for the **ICAR Centralized Combined Examination–2026** (Technical Assistant **T-3** & Senior Technical Assistant **T-4** — Field/Farm & Laboratory Technician, Agriculture), combining exhaustive SSC-level Paper-I study chapters, authentic TNAU/ICAR Paper-II Mains depth, one-click Chapter PDF export, 6 full mock tests, spaced-repetition flashcards, and a Gemini Chat + Live Voice Study Assistant.

## Highlights
- **Complete 24-Chapter Textbook (338 Lessons · ~335,000 Words):**
  - **Every single one of the 24 chapters** includes at least one flagship **3.8-to-8-page (2,100–4,600+ word)** in-depth study treatise written in plain, human-friendly English with worked numericals, structured comparison tables, and authentic TNAU/ICAR/SSC detail.
  - **Volume 1 · Paper-I Prelims (128 lessons · ~165,000 words):** Exhaustive SSC-level chapters across **General Knowledge** (45 lessons — Ancient, Medieval & Modern Indian History, Polity, Economy, Geography, Physics, Chemistry, Biology, Art & Culture, Static GK & Computers), **General English** (13 lessons — Grammar, Voice, Narration, Vocabulary, Idioms, One-Word Substitutions, Spellings, Cloze & Comprehension), **Quantitative Aptitude** (29 lessons with full step-by-step worked examples + 110 exercises), and **General Agriculture** (41 lessons grounded in TNAU Agritech Portal, ICAR Handbook & Nem Raj Sunda).
  - **Volume 2 · Paper-II Mains (210 lessons · ~170,000 words):** All 20 official agriculture units with 3–5+ page deep-dive treatments in every unit, 304 WebP diagrams, and bilingual English–Hindi support.
- **Clean Editorial Reading Experience:** Flat, distraction-free printed-book layout with `Literata` + `Plus Jakarta Sans` + `Noto Sans Devanagari` + `JetBrains Mono` across Paper, Cream/Sepia, and Dark themes, plus one-click **Chapter PDF Export** (including your saved Q&A notes).
- **6 Full 100-Question Mock Tests & 1,123 Total Practice Questions:** 2 Paper-I Prelims mocks (Official + SSC-Level Practice), 3 balanced Paper-II Mains mocks, the playable 2016 Official T-3 PYQ paper, plus chapter-wise timed drills and automatic Mistake Notebook retesting.
- **1,033 Flashcards & Reference Library:** 304-figure Picture Atlas, 822 bilingual glossary entries, 6 interactive agricultural numerical calculators, Institutions/Schemes/Dates tables, and 42 official 2026 PIB Current Affairs briefs with live Google Search refresh.
- **Study Assistant (`gemini-3.5-flash-lite` + `gemini-4-live`):** Low-token Book Search + single-call Google Search grounding, hands-free Live Voice tutoring, and one-click **Save as Note** on every Chat & Voice answer (attached directly to lessons & Chapter PDFs). Runs 100% client-side using your own Google AI Studio key stored locally in your browser.

## Local Development
```bash
cd web
npm install
npm run dev
```

## GitHub Pages Deployment
Pushes to `main` automatically run [.github/workflows/deploy-pages.yml](.github/workflows/deploy-pages.yml) to build `web/dist` and publish to GitHub Pages.
