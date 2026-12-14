# KrishiPath — ICAR T-3 / T-4 (2026) Complete Exam Studio

**Live Site:** https://anshulsc.github.io/krishipath/

An all-in-one, distraction-free book-style exam preparation studio for the **ICAR Centralized Combined Examination–2026** (Technical Assistant **T-3** & Senior Technical Assistant **T-4** — Field/Farm & Laboratory Technician, Agriculture), featuring a complete SSC-pattern accessible Paper-I syllabus, full 20-unit Paper-II Mains coverage, 1-click Chapter PDF export, 6 full CBT mocks, FSRS flashcards, and a latest-model Gemini AI Chat + Live Voice Tutor.

## Highlights
- **Complete 24-Chapter Study Book (317 Lessons):**
  - **Volume 1 · Paper-I Prelims (107 lessons):** SSC-style detailed syllabus calibrated to a beginner-friendly level across General Knowledge (28 lessons), General English (13 lessons — idioms, one-word, voice/narration, grammar from zero, spellings, homonyms, Cloze/PQRS), Quantitative Aptitude (29 lessons + 110 exercises), and General Agriculture (37 lessons).
  - **Volume 2 · Paper-II Mains (210 lessons):** All 20 official agriculture units with Topper Master Compendia, 304 zoomable WebP figures, and bilingual English–Hindi support.
- **Book-Grade Typography & Themes:** `Literata` + `Plus Jakarta Sans` + `Noto Sans Devanagari` + `JetBrains Mono` across Paper, Sepia, and Night themes, plus 1-click **Chapter PDF Export** (including your saved Q&A notes).
- **6 Full 100-Q CBT Mocks:** 2 Paper-I Prelims mocks (Official + SSC-Lite Accessible), 3 balanced Paper-II Mains mocks, and the playable 2016 Official T-3 PYQ archive, plus custom drills and AI-generated tests.
- **994 FSRS Flashcards & Reference Vaults:** 304-figure Picture Atlas, 624 bilingual glossary terms, 6 interactive Agri numerical calculators, Institutions/Schemes/Dates, and 2026 PIB Current Affairs with live web refresh.
- **Latest Gemini AI Tutor (`gemini-3.5-flash-lite` + `gemini-4-live`):** Low-token Book RAG + single-call Google Search grounding, hands-free Live Voice tutoring, and **1-click Save-as-Note** on every Chat & Voice answer (attached directly to lessons & Chapter PDFs). Runs 100% client-side using your private BYOK Google AI Studio key in `localStorage`.

## Local Development
```bash
cd web
npm install
npm run dev
```

## GitHub Pages Deployment
Pushes to `main` automatically run [.github/workflows/deploy-pages.yml](.github/workflows/deploy-pages.yml) to build `web/dist` and publish to GitHub Pages.
