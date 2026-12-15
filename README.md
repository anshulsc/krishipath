# KrishiPath — ICAR T-3 / T-4 (2026) Exam Preparation Book

**Live Site:** https://anshulsc.github.io/krishipath/

An all-in-one, clean textbook-style exam preparation site for the **ICAR Centralized Combined Examination–2026** (Technical Assistant **T-3** & Senior Technical Assistant **T-4** — Field/Farm & Laboratory Technician, Agriculture), combining exhaustive SSC-level Paper-I study chapters, authentic TNAU/ICAR Paper-II Mains depth, one-click Chapter PDF export, 6 full mock tests, spaced-repetition flashcards, and a Gemini Chat + Live Voice Study Assistant.

## Highlights
- **Complete 24-Chapter Textbook (338 Lessons · ~335,000 Words):**
  - **Every single one of the 24 chapters** includes at least one flagship **3.8-to-8-page (2,100–4,600+ word)** in-depth study treatise written in plain, human-friendly English with worked numericals, structured comparison tables, **48 bespoke SVG visual diagrams** (352 total figures), and **58 "Main Exam Facts at a Glance"** highlight cards.
  - **Volume 1 · Paper-I Prelims (128 lessons · ~165,000 words):** Exhaustive SSC-level chapters across **General Knowledge** (45 lessons — Ancient, Medieval & Modern Indian History, Polity, Economy, Geography, Physics, Chemistry, Biology, Art & Culture, Static GK & Computers), **General English** (13 lessons — Grammar, Voice, Narration, Vocabulary, Idioms, One-Word Substitutions, Spellings, Cloze & Comprehension), **Quantitative Aptitude** (29 lessons with full step-by-step worked examples + 110 exercises), and **General Agriculture** (41 lessons grounded in TNAU Agritech Portal, ICAR Handbook & Nem Raj Sunda).
  - **Volume 2 · Paper-II Mains (210 lessons · ~170,000 words):** All 20 official agriculture units with 3–5+ page deep-dive treatments in every unit, 352 visual diagrams & WebP figures, and bilingual English–Hindi support.
- **Points & Sub-Points Notes Mode + 5-Color Semantic Highlights:** Toggleable **Pointers** (default ON) vs **Prose** view with structured nested bullet/sub-bullet rails, plus calm 5-color exam highlighting (**Sage Green** Main Facts, **Warm Amber** Years/Articles/Thresholds, **Slate Blue** Worked Examples & Formulas, **Muted Crimson** Exam Traps, **Soft Lavender** Memory Aids) across Paper, Warm Cream, and Slate Dark themes, and one-click **Chapter PDF Export** with nested lists and saved notes.
- **100% Section-Wise Lesson Practice + 6 Full Mocks (1,393 Total Questions):** Every single one of all **338/338 lessons** includes an inline **Section Practice** self-check right below the notes (`1,183` Practice MCQs + `110` Quant Exercises + `100` Official PYQs), alongside 2 Paper-I Prelims mocks, 3 balanced Paper-II Mains mocks, the playable 2016 Official T-3 PYQ paper, and Mistake Notebook retesting.
- **1,060 Flashcards & Reference Library:** 352-figure Picture Atlas, 822 bilingual glossary entries, 6 interactive agricultural numerical calculators, Institutions/Schemes/Dates tables, and 42 official 2026 PIB Current Affairs briefs with live Google Search refresh.
- **Study Assistant (`gemini-3.5-flash-lite` + `gemini-4-live`):** Low-token Book Search + single-call Google Search grounding, hands-free Live Voice tutoring, and one-click **Save as Note** on every Chat & Voice answer (attached directly to lessons & Chapter PDFs). Runs 100% client-side using your own Google AI Studio key stored locally in your browser.

## Local Development
```bash
cd web
npm install
npm run dev
```

## GitHub Pages Deployment
Pushes to `main` automatically run [.github/workflows/deploy-pages.yml](.github/workflows/deploy-pages.yml) to build `web/dist` and publish to GitHub Pages.
