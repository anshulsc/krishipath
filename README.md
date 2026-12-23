# KrishiPath — ICAR T-3 / T-4 (2026) Exam Preparation Book

**Live Site:** https://anshulsc.github.io/krishipath/

An all-in-one, clean textbook-style exam preparation site for the **ICAR Centralized Combined Examination–2026** (Technical Assistant **T-3** & Senior Technical Assistant **T-4** — Field/Farm & Laboratory Technician, Agriculture), combining exhaustive SSC-level Paper-I study chapters, authentic TNAU/ICAR Paper-II Mains depth, one-click Chapter PDF export, 6 full mock tests, spaced-repetition flashcards, and a Gemini Chat + Live Voice Study Assistant.

## Highlights
- **Complete 24-Chapter Textbook (338 Lessons · ~411,000 Words):**
  - **Every single one of the 24 chapters** includes at least one flagship **3.8-to-8-page (2,100–4,600+ word)** in-depth study treatise written in plain, human-friendly English with worked numericals, structured comparison tables, **48 bespoke SVG visual diagrams** (352 total figures), and **58 "Main Exam Facts at a Glance"** highlight cards.
  - **Volume 1 · Paper-I Prelims (128 lessons · ~239,000 words):** Exhaustive SSC-level chapters across **General Knowledge** (45 lessons — Ancient, Medieval & Modern Indian History, Polity, Economy, Geography, Physics, Chemistry, Biology, Art & Culture, Static GK & Computers), **General English** (13 lessons — Grammar, Voice, Narration, Vocabulary, Idioms, One-Word Substitutions, Spellings, Cloze & Comprehension), **Quantitative Aptitude** (29 lessons with full step-by-step worked examples + 110 exercises), and **General Agriculture** (41 lessons grounded in TNAU Agritech Portal, ICAR Handbook & Nem Raj Sunda).
  - **Volume 2 · Paper-II Mains (210 lessons · ~227,000 words):** All 20 official agriculture units with 3–5+ page deep-dive treatments in every unit, 352 visual diagrams & WebP figures, and bilingual English–Hindi support.
- **Points & Sub-Points Notes Mode + 5-Color Semantic Highlights:** Toggleable **Pointers** (default ON) vs **Prose** view with structured nested bullet/sub-bullet rails, plus calm 5-color exam highlighting (**Sage Green** Main Facts, **Warm Amber** Years/Articles/Thresholds, **Slate Blue** Worked Examples & Formulas, **Muted Crimson** Exam Traps, **Soft Lavender** Memory Aids) across Paper, Warm Cream, and Slate Dark themes, and one-click **Chapter PDF Export** with nested lists and saved notes.
- **100% Section-Wise Lesson Practice + 6 Full Mocks (1,393 Total Questions):** Every single one of all **338/338 lessons** includes an inline **Section Practice** self-check right below the notes (`1,183` Practice MCQs + `110` Quant Exercises + `100` Official PYQs), alongside 2 Paper-I Prelims mocks, 3 balanced Paper-II Mains mocks, the playable 2016 Official T-3 PYQ paper, and Mistake Notebook retesting.
- **1,122 Flashcards & Reference Library:** 352-figure Picture Atlas, 921 bilingual glossary entries, 6 interactive agricultural numerical calculators, Institutions/Schemes/Dates tables, and 42 official 2026 PIB Current Affairs briefs with live Google Search refresh. The **ICAR Website** tab lists every page of icar.org.in by section and all institutes with their own websites.
- **One-Liners for last-minute reading:** 440 ready-made question/answer lines in 10 folders (Ancient, Medieval and Modern History, Polity, Geography, Economy, Culture, Current Affairs, ICAR Research, Agriculture Static GK), each linked to its lesson or source. Every folder is split into topics (BRICS, G20, Dams, 1857 Revolt), and a topic opens as its own page with everything on it. Sign in to add your own by speaking, pasting a YouTube link (each video also gets its own folder, named after it) or typing. Related video folders can be grouped one level deep: Gemini suggests groups from their playlist, channel and subject for you to accept or dismiss, and **Suggest folders**, **Edit** or the study assistant can group them instead. Grouping never moves or deletes their lines. Lines, topics and your own folders can be added, renamed, moved and deleted, each with Undo, and a History page keeps every added, edited and deleted line so it can be brought back. A fact that a second video gives too stays one line with both videos on it, and a different answer is pointed out. **Cover answers** hides them for self-testing. The page suggests where a line fits and which topics are still short. Long videos are worked through in 10-minute parts and carry on where they stopped. Whole playlists or many links go into the **Queue**: it does one video after the other as far as the free Gemini limit allows, shows for each playlist what is done and what is left, and goes on by itself when the limit is back, as long as the site is open somewhere. Any folder or topic saves as a phone-sized PDF. ICAR research news refreshes daily.
- **Study Assistant (`gemini-3.5-flash-lite` + `gemini-4-live`):** One assistant for typing and for live voice calls that does things on the site instead of only answering: finds and explains lessons, adds, edits and tidies one-liners in the right folder, looks for similar lines first, turns videos into one-liners, quizzes with the book's own questions, makes notes, cards and PDFs, checks the web with sources, and opens or uses any page. Wikipedia and a map of ICAR's website are searched without Gemini, also from the search button, so they work without a key or when the free limit is used up. Earlier chats stay under **Chats**, a line shows what is happening while you wait, and marked words in a lesson can be explained, noted or made into one-liners. Every change is shown with Open and Undo; deleting on a page and submitting a test stay with you. Runs 100% client-side using your own Google AI Studio key stored locally in your browser.

