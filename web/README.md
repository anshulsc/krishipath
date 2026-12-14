# KrishiPath — ICAR T-3 / T-4 (2026) Complete Exam Studio

A static, GitHub Pages–ready exam preparation platform compiled directly from the read-only `book_build/` corpus.

## What Is Included
- **Full 2026 Syllabus Workbench:** 24 chapters, 268 syllabus leaves (66 Paper-I Prelims + 202 Paper-II Mains), bilingual English–Hindi toggles, `--audit` citation toggle, 5 interactive callouts, and 304 zoomable figures with Picture-ID Quiz mode.
- **CBT Mock Exam Arena:** Paper-I Full CBT Mock 1 (`+1/−0.25`, 60 min), 3 balanced Paper-II Mains Full CBT Mocks (`+3/−1`, 120 min), 2016 Official T-3 Paper, Custom Unit Drills, Mistake Redemption Tests, and Gemini AI-grounded fresh test generator.
- **FSRS Spaced Repetition Studio:** 939+ auto-mined cards across 7 verified decks + auto-captured Mistake Notebook.
- **All-in-One Reference Vaults:** Formulas & 6 Interactive Agri Numerical Calculators, 304-Figure Picture Atlas, 552 Bilingual Glossary Terms, 98 Abbreviations, Institutions/Schemes/Dates (with 1-click Live Web Verify), and 100-Q 2016 Official PYQ Archive.
- **Gemini Chat + Hybrid Book RAG + Live Google Search + Gemini Live Voice Tutor:** Runs directly in your browser using your personal Google AI Studio API key stored privately in `localStorage`.

## Local Development
```bash
# 1. Recompile book_build/ -> web/public/ (only needed if book_build/ changes)
.venv/bin/python web/compiler/compile_content.py

# 2. Run local dev server
cd web
npm install
npm run dev
```

## Deploy to GitHub Pages
1. Initialize a GitHub repo (or push this repository to GitHub on the `main` branch — `web/public/data/` and `web/public/figures/` are pre-compiled and total ~33 MB).
2. In GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. The included `.github/workflows/deploy-pages.yml` automatically builds `web/dist` and publishes it live.
4. Open the live URL, click **Gemini AI** (or **Settings**), and paste your free Google AI Studio API key (`https://aistudio.google.com/apikey`). Your key is stored only in your browser and never committed to GitHub.
