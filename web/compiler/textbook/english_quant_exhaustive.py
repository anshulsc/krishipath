"""
Exhaustive Textbook Module for General English (P02) and
In-Place Chapter Elaborations for Quantitative Aptitude (P03).

Written in warm, clear, student-friendly English with step-by-step rules,
concrete examples, and worked solutions tailored to SSC and ICAR Paper-I exams.
"""

from typing import Any, Dict, List


# =============================================================================
# 1. GENERAL ENGLISH (P02) — TOPIC STRUCTURE
# =============================================================================

ENGLISH_TOPIC_PLANS: List[Dict[str, Any]] = [
    {
        "id": "P02.TE1",
        "letter": "A",
        "title": "Complete English Grammar",
        "leaf_order": [
            "P02.E01",
            "P02.E02",
            "P02.E03",
            "P02.E04",
            "P02.E05",
            "P02.E06",
            "P02.E07",
            "P02.T01.S01",
        ],
    },
    {
        "id": "P02.TE2",
        "letter": "B",
        "title": "Complete Vocabulary Builder",
        "leaf_order": [
            "P02.E08",
            "P02.E09",
        ],
    },
    {
        "id": "P02.TE3",
        "letter": "C",
        "title": "Comprehension, Cloze Test, Arrangement and Writing",
        "leaf_order": [
            "P02.E10",
            "P02.T01.S02",
            "P02.T01.S03",
        ],
    },
]


# =============================================================================
# 2. GENERAL ENGLISH (P02) — 10 EXHAUSTIVE LESSONS
# =============================================================================