## Local Development
```bash
cd web
npm install
npm run dev
```

## One-Liners
- Ready-made lines: `web/public/data/oneliners.json`. The order in the file is the reading order. A new line takes the next free `id` of its folder; never renumber one, because a reader's edit is saved under it. `topic` is the page it appears on inside the folder; reuse an existing name exactly.
- Sign-in and the reader's own lines: Firebase project `krishipath-icar` (Auth + Firestore), rules in `web/firestore.rules`. Test them, then deploy, from `web/`:
  ```bash
  npx firebase-tools emulators:exec --project demo-krishipath --only auth,firestore "node compiler/rules-test.mjs"
  npx firebase-tools deploy --only firestore,auth
  ```
- To run the app against the emulators: `npx firebase-tools emulators:start --project demo-krishipath --only auth,firestore`, then `VITE_FIREBASE_EMULATOR=1 npm run dev`.
- `sameFact` in `web/src/lib/oneLiners.ts` decides whether a new line is one the reader already has. It is strict on purpose: a wrong yes loses a fact, a wrong no only leaves a repeat.
- Deleting marks a line with the time (`deleted`); only "Remove for good" in the History removes it.
- ICAR news: `python3 web/compiler/fetch_icar.py` rewrites `web/public/data/icar_feed.json`. The deploy workflow runs it daily; GitHub pauses scheduled runs after 60 days without a commit.
- ICAR website: `python3 web/compiler/fetch_icar_site.py` rewrites `web/public/data/icar_site.json` from ICAR's own site map, daily in the same workflow. `web/src/lib/openSearch.ts` searches it together with Wikipedia.
- Gemini keys (`web/src/lib/geminiKeys.ts`): every request to Gemini goes through this file. The keys are used in their order; when Google refuses one (limit of the day or minute, or not valid), the next takes over, separately for answers, videos, Google searches and voice calls. Google has no way to ask what is left, so the numbers in Settings are counted on the device, and the limit of a day is learned from the refusal. Google counts limits per project, not per key. Keys stay in the browser and are not in backups.
- Video queue (`web/src/lib/videoQueue.ts`): everything known of a video, its progress and its place in the queue is one document, `users/{uid}/videos/{youtubeId}`; a new field also has to be allowed in `firestore.rules`. The device that works on a video marks it with `by` and `busy`, so that two open devices do not do the same one. Pausing and waiting for the limit are per device. Google's free limit starts again at midnight Pacific time. The browser holds the Gemini key, so nothing runs while the site is closed.

## Study Assistant
- Chat (`web/src/lib/agent.ts`) and voice (`web/src/lib/geminiLive.ts`) share one set of tools, `web/src/lib/agentTools.ts`. A tool returns facts for Gemini and one step for the reader (label, details, open, undo). To add an ability, add one entry to `TOOLS` there; both can use it at once. Google advises at most 10 to 20 tools, and there are 20 now, so extend an existing one first.
- Skills (`web/src/lib/agentSkills.ts`) are written instructions for longer tasks, such as filling a topic. Each is also a button in the chat.
- The wait is mostly Gemini's answer time multiplied by the number of requests. So look-ups of one round run side by side, and a change can end the turn with `finished: true` without another request. A connection silent for 20 seconds is opened again.
- Keep the fixed instructions first and everything that changes (student profile, date, page) in the question, so that Gemini can reuse its cache.
- Chats (`web/src/lib/chats.ts`, the last 30), notes and what the assistant remembers are kept in this browser only. One-liners are in Firestore.
- `web/src/lib/pageView.ts` lets the assistant read and press what is inside `#page`. Settings, with the Gemini keys, are outside it.

## GitHub Pages Deployment
Pushes to `main` automatically run [.github/workflows/deploy-pages.yml](.github/workflows/deploy-pages.yml) to build `web/dist` and publish to GitHub Pages.
