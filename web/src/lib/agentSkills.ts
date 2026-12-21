import type { ActiveTab } from '../types';

/**
 * Recipes for the tasks that need several tools in the right order. The assistant knows each title and
 * `when`, and loads the guide only when needed, so everyday questions stay short and cheap. The same list
 * is what the student can tap in the chat and in the voice call.
 */
export interface Skill {
  id: string;
  /** What the student taps. */
  title: string;
  hint: string;
  /** What is sent when tapped. Ends with a colon and a space when the student has to finish it. */
  ask: string;
  /** For the assistant: when to use it. */
  when: string;
  guide: string;
}

export const SKILLS: Skill[] = [
  {
    id: 'add-facts',
    title: 'Add one-liners',
    hint: 'Say facts in rough, they land in the right folder',
    ask: 'Add this to my one-liners: ',
    when: 'the student gives facts, a question or rough notes to keep',
    guide: `1. Understand the rough words (often Hinglish, half sentences, self-corrections) and split them into single facts.
2. search_site with the main words, where "one_liners": see what is already there and where such facts live.
3. If the fact is there already, do not add it again; say where it is. If it is there with another value, do not guess: check the book or the web, then edit the line that is wrong.
4. If an answer is missing, find it in the book (search_site, read_source) or, for anything that changes over time, on the web. Only if both fail use your own knowledge, with source "own_knowledge".
5. add_one_liners with the exact folder and topic names. Several facts about one subject go under one topic.
6. Say in one sentence what was added and where. Name anything the student should check.`,
  },
  {
    id: 'build-topic',
    title: 'Fill a whole topic',
    hint: 'Everything about BRICS, a dynasty, a scheme',
    ask: 'Collect everything important for the exam about this topic and save it as one-liners: ',
    when: 'the student wants everything about one subject collected in one topic',
    guide: `1. search_site for the subject everywhere. Note the lines that exist, and the best folder and topic.
2. read_source for the one or two lessons that cover it.
3. If it changes over time (summits, members, posts, prices, schemes, ranks), search_web once for the current state.
4. Think through what an objective exam asks: founded when and by whom, headquarters, members and how many, newest member, current chair, last and next summit with place and theme, India's role, firsts, largest, key numbers.
5. add_one_liners for what is missing, with source and url or lesson_id. Correct lines that are out of date with edit_one_liners.
6. open_page for that topic, and say how many lines are new and which question is still open.`,
  },
  {
    id: 'video',
    title: 'YouTube to one-liners',
    hint: 'One video, many links or a playlist',
    ask: 'Make one-liners from this YouTube video: ',
    when: 'the student gives YouTube links or a playlist, or asks how far the queue is',
    guide: `1. make_one_liners with all links in one call. Give a folder only if the student named one; else every line finds its own.
2. One video: say that it runs in parts, that the site must stay open, and that a message comes here when it is done. A playlist or several links: say how many videos were added, that they are done one by one, and that the queue goes on by itself when the free limit is back.
3. For how far it is, use video_queue from list_one_liners: done and left for each playlist.
4. Do not try to watch or describe a video yourself.`,
  },
  {
    id: 'explain-lesson',
    title: 'Explain this lesson',
    hint: 'Simple words, exam traps, one check question',
    ask: 'Explain the lesson I have open in simple words, with the exam traps.',
    when: 'the student wants a lesson or topic explained',
    guide: `1. read_source for the open lesson, or find it with search_site. Explain only what it says.
2. Three to five points in simple words, each with one everyday example where it helps. Keep numbers and names exact.
3. Name the one or two traps examiners use here.
4. End with one short check question and wait for the answer.`,
  },
  {
    id: 'quiz',
    title: 'Quiz me',
    hint: 'Real questions, mistakes are remembered',
    ask: 'Quiz me on what I am studying now, one question at a time.',
    when: 'the student wants to be tested, a viva, or practice questions',
    guide: `1. practice with action "get" (5 questions) for the open lesson or chapter, or from "my_mistakes" or "past_paper_2016" if asked.
2. Ask ONE question with its options. Do not give the answer or a hint of it. Wait.
3. After the answer: practice with action "record". Say right or wrong first, then the reason in one or two sentences, then the next question.
4. After the last one: the score, and what to read again as a lesson link. Offer to mark a weak lesson.`,
  },
  {
    id: 'recall',
    title: 'Last-minute recall',
    hint: 'Your one-liners, question first',
    ask: 'Do a quick recall round with my one-liners.',
    when: 'the student wants to revise one-liners by heart',
    guide: `1. list_one_liners for the folder or topic the student names; else the one that is open; else ask which.
2. Ask the "q" of one line, wait for the answer, then compare with "a". Accept other spellings and Hindi names.
3. Keep the pace: one short sentence per answer. Ask the missed ones again at the end.
4. After about 10 lines give the score, and offer to make revision cards of the missed ones.`,
  },
  {
    id: 'plan-today',
    title: 'Plan my day',
    hint: 'From your weak lessons, mistakes and exam date',
    ask: 'What should I study today? Make me a short plan.',
    when: 'the student asks what to study, for a plan or for priorities',
    guide: `1. get_progress.
2. Plan at most five blocks for the time the student has (ask only if they named none; assume two hours). Order: past mistakes and weak lessons, then one new lesson, then cards due, then ten minutes of one-liners.
3. For each block name the exact lesson as a link and the minutes. No general study advice.
4. Offer to open the first one.`,
  },
  {
    id: 'news',
    title: 'Latest current affairs',
    hint: 'Checked on the web, with sources',
    ask: "Give me the latest current affairs for the exam: agriculture, ICAR and national. Then offer to save them as one-liners.",
    when: 'the student wants news, a briefing, or updated facts',
    guide: `1. search_web with google true for agriculture and ICAR news, then once for national and international news. Use the current month and year. search_site with where "icar_news" for ICAR.
2. Tell five to eight facts that an exam can ask, each with its date or number. Leave out opinions and politics.
3. Compare with the student's one-liners on the same subject (search_site). Point out lines that are now out of date.
4. Offer to save them. If the student agrees: add_one_liners in Current Affairs or Scientific Research (ICAR), source "web", with the url.`,
  },
  {
    id: 'tidy',
    title: 'Tidy my one-liners',
    hint: 'Repeats, wrong places, answers to check',
    ask: 'Tidy up my one-liners: find repeats and lines in the wrong place, and check answers that AI filled in.',
    when: 'the student wants the list cleaned, checked or sorted',
    guide: `1. list_one_liners with only "possible_repeats". Two lines are a repeat only if they ask the same fact; lines that merely look alike (MSP of wheat, MSP of gram) stay.
2. list_one_liners with only "answers_to_check". Check each in the book or on the web, correct it with edit_one_liners and answer_checked true.
3. If videos that stand alone belong together (same playlist, subject or teacher), name the folder you would make and ask. After a yes, rename_place with their links.
4. Show the student what you want to delete or join, and ask once before deleting. Moving a line to a better topic needs no question.
5. Finish with what changed, in numbers.`,
  },
  {
    id: 'fix-weak',
    title: 'Fix my weak topics',
    hint: 'Goes through your mistakes with you',
    ask: 'Go through my past mistakes with me and help me fix them.',
    when: 'the student wants to work on mistakes or weak lessons',
    guide: `1. get_progress, then practice with action "get", from "my_mistakes".
2. Take the chapter with most mistakes first. For each question: ask it again, record the answer, and if it is wrong again explain the idea behind it from its lesson in two or three sentences.
3. Turn what was missed twice into one-liners or revision cards, after asking.
4. Mark the lesson as weak or mastered to match.`,
  },
];