ENGLISH_LEAVES: Dict[str, Dict[str, Any]] = {
    "P02.E01": {
        "id": "P02.E01",
        "title": "Nouns, Pronouns and Articles — Complete Rules with Examples",
        "hindi": "संज्ञा, सर्वनाम और आर्टिकल्स (a, an, the) — उदाहरण सहित संपूर्ण नियम",
        "visual": False,
        "searchTerms": [
            "nouns uncountable singular plural apostrophe compound nouns",
            "pronouns 231 rule 123 rule reflexive relative who whom each other one another",
            "articles a an the zero article rules English grammar",
            "संज्ञा सर्वनाम आर्टिकल्स नियम उदाहरण",
        ],
        "markdown": r"""
Every clear English sentence rests on naming things accurately (**Nouns**), referring back to them smoothly without awkward repetition (**Pronouns**), and signalling whether we mean something general or specific (**Articles**). In SSC and ICAR Paper-I exams, nearly a quarter of all error-spotting and sentence-improvement questions test these three foundations. Let us walk through each rule patiently with everyday examples so that spotting the right form feels natural.

#### 1. Nouns — Types and Number Rules

A **noun (संज्ञा)** is simply the name of a person, place, animal, thing, quality, or idea. Traditional grammar divides nouns into five helpful kinds:

| Kind of Noun | What It Names | Everyday Examples |
|---|---|---|
| **Proper Noun** | A specific person, place, river, or institution (always capitalized) | *Meera, Nagpur, the Ganga, ICAR, Monday* |
| **Common Noun** | A general member of a class | *farmer, city, river, book, teacher* |
| **Collective Noun** | A group treated as a single collection | *jury, committee, herd, team, fleet, flock* |
| **Material Noun** | A raw substance from which things are made | *iron, cotton, water, wheat, gold, milk* |
| **Abstract Noun** | A feeling, quality, state, or idea you cannot touch | *honesty, poverty, growth, wisdom, childhood* |

Most exam errors do not ask you to define these five kinds. Instead, they test how nouns behave with singular and plural verbs, with `a/an`, and with the apostrophe (`'s`). Master the five noun families below.

**Group A — Always Uncountable Nouns (No `-s`, No `a/an`, Singular Verb):**
Some English nouns are treated as a single mass rather than individual countable items. The most frequently tested ones are: *advice, baggage, bread, business, damage, equipment, evidence, furniture, hair, homework, information, jewellery, knowledge, luggage, machinery, mischief, music, paper, percentage, poetry, postage, scenery, stationery, traffic, work*.
- Wrong: *He gave me **many advices** and **useful informations**.*
- Right: *He gave me **much advice** (or **many pieces of advice**) and **useful information**.*
- Wrong: *The **sceneries** of Himachal Pradesh **are** breathtaking.*
- Right: *The **scenery** of Himachal Pradesh **is** breathtaking.*
- **How to count them:** Place a unit word in front: *a piece of advice, two loaves of bread, an item of furniture, a sheet of paper, a bit of information, a strand of hair*.
- **Subtle meaning shifts:** *Work* means job/effort (uncountable), while *works* means literary writings or a factory (*the works of Kalidasa; an iron works*). *Hair* as a whole on the head is singular (*Her hair is black*), while individual grey hairs can be counted (*I found two grey hairs*). *Paper* as material is uncountable, while *papers* means documents or newspapers.

**Group B — Nouns That Look Singular but Are Always Plural:**
*Cattle, cavalry, clergy, folk, gentry, infantry, peasantry, people, police, poultry, vermin*. Never add `-s` to *cattle* or *police*, and always pair them with a plural verb.
- Wrong: *The **cattles is** grazing near the canal.*
- Right: *The **cattle are** grazing near the canal.*
- Right: *The **police have** caught the suspect.* (*Note: *peoples* is valid only when it means distinct nations or ethnic groups, as in *the peoples of Asia*.*)

**Group C — Nouns That Look Plural (`-s`) but Take a Singular Verb:**
- **Academic subjects:** *Mathematics, Physics, Economics, Politics, Statistics, Ethics, Linguistics, Mechanics*.
- **Diseases and games:** *Measles, Mumps, Rickets, Shingles, Billiards, Darts, Draughts*.
- **Other classics:** *News, Innings, Summons* (plural: *summonses*), *Gallows*.
- Right: *No **news is** good news.* · ***Economics is** an interesting subject.* · *India won by an **innings** and ten runs.*
- **Important exception:** When a subject name is preceded by *my, his, the* to mean someone's calculations, data, or political views rather than the school subject, it takes a **plural verb**: ***His mathematics are** weak* (= his calculations). ***The statistics show** a rise in wheat yield* (= the figures).

**Group D — Always Plural Pair-Nouns and Collective Goods:**
Things made of two inseparable halves always end in `-s` and take a plural verb: *scissors, trousers, pants, shorts, jeans, spectacles, glasses, goggles, binoculars, tongs, pliers, shears, bellows*. The same applies to *alms, assets, auspices, belongings, congratulations, earnings, embers, outskirts, premises, proceeds, riches, savings, surroundings, thanks, valuables, wages* (when meaning salary, *wages are paid on Friday*; when meaning moral result, *the wages of sin is death*).
- Right: *My **spectacles are** on the desk.*
- Right: *A **pair of spectacles is** on the desk.* (Here the subject is singular *pair*.)

**Group E — Nouns with the Same Singular and Plural Form:**
*Aircraft, crossroads, deer, fish, headquarters, means, offspring, salmon, series, sheep, spacecraft, species, swine*.
- Right: *One **sheep is** missing, and five **sheep are** resting under the tree.*

#### 2. Compound Nouns and Apostrophe (Possessive) Rules

When making a **compound noun** plural, add `-s` to the **main (principal) word**, not blindly at the end:
- *brother-in-law* → **brothers-in-law** · *mother-in-law* → **mothers-in-law**
- *commander-in-chief* → **commanders-in-chief** · *passer-by* → **passers-by**
- *step-son* → **step-sons** · *spoonful* → **spoonfuls** · *maid-servant* → **maid-servants**
- *man-servant* → **men-servants** · *woman-doctor* → **women-doctors** (when *man/woman* describes gender of a profession, BOTH parts turn plural; compare *man-hater* → *man-haters*, where *man* is the object hated).

For **numeral + unit** nouns (*dozen, hundred, thousand, million, score, pair, stone*):
- After a definite number, keep the unit singular: *three **dozen** eggs, five **thousand** rupees, a **ten-rupee** note, a **five-year** plan*.
- Without a definite number, use plural + `of`: ***dozens of** eggs, **thousands of** farmers*.

**Clear Apostrophe (`'s`) Rules:**
1. **Living beings take `'s`; non-living things take `of`:** Say *the boy's bag* and *the cow's milk*, NOT *the table's leg* — write ***the leg of the table*** or *the roof of the house*.
2. **Accepted exceptions for non-living things:** Time, distance, weight, value, celestial bodies, and personified ideas freely take `'s`: *a **week's** holiday, at a **stone's** throw, a **tonne's** weight, **nature's** laws, **India's** exports, at **wit's** end*.
3. **Plural nouns ending in `-s` take only an apostrophe (`'`):** *the **boys'** hostel, **girls'** college*. Plural nouns not ending in `-s` take `'s`: *the **children's** park, **men's** wear*.
4. **Joint vs Separate Possession:** *Ravi and Ananya's shop* (one shop owned together) vs *Ravi's and Ananya's shops* (two separate shops).
5. **Compound nouns and `else`:** Put `'s` at the very end: *my **sister-in-law's** house*, ***somebody else's** notebook* (never *somebody's else*).
6. **Avoid double apostrophes:** Never write *My friend's father's car*. Write ***the car of my friend's father***.

#### 3. Pronouns — Clear Rules and Order

A **pronoun (सर्वनाम)** stands in place of a noun. Here are the rules tested most often:

**Rule 1 — Pronoun Order (`231` vs `123`):**
- When a sentence states something pleasant, ordinary, or neutral with singular pronouns, put **2nd person → 3rd person → 1st person (`2–3–1`)** out of politeness: ***You, he and I** will attend the seminar.* (For two pronouns: *You and I*, *He and I*, *You and he*.)
- When admitting a **mistake, crime, or guilt**, or when **all pronouns are plural**, use **`1–2–3`** order: ***I, you and he** broke the glass and must pay for it.* · ***We, you and they** should work together.*

**Rule 2 — Subjective Case vs Objective Case:**
- Use **subjective pronouns** (*I, we, you, he, she, they*) as subjects and after the verb *to be* (*is, am, are, was, were*) in formal grammar: *It was **he** who solved the puzzle.*
- Use **objective pronouns** (*me, us, you, him, her, them*) after **prepositions** (*between, among, except, but, like*) and after **let**:
  - Wrong: *There is no secret between you and **I**.* → Right: *There is no secret between you and **me**.*
  - Wrong: *Let **he** and **I** finish the chart.* → Right: *Let **him** and **me** finish the chart.*
- After **`than`** and **`as`**, compare like with like:
  - *She runs faster than **I** (do).* (comparing two subjects)
  - *The coach praised Ritu more than (she praised) **me**.* (comparing two objects)

**Rule 3 — Possessive Pronouns vs Possessive Adjectives:**
Never put an apostrophe in possessive pronouns: write ***yours, hers, ours, theirs, its*** (NEVER *your's* or *her's*). Remember: **`its`** = belonging to it (*The plant lost its leaves*), whereas **`it's`** = *it is / it has*.

**Rule 4 — Reflexive Pronouns (`myself, yourself, himself, herself, itself, ourselves, yourselves, themselves`):**
- Never begin a sentence with *Myself* as a subject: Wrong: *Myself Rohit.* → Right: ***I am** Rohit.*
- Certain verbs take a reflexive pronoun when no other object follows: ***avail, enjoy, absent, acquit, exert, resign, pride, avenge, reconcile, adapt, apply***.
  - Right: *You must **avail yourself of** this opportunity.* · *He **absented himself** from the meeting.* · *We **enjoyed ourselves** at the fair* (compare *We enjoyed **the music***, where *the music* is already the object).
- Verbs that do **NOT** take a reflexive pronoun: ***keep, stop, turn, qualify, bathe, move, rest, hide***.
  - Wrong: *He hid **himself** behind the wall.* → Right: *He **hid** behind the wall.*

**Rule 5 — Relative Pronouns (`Who, Whom, Which, That, Whose`):**
- **`Who`** acts as the **subject** of its clause (replace mentally with *he/she*); **`Whom`** acts as the **object** (replace mentally with *him/her*):
  - *The scientist **who** discovered this variety won an award.* (*he* discovered)
  - *The scientist **whom** the committee honoured is from Punjab.* (the committee honoured *him*)
- **`Which`** is used for animals and things, or to refer to an entire preceding clause.
- **Prefer `That` (instead of `who/which`)** after: superlative adjectives (*the best book **that** I read*), *all, same, only, none, nothing, any, little, few*, and when a single clause refers to a person AND an animal together (*The farmer and his bullock **that** crossed the bridge*).

**Rule 6 — Distributive, Reciprocal and Indefinite Pronouns:**
- **`Each other`** is used for **two** people/things; **`One another`** is used for **three or more**: *The two brothers helped **each other**.* · *All five teammates supported **one another**.*
- **`Either` / `Neither`** = for **two**; **`Any` / `None`** = for **more than two**: *Neither of the **two** roads is paved.* · ***None** of the **four** plans succeeded.*
- **`One`** must be followed by **`one's`** and **`oneself`**, never *his/himself*: ***One** should keep **one's** promise.*
- Singular indefinites (*everyone, everybody, someone, anyone, nobody, each, either, neither*) take a **singular verb** and singular possessive (*his/her*): *Everyone should bring **his or her** admit card.*

#### 4. Articles (`a`, `an`, `the`) and Zero Article

Articles tell the listener whether you mean *any one* member of a group (**indefinite: `a / an`**) or a *specific, identified* noun (**definite: `the`**).

**Indefinite Articles (`a` vs `an`) — Purely Based on SOUND, Never Spelling:**
- Use **`an`** before a **vowel sound** (*a, e, i, o, u* sounds — Hindi *अ, आ, इ, ई, उ, ऊ, ए, ऐ, ओ, औ*): ***an** apple, **an** umbrella, **an** hour* (silent *h*), ***an** honest officer, **an** heir, **an** M.Sc. student* ("em"), ***an** FIR* ("ef"), ***an** X-ray* ("ex"), ***an** MLA, **an** ICAR fellow*.
- Use **`a`** before a **consonant sound**: ***a** book, **a** university* ("yoo"), ***a** uniform, **a** union, **a** European* ("yoo"), ***a** useful tool, **a** one-rupee coin* ("wun"), ***a** one-eyed man*.
- Use `a/an` with professions (*She is **an** agronomist*), exclamations (*What **a** pleasant morning!*), rates (*forty rupees **a** kilo*), and `such a + singular countable noun` (*such **a** fine speech*).

**Definite Article (`the`) — When You MUST Use It:**
1. **Already mentioned or uniquely clear from context:** *I bought **a** notebook; **the** notebook has 200 pages.* · *Please close **the** window.*
2. **Geographical names:** Rivers (*the Ganga, the Godavari*), seas & oceans (*the Arabian Sea, the Indian Ocean*), mountain **ranges** (*the Himalayas, the Alps* — NOT single peaks like *Mount Everest* or *Kanchenjunga*!), deserts (*the Thar*), canals (*the Suez Canal*), island **groups** (*the Andamans, the Maldives* — NOT single islands like *Sri Lanka* or *Java*), and countries whose names include *United, Republic, Kingdom*, or a plural (*the USA, the UK, the Netherlands, the Philippines*).
3. **Unique celestial objects, directions (with preposition), holy books, newspapers, historic monuments, musical instruments:** *the Sun, the Earth, in **the** east, **the** Bhagavad Gita, **the** Hindu, **the** Taj Mahal, she plays **the** flute*.
4. **Superlative degree and ordinals:** ***the** tallest tree, **the** first chapter, **the** only reason*.
5. **Parallel comparison:** ***The** higher you climb, **the** cooler it feels.*
6. **`The` + adjective representing an entire class:** ***The** poor deserve fair prices.* (= all poor people; takes a plural verb).
7. **Proper noun used as a common comparison:** *Kalidasa is called **the** Shakespeare of India.*

**Zero Article (Omission) — When You MUST NOT Use `the`:**
- **Languages, meals, games, academic subjects, and most diseases:** *She speaks **Marathi**; we ate **dinner**; he plays **hockey**; **Botany** is fascinating; **Malaria** is preventable.* *(Exceptions: **the** measles, **the** mumps, **the** rickets; **the** English = English people; *a* quick lunch / *the* dinner you cooked yesterday when made specific!)*
- **Material and abstract nouns in a general sense:** ***Gold** is precious. **Honesty** is the best policy.* (Contrast when made specific: ***The** gold in this ring is pure. **The** honesty of that clerk won everyone's trust.*)
- **Primary purpose of institutions (`school, college, university, hospital, church, temple, prison, bed, court`):**
  - Primary purpose → **NO `the`**: *The injured worker was taken to **hospital**.* (as a patient) · *Children go to **school** at 8 a.m.* (to study)
  - Secondary purpose → **USE `the`**: *Her brother went to **the hospital** to visit a friend.* · *The parent walked to **the school** to meet the teacher.*
- **Phrases like:** *by bus, by train, on foot, at night, in winter, turn traitor, elect him chairman, appoint her director* (never *elect him the chairman*).

**Solved Examples:**
1. *Spot the error:* "The furnitures in this laboratory are old." → **Correction:** "The **furniture** in this laboratory **is** old." (*Furniture* is always uncountable and singular.)
2. *Fill in the blank:* "My elder brother is ___ M.A. in Economics from ___ university in Pune." → **Answer:** **`an`**, **`a`** (*M.A.* begins with the vowel sound "em"; *university* begins with the consonant sound "yoo").
3. *Improve the sentence:* "Myself and Ravi went to the school to study every day." → **Correction:** "**Ravi and I** went to **school** to study every day." (Use subjective *I* in `3–1` order, and omit *the* for primary purpose of school.)

**Caution:** Never pair `the` with a single mountain peak (*the Mount Everest* is wrong — write *Mount Everest*) and never write *one of my friend* — always write ***one of my friends*** (plural noun after *one of*!).
""",
    },
    "P02.E02": {
        "id": "P02.E02",
        "title": "Verbs, All 12 Tenses, Modal Auxiliaries and Non-Finite Verbs",
        "hindi": "क्रिया, सभी 12 काल (Tenses), मॉडल क्रियाएँ और नॉन-फाइनाइट क्रियाएँ",
        "visual": False,
        "searchTerms": [
            "verbs transitive intransitive lie lay hang hanged hung rise raise",
            "12 tenses chart signal words since for present perfect past perfect",
            "sequence of tenses modal auxiliaries can could may might must ought used to",
            "non finite verbs gerund infinitive participle dangling participle",
            "क्रिया काल मॉडल जेरंड इंफिनिटिव",
        ],
        "markdown": r"""
The **verb (क्रिया)** is the engine of every English sentence. It tells us *what happened* and *when it happened*. Once you understand confusing verb forms, the logic of all 12 tenses, how modal verbs express attitude, and how gerunds, infinitives, and participles work, most English grammar questions become straightforward.

#### 1. Transitive, Intransitive and Commonly Confused Verb Forms

- A **Transitive Verb** passes its action directly to an object (*The farmer **harvested** the wheat*). Only transitive verbs can be changed into passive voice.
- An **Intransitive Verb** completes its meaning without an object (*The baby **slept** peacefully. The sun **rises** in the east*).

Many exam traps come from verb pairs that look nearly identical but have different meanings and past forms. Study this table carefully:

| Base Form (`V1`) | Past (`V2`) | Past Participle (`V3`) | Plain Meaning & Clear Example |
|---|---|---|---|
| **Lie** (intransitive) | **lay** | **lain** | To rest or recline: *He **lay** on the grass after lunch. The book has **lain** there all week.* |
| **Lay** (transitive) | **laid** | **laid** | To put something down / lay eggs: *She **laid** the keys on the table. Hens **lay** eggs.* |
| **Lie** (intransitive) | **lied** | **lied** | To speak an untruth: *He **lied** to his teacher yesterday.* |
| **Hang** | **hanged** | **hanged** | To execute by rope: *The criminal was **hanged** at dawn.* |
| **Hang** | **hung** | **hung** | To suspend an object: *She **hung** the calendar on the wall.* |
| **Rise** (intransitive) | **rose** | **risen** | To go up on its own: *Prices **rose** sharply. The river has **risen**.* |
| **Raise** (transitive) | **raised** | **raised** | To lift something / rear crops: *Farmers **raise** cotton. Please **raise** your hand.* |
| **Fall** (intransitive) | **fell** | **fallen** | To drop down: *Leaves **fell** in autumn.* |
| **Fell** (transitive) | **felled** | **felled** | To cut down a tree: *The woodcutter **felled** the old oak.* |
| **Find** | **found** | **found** | To discover: *She **found** her lost pen.* |
| **Found** | **founded** | **founded** | To establish an institution: *ICAR was **founded** in 1929.* |
| **Bear** | **bore** | **borne** | To carry, tolerate, or produce: *She has **borne** many hardships patiently.* |
| **Bear** | **bore** | **born** | To give birth (used in passive): *He was **born** in Lucknow.* |
| **Flow** | **flowed** | **flowed** | Liquid moving smoothly: *Water **flowed** through the canal.* |
| **Fly** | **flew** | **flown** | Move through the air: *The birds have **flown** south.* |
| **Wind** | **wound** | **wound** | To twist or turn: *He **wound** his watch.* |
| **Wound** | **wounded** | **wounded** | To injure: *Two soldiers were **wounded**.* |
| **Affect** (verb) / **Effect** (noun) | affected | affected | *Frost **affects** (verb) yield; the **effect** (noun) is severe.* (*To effect* as a verb means *to bring about*.) |
| **Practise** (verb) / **Practice** (noun) | practised | practised | *You should **practise** daily; daily **practice** builds speed.* (Same for **advise** [v.] / **advice** [n.].) |

#### 2. All 12 Tenses — Clear Structure, Signal Words and Uses

English has three time frames (**Present, Past, Future**) and four aspects (**Simple, Continuous, Perfect, Perfect Continuous**), giving $3 \times 4 = 12$ tenses.

| Tense | Structure | When to Use & Signal Words | Model Sentence |
|---|---|---|---|
| **1. Simple Present** | `V1 / V1+s/es` (`do/does + V1`) | Habits, routines, universal truths, scheduled timetables (*always, daily, usually, often, seldom, every morning*) | *Wheat **grows** in winter. The train **leaves** at 6 a.m.* |
| **2. Present Continuous** | `is/am/are + V-ing` | Action happening right now or temporary trend (*now, at present, currently, Look!, Listen!*) | *The students **are revising** grammar right now.* |
| **3. Present Perfect** | `has/have + V3` | Completed action with present result, or unspecified past (*just, already, yet, recently, ever, never, so far*) | *She **has already completed** the report.* |
| **4. Present Perfect Cont.** | `has/have been + V-ing` | Started in past and still continuing (*since + point of time*, *for + duration*) | *It **has been raining** since morning.* |
| **5. Simple Past** | `V2` (`did + V1`) | Completed action at a definite past time (*yesterday, ago, last week, in 2015*) | *We **visited** the research farm yesterday.* |
| **6. Past Continuous** | `was/were + V-ing` | Action in progress at a past moment, often interrupted by Simple Past (*while, when*) | *He **was reading** when the lights went out.* |
| **7. Past Perfect** | `had + V3` | The **earlier** of two past actions (*before, after, by the time, already*) | *The train **had left** before we reached the station.* |
| **8. Past Perfect Cont.** | `had been + V-ing` | Ongoing action up to a past point (*since/for + past reference*) | *She **had been teaching** for ten years before she retired.* |
| **9. Simple Future** | `will/shall + V1` | Instant decisions, predictions, promises (*tomorrow, next month, soon*) | *The board **will announce** the result tomorrow.* |
| **10. Future Continuous** | `will/shall be + V-ing` | Action in progress at a specific future moment (*at this time tomorrow*) | *At 10 a.m. tomorrow, I **will be writing** the test.* |
| **11. Future Perfect** | `will/shall have + V3` | Action finished before a future deadline (*by next Monday, by 2027*) | *By Friday, we **will have finished** all chapters.* |
| **12. Future Perfect Cont.** | `will/shall have been + V-ing` | Duration continuing up to a future point (*by next year ... for five years*) | *By June, he **will have been working** here for six years.* |

**Five Essential Tense Rules to Keep in Mind:**
1. **Stative verbs do not take `-ing` in their normal meaning:** Verbs of perception, possession, emotion, and thought (*know, believe, understand, own, belong, love, hate, seem, appear, resemble, consist, contain*) stay in Simple or Perfect tense.
   - Wrong: *I **am knowing** him for five years.* → Right: *I **have known** him for five years.*
   - Wrong: *She **is owning** two acres of land.* → Right: *She **owns** two acres of land.*
2. **`Since` vs `For`:** Use **`since`** for a **starting point** (*since 2019, since Monday, since 7 a.m., since childhood*). Use **`for`** for a **length of time** (*for three hours, for two weeks, for a long time*).
3. **Never use Present Perfect (`has/have + V3`) with a definite past time word (`yesterday, ago, last night, in 1998`):**
   - Wrong: *He **has arrived** here yesterday.* → Right: *He **arrived** here yesterday.*
4. **Past Perfect (`had + V3`) needs two past events:** The earlier event takes `had + V3`, and the later event takes `V2`.
   - *The patient **had died** before the doctor **arrived**.* (Patient died first → `had died`; doctor arrived second → `arrived`.)
   - *It is high time / It is time + Subject + **`V2`**!* Always use Simple Past after *It is high time*: *It is high time we **started** preparing.* (NEVER *start* or *should start*!)
5. **No future tense inside time/condition clauses (`when, until, before, after, as soon as, if, unless`):**
   - Wrong: *I will call you when I **will reach** home.* → Right: *I will call you when I **reach** home.*

#### 3. Sequence of Tenses

When a sentence has a **main clause** and a **subordinate clause**, their tenses must match sensibly:
- **Main clause in Present or Future** → Subordinate clause can take **any tense** required by the meaning (*He says that he **is/was/will be** ready*).
- **Main clause in Past** → Subordinate clause normally shifts to a **Past tense** (*She told me that she **was** tired and **had finished** her work*).
- **Three Natural Exceptions (Past main clause still allows Present tense):**
  1. **Universal truth / scientific fact:** *The teacher explained that water **boils** at 100°C.*
  2. **Habitual fact still true today:** *He told me that his father **walks** five kilometres every morning.*
  3. **Comparison after `than`:** *She helped me more than she **helps** anyone else.*

#### 4. Modal Auxiliaries — Exact Uses and Nuances

Modal verbs never take `-s` in third-person singular and are always followed by the bare base verb (`V1`, except `ought to` and `used to`).

| Modal | Primary Uses | Clear Example |
|---|---|---|
| **Can** | Present ability, informal permission, general possibility | *She **can** solve mental math rapidly.* |
| **Could** | Past ability, polite request, weaker possibility | ***Could** you lend me your ruler? I **could** swim at age seven.* |
| **May** | Formal permission, factual possibility, blessing/wish | ***May** I come in? It **may** rain tonight. **May** you succeed!* |
| **Might** | Remote/slight possibility, past of *may* in indirect speech | *The clouds are light; it **might** drizzle.* |
| **Must** | Strong obligation, logical certainty, firm advice | *Candidates **must** carry photo ID. He worked all night; he **must** be tired.* |
| **Should** | Advice, mild duty, and **always after `lest`** | *You **should** revise daily. Walk carefully **lest** you **should** slip.* |
| **Ought to** | Moral duty or strong recommendation (equivalent to *should*) | *We **ought to** respect our elders and protect soil health.* |
| **Would** | Polite request, past habit, preference (`would rather`), unreal conditional | ***Would** you like some tea? I **would rather** walk than wait.* |
| **Used to** | Discontinued past habit (`used to + V1`); compare `be/get used to + V-ing` (accustomed to) | *He **used to live** in Indore. She **is used to waking** up at 5 a.m.* |
| **Need / Dare** | As modals (in negatives/questions) take bare `V1` without `to`; as main verbs take `to + V1` | *You **need not worry**.* (modal) vs *You do not **need to worry**.* (main verb) · *How **dare** he speak like that?* |

- **Fixed patterns:** **`Had better + V1`** (*You **had better leave** now*, NOT *to leave*) and **`Would rather + V1 ... than + V1`** (*I **would rather stay** home than go out*).

#### 5. Non-Finite Verbs — Infinitives, Gerunds and Participles

A **non-finite verb** does not change with the subject or tense. There are three kinds:

**1. The Infinitive (`to + V1` or Bare Infinitive `V1`):**
- Normal use: *She wants **to become** a technical officer.*
- **Bare Infinitive (WITHOUT `to`)** is required after:
  - Active voice of **`make, let, bid, watch, hear, see, feel, help`**: *The coach **made** us **run** two laps.* (*Note:* In **passive voice**, `to` returns for all except `let`: *We were **made to run** two laps.*)
  - **`had better, would rather, sooner than, rather than, cannot but`**, and **`but/except`** after *do*: *She did nothing **but cry**.*
  - Modal verbs (*can, may, must, should, need not, dare not*).

**2. The Gerund (`V-ing` acting as a Noun):**
- Acts as subject or object: ***Reading** improves vocabulary.*
- **Always use a Gerund (`V-ing`) after:**
  - Every preposition (*before **leaving**, fond of **singing**, insist on **going**, prevent from **entering***).
  - Phrases ending in the preposition **`to`**: ***look forward to, accustomed to, addicted to, averse to, devoted to, with a view to, be used to, object to, in addition to, prone to***.
    - Wrong: *I look forward to **meet** you.* → Right: *I look forward to **meeting** you.*
  - Verbs like ***avoid, admit, deny, enjoy, finish, mind, miss, postpone, practise, risk, suggest, worth, cannot help, it is no use / no good***: *Avoid **making** careless mistakes.* · *This book is worth **reading**.*
- **Possessive before a Gerund:** Put a possessive adjective (`my, his, her, our, their, Ravi's`) before a gerund, not an object pronoun:
  - Wrong: *My father objected to **me** going late.* → Right: *My father objected to **my** going late.*

**3. The Participle (Verb acting as an Adjective or Clause Shortener):**
- **Present Participle (`V-ing`):** Active, ongoing action (*a **barking** dog; **Seeing** the snake, he jumped back*).
- **Past Participle (`V3`):** Passive or completed state (*a **broken** chair; **Exhausted** by the trek, they rested*).
- **Perfect Participle (`Having + V3`):** One action completely finished before the next (* **Having finished** the exam, she checked her answers*).
- **Dangling (Misrelated) Participle — Classic Exam Error:** The participle at the start of a sentence MUST match the subject right after the comma!
  - Wrong: ***Walking** along the road, a scooter hit him.* (Was the scooter walking? No!)
  - Right: ***While he was walking** along the road, a scooter hit him.*
  - Wrong: ***Being** a rainy day, we cancelled the field visit.* (Were *we* a rainy day? No!)
  - Right: ***It being** a rainy day, we cancelled the field visit.*

**Solved Examples:**
1. *Spot the error:* "She has returned from Mumbai last Thursday." → **Correction:** "She **returned** from Mumbai last Thursday." (Definite past time takes Simple Past `V2`.)
2. *Spot the error:* "He is addicted to smoke since three years." → **Correction:** "He **has been** addicted to **smoking** **for** three years." (`addicted to + V-ing`, duration takes `for`, ongoing state from past takes Present Perfect.)
3. *Spot the error:* "Walking through the garden, a bee stung her." → **Correction:** "**While she was walking** through the garden, a bee stung her."

**Caution:** Do not confuse `used to + V1` (past habit: *I used to play chess*) with `am/is/are used to + V-ing` (present familiarity: *I am used to studying late*).
""",
    },
    "P02.E03": {
        "id": "P02.E03",
        "title": "Subject–Verb Agreement, Conditional Sentences and Question Tags",
        "hindi": "कर्ता-क्रिया मेल (Subject–Verb Agreement), शर्तवाचक वाक्य एवं प्रश्न-टैग",
        "visual": False,
        "searchTerms": [
            "subject verb agreement 20 rules either or neither nor as well as collective nouns",
            "a number of vs the number of many a one of the who",
            "conditional sentences zero first second third mixed inversion had I known",
            "question tags rules aren't I shall we semi negative seldom hardly",
            "कर्ता क्रिया मेल शर्तवाचक वाक्य प्रश्न टैग",
        ],
        "markdown": r"""
If there is one single grammar chapter that appears in almost every SSC and ICAR English paper, it is **Subject–Verb Agreement** alongside **Conditionals** and **Question Tags**. The principle behind Subject–Verb Agreement is delightfully simple: **a singular subject takes a singular verb (`is, was, has, goes`), and a plural subject takes a plural verb (`are, were, have, go`)**. Remember that adding `-s` to a noun usually makes it plural (*boy → boys*), whereas adding `-s` to a present-tense verb makes it **singular** (*go → goes*).

#### 1. Twenty Core Rules of Subject–Verb Agreement

**Rule 1 — Two subjects joined by `and`:** Usually take a **plural** verb (*Ravi and Meera **are** classmates*).

**Rule 2 — Two nouns expressing ONE single idea or referring to ONE person:** Take a **singular** verb.
- Single idea: ***Bread and butter is** my usual breakfast.* · ***Slow and steady wins** the race.* · ***Rice and curry is** served hot.* (Contrast: *Time and tide **wait** for none* — two distinct forces.)
- One person vs two people (watch the article **`the`**!):
  - ***The poet and philosopher has** arrived.* (One article = one person → singular)
  - ***The poet and the philosopher have** arrived.* (Two articles = two people → plural)

**Rule 3 — `Either ... or`, `Neither ... nor`, `Not only ... but also`, `or`, `nor`:** The verb always agrees with the **NEARER (second) subject**.
- *Neither the manager nor the **workers were** informed.* (nearer subject *workers* is plural)
- *Neither the workers nor the **manager was** informed.* (nearer subject *manager* is singular)
- *Either you or **he is** responsible.*

**Rule 4 — Adding phrases (`as well as, along with, together with, with, in addition to, besides, accompanied by, like, unlike, except, led by, rather than`):** Ignore the phrase and match the verb strictly to the **FIRST subject**.
- ***The captain**, along with all eleven players, **was** felicitated.*
- ***The farmers**, as well as the village sarpanch, **have** signed the petition.*
- *My **brother**, unlike his friends, **prefers** early mornings.*

**Rule 5 — Distributive and Indefinite Pronouns (`each, every, either of, neither of, one of, everyone, everybody, someone, nobody, anyone, anything`):** Always take a **singular verb**, even when `each/every` is repeated with `and`.
- ***Each** boy and **each** girl **was** given a certificate.*
- ***Neither of** the two proposals **is** practical.*
- ***One of** the students **has** won the national scholarship.* (*Structure:* `One of + plural noun + singular verb`.)
- **Crucial Relative-Pronoun Twist:**
  - *She is one of the players **who have** scored a century.* (Here *who* refers to *players* → plural verb `have`.)
  - *She is **the only one** of the players **who has** scored a century.* (*the only one* narrows the reference to one person → singular verb `has`.)

**Rule 6 — Collective Nouns (`jury, committee, audience, team, family, government, council, staff`):**
- Acting together as **one united body** → **singular verb** and singular pronoun (*its*): *The jury **has** given **its** unanimous verdict.*
- Acting individually or **divided in opinion** → **plural verb** and plural pronoun (*their*): *The jury **were** divided in **their** opinions.*

**Rule 7 — `A number of` vs `The number of`:**
- **`A number of`** (= many) + plural noun → **PLURAL verb**: ***A number of** candidates **have** applied.*
- **`The number of`** (= exact count) + plural noun → **SINGULAR verb**: ***The number of** applicants **has** doubled.*

**Rule 8 — `Many a` vs `A great many`:**
- **`Many a`** + **singular noun** → **SINGULAR verb**: ***Many a** student **has** cleared this exam on the first attempt.*
- **`A great many` / `A good many`** + plural noun → **PLURAL verb**: ***A great many** crops **depend** on monsoon rainfall.*

**Rule 9 — `More than one` vs `More + plural noun + than one`:**
- ***More than one** worker **was** absent today.* (singular noun + singular verb)
- ***More workers than one were** absent today.* (plural noun + plural verb)

**Rule 10 — Fractions, Percentages and Quantifiers (`half of, two-thirds of, 40% of, most of, some of, all of, plenty of, a lot of, the rest of`):** Look at the noun **after `of`**:
- Uncountable / singular noun → **singular verb**: *Two-thirds of the **land is** irrigated.* · *Most of the **milk has** turned sour.*
- Plural countable noun → **plural verb**: *Two-thirds of the **trees are** mangoes.* · *A lot of **books were** donated.*

**Rule 11 — Amounts of Money, Distances, Weights and Periods of Time as a Single Sum:** Take a **singular** verb.
- ***Ten kilometres is** a long walk in summer.* · ***Fifty thousand rupees is** a reasonable budget.* · ***Three hours is** enough for this paper.*

**Rule 12 — Titles of Books, Countries, Films and Organizations:** Always **singular**, even if plural in appearance.
- ***The Arabian Nights is** still read worldwide.* · ***The United Nations has** its headquarters in New York.*

**Rule 13 — Uncountable Nouns and Plural-Looking Singulars:** *News, scenery, furniture, luggage, physics, measles, innings* always take a **singular verb** (covered in detail in Section 2.1).

**Rule 14 — `The + Adjective` Representing a Class:** Always **plural** (*The rich **are** not always happy. The needy **deserve** support*).

**Rule 15 — Introductory `There` and `Here`:** The real subject sits **after** the verb, so look ahead before choosing!
- *There **is** a tall **banyan tree** near the pond.*
- *There **are** three **reasons** for this delay.*

**Rule 16 — `Nothing but + Noun`:** Always takes a **singular verb**, even if the noun is plural (*Nothing but trees **was** visible in the fog*).

**Rule 17 — Gerunds, Infinitives and Clauses as Subjects:** Always **singular** (unless two distinct gerunds are joined by `and`).
- ***Walking** early in the morning **keeps** you fresh.* · ***What he says matters** to the team.*

**Rule 18 — `A pair of` vs Standalone Pair-Nouns:** *These **trousers are** too tight*, but ***A pair of trousers is** hanging on the hook*.

**Rule 19 — `None of` and `No + Singular Noun`:** *No boy and no girl **was** left behind.* With uncountable nouns, `none` is always singular (*None of the water **is** clean*). With plural countable nouns, standard exam grammar prefers a **singular verb** (*None of the candidates **has** arrived yet*).

**Rule 20 — Unreal Wishes (`wish, if only, as if, as though`):** Always use **`were`** for ALL subjects (including *I, he, she, it*) when expressing an imaginary situation: *I wish I **were** taller.* · *He talks as if he **were** the director.*

#### 2. Conditional Sentences — All Five Patterns Made Simple

A conditional sentence has two halves: the **`If`-clause (condition)** and the **Main clause (result)**. Notice one golden rule across all types: **never place `will`, `would`, or `would have` inside the `If`-clause!**

| Type | `If`-Clause | Main Clause | Meaning & Clear Example |
|---|---|---|---|
| **Zero Conditional** | `If + Present Simple` | `Present Simple` | Scientific facts & always-true rules: *If you **cool** water to 0°C, it **freezes**.* |
| **First Conditional** | `If + Present Simple` | `will / can / may + V1` | Real, likely future situation: *If it **rains** tonight, we **will cancel** irrigation.* |
| **Second Conditional** | `If + Past Simple (V2 / were)` | `would / could + V1` | Imaginary or unlikely present/future: *If I **were** you, I **would revise** daily.* |
| **Third Conditional** | `If + Past Perfect (had + V3)` | `would / could have + V3` | Unfulfilled past regret (too late to change): *If she **had left** early, she **would have caught** the bus.* |
| **Mixed Conditional** | `If + had + V3` (past condition) | `would + V1` (present result) | Past action affecting right now: *If he **had saved** money earlier, he **would be** debt-free today.* |

**Conditional Inversion (Dropping `If` — A Classic Exam Favourite):**
In formal English, you can remove `If` and move **`Had`**, **`Were`**, or **`Should`** to the front:
- ***Had I known** about the traffic, I would have taken the metro.* (= *If I had known...*)
- ***Were she** the principal, she would extend library hours.* (= *If she were...*)
- ***Should you need** any help, please call the office.* (= *If you should need...*)

**Other Conditional Words:**
- **`Unless`** = *if not*. Never add `not` or `will` after `unless`: Wrong: *Unless you **do not** work hard, you will fail.* → Right: ***Unless** you **work** hard, you will fail.*
- **`Provided (that)`**, **`On condition that`**, **`In case`**, and **`Suppose`** never pair with `if` (never write *Suppose if*!).

#### 3. Question Tags — Complete Rules with Every Exception

A **question tag** is a short question added at the end of a statement to confirm agreement (*"isn't it?"*, *"do they?"*).

**Three Core Rules:**
1. **Opposite Polarity:** A **positive** statement takes a **negative** tag; a **negative** statement takes a **positive** tag.
2. **Same Helping Verb + Pronoun Subject:** Always repeat the sentence's auxiliary verb (or `do/does/did` if there is no auxiliary) and replace any noun subject with a **pronoun** (`he, she, it, they, there`).
3. **Always Use Short Negative Forms:** Write `isn't, aren't, wasn't, don't, doesn't, didn't, haven't, won't, can't, shan't` (never *is not he?*).

| Statement Type | Correct Tag | Model Example |
|---|---|---|
| Simple Present / Past (no auxiliary) | `don't / doesn't / didn't` | *She **writes** neatly, **doesn't she**?* · *They **left** early, **didn't they**?* |
| **`I am`** (positive) vs **`I am not`** | **`aren't I?`** vs **`am I?`** | *I **am** on time, **aren't I**?* · *I **am not** late, **am I**?* |
| **Semi-negatives** (*hardly, scarcely, barely, rarely, seldom, little, few, never, neither, none*) | **POSITIVE tag!** | *He **seldom** complains, **does he**?* · ***Few** people know this, **do they**?* |
| **`A little` / `A few`** (positive sense!) | **NEGATIVE tag!** | *She has **a few** coins, **doesn't she**?* |
| **`Everyone, Everybody, Someone, Anyone, Nobody, No one`** | **Plural pronoun `they`** | ***Everyone** cheered, **didn't they**?* · ***Nobody** called, **did they**?* |
| **`Everything, Something, Nothing, Anything`** | **Singular pronoun `it`** | ***Nothing** is impossible, **is it**?* |
| **`This / That`** vs **`These / Those`** | **`it`** vs **`they`** | ***That** is your bag, **isn't it**?* · ***Those** are ripe mangoes, **aren't they**?* |
| **`There + verb`** | Keep **`there`** | ***There** was a storm, **wasn't there**?* |
| **`Let's` / `Let us`** (suggestion) | **`shall we?`** | ***Let's** take a short break, **shall we**?* |
| **`Let me / him / them`** (permission) | **`will you?`** | ***Let him** finish his lunch, **will you**?* |
| **Imperatives** (request / command) | **`will you?` / `won't you?`** | *Please shut the gate, **will you**?* · *Don't forget your pen, **will you**?* |
| **Impatient scolding imperative** | **`can't you?`** | *Use your common sense, **can't you**?* |
| **`Used to`** | **`didn't` + pronoun** | *She **used to** live in Bhopal, **didn't she**?* |
| **`Have`** as main verb (possession) | `don't/doesn't/didn't` (or `haven't`) | *He **has** a bicycle, **doesn't he**?* |
| **Compound clause (`I think / I suppose`)** | Tag matches the **subordinate clause** | *I think he **is** honest, **isn't he**?* |

**Solved Examples:**
1. *Spot the error:* "Each of the students have submitted their assignment." → **Correction:** "Each of the students **has** submitted **his or her** assignment." (`Each of` is always singular.)
2. *Spot the error:* "If I would have reached earlier, I would have met the dean." → **Correction:** "If I **had reached** earlier, I would have met the dean." (Third conditional: `If + had + V3` → `would have + V3`.)
3. *Add the correct tag:* "Hardly anyone noticed the mistake, ___?" → **Answer:** **`did they?`** (*Hardly* makes the statement negative, and *anyone* takes plural pronoun `they`.)

**Caution:** Watch out for the subtle contrast between *few/little* (negative → **positive** tag: *Little water is left, **is it**?*) and *a few/a little* (positive → **negative** tag: *A little water is left, **isn't it**?*).
""",
    },

    "P02.E04": {
        "id": "P02.E04",
        "title": "Adjectives, Adverbs, Conjunctions and Inversion",
        "hindi": "विशेषण, क्रिया-विशेषण, संयोजक (Conjunctions) एवं वाक्य उलटाव (Inversion)",
        "visual": False,
        "searchTerms": [
            "adjectives degrees comparison interchange Latin comparatives to elder older farther further",
            "little a little the little few a few the few order of adjectives OSASCOMP",
            "adverbs position MPT too very fairly rather hard hardly late lately",
            "conjunctions hardly when no sooner than lest should until unless although yet inversion",
            "विशेषण क्रिया विशेषण संयोजक",
        ],
        "markdown": r"""
Once nouns, verbs, and tenses are in place, **Adjectives** add colour and precision to nouns, **Adverbs** tell us how, when, where, or how much an action happens, and **Conjunctions** join ideas cleanly into smooth sentences. Together with **Inversion**, these four topics create some of the sharpest, most rewarding grammar questions in SSC and ICAR exams.

#### 1. Adjectives — Degrees of Comparison and Interchange

An **adjective (विशेषण)** describes a noun or pronoun (*fertile soil, tall crop*). Adjectives change across three degrees:
- **Positive Degree:** describes one thing without comparison (*tall, useful, good*).
- **Comparative Degree:** compares two things (*taller, more useful, better*).
- **Superlative Degree:** compares three or more things and takes **`the`** (*the tallest, the most useful, the best*).

| Positive | Comparative | Superlative Degree | Note |
|---|---|---|---|
| *good / well* | *better* | *best* | Irregular |
| *bad / ill / evil* | *worse* | *worst* | Irregular |
| *little* | *less* | *least* | Quantity (uncountable) |
| *much / many* | *more* | *most* | Quantity / Number |
| *far* | *farther* / *further* | *farthest* / *furthest* | Physical distance vs additional |
| *late* | *later* / *latter* | *latest* / *last* | Time vs position/order |
| *old* | *older* / *elder* | *oldest* / *eldest* | General age vs blood family |

**Clean Interchange of Degrees (Classic Exam Pattern):**
- *Superlative (single best):* **Wheat is the most widely grown rabi crop in Punjab.**
  - *Comparative:* **Wheat is more widely grown than any other rabi crop in Punjab.** (Notice **`any other`** — without *other*, you accidentally compare wheat with itself!)
  - *Positive:* **No other rabi crop in Punjab is as widely grown as wheat.**
- *Superlative (`one of the` + plural noun):* **Bengaluru is one of the cleanest cities in India.**
  - *Comparative:* **Bengaluru is cleaner than most other cities in India.**
  - *Positive:* **Very few cities in India are as clean as Bengaluru.**

**Essential Adjective Rules:**
1. **Never use double comparatives or double superlative forms:** Wrong: *She is **more wiser** than her friend.* → Right: *She is **wiser** than her friend.*
2. **Comparing two qualities of the SAME person:** Always use **`more + Positive`**, never `-er`!
   - Wrong: *He is **braver** than wise.* → Right: *He is **more brave than wise**.*
3. **Absolute adjectives cannot be graded:** Words like *unique, ideal, perfect, complete, universal, supreme, chief, eternal, round, square, dead, full, empty* already express a full state. Never say *most unique* or *more perfect*; say ***unique*** or ***perfect***.
4. **Latin Comparatives take `to`, NEVER `than`:** ***Senior to, junior to, superior to, inferior to, prior to, anterior to, posterior to***. The same rule applies to ***prefer ... to*** and ***preferable to***:
   - Right: *She is **senior to** me by two years.* · *Milk is **preferable to** tea.* (Never say *more preferable* or *prefer than*!)
5. **`The` + Comparative + `of the two`:** When selecting between exactly two, put **`the`** before the comparative: *Anjali is **the taller of the two** sisters.*
6. **Parallel increase/decrease:** ***The more** you practise, **the better** you score.*

**Confusable Adjective Pairs You Must Know:**
- **`Elder / Eldest`** vs **`Older / Oldest`**: Use *elder/eldest* strictly for **members of the same family** (and never with *than*: *my elder sister*). Use *older/oldest* for age of any person or thing (*She is **older than** me. This is the **oldest** temple in town*).
- **`Farther`** vs **`Further`**: *Farther* = greater **physical distance** (*Jaipur is farther from Delhi than Agra*). *Further* = **additional / more** (*Wait for further instructions*).
- **`Later / Latest`** vs **`Latter / Last`**: *Later/latest* refer to **time** (*the latest news*). *Latter/last* refer to **order/position** (*Of tea and coffee, I prefer the **latter** [the second one]*).
- **`Nearest`** vs **`Next`**: *Nearest* = shortest distance (*the nearest hospital*). *Next* = immediately following in order (*the next train, the next house*).
- **`Little / A little / The little`** (for **UNCOUNTABLE** nouns like *water, time, money*):
  - **`Little`** = almost none (negative sense): *There is **little** hope of rain today.*
  - **`A little`** = some, though small (positive sense): ***A little** knowledge is a dangerous thing.*
  - **`The little`** = not much, yet **all** that is available: *He spent **the little** money he had saved.*
- **`Few / A few / The few`** (for **PLURAL COUNTABLE** nouns like *books, farmers, coins*):
  - **`Few`** = almost none (negative): ***Few** students solved the last riddle.*
  - **`A few`** = some (positive): *I stayed in Bhopal for **a few** days.*
  - **`The few`** = not many, yet **all** that exist: *She donated **the few** books she owned.*
- **`Much` vs `Many` and `Less` vs `Fewer`:** Use *much* and *less* with **uncountable** nouns (*less sugar, much effort*); use *many* and *fewer* with **countable plural** nouns (*fewer mistakes, many farmers*).
- **`Some` vs `Any`:** Use *some* in positive statements and polite offers (*Would you like some water?*); use *any* in negative sentences and open questions (*Do you have any doubt? I do not have any money*).
- **`Each` vs `Every`:** *Each* focuses on individuals in a small/definite group (2 or more); *every* refers to a larger group (3 or more) as a whole.

**Order of Adjectives (`OSASCOMP`):**
When placing several adjectives before a noun, follow this natural English sequence: **O**pinion → **S**ize → **A**ge → **S**hape → **C**olour → **O**rigin → **M**aterial → **P**urpose.
- Example: *a **lovely** (O) **small** (S) **old** (A) **round** (Sh) **brown** (C) **Indian** (Or) **wooden** (M) **tea** (P) table*.

#### 2. Adverbs — Types, Placement and Common Traps

An **adverb (क्रिया-विशेषण)** modifies a verb (*ran quickly*), an adjective (*very bright*), or another adverb (*quite neatly*).

**Position Rules:**
1. **`MPT` Order (Manner → Place → Time):** When two or three adverbs follow a verb, place **How → Where → When** in that exact order: *She sang **sweetly** (M) **in the auditorium** (P) **yesterday evening** (T).*
2. **Adverbs of Frequency** (*always, never, often, seldom, usually, rarely, sometimes*) sit **before the main verb** (*He **always arrives** early*) and **after the verb `be`** (*He **is always** punctual*).
3. **Verbs of Sensation take ADJECTIVES, NOT Adverbs:** After *look, seem, appear, taste, smell, sound, feel, become, grow, remain*, describe the subject with an adjective:
   - Wrong: *The mango tastes **sweetly**.* → Right: *The mango tastes **sweet**.*
   - Wrong: *She looks **happily** today.* → Right: *She looks **happy** today.*

**Frequently Confused Adverb Pairs:**
- **`Too` vs `Very`:** **`Very`** simply means *to a high degree* (used with both good and bad qualities: *very kind, very hot*). **`Too`** means *more than what is desirable or good* (*It is **too hot** to walk outside* — never say *I am too glad to meet you*; say *I am **very** glad to meet you*!).
  - Also watch **`too much` + Noun** (*too much noise*) vs **`much too` + Adjective** (*much too noisy*).
- **`Fairly` vs `Rather`:** **`Fairly`** goes with **pleasant/desirable** adjectives (*fairly easy, fairly clever*, never followed by *too*). **`Rather`** goes with **unpleasant/unexpected** adjectives or comparatives (*rather difficult, rather too cold, rather better*).
- **`Hard` vs `Hardly`:** *Hard* = with great effort (*She works **hard***). *Hardly* = almost not (*He **hardly** sleeps four hours*).
- **`Late` vs `Lately`:** *Late* = after the expected time (*The bus arrived **late***). *Lately* = recently (*Have you seen her **lately**?*).
- **`Fast` / `Straight` / `Direct`:** Never write *fastly*! *Fast* is both an adjective (*a fast train*) and an adverb (*He runs **fast***).
- **`Enough`:** Always sits **AFTER an adjective or adverb**, and **BEFORE a noun**:
  - Wrong: *She is **enough wise** to decide.* → Right: *She is **wise enough** to decide.* · *We have **enough water**.*
- **`Else` takes `but`; `Other / Rather` take `than`:** *It is nothing **else but** pride.* · *He has no **other** goal **than** serving farmers.*

#### 3. Conjunctions — Fixed Correlative Pairs and Usage Rules

Conjunctions join words or clauses cleanly:
- **Coordinating Conjunctions (`FANBOYS`):** *For, And, Nor, But, Or, Yet, So* — join equal grammatical units.
- **Subordinating Conjunctions:** *because, since, although, though, while, unless, until, before, after, whereas, if, that* — join a dependent clause to a main clause.
- **Correlative Conjunctions (Paired — NEVER mix halves!):**

| Correct Pair | Common Error to Avoid | Clear Model Sentence |
|---|---|---|
| **Hardly / Scarcely … `when`** | Do NOT use *than* or *then*! | ***Hardly** had we stepped out **when** the rain began.* |
| **No sooner … `than`** | Do NOT use *when* or *then*! | ***No sooner** did the bell ring **than** the students stood up.* |
| **Although / Though … `yet` (or comma)** | NEVER use *but* after *although/though*! | ***Although** he worked hard, (**yet**) he missed the cutoff by one mark.* |
| **Not only … `but also`** | Place both halves before matching structures! | *She speaks **not only** Hindi **but also** Marathi.* (Not *She not only speaks Hindi but also Marathi.*) |
| **Both … `and`** | NEVER use *as well as* or *along with* after *both*! | ***Both** Rohan **and** Priya qualified.* |
| **Either … `or` / Neither … `nor`** | Keep pairs exact | ***Neither** the soil **nor** the seed was tested.* |
| **Lest … `should`** | NEVER add *not* after *lest*! | *Revise your notes carefully **lest** you **should** forget key dates.* |
| **Whether … `or`** | Do NOT use *if ... or* in formal choices | *I do not know **whether** he will stay **or** leave.* |
| **Between … `and`** vs **From … `to`** | Never write *between 9 to 5*! | *The office stays open **between** 9 a.m. **and** 5 p.m.* (or ***from** 9 a.m. **to** 5 p.m.*) |
| **So … `that`** / **Such … `that`** | Result clauses | *He was **so** tired **that** he fell asleep at once.* |
| **Scarcely / Seldom `if ever`** vs **Seldom `or never`** | Do NOT mix them (*seldom or ever* is wrong!) | *She **seldom or never** misses a morning walk.* |

**Four More Frequently Tested Conjunction Rules:**
1. **`Until` (Time) vs `Unless` (Condition):** Both carry a negative meaning inside them. Never add `not` or `will` in their clause!
   - *Wait here **until** the rain **stops**.* (time) · *You cannot enter **unless** you **show** your pass.* (condition)
2. **Never pair `Because / Since / As` with `So / Therefore`:**
   - Wrong: ***Because** he was ill, **so** he stayed home.* → Right: ***Because** he was ill, he stayed home.*
3. **`Doubt` / `Doubtful`:** In an **affirmative** sentence, follow with **`if` or `whether`** (*I doubt **whether** it will rain*). In a **negative or question** sentence, follow with **`that`** (*I have **no doubt that** she will succeed*).
4. **`As ... as` vs `So ... as`:** Use `as ... as` in both positive and negative sentences; `so ... as` is used only in negative comparisons (*Copper is not **so** costly **as** gold*).

#### 4. Inversion — Putting the Auxiliary Verb Before the Subject

Normally English follows **Subject + Verb** (*I have never seen such snow*). **Inversion** flips this to **Auxiliary Verb + Subject + Main Verb** (*Never **have I seen** such snow*) for emphasis. Always watch for inversion in four exact exam triggers:

1. **Negative or restrictive expressions placed at the START of a sentence:** *Never, Seldom, Rarely, Hardly, Scarcely, Barely, No sooner, Little, Not only, Only then, Only by, Nowhere, Under no circumstances, On no account, At no time*.
   - Wrong: *No sooner **I reached** home than the phone rang.*
   - Right: *No sooner **did I reach** home than the phone rang.*
   - Wrong: *Seldom **we have** seen such dedication.*
   - Right: *Seldom **have we** seen such dedication.*
   - Right: ***Not only did** she top the written test, **but** she **also** helped her juniors.*
   - Right: ***Little did** he realize how valuable the soil sample was.*
2. **`So + Adjective / Adverb` at the start:** ***So clearly did** the teacher explain the rule that every student understood.*
3. **Conditional Inversion:** ***Had you informed** me earlier, I would have waited.* · ***Were I** in your place, I would accept the post.*
4. **Short agreement with `So`, `Neither`, `Nor`:** *Meera enjoys botany, and **so do I**.* · *Ravi did not attend the lecture, and **neither did Amit**.*

**Solved Examples:**
1. *Spot the error:* "No sooner he saw the inspector when he ran away." → **Correction:** "No sooner **did he see** the inspector **than** he ran away." (Use inversion `did he see` and pair `No sooner` with `than`.)
2. *Spot the error:* "Although the road was slippery, but the driver drove fastly." → **Correction:** "Although the road was slippery, (**yet**) the driver drove **fast**." (Remove `but`; replace `fastly` with `fast`.)
3. *Spot the error:* "She is enough strong to lift the crate, and she is senior than me." → **Correction:** "She is **strong enough** to lift the crate, and she is **senior to** me."

**Caution:** When a sentence begins with `Hardly`, `Scarcely`, or `No sooner`, check **two things every single time**: (1) Is there **inversion** (`had/did + Subject`)? (2) Is the second half paired accurately (`Hardly/Scarcely ... when`, `No sooner ... than`)?
""",
    },
    "P02.E05": {
        "id": "P02.E05",
        "title": "Complete Prepositions, Fixed Prepositions and Essential Phrasal Verbs",
        "hindi": "संपूर्ण पूर्वसर्ग (Prepositions), निश्चित पूर्वसर्ग एवं प्रमुख Phrasal Verbs",
        "visual": False,
        "searchTerms": [
            "prepositions at in on time place beside besides between among since for into by with",
            "zero preposition verbs discuss comprise despite enter resemble order",
            "80 fixed prepositions English grammar SSC ICAR",
            "phrasal verbs break bring call come cut fall get give go keep look make pass put run set take turn",
            "पूर्वसर्ग निश्चित पूर्वसर्ग फ्रेजल वर्ब",
        ],
        "markdown": r"""
A **preposition (पूर्वसर्ग)** is a small word (*at, in, on, by, to, with, from, of*) that shows how a noun or pronoun connects to the rest of the sentence in time, place, direction, or cause. Most errors happen when learners translate Hindi postpositions (*में, पर, से*) literally into English. Learning the core spatial logic, zero-preposition traps, fixed prepositions, and high-frequency phrasal verbs removes that guesswork completely.

#### 1. Core Prepositions of Time, Place and Movement

| Preposition Group | Clear Rule & Distinction | Concrete Examples |
|---|---|---|
| **`At / On / In` (Time)** | **`At`** = exact clock time / night / festivals; **`On`** = specific days & dates; **`In`** = months, years, seasons, centuries, parts of day | ***at** 7:30 a.m., **at** noon, **at** Diwali; **on** Monday, **on** 15 August, **on** Monday morning; **in** July, **in** 2026, **in** winter, **in** the morning* |
| **`At / In / On` (Place)** | **`At`** = exact point / small village / specific address; **`In`** = enclosed space / large city / country; **`On`** = touching a surface | *She lives **at** Pusa **in** New Delhi. The notebook is **on** the table.* |
| **`In` vs `Into`** | **`In`** = rest/position inside; **`Into`** = movement from outside to inside (or change of state) | *The frogs are **in** the pond. The frog jumped **into** the pond. Translate it **into** Hindi.* |
| **`On` vs `Onto`** | **`On`** = static surface; **`Onto`** = motion onto a surface | *The cat slept **on** the wall; then it leapt **onto** the roof.* |
| **`Beside` vs `Besides`** | **`Beside`** = next to (at the side of); **`Besides`** = in addition to | *Sit **beside** me. **Besides** wheat, they also grow mustard.* |
| **`Between` vs `Among`** | **`Between`** = two items (or distinct named items in a mutual relationship); **`Among`** = more than two as a group | *Divide the profit **between** Ravi and Sita. Distribute seeds **among** the villagers.* (*Treaty **between** India, Nepal and Bhutan* is also valid for distinct named parties!) |
| **`Since` vs `For` vs `From`** | **`Since`** = starting point (perfect tenses); **`For`** = total duration; **`From`** = starting point in any tense (often paired with `to/till`) | *It has rained **since** 6 a.m. **for** four hours. The seminar runs **from** Monday **to** Friday.* |
| **`By` vs `With`** | **`By`** = the doer (living agent) or mode of transport; **`With`** = the tool/instrument used | *The tree was cut **by** the farmer **with** an axe. Travel **by** train, go **on** foot.* |
| **`Across / Through / Along`** | **`Across`** = from one side to the other on a surface; **`Through`** = passing inside a 3D space; **`Along`** = parallel to a line/edge | *Swim **across** the river; walk **through** the forest/tunnel; stroll **along** the canal bank.* |
| **`Over / Above` & `Under / Below`** | **`Over / Under`** = directly vertical or covering/touching; **`Above / Below`** = higher/lower level on a scale without direct contact | *A fan hangs **over** the bed. Spread a sheet **over** the grain. Temperatures fell **below** 5°C; the village sits **above** sea level.* |
| **`In time` vs `On time`** | **`On time`** = punctual, right at the scheduled minute; **`In time`** = early enough before a deadline | *The train departed **on time** at 8:00. We reached the hall just **in time** to get front seats.* |
| **`In` vs `Within` (Future Time)** | **`In`** = at the end of a period; **`Within`** = before the period finishes | *He will return **in** a week (after 7 days). Submit the form **within** a week (anytime inside 7 days).* |
| **`Made of` vs `Made from`** | **`Made of`** = original material stays visible (physical change); **`Made from`** = material transforms (chemical change) | *The chair is **made of** wood. Curd is **made from** milk; paper is **made from** bamboo pulp.* |
| **`Die of` vs `Die from`** | **`Die of`** = disease, hunger, thirst, grief; **`Die from`** = wound, overwork, accident, snakebite | *He died **of** cholera. The crop died **from** severe frost.* (*Die **in** battle / **for** one's country.*) |

#### 2. Zero-Preposition Verbs (No Preposition in Active Voice!)

A very common mistake in exams is inserting an unnecessary preposition after verbs whose meaning already contains it:

| Wrong Expression | Correct Usage | Quick Explanation |
|---|---|---|
| *discuss **about** the issue* | **discuss the issue** | *Discuss* already means *talk about*. |
| *describe **about** the diagram* | **describe the diagram** | *Describe* takes a direct object. |
| *comprise **of** five units* | **comprise five units** | Say *comprise* OR *consist **of*** (in passive: *is comprised of* is avoided in strict exams). |
| *despite **of** heavy rain* | **despite heavy rain** | Say *despite* OR *in spite **of*** — never mix them! |
| *enter **into** the classroom* | **enter the classroom** | No *into* for physical entry (*enter **into** an agreement* IS correct!). |
| *resemble **with / to** her mother* | **resemble her mother** | Never add *with* or *to* after *resemble*. |
| *order **for** two cups of tea* | **order two cups of tea** | Verb *order* takes no *for* (noun *an order **for** seeds* takes *for*). |
| *emphasize / stress **on** revision* | **emphasize / stress revision** | Verb takes direct object (noun *put emphasis **on*** takes *on*). |
| *investigate **into** the matter* | **investigate the matter** | *Investigate* = *look into* (never add *into*). |
| *marry **with** someone (active)* | **marry someone** | Active: *Ram married Sita.* Passive: *Sita was **married to** Ram.* |
| *await **for** the result* | **await the result** | *Await* = *wait **for***. |
| *attack **on** the fort (verb)* | **attack the fort** | Verb takes direct object; noun takes *on* (*an attack **on** the fort*). |
| *reach **at** the station* | **reach the station** | Say *reach the station* OR *arrive **at** the station*. |
| *sign **on** the document* | **sign the document** | *Sign* directly takes the document as object. |
| *violate **against** / request **to** / tell **to** / ask **to** / lack **of** (verb)* | **violate rules / request him / tell her / ask them / lack funds** | Direct transitive verbs need no extra preposition. |

#### 3. Eighty Essential Fixed Prepositions (With Plain Meanings and Uses)

Memorize these combinations as complete chunks rather than isolated words:

| # | Fixed Expression | Meaning & Short Usage | # | Fixed Expression | Meaning & Short Usage |
|---|---|---|---|---|---|
| 1 | **Abide by** | Obey: *abide **by** the rules* | 41 | **Deal in / Deal with** | Trade (*deal **in** grains*) / Handle (*deal **with** clients*) |
| 2 | **Abound in / with** | Be rich in: *rivers abound **in** fish* | 42 | **Deficient in** | Lacking: *soil deficient **in** zinc* |
| 3 | **Absorbed in** | Deeply engaged: *absorbed **in** study* | 43 | **Depend on / upon** | Rely on: *yield depends **on** rainfall* |
| 4 | **Abstain from** | Keep away from: *abstain **from** tobacco* | 44 | **Deprive of** | Take away from: *deprived **of** water* |
| 5 | **Accede to** | Agree to: *accede **to** a request* | 45 | **Desirous of** | Wanting: *desirous **of** success* |
| 6 | **Access to** | Entry/reach: *access **to** clean water* | 46 | **Devoid of** | Completely lacking: *devoid **of** merit* |
| 7 | **Account for** | Explain: *account **for** the loss* | 47 | **Differ from / with** | Unlike (*differ **from** wheat*) / Disagree (*differ **with** you*) |
| 8 | **Accuse of** | Blame: *accused **of** negligence* | 48 | **Dispose of** | Get rid of (single `f`!): *dispose **of** waste* |
| 9 | **Accustomed to** | Used to (+ `V-ing`): *accustomed **to** working* | 49 | **Eligible for** | Qualified for: *eligible **for** the post* |
| 10 | **Acquainted with** | Familiar with: *acquainted **with** the method* | 50 | **Endowed with** | Gifted with: *endowed **with** patience* |
| 11 | **Acquit of** | Free from blame: *acquitted **of** theft* | 51 | **Envious of / Jealous of** | Resentful of: *envious **of** her progress* |
| 12 | **Adapt to** | Adjust: *adapt **to** arid climates* | 52 | **Exempt from** | Excused from: *exempt **from** fees* |
| 13 | **Addicted to** | Habitually dependent (+ `V-ing`): *addicted **to** gaming* | 53 | **Familiar with / to** | *I am familiar **with** it; his face is familiar **to** me* |
| 14 | **Adhere to** | Stick firmly to: *adhere **to** schedule* | 54 | **Fond of** | Liking strongly: *fond **of** reading* |
| 15 | **Afraid of** | Fearful: *afraid **of** snakes* | 55 | **Free from** | Without: *free **from** pests* |
| 16 | **Agree with / to / on** | *agree **with** a person, **to** a plan, **on** a point* | 56 | **Full of / Filled with** | *a basket full **of** fruit; filled **with** joy* |
| 17 | **Aim at** | Point toward: *aim **at** accuracy* | 57 | **Good at / Weak in** | *good **at** math; weak **in** spelling* |
| 18 | **Akin to** | Similar to: *a symptom akin **to** blight* | 58 | **Grateful to (person) for (thing)** | *grateful **to** you **for** your help* |
| 19 | **Aloof from** | Distant from: *keep aloof **from** rumours* | 59 | **Guilty of** | Responsible for fault: *guilty **of** delay* |
| 20 | **Alternative to** | Choice instead of: *an alternative **to** urea* | 60 | **Heir to (property) / of (person)** | *heir **to** the farm* |
| 21 | **Amazed / Astonished at** | Surprised: *amazed **at** his speed* | 61 | **Indifferent to** | Uncaring: *indifferent **to** criticism* |
| 22 | **Angry with / at** | *angry **with** a person, **at** a thing/delay* | 62 | **Inferior to / Superior to** | *superior **to** older varieties* |
| 23 | **Annoyed with / at** | *annoyed **with** him **at** his carelessness* | 63 | **Infested with** | Overrun by pests: *field infested **with** weeds* |
| 24 | **Anxious about / for** | Worried (*about* health) / Eager (*for* news) | 64 | **Insist on** | Demand firmly (+ `V-ing`): *insist **on** checking* |
| 25 | **Apologize to (person) for (fault)** | *apologize **to** her **for** being late* | 65 | **Interested in** | Curious about: *interested **in** agronomy* |
| 26 | **Approve of** | Support: *approve **of** the proposal* | 66 | **Key to** | Crucial solution: *revision is the key **to** success* |
| 27 | **Ashamed of** | Embarrassed: *ashamed **of** lying* | 67 | **Known to** | Recognized by (in passive): *known **to** everyone* |
| 28 | **Assure of** | Promise confidently: *assure you **of** help* | 68 | **Laugh at / Smile at** | Mock / look pleasantly at: *do not laugh **at** others* |
| 29 | **Attend to / on** | Pay attention (*attend **to** work*) / Serve (*attend **on** a patient*) | 69 | **Liable to / for** | Likely (*liable **to** frost*) / Legally responsible (*liable **for** loss*) |
| 30 | **Avail oneself of** | Make use of: *avail yourself **of** the library* | 70 | **Listen to** | Pay ear to: *listen **to** instructions* |
| 31 | **Averse to** | Strongly opposed (+ `V-ing`): *averse **to** taking risks* | 71 | **Obedient to / Obliged to** | *obedient **to** parents; obliged **to** my mentor* |
| 32 | **Aware of** | Informed about: *aware **of** the syllabus* | 72 | **Part from (person) / Part with (thing)** | *parted **from** friends; unwilling to part **with** old books* |
| 33 | **Believe in** | Trust existence/value: *believe **in** hard work* | 73 | **Persist in** | Continue steadily: *persist **in** your efforts* |
| 34 | **Beware of** | Be cautious about: *beware **of** pickpockets* | 74 | **Prefer to / Prevent from** | *prefer rice **to** bread; prevent soil **from** eroding* |
| 35 | **Blind in / Blind to** | *blind **in** one eye; blind **to** his own faults* | 75 | **Pride oneself on / Proud of** | *prides himself **on** neatness; proud **of** her work* |
| 36 | **Boast of** | Brag about: *never boast **of** wealth* | 76 | **Prohibit from / Refrain from** | *prohibited **from** smoking; refrain **from** gossip* |
| 37 | **Capable of** | Able (+ `V-ing`): *capable **of** solving this* | 77 | **Recover from / Rely on** | *recovered **from** fever; rely **on** verified notes* |
| 38 | **Comply with** | Obey: *comply **with** safety norms* | 78 | **Similar to / Sympathize with** | *similar **to** the sample; sympathize **with** farmers* |
| 39 | **Congratulate on** | Praise for achievement: *congratulate her **on** winning* | 79 | **Succeed in / Suffer from** | *succeeded **in** passing; suffered **from** drought* |
| 40 | **Consist of / Cope with** | *consists **of** four parts; cope **with** stress* (never *cope up with*!) | 80 | **Yield to / Zealous for** | *never yield **to** temptation; zealous **for** reform* |

#### 4. Sixty-Five High-Frequency Phrasal Verbs (Grouped by Base Verb)

A **phrasal verb** combines a simple verb with an adverb or preposition to create a fresh meaning. Learning them by root verb makes recall easy:

- **BREAK:** **break down** (stop working / lose emotional control: *The tractor broke down*); **break into** (enter by force: *Thieves broke into the store*); **break out** (start suddenly — war, fire, disease: *Rust broke out in the valley*); **break up** (end a relationship or gathering).
- **BRING:** **bring about** (cause to happen: *Irrigation brought about higher yields*); **bring out** (publish or highlight: *The institute brought out a handbook*); **bring up** (raise a child / mention a topic: *She was brought up in Jaipur*).
- **CALL:** **call off** (cancel: *The match was called off due to rain*); **call on** (visit a person: *We called on our retired professor*); **call at** (visit a place); **call for** (require/demand: *This crisis calls for swift action*); **call in** (summon an expert: *Call in the vet*).
- **COME:** **come across** (find by chance: *I came across an old map*); **come by** (obtain/acquire: *Good seeds are hard to come by*); **come off** (succeed / take place); **come round** (regain consciousness / change one's mind).
- **CUT:** **cut down** (reduce consumption / fell a tree: *Cut down on sugar*); **cut off** (disconnect/isolate: *Floods cut off three villages*); **cut out for** (naturally suited for: *He is cut out for research*).
- **FALL:** **fall back on** (rely on as backup: *We fell back on stored grain*); **fall out** (quarrel: *The partners fell out over costs*); **fall through** (fail/collapse: *The plan fell through*).
- **GET:** **get along with** (have friendly relations); **get away with** (escape punishment); **get over** (recover from illness/setback: *She got over the fever*); **get rid of** (remove/discard); **get through** (pass an exam / complete: *He got through Prelims easily*).
- **GIVE:** **give in** (surrender/yield: *Never give in to fear*); **give up** (stop trying / quit a habit: *He gave up smoking*); **give away** (distribute / reveal a secret); **give off** (emit smell/gas/heat: *Compost gives off warmth*).
- **GO:** **go through** (examine carefully / endure hardship: *Go through every option*); **go off** (explode / spoil — food: *The milk went off*); **go on** (continue); **go over** (review/check).
- **KEEP:** **keep up with** (stay at the same pace: *Keep up with daily revision*); **keep on** (continue persistently); **keep off** (stay away from: *Keep off the newly sown plot*).
- **LOOK:** **look after** (take care of: *Look after the seedlings*); **look down upon** (despise/treat as inferior); **look forward to** (await eagerly + `V-ing`); **look into** (investigate: *The officer looked into the complaint*); **look up** (search in a book/dictionary); **look up to** (admire/respect: *Juniors look up to her*).
- **MAKE:** **make out** (understand/decipher: *I could not make out his handwriting*); **make up** (invent a story / reconcile / compensate); **make up for** (compensate for lost time: *Extra study made up for the missed week*).
- **PASS:** **pass away** (die gently); **pass out** (faint/lose consciousness); **pass off** (happen / falsely present as genuine).
- **PUT:** **put off** (postpone: *Never put off today's revision*); **put out** (extinguish a fire/light: *Put out the lantern*); **put up with** (tolerate patiently: *She refused to put up with noise*); **put down** (write down / suppress a revolt).
- **RUN:** **run into** (meet unexpectedly / face trouble: *I ran into my classmate*); **run out of** (exhaust supply: *We ran out of ink*); **run over** (knock down with a vehicle).
- **SET:** **set off / set out** (begin a journey: *They set out at dawn*); **set up** (establish/start: *ICAR set up a new lab*); **set aside** (save/reserve or reject legally: *Set aside an hour daily*).
- **TAKE:** **take after** (resemble an older relative: *She takes after her mother*); **take off** (leave the ground / remove clothing / grow rapidly); **take over** (assume control); **take down** (write/note down).
- **TURN:** **turn down** (reject an offer/request: *He turned down the risky deal*); **turn up** (appear/arrive unexpectedly: *Only ten members turned up*); **turn out** (prove to be / attend: *The experiment turned out well*).

**Caution:** Never write *cope **up** with* (always **cope with**), *dispose **off*** (always **dispose of** with a single `f`), or *congratulate **for*** (always **congratulate on**)!
""",
    },
    "P02.E06": {
        "id": "P02.E06",
        "title": "Active and Passive Voice — Complete Conversion Rules and Practice",
        "hindi": "कर्तृवाच्य और कर्मवाच्य (Active & Passive Voice) — संपूर्ण नियम एवं अभ्यास",
        "visual": False,
        "searchTerms": [
            "active passive voice conversion table tenses modals imperatives",
            "double object passive wh questions who by whom infinitive passive",
            "passive voice fixed prepositions known to surprised at contained in",
            "कर्तृवाच्य कर्मवाच्य नियम उदाहरण",
        ],
        "markdown": r"""
Changing a sentence between **Active Voice** and **Passive Voice** is one of the cleanest, most reliable scoring sections in English papers because it follows exact mechanical rules. Once you remember one central formula, you can check any option in five seconds.

#### 1. The Core Idea and Golden Formula

- In **Active Voice**, the subject **performs** the action: *The farmer **irrigates** the field.*
- In **Passive Voice**, the receiver (object) moves to the front and **receives** the action: *The field **is irrigated** by the farmer.*

**The Golden Formula of Every Passive Sentence:**
$$\text{New Subject (old object)} + \textbf{form of 'be' (matching original tense)} + \textbf{V3 (Past Participle)} + (\text{by} + \text{agent})$$

Notice two vital checkpoints:
1. **The tense NEVER changes** when converting Active ↔ Passive (unlike Narration!). A Simple Past active sentence stays Simple Past in passive (*wrote → was written*).
2. **Only transitive verbs (verbs with an object)** can be converted cleanly into passive voice. An intransitive sentence like *The child sleeps* has no passive form.
3. **Pronoun Subject ↔ Object swap:** `I ↔ me`, `we ↔ us`, `you ↔ you`, `he ↔ him`, `she ↔ her`, `it ↔ it`, `they ↔ them`, `who ↔ whom`.

#### 2. Complete Tense-by-Tense Conversion Table

Out of 12 tenses, **8 tenses** regularly convert to Passive Voice. Four tenses (**Present Perfect Continuous, Past Perfect Continuous, Future Continuous, and Future Perfect Continuous**) do **not** normally form natural passive sentences because `been being` or `will be being` is clumsy.

| Tense | Active Structure | Passive Structure | Worked Conversion |
|---|---|---|---|
| **Simple Present** | `V1 / V1+s` | `is / am / are + V3` | *She **writes** letters.* → *Letters **are written** by her.* |
| **Present Continuous** | `is/am/are + V-ing` | `is/am/are + being + V3` | *They **are testing** the soil.* → *The soil **is being tested** by them.* |
| **Present Perfect** | `has/have + V3` | `has/have + been + V3` | *He **has repaired** the pump.* → *The pump **has been repaired** by him.* |
| **Simple Past** | `V2` (`did + V1`) | `was / were + V3` | *The committee **approved** the draft.* → *The draft **was approved** by the committee.* |
| **Past Continuous** | `was/were + V-ing` | `was/were + being + V3` | *Ravi **was painting** the gate.* → *The gate **was being painted** by Ravi.* |
| **Past Perfect** | `had + V3` | `had + been + V3` | *Rain **had damaged** the crop.* → *The crop **had been damaged** by rain.* |
| **Simple Future** | `will/shall + V1` | `will/shall + be + V3` | *We **will publish** the list.* → *The list **will be published** by us.* |
| **Future Perfect** | `will/shall have + V3` | `will/shall have + been + V3` | *She **will have typed** the report.* → *The report **will have been typed** by her.* |

**Quick Spotter Trick for MCQs:**
- See `-ing` in Active? Look for **`being + V3`** in Passive!
- See `has / have / had + V3` in Active? Look for **`been + V3`** in Passive!
- See a Modal (`can, could, may, might, must, should, ought to, would`) in Active? Look for **`Modal + be + V3`** (and `Modal + have + been + V3` for perfect modals)!
  - *Active:* *Students **must follow** the rules.* → *Passive:* *The rules **must be followed** by students.*
  - *Active:* *He **could have solved** the sum.* → *Passive:* *The sum **could have been solved** by him.*

#### 3. Special Sentence Patterns in Passive Voice

**Pattern 1 — Double-Object (Ditransitive) Verbs:**
Verbs like *give, send, teach, show, tell, offer, lend, ask* often take two objects (an indirect object = person, and a direct object = thing). **Either** object can become the passive subject:
- *Active:* *The teacher gave **me** **a book**.*
- *Passive 1 (more natural):* ***I** was given a book by the teacher.*
- *Passive 2:* ***A book** was given **to me** by the teacher.*

**Pattern 2 — Imperative Sentences (Commands, Requests, Advice, `Let`):**
- **Command with an object (`Let + Object + be + V3` or `You are ordered to...`):**
  - *Open the window.* → ***Let** the window **be opened**.* (or *You are ordered to open the window.*)
  - *Do not touch the wire.* → *Let the wire **not be touched**.* (or *You are warned **not to touch** the wire.*)
- **Request (`Please / Kindly`):** Drop *please/kindly* and begin with **`You are requested to`**:
  - *Please help the elderly lady.* → ***You are requested to** help the elderly lady.*
- **Moral duty or general advice (`should be + V3` or `You are advised to...`):**
  - *Respect your teachers.* → *Your teachers **should be respected**.*
  - *Help the poor.* → *The poor **should be helped**.*
- **Intransitive Imperative (no object):** Always use *You are ordered / advised / requested to...*:
  - *Work hard.* → *You are advised to work hard.* · *Stand up.* → *You are ordered to stand up.*
- **Sentences already starting with `Let`:** *Let him complete the chart.* → ***Let** the chart **be completed** by him.*

**Pattern 3 — Interrogative Sentences (Yes/No and Wh-Questions):**
Keep the sentence in **question form** (auxiliary verb BEFORE the subject, ending with `?`)!
- **Yes/No Questions:**
  - *Do you speak Tamil?* → ***Is** Tamil **spoken** by you?*
  - *Did she finish the work?* → ***Was** the work **finished** by her?*
  - *Have they invited Ravi?* → ***Has** Ravi **been invited** by them?*
- **Standard Wh-Questions (`What, When, Where, Why, How, Which`):** Keep the Wh-word first, followed immediately by the passive helping verb:
  - *Why did he break the jar?* → *Why **was** the jar **broken** by him?*
  - *What are you writing?* → *What **is being written** by you?*
- **The Two Famous Traps (`Who` and `Whom`):**
  - **`Who`** changes to **`By whom`** (+ auxiliary + subject + V3):
    - *Who broke this beaker?* → ***By whom** was this beaker broken?* (or *Who was this beaker broken **by**?*)
    - *Who teaches you English?* → ***By whom** are you taught English?*
  - **`Whom`** changes to **`Who`**:
    - *Whom did you invite?* → ***Who** was invited by you?*

**Pattern 4 — Infinitive Passive (`to + V1` → `to be + V3`):**
- *I have **to complete** this ledger.* → *This ledger has **to be completed** by me.*
- *There is no time **to lose**.* → *There is no time **to be lost**.*
- *It is time **to close** the lab.* → *It is time **for** the lab **to be closed**.*
- *Note on `let / make / hear / see`:* Remember bare infinitive regains `to` in passive (except `let`): *She **made** him **wait**.* → *He was **made to wait** by her.*

**Pattern 5 — Verbs Taking Fixed Prepositions Instead of `by`:**
This is an absolute exam favourite! Never blindly put `by` after these verbs in Passive Voice:

| Verb | Correct Preposition (NOT `by`!) | Model Passive Sentence |
|---|---|---|
| **Know, Oblige, Marry** | **`to`** | *He is **known to** me.* · *Sita was **married to** Ram.* |
| **Surprise, Astonish, Amaze, Shock, Alarm, Disappoint, Annoy (thing), Vex (thing)** | **`at`** | *I was **surprised at** his sudden arrival.* · *We were **alarmed at** the news.* |
| **Please, Satisfy, Disgust, Annoy (person), Fill, Cover, Crowd, Line, Decorate, Throng** | **`with`** | *The teacher was **pleased with** our work.* · *The hall was **filled with** smoke.* |
| **Contain, Interest, Engross, Absorb** | **`in`** | *This jar **contains** honey.* → *Honey is **contained in** this jar.* · *She is **interested in** botany.* |
| **Prepare** | **`for`** | *We are **prepared for** the worst.* |

**Pattern 6 — Quasi-Passive Verbs & Impersonal / Vague Agents:**
- **Quasi-passive (verbs of taste/smell/feel):** *Honey tastes sweet.* → *Honey is sweet **when it is tasted**.* · *The rose smells sweet.* → *The rose is sweet **when smelt**.*
- **Omit vague agents (`someone, somebody, people, one, police, they`):**
  - *Someone stole my bicycle.* → *My bicycle **was stolen**.* (no need for *by someone*)
  - *People say that he is honest.* → ***It is said that** he is honest.* (or *He is said **to be** honest.*)

#### 4. Fifteen Solved Practice Conversions

1. **Active:** *The gardener waters the seedlings every morning.*
   **Passive:** *The seedlings **are watered** by the gardener every morning.* (Simple Present → `are + V3`.)
2. **Active:** *Someone has stolen the laboratory microscope.*
   **Passive:** *The laboratory microscope **has been stolen**.* (Present Perfect; vague subject *someone* omitted.)
3. **Active:** *Why were the workers digging a trench?*
   **Passive:** *Why **was** a trench **being dug** by the workers?* (Past Continuous Wh-question → `was + subj + being + V3`.)
4. **Active:** *Who composed the Indian National Anthem?*
   **Passive:** ***By whom** was the Indian National Anthem composed?* (`Who` → `By whom` + Simple Past.)
5. **Active:** *Whom did the principal nominate for the prize?*
   **Passive:** ***Who** was nominated for the prize by the principal?* (`Whom` → `Who`.)
6. **Active:** *The news of the drought alarmed all the villagers.*
   **Passive:** *All the villagers were **alarmed at** the news of the drought.* (Fixed preposition `at`, not `by`.)
7. **Active:** *This bottle contains distilled water.*
   **Passive:** *Distilled water is **contained in** this bottle.* (Fixed preposition `in`.)
8. **Active:** *Everybody knows Dr. Swaminathan.*
   **Passive:** *Dr. Swaminathan is **known to** everybody.* (Fixed preposition `to`.)
9. **Active:** *Please keep your admit card safely.*
   **Passive:** ***You are requested to** keep your admit card safely.* (Polite imperative.)
10. **Active:** *Do not waste irrigation water.*
    **Passive:** ***Let** irrigation water **not be wasted**.* (or *Irrigation water should not be wasted.*)
11. **Active:** *The coach made the athletes run five kilometres.*
    **Passive:** *The athletes were **made to run** five kilometres by the coach.* (Bare infinitive takes `to` in passive.)
12. **Active:** *She is going to submit the thesis tomorrow.*
    **Passive:** *The thesis is **going to be submitted** by her tomorrow.* (`going to + V1` → `going to be + V3`.)
13. **Active:** *It is time to harvest the mustard crop.*
    **Passive:** *It is time **for** the mustard crop **to be harvested**.* (Infinitive pattern.)
14. **Active:** *Did the postman deliver the parcel on time?*
    **Passive:** ***Was** the parcel **delivered** by the postman on time?* (Simple Past Yes/No question.)
15. **Passive → Active:** *The old bridge was being repaired by the engineers.*
    **Active:** *The engineers **were repairing** the old bridge.* (Reverse `was being + V3` back to Past Continuous!)

**Caution:** Always check whether a sentence keeps its **original tense** and uses **V3**. If an active sentence is in Simple Past (`V2`), any passive option containing `had been` or `is` can be eliminated immediately!
""",
    },
    "P02.E07": {
        "id": "P02.E07",
        "title": "Direct and Indirect Speech (Narration) — Complete Rules and Practice",
        "hindi": "प्रत्यक्ष और अप्रत्यक्ष कथन (Direct & Indirect Speech) — संपूर्ण नियम एवं अभ्यास",
        "visual": False,
        "searchTerms": [
            "direct indirect speech narration rules tense backshift SON rule",
            "time place word changes today yesterday tomorrow indirect speech",
            "interrogative imperative let exclamatory optative narration SSC",
            "प्रत्यक्ष अप्रत्यक्ष कथन नियम उदाहरण",
        ],
        "markdown": r"""
In **Direct Speech**, we quote a speaker's exact words inside quotation marks: *Meera said, "I am revising English today."* In **Indirect (Reported) Speech**, we report what the speaker said in our own words without quotation marks: *Meera said that she was revising English that day.*

Just four clean steps handle almost every Narration question: **(1) Check the Reporting Verb, (2) Adjust Pronouns using `SON`, (3) Shift Tense if needed, and (4) Update Time/Place words.**

#### 1. The Reporting Verb Rule (When Tenses Change — and When They Do NOT!)

Look at the verb **outside** the quotation marks (*says, will say, said*):
- **If the reporting verb is in PRESENT or FUTURE tense** (*says, tells, has said, will say*): **DO NOT change the tense** inside the quotation marks! Only update pronouns naturally.
  - *Direct:* *Ravi **says**, "I **am** ready."* → *Indirect:* *Ravi **says** that he **is** ready.*
  - *Direct:* *She **will say**, "I **worked** hard."* → *Indirect:* *She **will say** that she **worked** hard.*
- **If the reporting verb is in PAST tense** (*said, told, asked*): **Backshift the tense** one step into the past according to the table below — **EXCEPT** when the quoted sentence states a **universal truth, scientific fact, proverb, habitual truth, or historical event**!
  - *Universal truth exception:* *The teacher said, "The Earth **revolves** around the Sun."* → *The teacher said that the Earth **revolves** around the Sun.* (NO backshift!)
  - *Proverb exception:* *He said, "Honesty **is** the best policy."* → *He said that honesty **is** the best policy.*

#### 2. Complete Tense and Modal Backshift Table (When Reporting Verb Is Past)

| Direct Speech Tense | Indirect Speech Tense | Clear Example |
|---|---|---|
| **Simple Present** (`V1 / V1+s`) | **Simple Past** (`V2`) | *"I **write** daily."* → *He said that he **wrote** daily.* |
| **Present Continuous** (`is/am/are + V-ing`) | **Past Continuous** (`was/were + V-ing`) | *"She **is reading**."* → *He said that she **was reading**.* |
| **Present Perfect** (`has/have + V3`) | **Past Perfect** (`had + V3`) | *"We **have won**."* → *They said that they **had won**.* |
| **Present Perfect Cont.** (`has/have been + V-ing`) | **Past Perfect Cont.** (`had been + V-ing`) | *"It **has been raining**."* → *She said that it **had been raining**.* |
| **Simple Past** (`V2`) | **Past Perfect** (`had + V3`) | *"I **saw** him."* → *She said that she **had seen** him.* |
| **Past Continuous** (`was/were + V-ing`) | **Past Perfect Cont.** (`had been + V-ing`) | *"He **was sleeping**."* → *She said that he **had been sleeping**.* |
| **Past Perfect / Past Perfect Cont.** | **No change!** | *"I **had finished**."* → *He said that he **had finished**.* |
| **`will` / `shall` (future)** | **`would`** (`should` for advice/question) | *"I **will** help."* → *He said that he **would** help.* |
| **`can` / `may`** | **`could` / `might`** | *"I **can** swim."* → *She said that she **could** swim.* |
| **`must`** (present obligation) | **`had to`** (stays `must` for eternal moral rule) | *"I **must** leave now."* → *He said that he **had to** leave then.* |
| **`could, would, should, might, ought to, used to`** | **No change!** | *"You **should** rest."* → *He said that I **should** rest.* |

#### 3. Pronoun Changes — The Simple `SON` (`1–2–3`) Rule

Memorize the three letters **`S – O – N`** lined up under **`1 – 2 – 3`**:
- **1st Person (`I, me, my, mine, we, us, our`)** changes according to the **S**ubject of the reporting verb.
  - ***She** said to me, "**I** lost **my** key."* → *She told me that **she** had lost **her** key.*
- **2nd Person (`you, your, yours`)** changes according to the **O**bject of the reporting verb.
  - *He said to **me**, "**You** did **your** best."* → *He told me that **I** had done **my** best.*
  - *He said to **her**, "**You** are kind."* → *He told her that **she** was kind.*
- **3rd Person (`he, she, it, they, him, her, them, names`)** → **N**o change!
  - *I said to him, "**Rohan** is honest."* → *I told him that **Rohan** was honest.*

#### 4. Time and Place Word Changes

When reporting from a later time and place, shift "near" words to "distant" words:

| Direct Speech | Indirect Speech | Direct Speech | Indirect Speech |
|---|---|---|---|
| `now` | **then** | `yesterday` | **the previous day / the day before** |
| `today` | **that day** | `tomorrow` | **the next day / the following day** |
| `tonight` | **that night** | `last night / week` | **the previous night / week** |
| `here` | **there** | `next week / year` | **the following week / year** |
| `this` | **that** | `ago` | **before** |
| `these` | **those** | `thus` | **so** |
| `hence` | **thence** | `come` *(when moving away)* | **go** *(keep `come` if reporting at the same spot)* |

#### 5. Conversion Rules for All Five Sentence Types

**1. Assertive Sentences (Statements):**
- `said` stays `said`; **`said to`** changes to **`told`** (NEVER write *told to*!).
- Remove comma and quotes; connect with **`that`**.
- *Direct:* *Amit said to Priya, "I finished the project yesterday."*
- *Indirect:* *Amit **told** Priya **that** he **had finished** the project **the previous day**.*

**2. Interrogative Sentences (Questions):**
- Change `said / said to` to **`asked`**, **`inquired of`**, or **`wanted to know`**.
- **NEVER use `that` before `if`, `whether`, or a `Wh`-word!**
- **Yes/No Questions** (starting with *is, are, do, did, have, can, will*): use connector **`if`** or **`whether`**.
- **Wh-Questions** (starting with *what, where, when, why, who, how*): use the **Wh-word itself** as the connector.
- **Most Crucial Step — Flip Question Order into Statement Order (`Subject + Verb`) and replace `?` with a full stop `.`:**
  - *Direct:* *She said to me, "Are you preparing for ICAR?"*
  - *Indirect:* *She **asked** me **if I was** preparing for ICAR.* (Notice `I was`, NOT `was I`!)
  - *Direct:* *The officer said to the farmer, "Where did you buy these seeds?"*
  - *Indirect:* *The officer **asked** the farmer **where he had bought** those seeds.* (Notice `did` disappears and verb shifts to `had bought`!)

**3. Imperative Sentences (Orders, Requests, Advice, Prohibitions):**
- Choose the reporting verb to match the speaker's tone: **`ordered`**, **`commanded`**, **`requested`** (drop *please/kindly*!), **`advised`**, **`warned`**, **`urged`**, **`begged`**, or **`forbade`**.
- Connect with **`to + V1`** for positive commands and **`not to + V1`** for negative (`Don't...`) commands.
- *Direct:* *The teacher said to the students, "Open your books."* → *The teacher **ordered** the students **to open** their books.*
- *Direct:* *She said to him, "Please lend me your pen."* → *She **requested** him **to lend** her his pen.*
- *Direct:* *The doctor said to the patient, "Do not eat oily food."*
  - *Indirect A:* *The doctor **advised** the patient **not to eat** oily food.*
  - *Indirect B:* *The doctor **forbade** the patient **to eat** oily food.* (Remember: **`forbade` already means "ordered NOT to"**, so NEVER write *forbade not to*!)

**4. `Let` Sentences — Proposal vs Permission:**
- **Proposal / Suggestion (`Let us / Let's`):** Change `said / said to` to **`proposed (to)`** or **`suggested (to)`**, and use **`that we/they should + V1`** (note: *proposed/suggested* ALWAYS keep **`to`** before a person: *He suggested **to** me*!):
  - *Direct:* *Ritu said to her friends, "Let's revise mock tests together."*
  - *Indirect:* *Ritu **suggested to** her friends **that they should revise** mock tests together.*
- **Permission / Wish (`Let me / him / them`):** Use `requested ... to let / to allow` or `wished that ... might`:
  - *Direct:* *The child said to his mother, "Let me play for ten minutes."*
  - *Indirect:* *The child **requested** his mother **to let him play** for ten minutes.*

**5. Exclamatory and Optative Sentences:**
- **Exclamatory Sentences** (*Hurrah!, Alas!, Bravo!, What a...!, How...!*) turn into **statements** joined by `that`:
  - `Hurrah! / Aha!` → **`exclaimed with joy`** · `Alas! / Oh!` → **`exclaimed with sorrow/grief`**
  - `Bravo! / Well done!` → **`applauded (object) saying that`** · `What! / How!` → **`exclaimed with wonder/surprise`** (replace *what/how* with **`very`** before an adjective or **`great`** before a noun!)
  - *Direct:* *They said, "Hurrah! We have won the trophy!"* → *They **exclaimed with joy that** they had won the trophy.*
  - *Direct:* *She said, "What a beautiful garden this is!"* → *She **exclaimed with wonder that** that was a **very** beautiful garden.*
- **Optative Sentences (Prayers, Wishes, Blessings, Greetings):**
  - *Direct:* *The old woman said to me, "May God bless you!"* → *The old woman **prayed that** God **might** bless me.*
  - *Direct:* *He said, "Would that I were rich!"* → *He **wished that** he were rich.*
  - *Direct:* *She said to her friend, "Good morning!"* → *She **wished** her friend good morning.* (For *Goodbye / Good night / Farewell*, use **`bade`**: *He **bade** his colleagues farewell.*)

#### 6. Fifteen Solved Practice Conversions

1. **Direct:** *Mohan said, "I am going to the library now."*
   **Indirect:** *Mohan said that he **was going** to the library **then**.*
2. **Direct:** *The professor says, "Soil pH controls nutrient availability."*
   **Indirect:** *The professor **says** that soil pH **controls** nutrient availability.* (Present reporting verb → no tense shift.)
3. **Direct:** *The guide said, "The Himalayas lie to the north of India."*
   **Indirect:** *The guide said that the Himalayas **lie** to the north of India.* (Geographical universal fact → no tense shift.)
4. **Direct:** *Kavita said to me, "Did you receive my email yesterday?"*
   **Indirect:** *Kavita **asked** me **if I had received** her email **the previous day**.*
5. **Direct:** *He said to the clerk, "When will the counter open?"*
   **Indirect:** *He **asked** the clerk **when the counter would open**.* (Statement word order: `the counter would open`.)
6. **Direct:** *She said to her brother, "Why are you making a noise?"*
   **Indirect:** *She **asked** her brother **why he was making** a noise.*
7. **Direct:** *The captain said to the soldiers, "March forward without fear."*
   **Indirect:** *The captain **commanded** the soldiers **to march** forward without fear.*
8. **Direct:** *The librarian said to us, "Do not write on library books."*
   **Indirect:** *The librarian **forbade** us **to write** on library books.* (Or *ordered us **not to write***.)
9. **Direct:** *Anil said to his friend, "Please wait for me here till tomorrow."*
   **Indirect:** *Anil **requested** his friend **to wait** for him **there** till **the next day**.*
10. **Direct:** *She said to us, "Let us plant shade trees around the hostel."*
    **Indirect:** *She **proposed to** us **that we should plant** shade trees around the hostel.*
11. **Direct:** *The boy said, "Alas! My pet bird is dead."*
    **Indirect:** *The boy **exclaimed with sorrow that** his pet bird **was** dead.*
12. **Direct:** *The coach said to the team, "Bravo! You played wonderfully."*
    **Indirect:** *The coach **applauded** the team, **saying that** they **had played** wonderfully.*
13. **Direct:** *My grandmother said to me, "May you live long and prosper!"*
    **Indirect:** *My grandmother **prayed/blessed that** I **might** live long and prosper.*
14. **Direct:** *He said to her, "What a clever solution you have found!"*
    **Indirect:** *He **exclaimed with surprise** that she **had found** a **very** clever solution.*
15. **Indirect → Direct:** *She told me that she had been waiting for the bus for an hour.*
    **Direct:** *She said to me, "I **have been waiting** (or **was waiting**) for the bus for an hour."*

**Caution:** Two tiny errors trap thousands of candidates in Narration MCQs: (1) writing `told to` (*She told to me* is ALWAYS wrong — write *She told me*!), and (2) putting `that` before a Wh-word or `if` (*He asked me that where I lived* is ALWAYS wrong — drop `that`!).
""",
    },

    "P02.E08": {
        "id": "P02.E08",
        "title": "Complete Vocabulary Part 1 — 140+ Idioms and Phrases & 140+ One-Word Substitutions",
        "hindi": "संपूर्ण शब्दावली भाग 1 — 140+ मुहावरे (Idioms) एवं 140+ वाक्यांश के लिए एक शब्द",
        "visual": False,
        "searchTerms": [
            "140 idioms and phrases SSC ICAR Blackbook English vocabulary",
            "one word substitutions phobia mania cide cracy logy places people",
            "मुहावरे वाक्यांश के लिए एक शब्द",
        ],
        "markdown": r"""
Idioms and One-Word Substitutions are the most direct way to score quickly in General English: you either know the meaning in three seconds, or you waste time guessing. Grouping them by natural themes makes them dramatically easier to remember than reading a giant alphabetical list.

---

### PART A: 145 Essential Idioms and Phrases (Grouped by Theme)

#### 1. Body Parts (20 Idioms)
1. **A feather in one's cap** — an extra honour or proud achievement (*Winning the gold medal was a feather in her cap*).
2. **All ears** — listening with full attention.
3. **Apple of one's eye** — someone deeply loved and cherished.
4. **At arm's length** — keeping at a safe distance (*Keep bad company at arm's length*).
5. **Break a leg** — wish someone good luck before a performance.
6. **By the skin of one's teeth** — narrowly, by the smallest margin (*He passed by the skin of his teeth*).
7. **Cold feet** — sudden fear or loss of confidence before an event.
8. **Cost an arm and a leg** — be extremely expensive.
9. **Eye-wash** — mere pretence or deception.
10. **Face the music** — accept the unpleasant consequences of one's actions.
11. **Get out of hand** — become uncontrollable.
12. **Give someone the cold shoulder** — deliberately ignore or treat coldly.
13. **Green thumb / green fingers** — natural skill at growing plants.
14. **Have an axe to grind** — have a personal selfish motive.
15. **Keep one's chin up** — stay brave and cheerful in trouble.
16. **Keep an ear to the ground** — stay alert to news and trends.
17. **Lend a hand** — help someone willingly.
18. **Pay through the nose** — pay an unfairly huge amount of money.
19. **Pull someone's leg** — tease playfully as a joke.
20. **Turn a blind eye** — pretend not to notice something wrong.

#### 2. Animals and Nature (22 Idioms)
21. **A dark horse** — an unexpected winner whose ability was hidden.
22. **A lion's share** — the largest portion of something.
23. **A snake in the grass** — a hidden enemy pretending to be a friend.
24. **A white elephant** — a costly possession that is useless or expensive to maintain.
25. **A wolf in sheep's clothing** — a dangerous person pretending to be gentle.
26. **At a snail's pace** — moving painfully slowly.
27. **Barking up the wrong tree** — blaming the wrong person or following a wrong lead.
28. **Bell the cat** — take the first dangerous step to solve a shared risk.
29. **Birds of a feather** — people with very similar character or tastes.
30. **Cat and dog life** — a life full of constant quarrels.
31. **Crocodile tears** — insincere, pretended sorrow.
32. **Cry wolf** — raise a false alarm repeatedly.
33. **Dog in the manger** — a selfish person who neither uses something nor lets others use it.
34. **Fish out of water** — feeling completely uncomfortable in unfamiliar surroundings.
35. **Hold your horses** — pause, be patient, do not rush.
36. **Kill two birds with one stone** — achieve two goals with a single effort.
37. **Let the cat out of the bag** — accidentally reveal a secret.
38. **Make a mountain out of a molehill** — exaggerate a minor trouble into a huge crisis.
39. **Smell a rat** — suspect trickery or foul play.
40. **Take the bull by the horns** — confront a tough problem bravely and directly.
41. **Under the weather** — feeling slightly unwell or sick.
42. **Wild goose chase** — a foolish, hopeless search.

#### 3. Colours and Food (18 Idioms)
43. **A bolt from the blue** — a sudden, completely unexpected shock.
44. **A couch potato** — a lazy person who sits watching screens all day.
45. **A hard nut to crack** — a tough problem or stubborn person to deal with.
46. **A piece of cake** — an extremely easy task.
47. **Black sheep** — a disgraceful or odd member of a family/group.
48. **Blue blood** — royal or aristocratic ancestry.
49. **Bread and butter** — one's main source of livelihood.
50. **Bring home the bacon** — earn money to support the family.
51. **Caught red-handed** — caught right in the act of doing wrong.
52. **Cry over spilt milk** — waste time regretting an unchangeable past mistake.
53. **Eat humble pie** — admit one's mistake humbly after being proven wrong.
54. **In black and white** — clearly written down on paper.
55. **In the red** — in debt or running at a financial loss.
56. **Once in a blue moon** — very rarely.
57. **Out of the blue** — unexpectedly, without warning.
58. **Red-letter day** — a joyful, memorable, or historic day.
59. **Spill the beans** — reveal secret information.
60. **Take with a pinch of salt** — accept a claim cautiously without trusting it completely.

#### 4. Effort, Success and Failure (20 Idioms)
61. **A Herculean task** — a job demanding enormous strength or effort.
62. **Back to square one** — return to the very beginning after a setback.
63. **Burn the midnight oil** — study or work very late into the night.
64. **Call it a day** — stop working for the day.
65. **Cut corners** — do a job cheaply or carelessly to save time/money.
66. **End in smoke** — come to nothing; fail completely.
67. **Go the extra mile** — put in more effort than expected.
68. **Hit the nail on the head** — state or identify the exact right point.
69. **Leave no stone unturned** — try every possible effort to succeed.
70. **Make hay while the sun shines** — use a good opportunity while it lasts.
71. **Miss the boat** — lose a chance by acting too slowly.
72. **Move heaven and earth** — make an extraordinary effort.
73. **Nip in the bud** — stop a problem right at the very beginning.
74. **Pull up one's socks** — start working harder to improve performance.
75. **Put one's shoulder to the wheel** — work energetically alongside others.
76. **Rest on one's laurels** — become lazy after past success.
77. **Throw in the towel** — admit defeat and quit.
78. **To come off with flying colours** — succeed brilliantly.
79. **Turn over a new leaf** — reform and start behaving much better.
80. **Work against the clock** — hurry to finish before a strict deadline.

#### 5. Money, Risk and Practical Life (16 Idioms)
81. **A penny for your thoughts** — asking what someone is quietly thinking.
82. **At stake** — at risk of being lost.
83. **Be in hot water** — be in serious trouble.
84. **Between the devil and the deep sea** — trapped between two equally bad dangers.
85. **Burn one's fingers** — suffer loss from a careless venture.
86. **Cut one's coat according to one's cloth** — live within one's income.
87. **Feather one's own nest** — enrich oneself dishonestly using a position of power.
88. **From hand to mouth** — surviving on just enough money for daily basic needs.
89. **Make both ends meet** — manage daily expenses within a limited income.
90. **On thin ice** — in a risky or precarious position.
91. **Penny wise and pound foolish** — overly frugal on tiny sums while careless with large ones.
92. **Play with fire** — take a foolish, dangerous risk.
93. **Put all one's eggs in one basket** — risk everything on a single plan.
94. **Save for a rainy day** — keep money aside for future emergencies.
95. **Take to one's heels** — run away swiftly in fear.
96. **Walk a tightrope** — balance delicately in a tricky situation.

#### 6. Speech, Honesty and Relationships (19 Idioms)
97. **A fair-weather friend** — a friend who disappears during hard times.
98. **A man of letters** — a scholarly person well-versed in literature.
99. **Add fuel to the fire** — make an already tense situation worse.
100. **At daggers drawn** — bitterly hostile toward each other.
101. **Bad blood** — lasting anger or ill feeling between people.
102. **Beat around the bush** — avoid the main topic by talking vaguely.
103. **Break the ice** — end awkward silence and start friendly conversation.
104. **Bury the hatchet** — end a quarrel and make peace.
105. **Call a spade a spade** — speak plainly and bluntly without sugar-coating.
106. **Close-fisted** — miserly, unwilling to spend.
107. **Gift of the gab** — natural fluency and persuasive speaking skill.
108. **Hand in glove** — working together closely, often in secret or mischief.
109. **Keep one's word** — fulfil a promise faithfully.
110. **Kith and kin** — blood relatives and close family.
111. **On good terms** — friendly and harmonious.
112. **Read between the lines** — grasp the hidden or implied meaning.
113. **See eye to eye** — agree completely with someone.
114. **Speak of the devil** — said when a person appears just as you are talking about them.
115. **Through thick and thin** — loyally in both good times and bad times.

#### 7. Conflict, Decisions and Mental States (15 Idioms)
116. **A blessing in disguise** — something that seems unlucky at first but turns out helpful.
117. **A bone of contention** — the main cause of a dispute.
118. **A storm in a teacup** — huge fuss over a tiny, trivial issue.
119. **At sea / At a loss** — completely confused and unsure what to do.
120. **At sixes and sevens** — in complete disorder or confusion.
121. **Bite the bullet** — endure an unavoidable difficulty bravely.
122. **Burn one's boats / bridges** — make a final decision with no turning back.
123. **Cross the Rubicon** — take an irreversible, decisive step.
124. **Die in harness** — die while still actively working before retirement.
125. **Hang by a thread** — be in a very uncertain, critical condition.
126. **Hit below the belt** — fight or criticize unfairly.
127. **In a nutshell** — summarized briefly in a few clear words.
128. **On the fence** — undecided, refusing to take either side.
129. **Sit on the fence** — delay making a clear choice to avoid offending either side.
130. **Throw cold water on** — discourage a plan or dampen enthusiasm.

#### 8. Everyday Exam Classics (15 Idioms)
131. **A bed of roses** — a comfortable, effortless life.
132. **A close shave / narrow escape** — barely escaping a danger.
133. **A dime a dozen** — very common and easy to find.
134. **A maiden speech** — a person's very first public speech.
135. **At the eleventh hour** — at the very last possible moment.
136. **Bag and baggage** — with all one's belongings completely (*He left the town bag and baggage* — never add *with*!).
137. **By leaps and bounds** — progressing very rapidly.
138. **Every cloud has a silver lining** — every difficulty holds some hidden hope.
139. **Far and wide** — everywhere, across distant places.
140. **In full swing** — operating at maximum activity.
141. **Null and void** — legally invalid and cancelled.
142. **Off and on** — irregularly, occasionally.
143. **Pros and cons** — arguments for and against a choice.
144. **Rank and file** — ordinary members of an organization or army.
145. **Spick and span** — spotless, neat, and clean.

---

### PART B: 150 Essential One-Word Substitutions (Grouped by Theme)

#### 1. Phobias — Specific Fears (18 Terms)
1. **Acrophobia** — fear of heights.
2. **Aerophobia** — fear of flying or fresh air drafts.
3. **Agoraphobia** — fear of open or crowded public spaces.
4. **Ailurophobia** — fear of cats.
5. **Androphobia** — fear of men.
6. **Arachnophobia** — fear of spiders.
7. **Bibliophobia** — fear or hatred of books.
8. **Claustrophobia** — fear of confined or closed spaces.
9. **Cynophobia** — fear of dogs.
10. **Entomophobia** — fear of insects.
11. **Gynophobia** — fear of women.
12. **Hydrophobia** — fear of water (also a symptom of rabies).
13. **Microphobia** — fear of small things / germs.
14. **Necrophobia** — fear of death or dead bodies.
15. **Nyctophobia** — fear of darkness or night.
16. **Ophidiophobia** — fear of snakes.
17. **Pyrophobia** — fear of fire.
18. **Xenophobia** — fear or dislike of foreigners and strangers.

#### 2. Manias — Intense Obsessions (15 Terms)
19. **Bibliomania** — craze for collecting books.
20. **Dipsomania** — irresistible craving for alcohol.
21. **Dromomania** — compulsive desire to wander or travel.
22. **Ergomania** — obsession with working nonstop.
23. **Kleptomania** — compulsive urge to steal without financial need.
24. **Logomania** — obsession with talking endlessly.
25. **Megalomania** — delusion of one's own supreme greatness or power.
26. **Mythomania** — compulsion to tell lies or exaggerate wildly.
27. **Nymphomania** — uncontrollable obsession in desire.
28. **Phagomania** — obsession with eating.
29. **Plutomania** — obsession with wealth and riches.
30. **Pyromania** — compulsive urge to set things on fire.
31. **Squandermania** — mania for spending money recklessly.
32. **Theomania** — delusion that one is a god or divinely chosen.
33. **Verbomania** — craze for using excessive words.

#### 3. Killings (`-cides`, 16 Terms)
34. **Fratricide** — killing of one's own brother.
35. **Fungicide / Herbicide / Insecticide** — chemical that kills fungi / weeds / insects.
36. **Genocide** — mass killing of an entire ethnic, national, or religious group.
37. **Homicide** — killing of one human being by another.
38. **Infanticide** — killing of a newborn infant.
39. **Matricide** — killing of one's own mother.
40. **Parricide** — killing of a parent or close relative.
41. **Patricide** — killing of one's own father.
42. **Regicide** — killing of a king or monarch.
43. **Sororicide** — killing of one's own sister.
44. **Suicide** — act of ending one's own life.
45. **Uxoricide** — killing of one's own wife.
46. **Mariticide** — killing of one's own husband.
47. **Foeticide** — destruction of a foetus in the womb.
48. **Filicide** — killing of one's own son or daughter.
49. **Germicide** — substance that destroys germs/bacteria.

#### 4. Forms of Government (`-cracy` & `-archy`, 18 Terms)
50. **Anarchy** — complete absence of government or law.
51. **Aristocracy** — government by the nobility or upper class.
52. **Autocracy** — rule by one person with absolute power.
53. **Bureaucracy** — administration run by salaried government officials.
54. **Democracy** — government elected by and accountable to the people.
55. **Diarchy** — government shared by two joint authorities.
56. **Gerontocracy** — government run by elderly people.
57. **Kakistocracy** — government run by the worst or least qualified citizens.
58. **Matriarchy / Patriarchy** — social rule led by women / men.
59. **Meritocracy** — system where power goes to those with proven ability.
60. **Monarchy** — hereditary rule by a king or queen.
61. **Neocracy** — government by new or inexperienced rulers.
62. **Ochlocracy** — rule by a disorderly mob (*mobocracy*).
63. **Oligarchy** — government controlled by a small privileged group.
64. **Plutocracy** — government by the wealthy class.
65. **Secular state** — a state that remains neutral toward all religions.
66. **Theocracy** — government run by priests or religious law.
67. **Totalitarianism** — centralized state controlling every aspect of public and private life.

#### 5. Studies, Sciences and Crafts (`-logy` & `-graphy`, 20 Terms)
68. **Agronomy** — science of soil management and field crop production.
69. **Anthropology** — study of human societies, origins, and cultures.
70. **Archaeology** — study of past civilizations through excavated remains.
71. **Calligraphy** — art of decorative, graceful handwriting (*Cacography* = bad handwriting).
72. **Cardiology** — study and medical treatment of the heart.
73. **Cartography** — art and science of making maps.
74. **Chronology** — arrangement of historical events in time order.
75. **Demography** — statistical study of human populations.
76. **Ecology** — study of interactions between organisms and their environment.
77. **Entomology** — scientific study of insects.
78. **Etymology** — study of the origin and history of words.
79. **Geology** — study of the Earth's rocks, crust, and structure.
80. **Gerontology** — study of ageing and problems of the elderly.
81. **Lexicography** — practice of compiling dictionaries.
82. **Meteorology** — scientific study of weather and atmospheric patterns.
83. **Mycology** — study of fungi (*Phycology* = study of algae).
84. **Numismatics** — study and collection of coins and medals.
85. **Ornithology** — scientific study of birds.
86. **Palaeontology** — study of prehistoric life through fossils.
87. **Philately** — collection and study of postage stamps.

#### 6. People, Personality and Habits (26 Terms)
88. **Altruist** — someone who works selflessly for the welfare of others.
89. **Ambidextrous** — able to use both left and right hands equally well.
90. **Atheist** — one who does not believe in God (*Agnostic* = one unsure whether God exists; *Theist* = believer).
91. **Ascetic** — one who practises strict self-discipline and avoids luxury.
92. **Bibliophile** — a great lover of books.
93. **Bohemian** — an unconventional person who ignores social rules.
94. **Connoisseur** — an expert judge of fine art, food, or taste.
95. **Cosmopolitan** — a person who feels at home anywhere in the world.
96. **Cynic** — one who distrusts human sincerity and expects selfishness.
97. **Egoist / Egotist** — self-centred person / one who talks endlessly about oneself.
98. **Emigrant / Immigrant** — one who leaves a country / one who enters a new country to settle.
99. **Epicure** — a person devoted to refined food and sensual pleasure.
100. **Fastidious** — very hard to please; overly fussy about tiny details.
101. **Fatalist** — one who believes all events are fixed by destiny.
102. **Gourmand / Glutton** — one who eats excessively.
103. **Gregarious** — fond of company; sociable.
104. **Hypocrite** — one who pretends to have virtues they do not actually possess.
105. **Iconoclast** — one who challenges cherished traditions or beliefs.
106. **Introvert / Extrovert / Ambivert** — inward-looking / outgoing / balanced personality.
107. **Misanthrope** — one who hates humankind (*Philanthropist* = one who loves and helps humanity).
108. **Misogynist** — one who hates women (*Misogamist* = one who hates marriage).
109. **Mercenary** — a soldier or worker motivated purely by money.
110. **Optimist / Pessimist** — one who looks on the bright side / dark side of life.
111. **Polyglot** — a person who speaks many languages fluently.
112. **Somnambulist** — a person who walks in their sleep (*Somniloquist* = talks in sleep).
113. **Stoic / Teetotaller** — one indifferent to pain or pleasure / one who completely abstains from alcohol.

#### 7. Places and Buildings (18 Terms)
114. **Abattoir** — a place where animals are slaughtered for meat.
115. **Apiary** — a place where honeybees are kept (*Aviary* = large enclosure for birds!).
116. **Aquarium** — glass tank where aquatic animals and plants are kept.
117. **Archive** — place where historical documents and public records are stored.
118. **Arsenal / Armoury** — place where weapons and ammunition are stored.
119. **Asylum** — safe refuge or shelter for those seeking protection.
120. **Cemetery / Crematorium** — burial ground / building where bodies are cremated.
121. **Cloakroom** — room at a station or hall for leaving luggage or coats.
122. **Dormitory** — large sleeping room with many beds in a hostel.
123. **Granary** — storehouse for threshed grain.
124. **Hangar** — large building where aircraft are housed and repaired.
125. **Herbarium** — collection of dried, labelled plant specimens for study.
126. **Kennel / Stable / Sty** — shelter for dogs / horses / pigs.
127. **Mint** — official facility where coins are manufactured.
128. **Morgue / Mortuary** — place where dead bodies are kept for identification.
129. **Orchard / Vineyard** — land planted with fruit trees / grapevines.
130. **Sanatorium** — residential health centre for long-term recovery.
131. **Tannery** — workshop where animal hides are turned into leather.

#### 8. Literary, Speech and General Exam Terms (19 Terms)
132. **Alibi** — proof that an accused person was elsewhere during a crime.
133. **Amnesty** — official pardon granted to political offenders.
134. **Anachronism** — something belonging to a different historical period.
135. **Anthology** — published collection of poems or short stories.
136. **Autobiography / Biography** — life story written by oneself / by another person.
137. **Blasphemy** — disrespectful speech against God or sacred things.
138. **Colloquial** — informal language used in everyday conversation.
139. **Ephemeral** — lasting for a very short time (*Transient*).
140. **Epitaph** — short inscription carved on a tombstone.
141. **Eulogy** — formal speech or writing praising someone highly.
142. **Extempore** — a speech delivered spontaneously without prior preparation.
143. **Infallible** — incapable of making a mistake.
144. **Insolvent / Bankrupt** — legally unable to pay one's debts.
145. **Manuscript** — a book or document written by hand.
146. **Obituary** — published notice announcing a person's death with a brief biography.
147. **Omnipotent / Omnipresent / Omniscient** — all-powerful / present everywhere / all-knowing.
148. **Panacea** — a single remedy believed to cure all diseases or solve all troubles.
149. **Plagiarism** — copying another writer's words or ideas as one's own.
150. **Posthumous / Pseudonym / Soliloquy / Verbatim** — occurring after death / pen name / speaking thoughts aloud alone on stage / word for word.

**Caution:** Do not confuse **Apiary** (place for *bees*, from Latin *apis*) with **Aviary** (place for *birds*, from Latin *avis*), or **Epitaph** (tombstone words) with **Epithet** (descriptive nickname) and **Epigram** (short witty saying).
""",
    },

    "P02.E09": {
        "id": "P02.E09",
        "title": "Complete Vocabulary Part 2 — Synonyms, Antonyms, Word Roots, Spellings and Confusable Words",
        "hindi": "संपूर्ण शब्दावली भाग 2 — पर्यायवाची, विलोम, शब्द-मूल, वर्तनी और भ्रमित करने वाले शब्द",
        "visual": False,
        "searchTerms": [
            "SSC synonyms antonyms repeated vocabulary simple meanings",
            "Latin Greek word roots spelling rules commonly misspelled words",
            "homonyms paronyms collective nouns scientific irregular plurals",
            "पर्यायवाची विलोम वर्तनी समान ध्वनि शब्द",
        ],
        "markdown": r"""
Learn each word with its meaning and use it in a small sentence; active recall works better than repeated reading.

### 1. Fifty Synonym Groups

| Word and simple meaning | Close words |
|---|---|
| **Abandon** — leave behind | forsake, desert |
| **Abbreviate** — make shorter | shorten, condense |
| **Abundant** — more than enough | plentiful, ample |
| **Acute** — severe or sharp | intense, keen |
| **Adamant** — refusing to yield | firm, inflexible |
| **Adequate** — enough | sufficient, satisfactory |
| **Adversity** — difficulty | misfortune, hardship |
| **Affable** — friendly | amiable, cordial |
| **Alleviate** — reduce pain | relieve, ease |
| **Amateur** — non-professional | beginner, novice |
| **Ancient** — very old | antique, archaic |
| **Arrogant** — too proud | haughty, conceited |
| **Audacity** — boldness | courage, daring |
| **Authentic** — genuine | real, reliable |
| **Barren** — unproductive | infertile, sterile |
| **Benevolent** — kind | charitable, generous |
| **Brittle** — easily broken | fragile, frail |
| **Candid** — honest speech | frank, straightforward |
| **Cease** — stop | discontinue, terminate |
| **Coarse** — rough | harsh, crude |
| **Concise** — briefly clear | brief, compact |
| **Conceal** — hide | cover, suppress |
| **Concur** — agree | assent, approve |
| **Confiscate** — seize legally | impound, seize |
| **Courageous** — brave | valiant, fearless |
| **Dearth** — shortage | scarcity, lack |
| **Diligent** — hardworking | industrious, assiduous |
| **Ecstatic** — very happy | delighted, overjoyed |
| **Edible** — fit to eat | eatable, consumable |
| **Elevate** — lift | raise, promote |
| **Enormous** — huge | immense, vast |
| **Evade** — avoid | escape, elude |
| **Feasible** — possible | practicable, workable |
| **Frugal** — careful with money | economical, thrifty |
| **Genuine** — not false | authentic, sincere |
| **Gloomy** — sad or dark | dismal, depressed |
| **Hinder** — obstruct | hamper, impede |
| **Impartial** — fair | unbiased, neutral |
| **Inevitable** — unavoidable | certain, bound |
| **Intricate** — detailed and complex | complicated, elaborate |
| **Jeopardy** — danger | peril, risk |
| **Jubilant** — joyful | exultant, triumphant |
| **Lucid** — clear | intelligible, plain |
| **Magnify** — enlarge | amplify, expand |
| **Mandatory** — required | compulsory, obligatory |
| **Meagre** — too little | scanty, insufficient |
| **Novice** — beginner | learner, tyro |
| **Obstacle** — barrier | hindrance, impediment |
| **Persuade** — convince | induce, influence |

### 2. Fifty Antonym Groups

| Word → opposite | Word → opposite |
|---|---|
| **Accept** → reject | **Advance** → retreat |
| **Ally** → enemy | **Amateur** → expert |
| **Ancient** → modern | **Apparent** → obscure |
| **Arrival** → departure | **Ascend** → descend |
| **Attract** → repel | **Barren** → fertile |
| **Begin** → conclude | **Blame** → praise |
| **Bless** → curse | **Bold** → timid |
| **Broad** → narrow | **Careless** → cautious |
| **Cheap** → costly | **Complex** → simple |
| **Compulsory** → optional | **Confess** → deny |
| **Consent** → dissent | **Cruel** → kind |
| **Dense** → sparse | **Discourage** → encourage |
| **Expand** → contract | **Exterior** → interior |
| **Flexible** → rigid | **Generous** → stingy |
| **Guilty** → innocent | **Harmony** → discord |
| **Haste** → delay | **Humble** → proud |
| **Include** → exclude | **Inferior** → superior |
| **Junior** → senior | **Knowledge** → ignorance |
| **Swift** → sluggish | **Lazy** → industrious |
| **Liberal** → narrow-minded | **Maximum** → minimum |
| **Moist** → dry | **Permanent** → temporary |
| **Polite** → rude | **Poverty** → wealth |
| **Scarce** → abundant | **Transparent** → opaque |
| **Victory** → defeat | **Wax** → wane |

### 3. Thirty Useful Latin and Greek Roots

A **root** carries the central meaning of a word.

| Root — meaning — example | Root — meaning — example |
|---|---|
| **bene** — good — benefit | **mal** — bad — malnutrition |
| **omni** — all — omniscient | **phil** — love — philanthropy |
| **chrono** — time — chronology | **graph** — write — autograph |
| **log/logy** — word/study — biology | **morph** — form — metamorphosis |
| **bio** — life — biography | **geo** — earth — geography |
| **hydro** — water — hydrology | **pyro** — fire — pyrotechnics |
| **photo** — light — photograph | **tele** — far — telescope |
| **micro** — small — microscope | **macro** — large — macrocosm |
| **mono** — one — monologue | **poly** — many — polyglot |
| **uni** — one — uniform | **bi** — two — bilingual |
| **tri** — three — triangle | **auto** — self — autobiography |
| **demo** — people — democracy | **theo** — god — theology |
| **anthropo** — human — anthropology | **biblio** — book — bibliography |
| **cardio** — heart — cardiology | **derma** — skin — dermatology |
| **neuro** — nerve — neurology | **psycho** — mind — psychology |

### 4. Spelling Rules and 86 Frequently Misspelled Words

1. **i before e**, except after c: *believe*, but *receive*. Note *seize, weird*.
2. Drop silent **e** before a vowel suffix: *write → writing*. Keep it before a consonant: *hope → hopeful*.
3. Keep **e** after soft c/g before *-able*: *noticeable, changeable*.
4. Change consonant + **y** to **i**: *happy → happiness*; after a vowel, keep y: *enjoy → enjoyment*.
5. Double a stressed final consonant after one vowel: *occur → occurred, prefer → preferred*.

**Correct spellings:** accommodate, accompaniment, achieve, acknowledgment, acquaintance, acquire, address, advertisement, aggressive, apparent, argument, arithmetic, attendance, beginning, belief, believe, beneficial, benefited, bureaucracy, business, calendar, category, cemetery, changeable, colleague, committee, comparative, conscientious, conscious, controversy, corrosion, courageous, criticism, criticize, definitely, desperate, dictionary, disappear, disappoint, discipline, embarrass, environment, exaggerate, excellent, exercise, exhibition, existence, experience, familiar, fascinate, finally, foreign, foreword, forty, fulfil, government, grammar, guarantee, harassment, height, hierarchy, humour, immediately, independent, indispensable, jewellery, knowledge, laboratory, leisure, library, license, lightning, loneliness, maintenance, manoeuvre, mathematics, millennium, miniature, mischievous, necessary, occurred, occurrence, parallel, parliament, receive, separate.

### 5. Fifty Confusable Homonym and Paronym Pairs

| Pair | Simple distinction |
|---|---|
| accept / except | receive / excluding |
| adapt / adopt / adept | adjust / accept / skilled |
| advice / advise | noun / verb |
| affect / effect | influence, usually verb / result, usually noun |
| allusion / illusion | indirect reference / false impression |
| altar / alter | worship table / change |
| ascent / assent | climb / agreement |
| bare / bear | uncovered / tolerate or animal |
| berth / birth | sleeping place / being born |
| brake / break | stopping device / shatter |
| canvas / canvass | cloth / seek votes |
| capital / capitol | chief city or money / legislative building |
| cite / site / sight | quote / location / vision |
| coarse / course | rough / path or study |
| complement / compliment | completes / praise |
| council / counsel | assembly / advice |
| dairy / diary | milk place / daily record |
| desert / dessert | dry land or abandon / sweet dish |
| devise / device | invent, verb / tool, noun |
| elicit / illicit | draw out / unlawful |
| emigrate / immigrate | leave a country / enter one |
| eminent / imminent | distinguished / about to happen |
| ensure / insure | make certain / cover against loss |
| fair / fare | just or exhibition / travel charge |
| farther / further | physical distance / additional |
| formally / formerly | officially / previously |
| hear / here | receive sound / this place |
| hoard / horde | stored stock / large crowd |
| hole / whole | opening / complete |
| ingenious / ingenuous | inventive / innocent |
| later / latter | afterwards / second of two |
| loose / lose | not tight / misplace |
| medal / meddle | award / interfere |
| moral / morale | ethical lesson / confidence |
| peace / piece | calm / portion |
| personal / personnel | private / staff |
| plain / plane | simple or flat land / aircraft |
| practice / practise | noun / verb in British English |
| precede / proceed | come before / continue |
| prescribe / proscribe | recommend or order / forbid |
| principal / principle | chief or head / rule |
| quiet / quite | silent / fairly or completely |
| rain / rein / reign | water / control strap / rule |
| raise / rise | lift something / go up oneself |
| stationary / stationery | motionless / writing materials |
| steal / steel | take unlawfully / metal |
| straight / strait | not curved / narrow waterway |
| waist / waste | body middle / misuse |
| weak / week | feeble / seven days |
| weather / whether | atmospheric condition / if |

### 6. Collective Nouns and Scientific Plurals

Use **a flock of birds/sheep, herd of cattle, pack of wolves, pride of lions, swarm of bees, school or shoal of fish, colony of ants, fleet of ships, crew of sailors, troupe of dancers, choir of singers, bunch of grapes, bouquet of flowers, constellation of stars, archipelago of islands, library of books, panel of experts, jury of judges, board of directors, army of soldiers**.

Scientific and classical plurals need care: *bacterium → bacteria, datum → data, medium → media, stratum → strata, curriculum → curricula, criterion → criteria, phenomenon → phenomena, fungus → fungi, radius → radii, focus → foci, syllabus → syllabi, analysis → analyses, axis → axes, basis → bases, crisis → crises, diagnosis → diagnoses, hypothesis → hypotheses, oasis → oases, parenthesis → parentheses, thesis → theses*. *Criteria* is plural; *criterion* is singular. *Sheep, deer, fish, species, series* keep the same form in both numbers.
""",
    },

    "P02.E10": {
        "id": "P02.E10",
        "title": "Reading Comprehension, Cloze Test, Sentence Arrangement (PQRS), Error Spotting and Superfluous Expressions",
        "hindi": "अपठित गद्यांश, क्लोज़ टेस्ट, वाक्य-क्रम (PQRS), त्रुटि पहचान और अनावश्यक अभिव्यक्तियाँ",
        "visual": False,
        "searchTerms": [
            "reading comprehension cloze test solved passages SSC",
            "PQRS sentence arrangement para jumbles solved step by step",
            "error spotting superfluous redundant expressions return back",
            "अपठित गद्यांश क्लोज़ टेस्ट वाक्य क्रम त्रुटि",
        ],
        "markdown": r"""
### 1. A Simple Method for RC, Cloze and PQRS

**Reading Comprehension (RC):** Read the questions first, leaving long options aside. Then read the passage once for its subject and the writer's attitude. For each factual question, locate the supporting line instead of relying on memory. An inference must follow from the passage; it must not introduce outside knowledge. For a title, choose an option covering the whole passage, not one example. Watch absolute words such as *always, all* and *never*: one exception makes them wrong.

**Cloze Test:** Read the entire passage before filling blanks. Identify its tense, subject and movement from general statement to example. At each blank, check grammar first, then meaning and collocation: *depend on*, *aware of*, *a rise in*. Reread with every answer inserted. A word may be individually correct but fail to connect its sentence with the previous one.

**PQRS:** Find the independent opener: it normally introduces a person or idea without an unexplained pronoun. Then make compulsory pairs: noun → pronoun, cause → result, question → answer, general statement → example, and connectors such as *although/but*, *first/then*, *this/these* → their reference. Finally read the full order aloud. Do not start by trying every possible sequence.

### 2. Twenty-Five Superfluous Expressions

Replace the left expression with the shorter correct form:

1. return back → **return**; 2. repeat again → **repeat**; 3. revert back → **revert**; 4. advance forward → **advance**; 5. final conclusion → **conclusion**; 6. free gift → **gift**; 7. past history → **history**; 8. future plans → **plans**; 9. each and every → **each** or **every**; 10. first and foremost → **first**.
11. basic fundamentals → **fundamentals**; 12. absolutely essential → **essential**; 13. completely unanimous → **unanimous**; 14. true facts → **facts**; 15. sudden crisis → **crisis**; 16. close proximity → **proximity**; 17. end result → **result**; 18. new innovation → **innovation**; 19. mutual cooperation → **cooperation**; 20. personal opinion → **opinion**.
21. repeat the same thing again → **repeat it**; 22. circle around → **circle**; 23. join together → **join**; 24. cousin brother/sister → **cousin**; 25. cope up with → **cope with**.

Also avoid doubled connectors: *Although he was tired, he worked* needs no *but*. *The reason is that prices rose* is cleaner than *the reason is because*.

### 3. Solved Cloze Test 1

Choose among the words in brackets, then read the solution:

Good soil is not merely dirt; it is a living system. Farmers should (1) [protect/protects] its cover because bare soil loses moisture rapidly. Rotating crops also helps (2) [maintain/maintained] fertility. A legume can add nitrogen, (3) [and/but] the benefit depends on suitable management. Too much chemical fertilizer may give a quick response (4) [however/but] damage soil life over time. Careful farmers therefore combine organic matter (5) [with/for] balanced nutrients.

**Answers:** 1. **protect** — *should* takes the base verb. 2. **maintain** — *helps* here takes the base verb. 3. **and** — it adds a related point. 4. **but** — it contrasts quick response with later damage; *however* would need stronger punctuation. 5. **with** — *combine X with Y* is the fixed pattern. Read the completed passage: healthy soil, rotation and balanced inputs form one connected argument.

### 4. Solved Cloze Test 2

Our village library opened last year (1) [with/in] a single room. At first, few children visited, so volunteers arranged readings (2) [every/each] Saturday. Their enthusiasm gradually attracted parents, (3) [whose/which] support brought more books. The room has now become a place where children can ask questions (4) [loudly/freely] and learn at their own pace. Its success shows what a small community can achieve (5) [when/unless] people share responsibility.

**Answers:** 1. **in** — *in a single room* states location. 2. **every** — *every Saturday* means recurring Saturdays. 3. **whose** — parents possess the support. 4. **freely** — context concerns comfortable learning, not volume. 5. **when** — shared responsibility is the condition for achievement; *unless* reverses the logic.

### 5. Five Fully Solved PQRS Para-Jumbles

**Jumble 1:** P. She watered the pots each morning. Q. Meena planted tulsi and mint on her balcony. R. Soon, the family used fresh leaves in its meals. S. Within weeks, green shoots covered the railing.

**Order: Q → P → S → R.** Q introduces Meena and planting; *she* in P refers to Meena. Shoots appear after regular watering, and R gives the final use.

**Jumble 2:** P. As a result, many passengers reached work late. Q. A fallen tree blocked the main road. R. Buses had to take a longer route. S. Heavy rain lashed the city before dawn.

**Order: S → Q → R → P.** S sets the weather; Q gives its specific effect. *A longer route* in R follows the blockage; P begins with *as a result* and states the final delay.

**Jumble 3:** P. This habit improves recall and saves revision time. Q. First, read the heading and subheadings. R. Then write five questions that the passage should answer. S. Active reading needs a purpose.

**Order: S → Q → R → P.** S states the topic. *First* and *then* lock Q–R. *This habit* in P refers to the explained method, so P closes.

**Jumble 4:** P. Nevertheless, he continued his experiment. Q. Raman's first attempt failed. R. He checked the apparatus and changed one setting. S. The next reading was accurate.

**Order: Q → P → R → S.** Q supplies the failure; *nevertheless* in P contrasts with it. R explains how he continued; S reports the accurate outcome.

**Jumble 5:** P. Therefore, protecting wetlands protects people too. Q. Wetlands store excess rainwater. R. They also support fish, birds and many plants. S. During heavy rain, this storage reduces flooding in nearby towns.

**Order: Q → S → R → P.** Q introduces storage and *this storage* in S refers to it. R adds ecological value. *Therefore* makes P the conclusion covering human protection.

### 6. Fully Solved Reading Comprehension

A farmer cooperative in a drought-prone village replaced its fixed irrigation schedule with weekly field checks. Members measured soil moisture before opening the canal gates. In the first season, water use fell, but yields remained steady. Encouraged, the cooperative bought simple moisture meters and trained two residents from every hamlet. Some older farmers initially distrusted the instruments. They changed their minds after comparing meter readings with the feel of the soil. The cooperative did not claim that technology alone could end drought; its larger aim was to make shared decisions from local evidence.

**Q1. What was the main change in irrigation?** A. A new canal was dug. B. Field checks replaced fixed timing. C. Farming stopped for a season. D. Meter companies managed fields.
**Answer: B.** The first two sentences state this directly.

**Q2. Why did some older farmers accept the meters?** A. They were free. B. Officials ordered it. C. Readings agreed with soil feel. D. Yields doubled.
**Answer: C.** Their comparison built trust.

**Q3. What can be inferred about training?** A. It included residents across the village. B. It excluded hamlets. C. It replaced all farmers. D. It guaranteed drought would end.
**Answer: A.** Two residents from every hamlet were trained.

**Q4. Which title is most suitable?** A. Technology Ends Every Drought. B. The History of Canals. C. Local Evidence Improves Shared Irrigation. D. Old Farmers Oppose Change.
**Answer: C.** It covers measurement, cooperation and evidence without exaggeration.

### 7. Fifteen Solved Error-Spotting Sentences

1. Wrong: *One of my friend lives in Leh.* Correct: **One of my friends lives in Leh.** *One of* takes a plural noun.
2. Wrong: *The cattle is grazing.* Correct: **The cattle are grazing.** *Cattle* is plural.
3. Wrong: *She has returned yesterday.* Correct: **She returned yesterday.** A finished past time takes Past Simple.
4. Wrong: *I am living here since 2020.* Correct: **I have been living here since 2020.** The action continues into the present.
5. Wrong: *He did not went.* Correct: **He did not go.** After *did*, use the base verb.
6. Wrong: *Between you and I, this is risky.* Correct: **Between you and me, this is risky.** A preposition takes object form.
7. Wrong: *Each boy and girl were present.* Correct: **Each boy and girl was present.** *Each* makes the subject singular.
8. Wrong: *No sooner he arrived than it rained.* Correct: **No sooner did he arrive than it rained.** Negative opening needs inversion.
9. Wrong: *Although she was ill, but she attended.* Correct: **Although she was ill, she attended.** Use one connector.
10. Wrong: *He is more taller than Ravi.* Correct: **He is taller than Ravi.** Do not double the comparative.
11. Wrong: *She prefers tea than coffee.* Correct: **She prefers tea to coffee.** *Prefer* takes *to*.
12. Wrong: *I look forward to meet you.* Correct: **I look forward to meeting you.** Here *to* is a preposition.
13. Wrong: *The news are encouraging.* Correct: **The news is encouraging.** *News* takes a singular verb.
14. Wrong: *He asked where was I going.* Correct: **He asked where I was going.** Indirect questions use statement order.
15. Wrong: *Please explain me this rule.* Correct: **Please explain this rule to me.** *Explain* does not take an indirect person object directly.
""",
    },
}


# =============================================================================
# 3. GENERAL ENGLISH (P02) — PRACTICE MCQs
# =============================================================================

ENGLISH_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Pronouns and Determiners",
        "leafId": "P02.E01",
        "stem": "Everyone should bring _____ admit card to the examination hall.",
        "options": [
            {"label": "A", "text": "their own"},
            {"label": "B", "text": "his or her"},
            {"label": "C", "text": "our"},
            {"label": "D", "text": "its"},
        ],
        "answer": "B",
        "explanation": "In formal exam grammar, singular 'everyone' takes the singular possessive 'his or her'.",
    },
    {
        "topic": "Nouns and Verb Agreement",
        "leafId": "P02.E01",
        "stem": "One of the boys _____ his notebook in the library.",
        "options": [
            {"label": "A", "text": "have forgotten"},
            {"label": "B", "text": "were forgetting"},
            {"label": "C", "text": "has forgotten"},
            {"label": "D", "text": "are forgetting"},
        ],
        "answer": "C",
        "explanation": "The head of the subject is singular 'one', so the singular auxiliary 'has' is correct.",
    },
    {
        "topic": "Articles",
        "leafId": "P02.E01",
        "stem": "Riya studies at _____ university in Pune.",
        "options": [
            {"label": "A", "text": "a"},
            {"label": "B", "text": "an"},
            {"label": "C", "text": "the only"},
            {"label": "D", "text": "no article"},
        ],
        "answer": "A",
        "explanation": "'University' begins with a consonant /y/ sound, so it takes 'a', not 'an'.",
    },
    {
        "topic": "Tenses: Since and For",
        "leafId": "P02.E02",
        "stem": "I have known Asha _____ 2018.",
        "options": [
            {"label": "A", "text": "for"},
            {"label": "B", "text": "from"},
            {"label": "C", "text": "since"},
            {"label": "D", "text": "during"},
        ],
        "answer": "C",
        "explanation": "'Since' marks the starting point of a continuing action; 'for' marks a duration.",
    },
    {
        "topic": "Conditional Sentences",
        "leafId": "P02.E03",
        "stem": "If she _____ earlier, she would have caught the train.",
        "options": [
            {"label": "A", "text": "left"},
            {"label": "B", "text": "had left"},
            {"label": "C", "text": "has left"},
            {"label": "D", "text": "would leave"},
        ],
        "answer": "B",
        "explanation": "A past unreal condition uses 'if + past perfect' with 'would have + V3' in the result clause.",
    },
    {
        "topic": "Inversion",
        "leafId": "P02.E04",
        "stem": "Hardly had the meeting begun _____ the lights went out.",
        "options": [
            {"label": "A", "text": "than"},
            {"label": "B", "text": "then"},
            {"label": "C", "text": "when"},
            {"label": "D", "text": "while"},
        ],
        "answer": "C",
        "explanation": "The standard pair is 'Hardly ... when'; 'No sooner' takes 'than'.",
    },
    {
        "topic": "Active–Passive Voice",
        "leafId": "P02.E06",
        "stem": "Choose the passive form: 'The scientists are testing the new wheat variety.'",
        "options": [
            {"label": "A", "text": "The new wheat variety was tested by the scientists."},
            {"label": "B", "text": "The new wheat variety is being tested by the scientists."},
            {"label": "C", "text": "The new wheat variety has been tested by the scientists."},
            {"label": "D", "text": "The new wheat variety will be tested by the scientists."},
        ],
        "answer": "B",
        "explanation": "Present Continuous keeps its tense and uses 'is/am/are + being + V3'.",
    },
    {
        "topic": "Passive Imperatives",
        "leafId": "P02.E06",
        "stem": "Choose the passive form: 'Open the laboratory door.'",
        "options": [
            {"label": "A", "text": "The laboratory door opens."},
            {"label": "B", "text": "Let the laboratory door be opened."},
            {"label": "C", "text": "The laboratory door is opening by you."},
            {"label": "D", "text": "Let the laboratory door opened."},
        ],
        "answer": "B",
        "explanation": "An imperative becomes 'Let + object + be + V3'.",
    },
    {
        "topic": "Narration: Questions",
        "leafId": "P02.E07",
        "stem": "He asked me, 'Where do you live?' Choose the correct indirect speech.",
        "options": [
            {"label": "A", "text": "He asked me where did I live."},
            {"label": "B", "text": "He asked me that where I lived."},
            {"label": "C", "text": "He asked me where I lived."},
            {"label": "D", "text": "He asked me where I live now."},
        ],
        "answer": "C",
        "explanation": "Indirect Wh-questions use statement order and backshift 'live' to 'lived'; no 'that' or 'did' is added.",
    },
    {
        "topic": "Narration: Universal Truth",
        "leafId": "P02.E07",
        "stem": "The teacher said, 'The Earth revolves around the Sun.' Choose the correct indirect speech.",
        "options": [
            {"label": "A", "text": "The teacher said that the Earth revolved around the Sun."},
            {"label": "B", "text": "The teacher said that the Earth revolves around the Sun."},
            {"label": "C", "text": "The teacher said that the Earth had revolved around the Sun."},
            {"label": "D", "text": "The teacher said that the Earth would revolve around the Sun."},
        ],
        "answer": "B",
        "explanation": "A universal truth remains in the Present Simple even after a past reporting verb.",
    },
    {
        "topic": "Fixed Prepositions",
        "leafId": "P02.E05",
        "stem": "All laboratory assistants must comply _____ the safety protocol.",
        "options": [
            {"label": "A", "text": "to"},
            {"label": "B", "text": "by"},
            {"label": "C", "text": "with"},
            {"label": "D", "text": "for"},
        ],
        "answer": "C",
        "explanation": "The fixed expression is 'comply with', meaning act according to a rule.",
    },
    {
        "topic": "Dependent Prepositions",
        "leafId": "P02.E05",
        "stem": "This soil is deficient _____ nitrogen.",
        "options": [
            {"label": "A", "text": "of"},
            {"label": "B", "text": "in"},
            {"label": "C", "text": "with"},
            {"label": "D", "text": "from"},
        ],
        "answer": "B",
        "explanation": "'Deficient in' means lacking a particular substance or quality.",
    },
    {
        "topic": "Idioms",
        "leafId": "P02.E08",
        "stem": "What does 'get cold feet' mean?",
        "options": [
            {"label": "A", "text": "To become suddenly nervous about an action"},
            {"label": "B", "text": "To suffer in winter"},
            {"label": "C", "text": "To walk slowly"},
            {"label": "D", "text": "To become physically ill"},
        ],
        "answer": "A",
        "explanation": "'Get cold feet' means lose confidence or become afraid just before doing something.",
    },
    {
        "topic": "Idioms",
        "leafId": "P02.E08",
        "stem": "The collection was the 'apple of her eye'. It was something she _____.",
        "options": [
            {"label": "A", "text": "deeply cherished"},
            {"label": "B", "text": "wanted to sell"},
            {"label": "C", "text": "had never seen"},
            {"label": "D", "text": "regarded as useless"},
        ],
        "answer": "A",
        "explanation": "The 'apple of one's eye' is a person or thing loved and cherished greatly.",
    },
    {
        "topic": "One-Word Substitution",
        "leafId": "P02.E08",
        "stem": "Which word means 'all-knowing'?",
        "options": [
            {"label": "A", "text": "Omnipotent"},
            {"label": "B", "text": "Omnipresent"},
            {"label": "C", "text": "Omniscient"},
            {"label": "D", "text": "Polyglot"},
        ],
        "answer": "C",
        "explanation": "'Omniscient' means all-knowing; omnipotent means all-powerful and omnipresent means present everywhere.",
    },
    {
        "topic": "One-Word Substitution",
        "leafId": "P02.E08",
        "stem": "A collection of dried, labelled plant specimens kept for study is called a _____.",
        "options": [
            {"label": "A", "text": "herbarium"},
            {"label": "B", "text": "apiary"},
            {"label": "C", "text": "aviary"},
            {"label": "D", "text": "aquarium"},
        ],
        "answer": "A",
        "explanation": "A herbarium holds preserved plant specimens; an apiary keeps bees and an aviary houses birds.",
    },
    {
        "topic": "Synonyms",
        "leafId": "P02.E09",
        "stem": "Choose the word closest in meaning to 'candid'.",
        "options": [
            {"label": "A", "text": "Frank"},
            {"label": "B", "text": "Cunning"},
            {"label": "C", "text": "Silent"},
            {"label": "D", "text": "Rude"},
        ],
        "answer": "A",
        "explanation": "'Candid' means honest and straightforward in speech; 'frank' is its closest synonym.",
    },
    {
        "topic": "Synonyms",
        "leafId": "P02.E09",
        "stem": "Choose the word closest in meaning to 'alleviate'.",
        "options": [
            {"label": "A", "text": "Worsen"},
            {"label": "B", "text": "Relieve"},
            {"label": "C", "text": "Delay"},
            {"label": "D", "text": "Conceal"},
        ],
        "answer": "B",
        "explanation": "'Alleviate' means reduce pain or difficulty, so 'relieve' is correct.",
    },
    {
        "topic": "Antonyms",
        "leafId": "P02.E09",
        "stem": "Choose the opposite of 'abundant'.",
        "options": [
            {"label": "A", "text": "Ample"},
            {"label": "B", "text": "Plentiful"},
            {"label": "C", "text": "Scarce"},
            {"label": "D", "text": "Copious"},
        ],
        "answer": "C",
        "explanation": "'Abundant' means present in large quantity; 'scarce' means insufficient or rare.",
    },
    {
        "topic": "Antonyms",
        "leafId": "P02.E09",
        "stem": "Choose the opposite of 'expand'.",
        "options": [
            {"label": "A", "text": "Contract"},
            {"label": "B", "text": "Enlarge"},
            {"label": "C", "text": "Extend"},
            {"label": "D", "text": "Magnify"},
        ],
        "answer": "A",
        "explanation": "'Contract' means become smaller, the opposite of 'expand'.",
    },
    {
        "topic": "Word Roots",
        "leafId": "P02.E09",
        "stem": "What does the Greek root 'chrono' mean in 'chronology'?",
        "options": [
            {"label": "A", "text": "Earth"},
            {"label": "B", "text": "Time"},
            {"label": "C", "text": "Writing"},
            {"label": "D", "text": "Life"},
        ],
        "answer": "B",
        "explanation": "'Chrono' means time; chronology is the arrangement of events in time order.",
    },
    {
        "topic": "Spellings",
        "leafId": "P02.E09",
        "stem": "Choose the correctly spelt word.",
        "options": [
            {"label": "A", "text": "Occurence"},
            {"label": "B", "text": "Occurance"},
            {"label": "C", "text": "Occurrence"},
            {"label": "D", "text": "Occurrance"},
        ],
        "answer": "C",
        "explanation": "'Occurrence' has double c and double r, and ends in '-ence'.",
    },
    {
        "topic": "Confusable Words",
        "leafId": "P02.E09",
        "stem": "The new irrigation policy had a positive _____ on water use.",
        "options": [
            {"label": "A", "text": "affect"},
            {"label": "B", "text": "effect"},
            {"label": "C", "text": "effective"},
            {"label": "D", "text": "affected"},
        ],
        "answer": "B",
        "explanation": "Here a noun meaning 'result' is needed, so 'effect' is correct.",
    },
    {
        "topic": "Homonyms and Paronyms",
        "leafId": "P02.E09",
        "stem": "Dryland crops must _____ to low moisture, while farmers may _____ improved varieties.",
        "options": [
            {"label": "A", "text": "adopt; adapt"},
            {"label": "B", "text": "adept; adapt"},
            {"label": "C", "text": "adapt; adopt"},
            {"label": "D", "text": "adapt; adept"},
        ],
        "answer": "C",
        "explanation": "Crops adapt (adjust) to conditions; farmers adopt (take up) new varieties.",
    },
    {
        "topic": "Homonyms",
        "leafId": "P02.E09",
        "stem": "After dinner, the children asked for _____.",
        "options": [
            {"label": "A", "text": "desert"},
            {"label": "B", "text": "dessert"},
            {"label": "C", "text": "deserts"},
            {"label": "D", "text": "deserted"},
        ],
        "answer": "B",
        "explanation": "'Dessert' is the sweet course after a meal; 'desert' is dry land or the act of abandoning.",
    },
    {
        "topic": "Confusable Words",
        "leafId": "P02.E09",
        "stem": "The law may _____ dangerous practices, while a doctor may _____ medicine.",
        "options": [
            {"label": "A", "text": "prescribe; proscribe"},
            {"label": "B", "text": "proscribe; prescribe"},
            {"label": "C", "text": "proceed; precede"},
            {"label": "D", "text": "prescribe; prescribe"},
        ],
        "answer": "B",
        "explanation": "'Proscribe' means forbid officially; 'prescribe' means recommend or order treatment.",
    },
    {
        "topic": "Scientific Plurals",
        "leafId": "P02.E09",
        "stem": "Which singular → plural pair is correct?",
        "options": [
            {"label": "A", "text": "Criterion → criterias"},
            {"label": "B", "text": "Phenomenon → phenomena"},
            {"label": "C", "text": "Bacterium → bacteriums"},
            {"label": "D", "text": "Analysis → analysises"},
        ],
        "answer": "B",
        "explanation": "Phenomenon becomes phenomena; the other standard plurals are criteria, bacteria and analyses.",
    },
    {
        "topic": "Collective Nouns",
        "leafId": "P02.E09",
        "stem": "Choose the correct group: a _____ of lions.",
        "options": [
            {"label": "A", "text": "swarm"},
            {"label": "B", "text": "fleet"},
            {"label": "C", "text": "pride"},
            {"label": "D", "text": "choir"},
        ],
        "answer": "C",
        "explanation": "The standard collective expression is 'a pride of lions'.",
    },
    {
        "topic": "PQRS Sentence Arrangement",
        "leafId": "P02.E10",
        "stem": "Arrange: P. As a result, many passengers reached work late. Q. A fallen tree blocked the main road. R. Buses had to take a longer route. S. Heavy rain lashed the city before dawn.",
        "options": [
            {"label": "A", "text": "S → Q → R → P"},
            {"label": "B", "text": "Q → S → P → R"},
            {"label": "C", "text": "P → R → S → Q"},
            {"label": "D", "text": "S → R → Q → P"},
        ],
        "answer": "A",
        "explanation": "Rain precedes the fallen tree; blockage causes rerouting, and 'as a result' introduces the final delay.",
    },
    {
        "topic": "Superfluous Expressions",
        "leafId": "P02.E10",
        "stem": "Choose the concise, correct sentence.",
        "options": [
            {"label": "A", "text": "Please return back the book tomorrow."},
            {"label": "B", "text": "Please return the book tomorrow."},
            {"label": "C", "text": "Please return again the book tomorrow."},
            {"label": "D", "text": "Please revert back the book tomorrow."},
        ],
        "answer": "B",
        "explanation": "'Return' already includes the idea of going back, so 'back' is superfluous.",
    },
]