export const skillOf = (id: string) => SKILLS.find((s) => s.id === id)!;

export interface Suggestion {
  title: string;
  ask: string;
  skill?: string;
}

/** What helps on the page the student has open. `lesson` and `place` (a topic, folder or video) are names. */
export function suggestionsFor(tab: ActiveTab, lesson?: string, place?: string): Suggestion[] {
  if (tab === 'study' && lesson) {
    return [
      { title: `Explain ${lesson}`, ask: skillOf('explain-lesson').ask, skill: 'explain-lesson' },
      { title: 'Quiz me on this lesson', ask: 'Quiz me on the open lesson, one question at a time.', skill: 'quiz' },
      { title: 'Write a revision note of it', ask: 'Write a short revision note of the open lesson and save it to my notes.' },
      { title: 'Make one-liners from it', ask: 'Make one-liners from the open lesson.' },
    ];
  }
  if (tab === 'one-liners' && place) {
    return [
      { title: `Quiz me on ${place}`, ask: `Do a quick recall round with my one-liners on ${place}.`, skill: 'recall' },
      { title: `Add what is missing on ${place}`, ask: `Collect everything important for the exam about ${place} that is still missing, and save it as one-liners.`, skill: 'build-topic' },
      { title: 'Check these lines for mistakes', ask: `Check my one-liners on ${place}: repeats, different answers, and answers that AI filled in.`, skill: 'tidy' },
    ];
  }
  if (tab === 'one-liners') return ['add-facts', 'recall', 'tidy'].map(skillOf).map(({ title, ask, id }) => ({ title, ask, skill: id }));
  if (tab === 'mocks') {
    return [
      { title: 'Go through my mistakes', ask: skillOf('fix-weak').ask, skill: 'fix-weak' },
      { title: 'What did my last test show?', ask: 'Look at my last test results and tell me what to read again.' },
    ];
  }
  if (tab === 'flashcards') return [{ title: 'Make cards from my mistakes', ask: 'Make revision cards from my past mistakes.' }];
  if (tab === 'vaults') return [{ title: 'Quiz me on formulas', ask: 'Quiz me on the formulas in the Quick Reference, one at a time.' }];
  if (tab === 'current-affairs') return [{ title: skillOf('news').title, ask: skillOf('news').ask, skill: 'news' }];
  return ['plan-today', 'news'].map(skillOf).map(({ title, ask, id }) => ({ title, ask, skill: id }));
}