# =============================================================================
# 4. GENERAL ENGLISH (P02) — RAPID REVISION
# =============================================================================

ENGLISH_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "E01: Nouns, Pronouns and Articles",
        "recall": "Uncountables take singular verbs; police/cattle are plural; ordinary pronoun order is 2–3–1; a/an follows sound, so 'an hour' but 'a university'.",
        "caution": "Use 'between you and me'; its = possession, it's = it is; one of + plural noun + singular verb.",
    },
    {
        "focus": "E02: Verbs, Tenses and Non-Finites",
        "recall": "Since marks a starting point and for a duration; did + base verb; present perfect cannot stand with yesterday; gerunds follow enjoy and avoid.",
        "caution": "In 'look forward to', 'to' is a preposition: use 'meeting', not 'meet'.",
    },
    {
        "focus": "E03: Agreement, Conditionals and Tags",
        "recall": "Each/every takes singular; past unreal conditions use if + had + V3 with would have + V3; negative statements take positive tags.",
        "caution": "Do not use 'would' in the ordinary if-clause of this conditional; find the real head noun before choosing the verb.",
    },
    {
        "focus": "E04: Modifiers, Conjunctions and Inversion",
        "recall": "Hardly ... when; no sooner ... than; scarcely ... when; negative openings invert auxiliary and subject; avoid double comparatives.",
        "caution": "'Although' and 'but' do not belong together; than compares, then marks time.",
    },
    {
        "focus": "E05: Prepositions and Phrasal Verbs",
        "recall": "Comply with, deficient in, depend on, die of, good at, listen to, consist of, prefer X to Y.",
        "caution": "Learn the verb/adjective and preposition as one unit; a nearby familiar preposition may still be wrong.",
    },
    {
        "focus": "E06: Active and Passive Voice",
        "recall": "Object becomes subject; tense stays fixed; continuous adds being + V3; perfect adds been + V3; imperative uses let + object + be + V3.",
        "caution": "Fixed forms include known to, contained in and surprised at; passive voice needs the correct past participle.",
    },
    {
        "focus": "E07: Direct and Indirect Narration",
        "recall": "Past reporting verbs normally backshift tense; Wh-questions use statement order; yes/no questions take if/whether; yesterday becomes the previous day.",
        "caution": "Universal truths remain present; use told me, never told to me; do not add that before a Wh-word.",
    },
    {
        "focus": "E08: Idioms and One-Word Substitutions",
        "recall": "Cold feet = nervousness; apple of one's eye = cherished; omniscient = all-knowing; herbarium = dried plant collection; panacea = cure-all.",
        "caution": "Apiary keeps bees but aviary houses birds; epitaph is tombstone writing, epigram a witty saying.",
    },
    {
        "focus": "E09: Vocabulary, Roots and Spellings",
        "recall": "Candid = frank; abundant ↔ scarce; chrono = time, bio = life; accommodate = cc + mm; adaptation adjusts and adoption accepts.",
        "caution": "Affect usually influences; effect is usually the result; criterion/criteria and phenomenon/phenomena are singular/plural.",
    },
    {
        "focus": "E10: RC, Cloze, PQRS and Error Spotting",
        "recall": "Support RC answers from the passage; in cloze check grammar, meaning and collocation; in PQRS lock reference and connector pairs before ordering.",
        "caution": "Delete redundancy such as return back and revert back; indirect questions use 'where I was', never question inversion.",
    },
]
