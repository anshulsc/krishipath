"""
Zero-to-Topper Deep Syllabus Expansions for Paper-I Chapters:
  - Chapter 2: General English (P02) — 7 new in-depth leaves (Grammar From Zero,
    Fixed Prepositions & Phrasal Verbs, 100+ Idioms & Phrases, 100+ One-Word Substitutions,
    Synonyms/Antonyms & Root Words, 80+ Spelling Traps, Cloze/PQRS/Error Spotting Playbook) + 30 MCQs
  - Chapter 3: Quantitative Aptitude (P03) — 3 Zero-to-Hero Foundation & Shortcut Leaves + 12 MCQs
  - Chapter 4: General Agriculture (P04) — 3 Topper Synthesis & Quick-Reference Leaves + 12 MCQs
"""

from typing import Any, Dict, List

from ssc_lite_expansions import (
    SSC_P02_LEAVES,
    SSC_P02_MCQS,
    SSC_P02_REVISION_ROWS,
    SSC_P03_LEAVES,
    SSC_P03_MCQS,
    SSC_P03_REVISION_ROWS,
)
from ssc_deep_modules import (
    DEEP_P02_LEAVES,
    DEEP_P03_LEAVES,
    DEEP_P04_LEAVES,
    DEEP_PAPER1_MCQS,
    DEEP_PAPER1_REVISION_ROWS,
)


# =============================================================================
# CHAPTER 2 — GENERAL ENGLISH (P02)
# =============================================================================

P02_TOPIC_PLAN = [
    {
        "id": "P02.T01",
        "letter": "A",
        "title": "Grammar Foundations, Tenses, Articles, Voice, Narration & Usage Rules",
        "leaf_order": ["P02.T01.S01A", "P02.T01.S01", "P02.T01.S01D", "P02.T01.S01B", "P02.T01.S01C"],
    },
    {
        "id": "P02.T02",
        "letter": "B",
        "title": "Vocabulary Powerhouse — Idioms, One-Word, Synonyms, Spellings & Homonyms",
        "leaf_order": ["P02.T02.S01", "P02.T02.S02", "P02.T02.S03", "P02.T02.S04", "P02.T02.S05"],
    },
    {
        "id": "P02.T03",
        "letter": "C",
        "title": "Reading Comprehension, Cloze Test, Para-Jumbles & Writing Skills",
        "leaf_order": ["P02.T01.S02", "P02.T03.S01", "P02.T01.S03"],
    },
]

EXTRA_P02_LEAVES: Dict[str, Dict[str, Any]] = {
    "P02.T01.S01A": {
        "id": "P02.T01.S01A",
        "title": "English Grammar From Zero — Parts of Speech, Noun Traps, Conditionals, Inversions & Question Tags",
        "hindi": "शून्य से अंग्रेजी व्याकरण — शब्द-भेद, संज्ञा अपवाद, शर्तवाचक वाक्य एवं प्रश्न-टैग",
        "visual": False,
        "searchTerms": [
            "English grammar from zero parts of speech",
            "uncountable nouns furniture information scenery cattle police",
            "conditionals if clauses zero first second third",
            "hardly scarcely no sooner inversion question tags",
            "अंग्रेजी व्याकरण शब्द भेद",
        ],
        "markdown": r"""
If you feel rusty in English grammar, start right here. Every English sentence is built from **8 Parts of Speech**, and 80% of competitive exam error-spotting questions come from **12 repeatable grammar rules**.

#### 1. The 8 Parts of Speech at a Glance (शब्द-भेद)

| Part of Speech | Job in a Sentence | Instant Example |
|---|---|---|
| **Noun (संज्ञा)** | Names a person, place, thing, or idea | *farmer, soil, honesty, ICAR* |
| **Pronoun (सर्वनाम)** | Replaces a noun to avoid repetition | *she, they, who, itself* |
| **Verb (क्रिया)** | Shows action or state of being | *cultivate, measure, is, seem* |
| **Adjective (विशेषण)** | Describes a noun or pronoun | *fertile* soil, *rapid* growth |
| **Adverb (क्रिया-विशेषण)** | Modifies a verb, adjective, or another adverb | grows *rapidly*, *very* fertile |
| **Preposition (संबंधसूचक)** | Shows position, time, or relation before a noun | *in* the field, *at* dawn, *with* care |
| **Conjunction (संयोजक)** | Joins words, phrases, or clauses | *and, but, although, unless* |
| **Interjection (विस्मयादिबोधक)** | Expresses sudden emotion | *Alas!, Bravo!, Oh!* |

#### 2. High-Frequency Noun Traps (Wren & Martin / S.P. Bakshi Classics)
- **Always Uncountable (NEVER add `-s` and NEVER use `a/an`, always take a SINGULAR verb!):**
  *Advice, Baggage, Equipment, Furniture, Information, Jewellery, Luggage, Machinery, Poetry, Scenery, Stationery, Traffic, Work*.
  - Wrong: *The sceneries of Kashmir are beautiful.* → Right: *The **scenery** of Kashmir **is** beautiful.*
  - To count them, say *a piece of advice / an item of furniture / pieces of information*.
- **Look Singular, Always Take PLURAL Verb:** *Cattle, Clergy, Folk, Gentry, Infantry, Peasantry, People, Police, Poultry, Vermin*.
  - Right: *The **cattle are** grazing. The **police have** arrived.*
- **Look Plural (`-s`), Always Take SINGULAR Verb:**
  - Subjects: *Mathematics, Physics, Economics, Politics, Statistics, Ethics, Linguistics*.
  - Diseases & Games: *Measles, Mumps, Rickets, Billiards, Darts*; plus *News, Innings, Summons*.
  - Right: *No **news is** good news. **Rickets is** caused by Vitamin D deficiency.*
- **Always Plural Pairs:** *Scissors, Trousers, Spectacles, Binoculars, Tongs, Pliers* → *My spectacles **are** missing* (or *A **pair of** spectacles **is** missing*).

#### 3. Adjectives, Adverbs & Famous Inversion Traps
- **Latin Comparatives take `TO`, NEVER `than`:** *Senior to, Junior to, Superior to, Inferior to, Prior to, Anterior to, Prefer tea **to** coffee*. (Also NEVER say *more senior* or *most unique* — words like *unique, ideal, perfect, complete, universal* are absolute!).
- **Elder vs Older:** *Elder / eldest* is used for **blood relations in the same family** (and never takes *than*); *Older / oldest* is used for age of people/things (*She is **older than** her friend; he is my **elder** brother*).
- **Correlative Pairs (NEVER mix them!):**
  - **Hardly / Scarcely … WHEN** (NOT *than*!) → *Hardly **had** I reached the station **when** the train left.*
  - **No sooner … THAN** (NOT *when*!) → *No sooner **did** she enter **than** the bell rang.*
  - **Not only … BUT ALSO** · **Both … AND** (never *both…as well as*) · **Lest … SHOULD** (never *not* after *lest*: *Walk carefully **lest** you **should** fall*).
  - **Between** (for two) vs **Among** (for three or more).

#### 4. The 4 Conditional Sentences (If-Clauses — Guaranteed Exam Favorite!)

| Type | Structure | Meaning & Model Sentence |
|---|---|---|
| **Zero Conditional** | `If + Present Simple` → `Present Simple` | Scientific facts / universal truths: *If you **heat** ice, it **melts**.* |
| **1st Conditional** | `If + Present Simple` → `will + V1` | Real future possibility: *If it **rains**, we **will postpone** sowing.* |
| **2nd Conditional** | `If + Past Simple (were)` → `would + V1` | Unreal / imaginary present: *If I **were** a bird, I **would fly**.* (Use **were**, not *was*!) |
| **3rd Conditional** | `If + had + V3` → `would have + V3` | Unfulfilled past regret: *If she **had studied**, she **would have topped**.* |

**Exam trap:** NEVER put `will` or `would` inside the `If` clause! Wrong: *If he **will come**, I will go.* → Right: *If he **comes**, I will go.* Wrong: *If I **would have known**, I would have helped.* → Right: *If I **had known**, I would have helped.*

#### 5. Question Tags Made Effortless (2-Second Rule)
- **Positive statement → Negative tag; Negative statement → Positive tag** (using the same helping verb + pronoun!):
  - *She works hard, **doesn't she**?* · *They have finished, **haven't they**?* · *He didn't go, **did he**?*
- **Special Tag Traps:**
  - `I am` → **`aren't I?`** (*I am right, **aren't I**?*)
  - `Let's` → **`shall we?`** (*Let's revise, **shall we**?*)
  - Commands → **`will you?`** (*Open the door, **will you**?*)
  - Semi-negatives (*hardly, seldom, rarely, scarcely, barely, few, little*) count as **NEGATIVE**, so they take a **POSITIVE tag**: *He seldom visits, **does he**?*
""",
    },

    "P02.T01.S01B": {
        "id": "P02.T01.S01B",
        "title": "Fixed Prepositions & High-Frequency Phrasal Verbs Master Bank",
        "hindi": "निश्चित पूर्वसर्ग (Fixed Prepositions) एवं महत्वपूर्ण Phrasal Verbs",
        "visual": False,
        "searchTerms": [
            "fixed prepositions list English grammar",
            "phrasal verbs competitive exams break call give look put take turn",
            "abide by abstain from comply with die of differ from",
            "अंग्रेजी पूर्वसर्ग फ्रेजल वर्ब",
        ],
        "markdown": r"""
Prepositions and Phrasal Verbs are the #1 place where translating word-for-word from Hindi leads to negative marking (e.g. saying *married with* instead of ***married to***, or *die from cancer* instead of ***die of cancer***). Memorize these high-frequency exam collocations directly.

#### 1. 60+ High-Frequency Fixed Prepositions (Exam Goldmine)

| Expression + Fixed Preposition | Meaning / Contrast & Model Sentence |
|---|---|
| **Abide BY** | Follow rules: *All candidates must **abide by** exam rules.* |
| **Abstain FROM / Refrain FROM** | Keep away from: *Abstain **from** smoking.* |
| **Accuse OF / Acquitted OF / Guilty OF** | Blame or clear of a charge: *He was acquitted **of** theft.* |
| **Accustomed TO / Addicted TO / Used TO** | Takes **verb + -ing**: *She is accustomed **to waking** early.* |
| **Agree WITH (person) / Agree TO (proposal) / Agree ON (point)** | *I agree **with** you, agree **to** your plan, and agree **on** the date.* |
| **Angry WITH (person) / Angry AT (behaviour/thing)** | *He was angry **with** the clerk **at** the delay.* |
| **Avail ONESELF OF** | Make use of (needs reflexive pronoun!): *Avail **yourself of** this chance.* |
| **Beware OF** | Watch out for: ***Beware of** pickpockets.* |
| **Capable OF / Fond OF / Proud OF / Ashamed OF / Aware OF** | Always take **OF**: *She is capable **of** clearing the exam.* |
| **Comply WITH / Cope WITH** | Follow / handle: *Comply **with** instructions.* (NEVER *cope up with*!) |
| **Congratulate ON / Insist ON / Rely ON / Depend ON** | Always take **ON**: *I congratulated her **on** her success.* |
| **Consist OF** (= **Comprise** with NO *of*!) | *The book **consists of** 24 chapters* = *The book **comprises** 24 chapters.* |
| **Deal IN (goods/trade) / Deal WITH (person/problem)** | *He deals **in** organic seeds; she deals **with** difficult clients.* |
| **Die OF (disease) / Die FROM (external cause: wound, overwork)** | *He died **of** malaria; the soldier died **from** a wound.* |
| **Differ FROM (be unlike) / Differ WITH (disagree with person)** | *Wheat differs **from** barley; I differ **with** you on this.* |
| **Different FROM / Exempt FROM / Prevent FROM / Prohibit FROM** | Always take **FROM**: *This variety is different **from** the older one.* |
| **Good AT / Weak IN / Proficient IN** | *She is good **at** Mathematics and proficient **in** Agronomy.* |
| **Inferior TO / Superior TO / Senior TO / Junior TO / Prefer TO** | Never use *than*: *Quality is superior **to** quantity.* |
| **Key TO / Solution TO / Access TO / Alternative TO / Married TO** | *Practice is the **key to** success. She is **married to** a scientist.* |
| **Listen TO / Look forward TO (+ -ing)** | *I look forward **to meeting** you.* |
| **Part FROM (a person) / Part WITH (a thing)** | *She parted **from** her friends; he cannot part **with** his books.* |
| **Wait FOR** (= **Await** with NO *for*!) | *We **wait for** the result* = *We **await** the result.* |

**Exam trap — Zero-Preposition Verbs (NEVER put a preposition after these active verbs!):** *Discuss* (NOT *discuss about*), *Describe* (NOT *describe about*), *Order* (NOT *order for*), *Enter a room* (NOT *enter into a room* — though *enter into an agreement* is correct!), *Resemble* (NOT *resemble with*), *Attack* (NOT *attack on*), *Investigate* (NOT *investigate into*), *Despite* (NOT *despite of* — use *Despite* OR *In spite of*).

#### 2. 45+ High-Yield Phrasal Verbs (Every Exam Favourite)

| Phrasal Verb | Exact Exam Meaning | Quick Model |
|---|---|---|
| **Back out** | Withdraw from a promise/deal | *He backed out at the last minute.* |
| **Bear with** | Be patient with | *Please bear with me for a moment.* |
| **Break down** | Stop working (machine) / lose emotional control | *The tractor broke down mid-field.* |
| **Break into** | Enter forcibly (burglar) | *Thieves broke into the storehouse.* |
| **Break out** | Start suddenly (war, fire, epidemic) | *Blast disease broke out after heavy rain.* |
| **Bring about** | Cause to happen | *Green Revolution brought about food security.* |
| **Bring up** | Raise a child / mention a topic | *She was brought up in Dehradun.* |
| **Call off** | Cancel | *The match was called off due to rain.* |
| **Call on** | Pay a brief visit to a person | *The officer called on the farmers.* |
| **Carry on / Carry out** | Continue / Execute a plan or test | *Carry out the soil test carefully.* |
| **Come across** | Meet or find by chance | *I came across a great idiom.* |
| **Cut down on** | Reduce consumption | *Cut down on careless negative guesses.* |
| **Do away with** | Abolish / eliminate | *We must do away with outdated habits.* |
| **Fall out** | Quarrel / disagree | *The two partners fell out over profits.* |
| **Get over** | Recover from an illness or setback | *She quickly got over the fever.* *(2016 PYQ Q33!)* |
| **Give in / Give up** | Surrender / Stop trying or quit a habit | *Never give up before the exam!* |
| **Keep up with** | Stay at the same level / pace | *Keep up with current affairs.* |
| **Look after / Look into** | Take care of / Investigate | *The committee will look into the issue.* |
| **Look down upon** | Regard with contempt | *Never look down upon anyone.* |
| **Look up / Look up to** | Search in a dictionary / Admire & respect | *Look up the word; students look up to her.* |
| **Make out / Make up** | Understand / Invent a story or reconcile | *I could not make out his handwriting.* |
| **Pass away / Pass out** | Die / Faint | *The veteran scientist passed away peacefully.* |
| **Put off / Put out** | Postpone / Extinguish (fire/light) | *Never put off today's revision; put out the fire.* |
| **Put up with** | Tolerate / endure | *I cannot put up with noise while studying.* |
| **Run into / Run out of** | Meet unexpectedly / Exhaust supply | *We have run out of reagent.* |
| **Set up / Set off** | Establish / Start a journey | *ICAR set up KVKs in every district.* |
| **Take after / Take over** | Resemble a parent / Assume control | *She takes after her mother.* |
| **Turn down / Turn up** | Reject an offer / Arrive unexpectedly | *He turned down the offer; everyone turned up.* |
""",
    },

    "P02.T02.S01": {
        "id": "P02.T02.S01",
        "title": "High-Frequency Idioms & Phrases Master Bank (100+ Most Repeated Exam Idioms)",
        "hindi": "प्रमुख मुहावरे एवं लोकोक्तियाँ (100+ सर्वाधिक पूछे जाने वाले Idioms & Phrases)",
        "visual": False,
        "searchTerms": [
            "idioms and phrases competitive exams India",
            "at a stone's throw beat around the bush bite the bullet burn the midnight oil",
            "dark horse gift of the gab lion's share nip in the bud white elephant",
            "मुहावरे अंग्रेजी इडियम्स",
        ],
        "markdown": r"""
Idioms & Phrases (directly tested in 2016 Q32 and nearly every Indian objective English test!) cannot be guessed literally—they must be recognized quickly. Grouping them by **visual themes** makes memorizing 100+ idioms effortless!

#### Theme 1: Effort, Work, Success & Time

| Idiom / Phrase | Exact Exam Meaning | Quick Usage |
|---|---|---|
| **A blessing in disguise** | Something bad at first that brings good later | *Missing that bus was a blessing in disguise.* |
| **A piece of cake / Child's play** | Very easy task | *After revision, Quant became a piece of cake.* |
| **At the eleventh hour** | At the very last moment | *Don't submit your form at the eleventh hour.* |
| **Back to the drawing board** | Start over from scratch after failure | *The experiment failed; back to the drawing board.* |
| **Beat around the bush** | Avoid the main point; talk indirectly | *Stop beating around the bush and answer directly.* |
| **Bite the bullet** | Face a difficult task bravely | *She bit the bullet and finished all 20 units.* |
| **Burn the midnight oil** | Study or work late into the night | *Toppers burn the midnight oil before Mains.* |
| **By leaps and bounds** | Very rapidly | *India's horticulture output grew by leaps and bounds.* |
| **Call it a day** | Stop working for the day | *After 4 chapters, let's call it a day.* |
| **Cut corners** | Do something cheaply or carelessly | *Never cut corners on syllabus coverage.* |
| **Every cloud has a silver lining** | Every setback has a hopeful side | *Stay calm—every cloud has a silver lining.* |
| **Feather in one's cap** | A proud achievement | *Clearing ICAR T-4 was a feather in her cap.* |
| **Go the extra mile** | Make extra effort beyond expectations | *She went the extra mile to master diagrams.* |
| **Hit the nail on the head** | Identify the exact cause or truth | *Your diagnosis hit the nail on the head.* |
| **In full swing** | At the height of activity | *Harvesting is in full swing across Punjab.* |
| **Leave no stone unturned** | Try every possible effort | *Leave no stone unturned in your preparation.* |
| **Make hay while the sun shines** | Seize an opportunity while it lasts | *Make hay while the sun shines!* |
| **Nip in the bud** | Stop a problem at its very early stage | *Nip pest outbreaks in the bud.* |
| **Once in a blue moon** | Very rarely | *He visits his hometown once in a blue moon.* |
| **Pull oneself together** | Regain composure and focus | *Pull yourself together and try the next mock.* |
| **Rome was not built in a day** | Great work takes patience and time | *Mastery grows daily—Rome wasn't built in a day.* |
| **Through thick and thin** | In both good and bad times | *True friends stand by you through thick and thin.* |
| **To make ends meet** | Earn just enough money to live | *Small farmers struggled to make ends meet.* |

#### Theme 2: Animals, Nature & Food Idioms

| Idiom / Phrase | Exact Exam Meaning | Quick Usage |
|---|---|---|
| **A dark horse** | An unexpected winner or hidden talent | *The quiet candidate turned out to be a dark horse.* |
| **A white elephant** | A costly possession that is useless to maintain | *The idle factory became a white elephant.* |
| **A wild goose chase** | A futile, hopeless search | *Searching without a syllabus is a wild goose chase.* |
| **A wolf in sheep's clothing** | A hypocrite hiding bad intentions behind kindness | *Beware of a wolf in sheep's clothing.* |
| **At a snail's pace** | Extremely slowly | *Traffic moved at a snail's pace.* |
| **Belling the cat** | Taking a dangerous risk for the group | *Who will bell the cat and tell the boss?* |
| **Bird's-eye view** | A broad general overview from above | *The revision card gives a bird's-eye view.* |
| **Crocodile tears** | Insincere, fake sorrow | *He shed crocodile tears over his rival's loss.* |
| **Cry over spilt milk** | Regret a past mistake that cannot be undone | *Learn from the mock; don't cry over spilt milk.* |
| **Dog in the manger** | Selfish person who won't let others enjoy what they don't use | *Don't be a dog in the manger.* |
| **Fish out of water** | Feeling completely uncomfortable in a new setting | *He felt like a fish out of water in the city.* |
| **Kill two birds with one stone** | Achieve two aims with a single action | *Practising PYQs kills two birds with one stone.* |
| **Let the cat out of the bag** | Reveal a secret accidentally | *She accidentally let the cat out of the bag.* |
| **Lion's share** | The largest portion | *Paper-II carries the lion's share of final merit.* |
| **Rain cats and dogs** | Rain very heavily | *It rained cats and dogs during the monsoon.* |
| **Smell a rat** | Suspect trickery or something wrong | *The auditor smelled a rat in the accounts.* |
| **Spill the beans** | Reveal secret information | *Who spilled the beans about the surprise?* |
| **Take with a pinch / grain of salt** | View a claim with healthy skepticism | *Take unverified rumours with a pinch of salt.* |
| **The apple of one's eye** | Someone dearly loved and cherished | *The child was the apple of her parents' eye.* |
| **Weather the storm** | Survive a difficult crisis safely | *Drought-tolerant millets weather the storm.* |

#### Theme 3: Body Parts, Colours, Money & Everyday Expressions

| Idiom / Phrase | Exact Exam Meaning |
|---|---|
| **A bolt from the blue** | A sudden, completely unexpected shock |
| **A bone of contention** | A subject of ongoing dispute or quarrel |
| **A cock-and-bull story** | An absurd, unbelievable excuse or tale |
| **A red-letter day** | A very important, memorable, joyous day |
| **Add fuel to the fire** | Make a bad situation or anger worse |
| **All ears / All eyes** | Listening / watching with complete attention |
| **At a stone's throw** | Very close / at a short distance |
| **At daggers drawn** | Bitterly hostile; on the verge of fighting |
| **At sixes and sevens** | In complete disorder or confusion |
| **Between the devil and the deep blue sea** | Caught between two equally difficult choices |
| **Blow one's own trumpet** | Boast about one's own achievements |
| **Break the ice** | Ease initial awkwardness and start conversation |
| **Burn one's fingers** | Suffer loss or trouble from reckless action |
| **Bury the hatchet** | End a quarrel and make peace |
| **By hook or by crook** | By any means necessary (fair or unfair) |
| **Call a spade a spade** | Speak plainly and bluntly without sugar-coating |
| **Caught red-handed** | Caught right in the act of doing something wrong |
| **Cold shoulder** | Deliberate unfriendly or indifferent treatment |
| **Cost an arm and a leg** | Be extremely expensive |
| **Cut the Gordian knot** | Solve a very complex problem decisively |
| **End in smoke** | Fail completely; yield no result |
| **Face the music** | Accept unpleasant consequences bravely |
| **From hand to mouth** | Living with bare minimum; no savings |
| **Get cold feet** | Suddenly become nervous before a big step |
| **Gift of the gab** | Talent for speaking fluently and persuasively |
| **Greek and Latin** | Completely incomprehensible language |
| **Have an axe to grind** | Have a hidden selfish motive |
| **In black and white** | Officially written down on paper |
| **In the doldrums** | Depressed, sluggish, or stagnant |
| **In the nick of time** | Just in time before it is too late |
| **Keep at arm's length** | Maintain safe distance; avoid close contact |
| **Kick the bucket** | Die (informal) |
| **Make a mountain out of a molehill** | Exaggerate a tiny problem wildly |
| **On cloud nine** | Extremely happy / ecstatic |
| **Out of the blue** | Suddenly and without warning |
| **Pandora's box** | A source of many unforeseen troubles |
| **Pay through the nose** | Pay an unreasonably high price |
| **Pros and cons** | Advantages and disadvantages |
| **Pull someone's leg** | Tease or joke playfully |
| **Read between the lines** | Understand the hidden or implied meaning |
| **Red tape / Red-tapism** | Excessive bureaucratic rules causing delay |
| **See eye to eye** | Agree completely with someone |
| **Sit on the fence** | Refuse to take a side; remain undecided |
| **Steal someone's thunder** | Take credit or attention away from someone else |
| **Take to task** | Scold or criticize severely |
| **The Achilles' heel** | One's sole fatal weak spot |
| **Throw in the towel** | Admit defeat and quit |
| **Turn a blind eye / Turn a deaf ear** | Deliberately ignore / refuse to listen |
| **Under the weather** | Feeling slightly unwell or ill |
| **Yeoman's service** | Excellent, loyal, selfless hard work |
""",
    },

    "P02.T02.S02": {
        "id": "P02.T02.S02",
        "title": "One-Word Substitutions Master Compendium (100+ Top Exam Words)",
        "hindi": "अनेक शब्दों के लिए एक शब्द (100+ One-Word Substitutions)",
        "visual": False,
        "searchTerms": [
            "one word substitutions English competitive exams",
            "altruist ambidextrous misanthrope philanthropist polyglot stoic",
            "anarchy bureaucracy oligarchy plutocracy theocracy",
            "acrophobia claustrophobia kleptomania genocide regicide",
            "apiary aviary panacea plagiarism posthumous verbatim",
            "अनेक शब्दों के लिए एक शब्द",
        ],
        "markdown": r"""
One-word substitutions (directly tested in 2016 Q25!) reward smart grouping. Learn them by **category**—People, Governance, Phobias/Manias, Killings (`-cide`), Studies (`-logy`), Places, and Literature/Speech!

#### 1. People, Character & Habits (28 High-Yield Words)

| One Word | Exact Definition |
|---|---|
| **Altruist** | One who selflessly works for the welfare of others |
| **Amateur** | One who pursues an art/sport for pleasure, not professionally |
| **Ambidextrous** | Able to use both left and right hands equally skillfully |
| **Agnostic** | One who believes nothing can be known about God's existence |
| **Atheist** | One who does not believe in the existence of God (opposite: **Theist**) |
| **Bibliophile** | A great lover and collector of books |
| **Bohemian** | An unconventional person who ignores social norms |
| **Chauvinist** | Blindly devoted to one's own country, group, or gender |
| **Connoisseur** | An expert judge in matters of art, food, or taste |
| **Contemporary** | Living or occurring at the same period of time |
| **Cosmopolitan** | A citizen of the whole world, free from narrow local prejudices |
| **Cynic** | One who distrusts human sincerity and expects selfish motives |
| **Egoist / Egotist** | Self-centred person / one who constantly talks about oneself |
| **Epicure** | One devoted to fine food, comfort and sensory pleasure |
| **Fastidious** | Hard to please; overly particular about tiny details |
| **Fatalist** | One who believes all events are fixed by fate |
| **Gourmet / Glutton** | Judge of fine food (**Gourmet**) vs one who eats excessively (**Glutton**) |
| **Iconoclast** | One who attacks cherished traditional beliefs or institutions |
| **Introvert / Extrovert** | Quiet, inward-looking person vs outgoing, sociable person |
| **Mercenary** | A soldier or person who works purely for money |
| **Misanthrope** | A hater of humankind (opposite: **Philanthropist** — lover of mankind!) |
| **Misogynist** | A hater of women (**Misogamist** = hater of marriage) |
| **Novice / Tyro** | A beginner inexperienced in a job or skill (opposite: **Veteran**) |
| **Optimist / Pessimist** | Looks at the bright side vs looks at the dark side |
| **Pacifist** | One who opposes all war and violence |
| **Polyglot** | One who speaks or knows **many languages** (**Bilingual** = two) |
| **Recluse / Hermit** | One who withdraws from society to live alone |
| **Stoic** | One who endures pain or hardship calmly without complaining |

#### 2. Systems of Government & Society

| One Word | Exact Definition |
|---|---|
| **Anarchy** | Complete absence of government or law and order |
| **Aristocracy** | Government by the nobility / privileged upper class |
| **Autocracy / Dictatorship** | Government by one person with absolute power |
| **Bureaucracy** | Government run by state officials / administrative departments |
| **Democracy** | Government of the people, by the people, for the people |
| **Gerontocracy** | Government by old people |
| **Monarchy** | Government headed by a King or Queen |
| **Oligarchy** | Government by a small powerful elite group |
| **Plutocracy** | Government by the wealthy / rich class |
| **Secular** | State neutral in matters of religion (equal respect to all faiths) |
| **Theocracy** | Government by religious leaders in the name of God |

#### 3. Phobias (Fears), Manias (Obsessions), Killings (`-cide`) & Places

| Category | Must-Know Exam Words |
|---|---|
| **Phobias (Fears)** | **Acrophobia** (heights), **Agoraphobia** (open/crowded spaces), **Claustrophobia** (closed/confined spaces), **Hydrophobia** (water — rabies symptom!), **Nyctophobia** (darkness), **Xenophobia** (foreigners/strangers), **Arachnophobia** (spiders). |
| **Manias (Obsessions)** | **Bibliomania** (books), **Dipsomania** (alcohol), **Kleptomania** (compulsive stealing), **Megalomania** (power/grandeur), **Pyromania** (setting fires). |
| **Killings (`-cide`)** | **Suicide** (self), **Homicide** (human), **Genocide** (entire race/community), **Fratricide** (brother), **Sororicide** (sister), **Patricide** (father), **Matricide** (mother), **Infanticide** (infant), **Regicide** (king/monarch), **Herbicide / Insecticide / Fungicide** (weeds / insects / fungi). |
| **Places & Storage** | **Apiary** (where **bees** are kept), **Aviary** (where **birds** are kept!), **Aquarium** (fish), **Archive** (historical records), **Arsenal / Armoury** (weapons), **Granary** (grain store), **Hangar** (aircraft shed), **Mint** (where coins are made), **Orchard** (fruit trees), **Sanctuary** (wildlife refuge). |

**Exam trap:** Never mix up **Apiary** (bees — *Apis*) and **Aviary** (birds — *Aves*)!

#### 4. Speech, Books, Time & Universal Qualities (25+ Exam Gems)

| One Word | Exact Definition |
|---|---|
| **Ambiguous** | Capable of having more than one meaning; unclear |
| **Anonymous** | Written or done by someone whose name is not known |
| **Autobiography / Biography** | Life story written by **oneself** vs written by **someone else** |
| **Calligraphy / Cacography** | Beautiful handwriting vs bad/illegible handwriting |
| **Chronological** | Arranged strictly in order of time |
| **Ephemeral / Transient** | Lasting for a very short time |
| **Epitaph** | Words inscribed on a tomb or gravestone |
| **Extempore / Impromptu** | A speech delivered **without prior preparation** |
| **Illegible / Inaudible** | Impossible to **read** vs impossible to **hear** |
| **Indispensable** | Absolutely essential; cannot be done without |
| **Inevitable** | Certain to happen; impossible to avoid |
| **Infallible** | Incapable of making mistakes or failing |
| **Invincible** | Too strong to be defeated or conquered |
| **Manuscript** | A document or book written by hand (before printing) |
| **Obsolete** | Out of date; no longer in use |
| **Omnipotent / Omnipresent / Omniscient** | **All-powerful** / **Present everywhere** / **All-knowing** |
| **Panacea** | A universal cure or remedy for **all** diseases or problems |
| **Plagiarism** | Copying someone else's writing or ideas as your own |
| **Posthumous** | Occurring or published **after the author's / father's death** |
| **Pseudonym** | A fictitious pen-name used by an author |
| **Soliloquy** | Speaking one's thoughts aloud while alone on stage |
| **Unanimous** | Agreed upon by **every single person** with zero opposition |
| **Verbatim** | Word for word; in the exact original words |
| **Verbose** | Using far more words than necessary |
""",
    },

    "P02.T02.S03": {
        "id": "P02.T02.S03",
        "title": "High-Frequency Synonyms, Antonyms & Root-Word Vocabulary Builder",
        "hindi": "प्रमुख पर्यायवाची, विलोम एवं मूल-शब्द (Synonyms, Antonyms & Root Words)",
        "visual": False,
        "searchTerms": [
            "synonyms antonyms competitive exams English",
            "root words vocabulary builder bene mal chron cred omni",
            "abundant ambiguous benevolent candid diligent frugal mitigate pragmatic",
            "अंग्रेजी पर्यायवाची विलोम शब्द",
        ],
        "markdown": r"""
Instead of blindly cramming random dictionary lists, top scorers use **two smart levers**: (1) **15 Greek/Latin Root Words** that instantly unlock 500+ unfamiliar exam words, and (2) **High-Frequency Word Families** tested repeatedly across Indian graduate exams.

#### 1. 15 Power Root Words (Decode Unknown Words in the Exam!)

| Root | Core Meaning | Instant Family of Exam Words |
|---|---|---|
| **Bene / Eu** | Good, well | *Benevolent* (kind), *Beneficial*, *Eulogy* (praise speech), *Euphemism* |
| **Mal** | Bad, evil | *Malevolent* (spiteful), *Malnutrition*, *Malice*, *Malign* |
| **Chron** | Time | *Chronology*, *Chronic* (long-lasting), *Synchronize*, *Anachronism* |
| **Cred** | Believe, trust | *Credible* (believable), *Credulous* (too easily fooled), *Incredulous* |
| **Dict / Loqu** | Speak, say | *Contradict*, *Verdict*, *Eloquent* (fluent speaker), *Loquacious* (talkative) |
| **Omni** | All | *Omnipotent*, *Omniscient*, *Omnipresent*, *Omnivorous* |
| **Path** | Feeling, suffering | *Sympathy*, *Empathy*, *Apathy* (no feeling), *Antipathy* (dislike), *Pathology* |
| **Phil / Mis** | Love / Hate | *Philanthropist*, *Bibliophile* vs *Misanthrope*, *Misogynist* |
| **Spec / Vid** | See, look | *Inspect*, *Introspect*, *Conspicuous* (clearly visible), *Evident* |
| **Luc / Lum** | Light, clear | *Lucid* (crystal clear), *Elucidate* (explain clearly), *Illuminate* |
| **Ambi / Amphi** | Both | *Ambiguous*, *Ambidextrous*, *Ambivalent*, *Amphibian* |
| **Vert / Vers** | Turn | *Introvert*, *Extrovert*, *Versatile*, *Adverse*, *Convert* |
| **Pac / Plac** | Peace, calm | *Pacify*, *Pacifist*, *Placate* (soothe), *Implacable* |
| **Cide** | Kill | *Pesticide*, *Herbicide*, *Genocide*, *Homicide*, *Regicide* |
| **Auto / Bio / Graph** | Self / Life / Write | *Autobiography*, *Autonomous*, *Calligraphy*, *Demography* |

#### 2. 60 High-Frequency Exam Words (Synonyms, Antonyms & Hindi Meaning)

| Headword (हिंदी अर्थ) | Closest Synonyms | Closest Antonyms |
|---|---|---|
| **Abandon** (त्यागना) | Forsake, desert, relinquish | Retain, keep, uphold |
| **Abundant** (प्रचुर) | Plentiful, ample, copious | Scarce, meagre, sparse |
| **Adept** (निपुण) | Skilful, proficient, adroit | Inept, clumsy, unskilled |
| **Adverse** (प्रतिकूल) | Unfavourable, hostile, contrary | Favourable, propitious |
| **Alleviate / Mitigate** (कम करना) | Ease, lessen, assuage, relieve | Aggravate, intensify, worsen |
| **Ambiguous** (अस्पष्ट) | Vague, obscure, equivocal | Clear, explicit, lucid |
| **Amicable** (मैत्रीपूर्ण) | Friendly, cordial, harmonious | Hostile, antagonistic |
| **Apathy** (उदासीनता) | Indifference, unconcern | Enthusiasm, empathy, concern |
| **Arduous** (कठिन) | Strenuous, laborious, difficult | Easy, effortless |
| **Audacious** (साहसी/धृष्ट) | Bold, daring, fearless | Timid, cowardly, cautious |
| **Authentic** (प्रामाणिक) | Genuine, real, bona fide | Spurious, fake, counterfeit |
| **Benevolent** (परोपकारी) | Kind, charitable, generous | Malevolent, cruel, selfish |
| **Candid** (स्पष्टवादी) | Frank, outspoken, sincere | Deceptive, guarded, evasive |
| **Cautious / Prudent** (सतर्क/विवेकी) | Careful, discreet, judicious | Reckless, rash, imprudent |
| **Coherent** (सुसंगत) | Logical, consistent, clear | Disjointed, muddled |
| **Concise** (संक्षिप्त) | Brief, succinct, terse, pithy | Verbose, prolix, lengthy |
| **Cordial** (सौहार्दपूर्ण) | Warm, affable, genial | Cold, aloof, hostile |
| **Credible** (विश्वसनीय) | Believable, trustworthy, plausible | Implausible, doubtful |
| **Deteriorate** (बिगड़ना) | Decline, worsen, degenerate | Improve, ameliorate, flourish |
| **Diligent** (परिश्रमी) | Hardworking, industrious, assiduous | Lazy, indolent, lethargic |
| **Eloquent** (वाक्पटु) | Articulate, fluent, expressive | Inarticulate, halting |
| **Eminent** (प्रतिष्ठित) | Distinguished, renowned, prominent | Obscure, unknown |
| **Ephemeral / Transient** (क्षणिक) | Temporary, fleeting, short-lived | Permanent, perpetual, eternal |
| **Exaggerate** (बढ़ा-चढ़ाकर कहना) | Overstate, magnify, amplify | Understate, minimize |
| **Feasible** (व्यावहारिक/संभव) | Practical, viable, workable | Impractical, impossible |
| **Frugal** (मितव्ययी) | Economical, thrifty, sparing | Extravagant, lavish, prodigal |
| **Gregarious** (मिलनसार) | Sociable, outgoing, convivial | Solitary, reclusive, introverted |
| **Harmony** (सामंजस्य) | Accord, concord, unity | Discord, strife, conflict |
| **Hazard / Peril** (जोखिम) | Danger, risk, jeopardy | Safety, security |
| **Humility** (विनम्रता) | Modesty, meekness | Arrogance, haughtiness, pride |
| **Impartial** (निष्पक्ष) | Unbiased, neutral, objective | Biased, prejudiced, partial |
| **Indigenous** (स्वदेशी/देशज) | Native, local, endemic | Exotic, foreign, alien |
| **Inevitable** (अपरिहार्य) | Unavoidable, certain, inescapable | Avoidable, preventable |
| **Innovative** (नवोन्मेषी) | Creative, novel, pioneering | Traditional, conventional |
| **Jubilant** (उल्लासित) | Overjoyed, elated, triumphant | Dejected, gloomy, despondent |
| **Lethargic** (सुस्त) | Sluggish, listless, torpid | Energetic, vigorous, lively |
| **Lucid** (सुस्पष्ट) | Clear, intelligible, transparent | Obscure, confusing, vague |
| **Magnanimous** (उदार) | Generous, noble, forgiving | Petty, mean, vindictive |
| **Meticulous** (सूक्ष्म/सावधान) | Thorough, painstaking, scrupulous | Careless, sloppy, negligent |
| **Mundane** (साधारण/नीरस) | Ordinary, routine, humdrum | Extraordinary, exciting |
| **Negligent** (लापरवाह) | Careless, remiss, inattentive | Attentive, diligent, careful |
| **Obsolete** (अप्रचलित) | Outdated, archaic, outmoded | Modern, current, up-to-date |
| **Obstinate** (ज़िद्दी) | Stubborn, adamant, rigid | Flexible, compliant, docile |
| **Persevere** (दृढ़ रहना) | Persist, endure, keep going | Quit, surrender, abandon |
| **Plausible** (संभाव्य) | Reasonable, believable, credible | Implausible, absurd |
| **Pragmatic** (व्यावहारिक) | Practical, realistic, sensible | Idealistic, impractical |
| **Prolific** (अत्यधिक उत्पादक) | Productive, fertile, abundant | Barren, unproductive |
| **Reluctant** (अनिच्छुक) | Unwilling, hesitant, averse | Eager, willing, keen |
| **Resilient** (लचीला/सहनशील) | Tough, adaptable, hardy | Fragile, vulnerable, brittle |
| **Scrutinize** (गहन जाँच करना) | Examine closely, inspect, audit | Glaze over, neglect, ignore |
| **Spontaneous** (स्वाभाविक) | Natural, unforced, impromptu | Planned, forced, rehearsed |
| **Substantial** (पर्याप्त/ठोस) | Considerable, significant, ample | Trivial, negligible, slight |
| **Tedious** (उबाऊ) | Boring, monotonous, tiresome | Interesting, engaging, lively |
| **Tenacious** (दृढ़निश्चयी) | Persistent, resolute, determined | Yielding, weak, irresolute |
| **Ubiquitous** (सर्वव्यापी) | Omnipresent, universal, everywhere | Rare, scarce |
| **Vigorous** (ऊर्जावान) | Energetic, robust, forceful | Weak, feeble, lethargic |
| **Vulnerable** (संवेदनशील) | Susceptible, exposed, defenseless | Immune, protected, resilient |
| **Zealous** (उत्साही) | Passionate, fervent, ardent | Apathetic, indifferent |
""",
    },

    "P02.T02.S04": {
        "id": "P02.T02.S04",
        "title": "Spelling Mastery — Core Rules & 80 Most Frequently Misspelled Exam Words",
        "hindi": "वर्तनी शुद्धता — मुख्य नियम एवं 80 सर्वाधिक भ्रमित करने वाले शब्द",
        "visual": False,
        "searchTerms": [
            "spelling correction competitive exams English",
            "accommodation bureaucracy committee definite embarrass maintenance millennium",
            "necessary occurrence parallel parliament privilege pronunciation questionnaire separate",
            "अंग्रेजी वर्तनी स्पेलिंग",
        ],
        "markdown": r"""
Spelling questions (directly tested in **2016 PYQ Q30 & Q31**) are **free marks** once you spot the recurring double-letter and vowel traps!

#### 1. Five Golden Spelling Rules
1. **`i` before `e`, except after `c`:** *bel**ie**ve, ach**ie**ve, p**ie**ce, fr**ie**nd* — BUT after `c`: *rec**ei**ve, dec**ei**ve, c**ei**ling, rec**ei**pt*! *(Common exceptions: **weird, seize, leisure, foreign, height, counterfeit**.)*
2. **Double the final consonant** in 1-syllable or end-stressed CVC words before `-ing/-ed`: *begin → begi**nn**ing, occur → occu**rr**ed, refer → refe**rr**ed* (BUT *benefit → bene**fit**ed*, *develop → deve**lop**ed* — stress is NOT on last syllable!).
3. **Final `-y` after consonant → `-ies / -ied`:** *carry → carr**ied***, *study → stud**ies***; keep `y` after a vowel (*play → played*, *key → keys*).
4. **`-ful` has ONLY ONE `l`:** *beautif**ul**, gratef**ul**, caref**ul**, skilf**ul** / skillf**ul*** (never *usefull*!).
5. **Silent-letter & French/Latin traps:** *Col**o**nel, L**ieu**tenant, P**neu**monia, P**sy**chology, R**h**ythm, B**u**reaucracy*.

#### 2. The 80 Most Tested Exam Spelling Traps (Memorize the Highlighted Letters!)

| Group | Correct Spellings (Watch Bolded Traps!) |
|---|---|
| **Double-Double Champions** | Acc**omm**odation (**2 c, 2 m**), Comm**itt**ee (**2 m, 2 t, 2 e**), Emb**arr**a**ss** (**2 r, 2 s**), Mill**enn**ium (**2 l, 2 n**), Mi**ss**i**ss**i**pp**i, Occ**urr**ence (**2 c, 2 r**), Po**ss**e**ss**ion (**4 s!**), Que**stionn**aire (**2 n**), Rec**omm**end (**1 c, 2 m**), Vac**uu**m (**1 c, 2 u**). |
| **Single vs Double Traps** | A**pp**arent, B**all**oon, C**al**endar (**-ar**), C**om**memorate, Con**s**en**s**us (**s**, not *c*), De**sc**end, Di**lem**ma (**2 m**), Exa**gg**erate (**2 g**), Guar**an**tee, Hara**ss**ment (**1 r, 2 s**), Indep**end**ent (**-ent**), Innocu**ou**s, M**ai**nt**en**ance (**ten**, not *tain*), Ne**c**e**ss**ary (**1 c, 2 s** — "1 collar, 2 sleeves!"), O**cc**a**s**ion (**2 c, 1 s**), Par**all**el (**2 l, then 1 l**), Pr**of**e**ss**or (**1 f, 2 s**), Tom**orr**ow (**1 m, 2 r**), Unt**il** (**1 l**). |
| **Vowel & `-able/-ible` Traps** | Ach**ie**ve, A**eq**uivalent → Eq**ui**valent, Bel**ie**ve, B**u**reaucracy, Chang**ea**ble, Consc**ie**ntious, Def**ini**te (**-ite**), Diarrh**oe**a, Env**iron**ment, Fahr**en**h**ei**t, For**ei**gn, Gr**ie**vance, H**ie**rarchy, Hyg**ie**ne, Man**oeu**vre, Med**ie**val, Miscell**ane**ous, N**ui**sance, Parl**ia**ment, Persev**er**ance, Privil**e**ge (**no `d`!**), Pron**un**ciation (**no `o`!**), Rec**ei**pt, Rest**au**rant, S**e**p**a**rate (**a rat** in sep**arat**e!), S**e**rgeant, Superint**end**ent, Tw**el**fth (**f**!), W**ei**rd. |

**Memory aid — Classic Spelling Hooks:**
- **Necessary:** *One **C**ollar, Two **S**leeves* → `ne-C-e-SS-ary`.
- **Separate:** *There is **A RAT** in sep**arat**e!*
- **Stationery vs Stationary:** *Station**e**ry* has **E** for **E**nvelopes; *Station**a**ry* has **A** for **A**t rest!
""",
    },

    "P02.T03.S01": {
        "id": "P02.T03.S01",
        "title": "Cloze Test, Para-Jumbles (PQRS), Error Spotting & Sentence Improvement Playbook",
        "hindi": "क्लोज़ टेस्ट, वाक्य पुनर्व्यवस्था (PQRS) एवं त्रुटि पहचान रणनीति",
        "visual": False,
        "searchTerms": [
            "cloze test tricks English exam",
            "para jumbles PQRS mandatory pair method",
            "error spotting 5 step checklist",
            "sentence improvement active passive narration",
            "क्लोज टेस्ट पीक्यूआरएस रणनीति",
        ],
        "markdown": r"""
Objective English papers often dedicate 8–12 marks to **Cloze Tests**, **Para-Jumbles (PQRS)**, and **Error Spotting / Sentence Improvement**. Use these repeatable, mechanical checklists instead of guessing "by ear".

#### 1. The 5-Step Error Spotting Checklist (In Exact Order!)
Whenever you read a sentence split into `(A) / (B) / (C) / (D) No Error`, scan in this fast 10-second order:
1. **Subject–Verb Agreement:** Find the true head subject (ignore `of/with/along with` phrases) and verify singular/plural verb.
2. **Tense & Time Marker:** Check for `since/for`, `yesterday`, `before/after` (past perfect), or `If` conditionals.
3. **Pronouns & Modifiers:** Check `who/whom`, `their/its`, `each/every` (singular!), and `senior/prefer + to`.
4. **Articles, Prepositions & Pairs:** Check `a/an` by **sound**, fixed prepositions (`comply with`, `despite` with no *of*), and correlatives (`Hardly…when`, `No sooner…than`, `Although…[no but]`).
5. **Redundancy & Parallelism:** Catch `return back`, `repeat again`, `reason is because`, or mismatched list forms (`reading, writing, and to speak`).

#### 2. Para-Jumbles (PQRS) — The Mandatory Pair Method
Never try to build the whole paragraph from sentence 1 blindly. Instead, hunt for **Mandatory Pairs** and eliminate 3 options in seconds:
- **Opening Sentence Clues:** Introduces a **full noun/name/definition** (rarely begins with *He, She, It, They, This, However, Therefore, Also*).
- **Acronym Rule:** Full form ALWAYS comes **before** abbreviation (*Indian Council of Agricultural Research* → then *ICAR*).
- **Pronoun / Demonstrative Link:** *This technology…*, *Such measures…*, *He…* MUST immediately follow the sentence naming that noun!
- **Article Link:** First mention uses **`a/an`** (*a soil sensor*); second mention uses **`the`** (*the sensor*).
- **Chronology & Cause–Effect:** Earlier year → later year; problem → solution; *Although/However* flips tone from positive to negative (or vice versa); *Therefore/Thus/Finally* usually sits near the end.

#### 3. Cloze Test (Fill-in-the-Blanks Passage) — 3-Pass Strategy
1. **Skim first (20 sec)** without filling blanks to identify the **topic and tone** (positive, critical, scientific, or historical).
2. **Check Grammar BEFORE Meaning:** Look immediately before and after the blank!
   - After `to` → usually base verb `V1` (unless fixed phrase like `look forward to + V-ing`).
   - After `a/an` → consonant vs vowel **sound** eliminates half the options instantly!
   - Check the **preposition right after the blank**: if `with` follows, pick *comply / cope / agree* rather than *follow / tolerate*.
3. **Eliminate Tone Mismatches:** If the sentence has `however / although`, choose a word contrasting with the previous clause.

**Worked Cloze Example:** *"Excessive irrigation without drainage ___(1)___ soil salinity, ___(2)___ reduces crop yields dramatically."*
- Blank (1): Subject is singular (*Excessive irrigation*) → needs singular verb (`causes` / `aggravates`, NOT `cause`).
- Blank (2): Refers back to the whole clause with a comma → needs **`which`** (NOT `that` after a comma, NOT `who`!).
""",
    },
}

EXTRA_P02_REVISION_ROWS = [
    {
        "focus": "Noun & Grammar Traps",
        "recall": "Always singular uncountable: advice, furniture, information, luggage, scenery, equipment; Always plural: cattle, police, poultry, people; Hardly/Scarcely…when; No sooner…than; Lest…should",
        "caution": "Never put 'will/would' inside an If-clause; Latin comparatives (senior/junior/superior/prefer) take TO, not than; 'I am' tag = 'aren't I?'",
    },
    {
        "focus": "Fixed Prepositions & Phrasal Verbs",
        "recall": "Abide by, abstain from, acquitted of, comply with, congratulate on, die of (disease) / from (wound), different from, good at, married to; Call off=cancel, Put off=postpone, Put out=extinguish, Put up with=tolerate, Get over=recover",
        "caution": "Zero preposition after active discuss, describe, order, resemble, attack, comprise, await, despite (never 'despite of' or 'cope up with')",
    },
    {
        "focus": "Top Idioms & One-Word Substitutions",
        "recall": "White elephant (costly & useless), Dark horse (surprise winner), Nip in the bud (stop early), Burn midnight oil (study late); Altruist, Ambidextrous, Panacea (cure-all), Posthumous, Verbatim, Extempore",
        "caution": "Apiary = bees (Apis) vs Aviary = birds (Aves); Autobiography (by self) vs Biography (by another)",
    },
    {
        "focus": "Spellings, Cloze & PQRS",
        "recall": "Accommodation (2c,2m), Committee (2m,2t,2e), Necessary (1c,2s), Separate (a rat), Occurrence (2c,2r), Privilege (no d), Pronunciation (no o); PQRS: Full name before acronym/pronoun, 'a/an' before 'the'",
        "caution": "In Cloze tests, always check the preposition and verb agreement right next to the blank before judging synonyms",
    },
]

EXTRA_P02_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Grammar — Uncountable noun trap",
        "leafId": "P02.T01.S01A",
        "stem": "Choose the grammatically CORRECT sentence:",
        "options": [
            {"label": "A", "text": "The sceneries of Himachal Pradesh are breathtaking."},
            {"label": "B", "text": "He gave me many useful advices before the exam."},
            {"label": "C", "text": "The furniture in the laboratory is completely new."},
            {"label": "D", "text": "The cattle is grazing near the canal."},
        ],
        "answer": "C",
        "explanation": "'Furniture', 'scenery', and 'advice' are uncountable singular nouns (never pluralized), whereas 'cattle' is always plural ('cattle are grazing').",
    },
    {
        "topic": "Grammar — Correlative conjunctions",
        "leafId": "P02.T01.S01A",
        "stem": "Hardly had the rain stopped _____ the farmers resumed sowing.",
        "options": [
            {"label": "A", "text": "than"},
            {"label": "B", "text": "when"},
            {"label": "C", "text": "then"},
            {"label": "D", "text": "that"},
        ],
        "answer": "B",
        "explanation": "'Hardly' and 'Scarcely' pair strictly with 'when'; 'No sooner' pairs strictly with 'than'.",
    },
    {
        "topic": "Grammar — Third Conditional",
        "leafId": "P02.T01.S01A",
        "stem": "If she _____ the rapid revision card, she would have answered all 25 questions correctly.",
        "options": [
            {"label": "A", "text": "would have read"},
            {"label": "B", "text": "had read"},
            {"label": "C", "text": "reads"},
            {"label": "D", "text": "will read"},
        ],
        "answer": "B",
        "explanation": "Third Conditional uses 'If + had + V3' in the condition clause and 'would have + V3' in the main clause.",
    },
    {
        "topic": "Grammar — Question Tag",
        "leafId": "P02.T01.S01A",
        "stem": "Select the correct question tag: 'She seldom misses a mock test, _____?'",
        "options": [
            {"label": "A", "text": "doesn't she"},
            {"label": "B", "text": "does she"},
            {"label": "C", "text": "isn't she"},
            {"label": "D", "text": "did she"},
        ],
        "answer": "B",
        "explanation": "'Seldom' is negative in meaning, so it takes a positive question tag ('does she?').",
    },
    {
        "topic": "Fixed Preposition",
        "leafId": "P02.T01.S01B",
        "stem": "All laboratory assistants must comply _____ the safety protocol.",
        "options": [
            {"label": "A", "text": "to"},
            {"label": "B", "text": "by"},
            {"label": "C", "text": "with"},
            {"label": "D", "text": "for"},
        ],
        "answer": "C",
        "explanation": "'Comply' always takes 'with' (whereas 'abide' takes 'by' and 'adhere' takes 'to').",
    },
    {
        "topic": "Fixed Preposition — Disease vs External Cause",
        "leafId": "P02.T01.S01B",
        "stem": "The patient died _____ severe malaria last winter.",
        "options": [
            {"label": "A", "text": "from"},
            {"label": "B", "text": "with"},
            {"label": "C", "text": "of"},
            {"label": "D", "text": "by"},
        ],
        "answer": "C",
        "explanation": "Use 'die OF' for a disease/illness, and 'die FROM' for an external cause such as a wound or overwork.",
    },
    {
        "topic": "Phrasal Verb",
        "leafId": "P02.T01.S01B",
        "stem": "Because of the sudden thunderstorm, the field demonstration was _____.",
        "options": [
            {"label": "A", "text": "called off"},
            {"label": "B", "text": "called on"},
            {"label": "C", "text": "broken into"},
            {"label": "D", "text": "put up with"},
        ],
        "answer": "A",
        "explanation": "'Call off' means to cancel; 'call on' means to visit; 'put up with' means to tolerate.",
    },
    {
        "topic": "Phrasal Verb",
        "leafId": "P02.T01.S01B",
        "stem": "Never _____ till tomorrow what you can revise today.",
        "options": [
            {"label": "A", "text": "put out"},
            {"label": "B", "text": "put off"},
            {"label": "C", "text": "turn up"},
            {"label": "D", "text": "break out"},
        ],
        "answer": "B",
        "explanation": "'Put off' means postpone; 'put out' means extinguish a fire/light.",
    },
    {
        "topic": "Idiom & Phrase",
        "leafId": "P02.T02.S01",
        "stem": "What does the idiom 'a white elephant' mean?",
        "options": [
            {"label": "A", "text": "A rare and lucky event"},
            {"label": "B", "text": "A costly possession that is useless or burdensome to maintain"},
            {"label": "C", "text": "An unexpected winner"},
            {"label": "D", "text": "A very easy job"},
        ],
        "answer": "B",
        "explanation": "A 'white elephant' is something very expensive to keep yet of little practical use. ('Dark horse' = unexpected winner; 'piece of cake' = easy job.)",
    },
    {
        "topic": "Idiom & Phrase",
        "leafId": "P02.T02.S01",
        "stem": "Choose the best meaning of the idiom 'to nip in the bud':",
        "options": [
            {"label": "A", "text": "To encourage growth"},
            {"label": "B", "text": "To stop a problem at its very beginning"},
            {"label": "C", "text": "To speak indirectly"},
            {"label": "D", "text": "To accept defeat"},
        ],
        "answer": "B",
        "explanation": "'Nip in the bud' means halting an issue or bad habit at an early stage before it spreads.",
    },
    {
        "topic": "Idiom & Phrase",
        "leafId": "P02.T02.S01",
        "stem": "What is the meaning of 'to read between the lines'?",
        "options": [
            {"label": "A", "text": "To read aloud slowly"},
            {"label": "B", "text": "To skip difficult paragraphs"},
            {"label": "C", "text": "To understand the hidden or implied meaning"},
            {"label": "D", "text": "To write officially on paper"},
        ],
        "answer": "C",
        "explanation": "'Read between the lines' means grasping a subtle or unstated meaning; 'in black and white' means written officially.",
    },
    {
        "topic": "Idiom & Phrase",
        "leafId": "P02.T02.S01",
        "stem": "The phrase 'a bolt from the blue' refers to:",
        "options": [
            {"label": "A", "text": "A sudden, completely unexpected shock or event"},
            {"label": "B", "text": "Heavy monsoon rainfall"},
            {"label": "C", "text": "A long-planned victory"},
            {"label": "D", "text": "Excessive official paperwork"},
        ],
        "answer": "A",
        "explanation": "'A bolt from the blue' means an unexpected shock (like lightning from a clear blue sky); 'red tape' = bureaucratic delay.",
    },
    {
        "topic": "One-Word Substitution",
        "leafId": "P02.T02.S02",
        "stem": "A single universal remedy believed to cure all diseases or solve all problems is called a:",
        "options": [
            {"label": "A", "text": "Placebo"},
            {"label": "B", "text": "Panacea"},
            {"label": "C", "text": "Pathogen"},
            {"label": "D", "text": "Paradox"},
        ],
        "answer": "B",
        "explanation": "'Panacea' denotes a cure-all or universal remedy.",
    },
    {
        "topic": "One-Word Substitution",
        "leafId": "P02.T02.S02",
        "stem": "A place where bees are kept for honey production is called an _____, whereas a large enclosure for birds is an _____.",
        "options": [
            {"label": "A", "text": "Aviary; Apiary"},
            {"label": "B", "text": "Apiary; Aviary"},
            {"label": "C", "text": "Orchard; Archive"},
            {"label": "D", "text": "Hangar; Mint"},
        ],
        "answer": "B",
        "explanation": "'Apiary' (from Latin Apis = bee) is for bees; 'Aviary' (from Aves = bird) is for birds.",
    },
    {
        "topic": "One-Word Substitution",
        "leafId": "P02.T02.S02",
        "stem": "A speech delivered without any previous preparation is called:",
        "options": [
            {"label": "A", "text": "Soliloquy"},
            {"label": "B", "text": "Verbatim"},
            {"label": "C", "text": "Extempore"},
            {"label": "D", "text": "Epitaph"},
        ],
        "answer": "C",
        "explanation": "'Extempore' (or 'impromptu') means spoken without prior preparation; 'soliloquy' = speaking aloud alone; 'verbatim' = word for word.",
    },
    {
        "topic": "One-Word Substitution",
        "leafId": "P02.T02.S02",
        "stem": "A person who can use both left and right hands with equal skill is:",
        "options": [
            {"label": "A", "text": "Ambiguous"},
            {"label": "B", "text": "Ambidextrous"},
            {"label": "C", "text": "Altruist"},
            {"label": "D", "text": "Polyglot"},
        ],
        "answer": "B",
        "explanation": "'Ambidextrous' combines 'ambi' (both) + 'dexter' (right/skilful).",
    },
    {
        "topic": "Synonym",
        "leafId": "P02.T02.S03",
        "stem": "Choose the closest SYNONYM of 'MITIGATE':",
        "options": [
            {"label": "A", "text": "Aggravate"},
            {"label": "B", "text": "Alleviate"},
            {"label": "C", "text": "Provoke"},
            {"label": "D", "text": "Complicate"},
        ],
        "answer": "B",
        "explanation": "'Mitigate' means to make less severe or painful — closest to 'alleviate' (antonym: 'aggravate').",
    },
    {
        "topic": "Antonym",
        "leafId": "P02.T02.S03",
        "stem": "Choose the exact ANTONYM of 'FRUGAL':",
        "options": [
            {"label": "A", "text": "Thrifty"},
            {"label": "B", "text": "Economical"},
            {"label": "C", "text": "Extravagant"},
            {"label": "D", "text": "Prudent"},
        ],
        "answer": "C",
        "explanation": "'Frugal' means careful and economical with money/resources; its opposite is 'extravagant' (wasteful/lavish).",
    },
    {
        "topic": "Synonym",
        "leafId": "P02.T02.S03",
        "stem": "Choose the closest SYNONYM of 'METICULOUS':",
        "options": [
            {"label": "A", "text": "Sloppy"},
            {"label": "B", "text": "Painstaking"},
            {"label": "C", "text": "Hasty"},
            {"label": "D", "text": "Obscure"},
        ],
        "answer": "B",
        "explanation": "'Meticulous' means extremely thorough and attentive to tiny details — synonymous with 'painstaking'.",
    },
    {
        "topic": "Spelling Correction",
        "leafId": "P02.T02.S04",
        "stem": "Identify the CORRECTLY spelled word:",
        "options": [
            {"label": "A", "text": "Accomodation"},
            {"label": "B", "text": "Acommodation"},
            {"label": "C", "text": "Accommodation"},
            {"label": "D", "text": "Accommadation"},
        ],
        "answer": "C",
        "explanation": "'Accommodation' has TWO c's and TWO m's (ac-com-mo-da-tion).",
    },
    {
        "topic": "Spelling Correction",
        "leafId": "P02.T02.S04",
        "stem": "Which of the following four words is MISSPELLED?",
        "options": [
            {"label": "A", "text": "Committee"},
            {"label": "B", "text": "Maintenance"},
            {"label": "C", "text": "Privilage"},
            {"label": "D", "text": "Separate"},
        ],
        "answer": "C",
        "explanation": "The correct spelling is 'Privilege' (no 'a' or 'd': pri-vi-lege).",
    },
    {
        "topic": "Sentence Arrangement (PQRS)",
        "leafId": "P02.T03.S01",
        "stem": "Arrange into a coherent paragraph:\nP. This technique cuts water loss by up to half.\nQ. Drip irrigation delivers water slowly right at the root zone.\nR. Consequently, farmers in arid regions achieve higher crop productivity.\nS. Unlike flood irrigation, it avoids heavy evaporation.",
        "options": [
            {"label": "A", "text": "Q-S-P-R"},
            {"label": "B", "text": "P-Q-R-S"},
            {"label": "C", "text": "R-Q-S-P"},
            {"label": "D", "text": "S-P-Q-R"},
        ],
        "answer": "A",
        "explanation": "Q introduces the subject ('Drip irrigation'); S contrasts it with flood irrigation; P uses 'This technique' to state its water saving; R concludes with 'Consequently'.",
    },
]


# =============================================================================
# CHAPTER 3 — QUANTITATIVE APTITUDE (P03) ZERO-TO-HERO COMPANIONS
# =============================================================================

EXTRA_P03_LEAVES: Dict[str, Dict[str, Any]] = {
    "P03.T00.S01": {
        "id": "P03.T00.S01",
        "title": "Math From Zero — BODMAS, Divisibility Rules, Squares/Cubes & Golden Percentage–Fraction Table",
        "hindi": "शून्य से गणित — BODMAS, विभाज्यता नियम, वर्ग-घन एवं प्रतिशत-भिन्न सारणी",
        "visual": False,
        "searchTerms": [
            "math from zero BODMAS divisibility rules",
            "squares 1 to 30 cubes 1 to 15",
            "percentage to fraction conversion table shortcut",
            "unit digit prime numbers",
            "गणित बुनियादी नियम विभाज्यता प्रतिशत भिन्न",
        ],
        "markdown": r"""
If you have not touched mathematics since school, **read this foundation lesson first** before solving any chapter exercises. Memorizing these four small tables alone doubles your Paper-I speed (remember: you have only **36 seconds per question** in Paper-I!).

#### 1. Order of Operations (VBODMAS) & Divisibility Tests
Always simplify in strict order: **V**inculum (bar) → **B**rackets `() → {} → []` → **O**f (multiply) → **D**ivision → **M**ultiplication → **A**ddition → **S**ubtraction.

| Divisor | Instant Mental Check | Quick Example |
|---|---|---|
| **2 / 5 / 10** | Last digit is even / `0 or 5` / `0` | $348$ (div by 2), $725$ (div by 5) |
| **3 / 9** | **Sum of all digits** is divisible by 3 / 9 | $729 \rightarrow 7+2+9=18$ (div by both 3 & 9!) |
| **4 / 8** | Last **2 digits** div by 4 / Last **3 digits** div by 8 | $5,316$ (16 div by 4) |
| **6** | Divisible by **both 2 and 3** | $432$ (even & sum $=9$) |
| **11** | Difference between **(sum of odd-place digits)** and **(sum of even-place digits)** is `0` or multiple of `11` | $1331 \rightarrow (1+3)-(3+1)=0$ ✓ |

#### 2. Golden Percentage ↔ Fraction Speed Table (Saves 20 Seconds Per Problem!)
Never multiply by $\frac{12.5}{100}$ or $\frac{16.67}{100}$ in the exam—swap straight to the exact fraction:

| Fraction | % Value | Fraction | % Value | Fraction | % Value |
|---|---|---|---|---|---|
| $1/2$ | **50%** | $1/7$ | **$14\frac{2}{7}\%$ (14.28%)** | $1/12$ | **$8\frac{1}{3}\%$ (8.33%)** |
| $1/3$ | **$33\frac{1}{3}\%$ (33.33%)** | $1/8$ | **12.5%** | $1/15$ | **$6\frac{2}{3}\%$ (6.67%)** |
| $2/3$ | **$66\frac{2}{3}\%$ (66.67%)** | $3/8$ | **37.5%** | $1/16$ | **6.25%** |
| $1/4$ | **25%** | $5/8$ | **62.5%** | $1/20$ | **5%** |
| $3/4$ | **75%** | $1/9$ | **$11\frac{1}{9}\%$ (11.11%)** | $1/25$ | **4%** |
| $1/5$ | **20%** | $1/10$ | **10%** | $1/40$ | **2.5%** |
| $1/6$ | **$16\frac{2}{3}\%$ (16.67%)** | $1/11$ | **$9\frac{1}{11}\%$ (9.09%)** | $1/50$ | **2%** |

#### 3. Must-Know Squares (1–30), Cubes (1–15) & Prime Numbers
- **Squares (11–30):** $11^2=121,\ 12^2=144,\ 13^2=169,\ 14^2=196,\ 15^2=225,\ 16^2=256,\ 17^2=289,\ 18^2=324,\ 19^2=361,\ 20^2=400,\ 21^2=441,\ 22^2=484,\ 23^2=529,\ 24^2=576,\ 25^2=625,\ 26^2=676,\ 27^2=729,\ 28^2=784,\ 29^2=841,\ 30^2=900$.
- **Cubes (1–12):** $1^3=1,\ 2^3=8,\ 3^3=27,\ 4^3=64,\ 5^3=125,\ 6^3=216,\ 7^3=343,\ 8^3=512,\ 9^3=729,\ 10^3=1000,\ 11^3=1331,\ 12^3=1728$.
- **Prime Numbers (1–50):** $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47$ (**15 primes** up to 50; **25 primes** up to 100). **2** is the ONLY even prime; **1 is NEITHER prime nor composite!**
""",
    },

    "P03.T00.S02": {
        "id": "P03.T00.S02",
        "title": "Arithmetic Word-Problem Shortcuts — Percentage, Profit/Loss, CI–SI, Alligation, Trains & Time–Work",
        "hindi": "अंकगणित त्वरित सूत्र — प्रतिशत, लाभ-हानि, ब्याज, मिश्रण, ट्रेन एवं समय-कार्य",
        "visual": False,
        "searchTerms": [
            "arithmetic shortcuts quantitative aptitude",
            "successive percentage change CI SI difference 2 years 3 years",
            "boats streams trains relative speed pipes cisterns LCM method",
            "अंकगणित ट्रिक्स सूत्र",
        ],
        "markdown": r"""
Every major Paper-I arithmetic word problem reduces to **one clean mental model**—zero long algebra required!

| Topic | Exam-Ready Shortcut Formula | Instant Worked Check |
|---|---|---|
| **Successive % Change** ($a\%$ then $b\%$) | $\text{Net }\% = a + b + \frac{ab}{100}$ | $+20\%$ then $-20\%$: $20-20-\frac{400}{100}=-4\%$ (always a loss of $\frac{x^2}{100}\%$!) |
| **A is $x\%$ more than B → B is how much % less?** | $\frac{x}{100+x}\times 100$ | A is $25\%$ more → B is $\frac{25}{125}\times 100 = 20\%$ less. |
| **Profit/Loss & Marked Price** | $\text{Profit}\% = \frac{SP-CP}{CP}\times 100$; $\text{Discount}\% = \frac{MP-SP}{MP}\times 100$ | Always compute Profit/Loss on **CP**, and Discount on **MP**! |
| **2-Year CI − SI Difference** | $\text{CI} - \text{SI} = P\left(\frac{r}{100}\right)^2$ | $P=₹10{,}000,\ r=10\% \Rightarrow 10{,}000\times 0.01 = ₹100$. |
| **3-Year CI − SI Difference** | $\text{CI} - \text{SI} = P\left(\frac{r}{100}\right)^2\left(3+\frac{r}{100}\right)$ | Instant 1-line check without cubing! |
| **Rule of Alligation (Mixture)** | $\frac{\text{Qty of Cheaper}}{\text{Qty of Dearer}} = \frac{d - m}{m - c}$ | Mix ₹40/kg & ₹60/kg rice for ₹48/kg → ratio $(60-48):(48-40) = 12:8 = 3:2$. |
| **Speed Conversion** | $\text{km/h} \xrightarrow{\times \frac{5}{18}} \text{m/s}$; $\text{m/s} \xrightarrow{\times \frac{18}{5}} \text{km/h}$ | $72\text{ km/h} = 72\times\frac{5}{18} = 20\text{ m/s}$. |
| **Average Speed (Equal Distances)** | $v_{\text{avg}} = \frac{2xy}{x+y}$ (Harmonic Mean!) | Go at 40 km/h, return at 60 km/h → $\frac{2\times 40\times 60}{100} = 48\text{ km/h}$ (NOT 50!). |
| **Relative Speed (Trains)** | Same direction: $|v_1 - v_2|$; Opposite direction: $v_1 + v_2$ | Crossing a pole = train's own length $L$; crossing a platform = $L_{\text{train}}+L_{\text{platform}}$. |
| **Boats & Streams** | Downstream $D = u+v$; Upstream $U = u-v$ | Boat in still water $u = \frac{D+U}{2}$; Stream speed $v = \frac{D-U}{2}$. |
| **Time & Work (LCM Method!)** | Take $\text{Total Work} = \text{LCM of days}$; $\text{Efficiency} = \frac{\text{Work}}{\text{Days}}$ | A takes 12d, B takes 15d → Work $=60$; rates $5+4=9$/day → together $\frac{60}{9}=6\frac{2}{3}$ days! |
| **Man–Days–Hours Chain Rule** | $\frac{M_1 D_1 H_1}{W_1} = \frac{M_2 D_2 H_2}{W_2}$ | Works for any workforce/harvest-rate scaling problem! |
""",
    },

    "P03.T00.S03": {
        "id": "P03.T00.S03",
        "title": "Geometry, Mensuration & Trigonometry One-Glance Formula Vault",
        "hindi": "ज्यामिति, क्षेत्रमिति एवं त्रिकोणमिति — एक-नज़र सूत्र सारणी",
        "visual": False,
        "searchTerms": [
            "trigonometry standard angle table 0 30 45 60 90",
            "Pythagorean triplets heights and distances shortcut",
            "mensuration 3D cylinder cone sphere hemisphere prism pyramid",
            "त्रिकोणमिति क्षेत्रमिति सूत्र",
        ],
        "markdown": r"""
#### 1. Standard Trigonometric Values & Heights–Distances Ratio Shortcut

| Ratio | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ |
|---|---|---|---|---|---|
| $\sin\theta$ | $0$ | $1/2$ | $1/\sqrt{2}$ | $\sqrt{3}/2$ | $1$ |
| $\cos\theta$ | $1$ | $\sqrt{3}/2$ | $1/\sqrt{2}$ | $1/2$ | $0$ |
| $\tan\theta$ | $0$ | $1/\sqrt{3}$ | $1$ | $\sqrt{3}$ | Undefined |

- **3 Core Identities:** $\sin^2\theta + \cos^2\theta = 1$; $1 + \tan^2\theta = \sec^2\theta$; $1 + \cot^2\theta = \csc^2\theta$.
- **Heights & Distances Instant Triangle Ratios:**
  - $30^\circ\text{–}60^\circ\text{–}90^\circ$ triangle sides opposite these angles are ALWAYS in ratio **$1 : \sqrt{3} : 2$**!
  - $45^\circ\text{–}45^\circ\text{–}90^\circ$ triangle sides are ALWAYS in ratio **$1 : 1 : \sqrt{2}$**!
- **Top 6 Pythagorean Triplets (Memorize!):** $(3,4,5)$, $(5,12,13)$, $(8,15,17)$, $(7,24,25)$, $(9,40,41)$, $(20,21,29)$.

#### 2. 3D Mensuration Master Comparison Table

| Solid | Curved / Lateral Surface Area | Total Surface Area (TSA) | Volume ($V$) |
|---|---|---|---|
| **Cuboid** ($l,b,h$) | $2h(l+b)$ | $2(lb+bh+hl)$ | $lbh$ |
| **Cube** (side $a$) | $4a^2$ | $6a^2$ | $a^3$ (Diagonal $= a\sqrt{3}$) |
| **Cylinder** ($r,h$) | $2\pi rh$ | $2\pi r(h+r)$ | $\pi r^2 h$ |
| **Cone** ($r,h,l=\sqrt{r^2+h^2}$) | $\pi r l$ | $\pi r(l+r)$ | $\frac{1}{3}\pi r^2 h$ |
| **Sphere** ($r$) | $4\pi r^2$ | $4\pi r^2$ | $\frac{4}{3}\pi r^3$ |
| **Solid Hemisphere** ($r$) | $2\pi r^2$ | **$3\pi r^2$** *(includes flat circular base!)* | $\frac{2}{3}\pi r^3$ |
| **Right Prism / Pyramid** | Perimeter $\times h$ / $\frac{1}{2}\text{Perim}\times l$ | $\text{LSA} + 2\text{Base}$ / $\text{LSA} + \text{Base}$ | $\text{Base Area}\times h$ / $\frac{1}{3}\text{Base Area}\times h$ |
""",
    },
}

EXTRA_P03_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Speed math — divisibility by 11",
        "leafId": "P03.T00.S01",
        "stem": "Which digit should replace `*` in the number `48*37` so that it is completely divisible by 11?",
        "options": [
            {"label": "A", "text": "0"},
            {"label": "B", "text": "2"},
            {"label": "C", "text": "5"},
            {"label": "D", "text": "9"},
        ],
        "answer": "A",
        "explanation": "Odd-place sum = 4 + * + 7 = 11 + *; Even-place sum = 8 + 3 = 11. Difference = (11 + *) − 11 = *. For divisibility by 11, * = 0.",
    },
    {
        "topic": "Arithmetic shortcut — average speed",
        "leafId": "P03.T00.S02",
        "stem": "A technician drives to a field station at 40 km/h and returns along the exact same route at 60 km/h. What is the average speed for the entire round trip?",
        "options": [
            {"label": "A", "text": "50 km/h"},
            {"label": "B", "text": "48 km/h"},
            {"label": "C", "text": "45 km/h"},
            {"label": "D", "text": "52 km/h"},
        ],
        "answer": "B",
        "explanation": "For equal distances, average speed = 2xy / (x + y) = (2 × 40 × 60) / (40 + 60) = 4800 / 100 = 48 km/h (NOT the plain mean 50).",
    },
    {
        "topic": "Arithmetic shortcut — 2-year CI minus SI",
        "leafId": "P03.T00.S02",
        "stem": "What is the difference between Compound Interest and Simple Interest on ₹12,500 at 8% per annum for 2 years?",
        "options": [
            {"label": "A", "text": "₹64"},
            {"label": "B", "text": "₹80"},
            {"label": "C", "text": "₹100"},
            {"label": "D", "text": "₹125"},
        ],
        "answer": "B",
        "explanation": "2-year difference = P(r/100)² = 12,500 × (8/100)² = 12,500 × 64 / 10,000 = ₹80.",
    },
    {
        "topic": "Mensuration trap — solid hemisphere TSA",
        "leafId": "P03.T00.S03",
        "stem": "What is the TOTAL surface area of a solid hemisphere of radius 7 cm (take π = 22/7)?",
        "options": [
            {"label": "A", "text": "308 cm²"},
            {"label": "B", "text": "462 cm²"},
            {"label": "C", "text": "616 cm²"},
            {"label": "D", "text": "154 cm²"},
        ],
        "answer": "B",
        "explanation": "Solid hemisphere TSA = 3πr² = 3 × (22/7) × 7 × 7 = 462 cm². (308 cm² is only the curved area 2πr².)",
    },
]


# =============================================================================
# CHAPTER 4 — GENERAL AGRICULTURE (P04) ZERO-TO-TOPPER SYNTHESIS LEAVES
# =============================================================================

EXTRA_P04_LEAVES: Dict[str, Dict[str, Any]] = {
    "P04.T00.S01": {
        "id": "P04.T00.S01",
        "title": "Agriculture From Zero — Branches, Pioneers (Fathers), Crop Families & Core Terminology",
        "hindi": "शून्य से कृषि विज्ञान — शाखाएँ, जनक, फसल कुल एवं आधारभूत शब्दावली",
        "visual": False,
        "searchTerms": [
            "agriculture from zero branches agronomy pomology olericulture apiculture",
            "fathers of agricultural sciences Swaminathan Borlaug Kurien Jethro Tull Mendel Dokuchaev",
            "crop botanical families Poaceae Fabaceae Solanaceae Brassicaceae Malvaceae",
            "कृषि विज्ञान शाखाएँ जनक फसल कुल",
        ],
        "markdown": r"""
If you are revising **General Agriculture** from scratch, this orientation sheet connects **every major branch, founder, botanical family, and fundamental principle** across Paper-I (`P04`) and all 20 Paper-II Mains units.

#### 1. Major Branches of Agriculture & Allied Sciences (कृषि की प्रमुख शाखाएँ)

| Branch | Focus Area | Root Hint |
|---|---|---|
| **Agronomy (सस्य विज्ञान)** | Principles & practices of **field crop production & soil management** | *Agros* (field) + *Nomos* (manage) |
| **Pedology vs Edaphology** | **Pedology** = soil origin/classification; **Edaphology** = soil in relation to **plant growth** | Remember: *Eda = Edible/Crop!* |
| **Pomology / Olericulture / Floriculture** | **Fruits** / **Vegetables** / **Flowers & ornamentals** | *Pome* (fruit), *Oleris* (pot-herb) |
| **Silviculture / Agroforestry** | Growing & managing **forest trees** / integrating **trees + crops/livestock** | *Silva* = forest |
| **Apiculture / Sericulture / Lac Culture** | **Honeybee** keeping / **Silkworm** rearing / **Lac insect** (*Kerria lacca*) | *Apis* = bee |
| **Pisciculture / Aquaculture / Vermiculture** | **Fish** farming / Aquatic organisms / **Earthworm** composting | *Pisces* = fish; *Vermis* = worm |
| **Entomology / Plant Pathology / Nematology** | **Insects** / **Plant diseases** (fungi, bacteria, viruses) / **Nematodes** | Core of Plant Protection |

#### 2. Pioneers ("Fathers") of Agricultural & Biological Sciences

| Title | Scientist | Milestone Contribution |
|---|---|---|
| **Father of Agronomy** | Pietro de' Crescenzi | Early systematic treatise on field crops |
| **Father of Tillage & Zero-Tillage** | **Jethro Tull** (Tillage & Seed Drill) / **Glubler B. Triplet** (Zero Tillage) | Invented horse-drawn seed drill; coined the word *"Weed"* |
| **Father of Soil Science / Pedology** | **V.V. Dokuchaev** | Showed soil is a natural body formed by climate, organisms, relief, parent rock & time |
| **Father of Agricultural Chemistry** | **Justus von Liebig** | **Law of the Minimum** (yield is limited by the scarcest essential nutrient) |
| **Father of Genetics / Modern Genetics** | **Gregor Johann Mendel** / **T.H. Morgan** | Laws of Inheritance (garden pea *Pisum sativum*) |
| **Father of World Green Revolution** | **Dr. Norman E. Borlaug** | Semi-dwarf high-yielding wheat (*Norin 10* gene), 1970 Nobel Peace Prize |
| **Father of Indian Green Revolution** | **Dr. M.S. Swaminathan** | Spearheaded HYV wheat/rice & food self-sufficiency in India (Bharat Ratna 2024) |
| **Father of White Revolution (India)** | **Dr. Verghese Kurien** | Operation Flood, NDDB, Amul dairy cooperative model |
| **Father of Plant Pathology (India)** | **E.J. Butler** | Pioneer of Indian mycology & crop disease research at Pusa |
| **Father of Hybrid Rice** | **Yuan Longping** | Developed cytoplasmic male sterility (CMS) hybrid rice |
| **Father of Golden Rice** | **Ingo Potrykus** | Beta-carotene (pro-Vitamin A) enriched transgenic rice |

#### 3. Major Botanical Families of Indian Crops (Instant Exam Recall!)

| Botanical Family | Major Indian Crops | Key Exam Feature |
|---|---|---|
| **Poaceae / Gramineae** (Grass family) | **Rice, Wheat, Maize, Sorghum, Bajra, Barley, Oats, Sugarcane, Bamboo** | Fibrous roots, parallel leaf venation, **caryopsis** grain; world's staple cereals! |
| **Fabaceae / Leguminosae** (Pulse family) | **Chickpea (Gram), Pigeonpea (Arhar), Greengram, Blackgram, Pea, Soybean, Groundnut, Berseem, Lucerne** | **Root nodules with *Rhizobium*** fix atmospheric $\text{N}_2$; protein-rich seeds! |
| **Brassicaceae / Cruciferae** | **Mustard, Rapeseed, Cabbage, Cauliflower, Radish, Turnip, Knol-khol** | Characteristic pungent **glucosinolates**; 4 cross-shaped petals. |
| **Solanaceae** (Nightshade family) | **Potato, Tomato, Brinjal (Eggplant), Chilli, Tobacco** | Rich in alkaloids; major vegetable group. |
| **Malvaceae** | **Cotton, Okra (Bhindi), Mesta, Hibiscus** | Fibre & mucilaginous fruit crops. |
| **Cucurbitaceae** | **Cucumber, Watermelon, Muskmelon, Bottle/Bitter/Ridge gourd, Pumpkin** | Trailing vines with tendrils; **pepo** fruit; mostly Zaid/summer crops! |
| **Asteraceae / Compositae** | **Sunflower, Safflower, Marigold, Chrysanthemum** | Capitulum (head) inflorescence. |
| **Rutaceae / Anacardiaceae / Musaceae** | **Citrus** (Rutaceae) · **Mango & Cashew** (Anacardiaceae) · **Banana** (Musaceae) | Top Indian fruit families. |
""",
    },

    "P04.T00.S02": {
        "id": "P04.T00.S02",
        "title": "Topper's Master Crop & Nutrient Disorder Quick-Reference Atlas",
        "hindi": "प्रमुख फसलों एवं पोषक तत्व विकारों की त्वरित संदर्भ सारणी",
        "visual": False,
        "searchTerms": [
            "crop critical irrigation stages wheat CRI rice panicle initiation",
            "physiological nutrient disorders Khaira rice zinc whiptail cauliflower molybdenum",
            "blossom end rot tomato calcium dieback citrus copper hollow heart",
            "फसल सिंचाई क्रांतिक अवस्था पोषक तत्व विकार",
        ],
        "markdown": r"""
#### 1. Critical Stages of Irrigation & Key Agronomic Benchmarks (Guaranteed Questions!)

| Crop | Most Critical Stage(s) for Irrigation | Key Exam Fact / Test Weight / Origin |
|---|---|---|
| **Wheat (*Triticum aestivum*)** | **CRI — Crown Root Initiation (20–25 DAS)** *(MOST critical!)* → Tillering → Jointing → Flowering → Milking | Origin: SW Asia; **Dwarfing gene: *Norin 10***; 1000-grain wt ~40 g; Phalaris minor is mimic weed! |
| **Rice (*Oryza sativa*)** | **Active Tillering → Panicle Initiation (PI) → Booting / Flowering** | Origin: Indo-Burma; **Dwarfing gene: *Dee-Geo-Woo-Gen (DGWG)***; puddling reduces percolation; SRI = System of Rice Intensification. |
| **Maize (*Zea mays*)** | **Tasseling & Silking** *(MOST critical!)* | "Queen of Cereals"; **C₄ plant**; monoecious (male tassel on top, female silk below). |
| **Sorghum / Pearl Millet** | **Booting / Flowering & Grain Filling** | C₄ dryland millets; Sorghum contains **HCN (Dhurrin)** at young/drought-stressed stage (toxic to cattle!). |
| **Chickpea / Pulses** | **Pre-flowering & Pod Development** | Chickpea sour leaf taste = **Malic acid (~90%) + Oxalic acid**. |
| **Groundnut (*Arachis hypogaea*)** | **Pegging & Pod Formation** | Needs loose sandy loam for pegs to penetrate soil + **Gypsum ($\text{CaSO}_4$)** at pegging to prevent empty pods (*pops*)! |
| **Cotton (*Gossypium* spp.)** | **Square Formation → Flowering & Boll Development** | "White Gold"; Ginning % = $\frac{\text{Lint wt}}{\text{Seed cotton wt}}\times 100$ (~30–35%); *Bt* cotton uses *Bacillus thuringiensis* (`Cry1Ac`) against bollworm! |
| **Sugarcane (*Saccharum officinarum*)** | **Formative Phase (60–130 DAP)** & Grand Growth | Propagated via 3-bud stem **setts**; maturity tested by **Hand Refractometer Brix ($18\text{–}20\%$)**; **Ratooning** = growing regrowth crop. |
| **Potato (*Solanum tuberosum*)** | **Stolon Formation & Tuber Bulking** | Modified underground stem (**tuber**); **TPS** = True Potato Seed; greening caused by toxic **Solanine** on light exposure. |

#### 2. Physiological & Nutrient-Deficiency Disorders Master Table (Most Repeated ICAR Topic!)

| Crop Disorder | Causal Deficiency / Factor | Easy Memory Hook |
|---|---|---|
| **Khaira disease of Rice** | **Zinc (Zn)** deficiency | Discovered by **Y.L. Nene** at Pantnagar; treated with $\text{ZnSO}_4$ spray! |
| **Akiochi of Rice** | **Hydrogen sulphide ($\text{H}_2\text{S}$)** toxicity in poorly drained flooded soils | Root rot & blackening |
| **White Bud of Maize** | **Zinc (Zn)** deficiency | Bleached white emerging leaves |
| **Whiptail of Cauliflower** | **Molybdenum (Mo)** deficiency | Narrow whip-like leaf midribs (acidic soils!) |
| **Browning / Hollow Stem of Cauliflower** | **Boron (B)** deficiency | Hollow/brown curd |
| **Buttoning of Cauliflower** | **Nitrogen (N)** deficiency / planting over-aged seedlings | Tiny button-sized curds |
| **Blossom End Rot (BER) of Tomato** | **Calcium (Ca)** deficiency + irregular watering | Dark sunken patch at bottom of fruit |
| **Fruit Cracking (Tomato / Pomegranate / Litchi)** | **Boron (B)** deficiency + sudden moisture fluctuation | Skin splits during rapid expansion |
| **Die-back & Exanthema of Citrus** | **Copper (Cu)** deficiency | Twigs die from tip backward |
| **Little Leaf of Citrus / Brinjal** | **Zinc (Zn)** in Citrus; **Phytoplasma** (transmitted by leafhopper) in Brinjal! | Watch the crop! |
| **Black Tip of Mango** | **Brick-kiln gases ($\text{SO}_2, \text{CO}, \text{C}_2\text{H}_4$)** & Boron deficiency | Distal fruit tip turns black & hard |
| **Spongy Tissue of Mango (Alphonso)** | **Convective heat** rising from soil during ripening | Major export constraint in Alphonso! |
| **Internal Necrosis of Aonla / Hen & Chicken of Grape** | **Boron (B)** deficiency | Irregular berry sizes in grape |
| **Marsh Spot of Pea / Grey Speck of Oat** | **Manganese (Mn)** deficiency | Brown spot inside pea cotyledon |
| **Black Heart of Potato** | **Oxygen ($\text{O}_2$) deficiency** in poorly ventilated hot storage | Dark central cavity inside tuber |
| **Heart Rot of Sugarbeet** | **Boron (B)** deficiency | Growing point decays |
""",
    },

    "P04.T00.S03": {
        "id": "P04.T00.S03",
        "title": "Livestock Breeds, Poultry, Apiculture, Fisheries & Major ICAR Institutes Quick-Chart",
        "hindi": "पशुधन नस्लें, कुक्कुट, मधुमक्खी, मत्स्य पालन एवं प्रमुख भाकृअनुप संस्थान",
        "visual": False,
        "searchTerms": [
            "cattle breeds Sahiwal Gir Red Sindhi Murrah buffalo Bhadawari",
            "goat sheep breeds Jamunapari Barbari Pashmina poultry White Leghorn",
            "honeybee species Apis mellifera cerana dorsata composite fish culture",
            "ICAR institutes headquarters IARI IVRI NDRI NRRI CPRI CSSRI CRIDA",
            "पशुधन नस्लें मुर्गी पालन भाकृअनुप संस्थान",
        ],
        "markdown": r"""
#### 1. High-Yield Indian Livestock, Poultry, Bee & Fish Reference

| Species | Categories & Top Exam Breeds / Facts |
|---|---|
| **Indigenous Dairy Cattle** | **Sahiwal** (highest milk yield among Indian breeds; sweet milk), **Gir** (Gujarat), **Red Sindhi**, **Deoni**. |
| **Dual-Purpose Cattle** | **Tharparkar** (Rajasthan desert), **Haryana**, **Ongole** (AP), **Kankrej** (heaviest Indian breed; *sawai chal* gait!). |
| **Draught Cattle** | **Amritmahal, Hallikar** (Karnataka), **Kangayam** (TN), **Nagori** (fast trotters). |
| **Exotic Dairy Cattle** | **Holstein-Friesian (HF)** (Netherlands — highest milk volume, ~3.5% fat), **Jersey** (highest milk fat ~5% among exotic cows!), **Brown Swiss**, **Ayrshire**. |
| **Buffaloes** *(India = #1 milk producer globally!)* | **Murrah** (Haryana — jet-black, tightly curled horns, **highest milk yield**), **Bhadawari** (UP/MP — copper-coloured, **highest milk fat 12–14%!**), **Mehsana**, **Surti** (sickle-shaped horns), **Jaffarabadi** (heaviest), **Nili-Ravi**, **Toda**. |
| **Goats ("Poor Man's Cow")** | **Jamunapari** (tallest dual-purpose, UP), **Barbari** (urban stall-fed dairy), **Beetal**, **Black Bengal** (prolific twins/triplets, finest skin), **Changthangi** (Ladakh — **Pashmina** wool!), **Saanen** (exotic "Milk Queen"). |
| **Sheep** | **Nellore** (tallest Indian mutton breed), **Marwari**, **Chokla** (carpet wool), **Merino** (Spain/Australia — finest apparel wool!). |
| **Poultry** | **White Leghorn** (Mediterranean — #1 egg layer, ~280+ eggs/yr!), **Rhode Island Red (RIR)** (dual purpose), **Cornish / Plymouth Rock** (broiler/meat), **Kadaknath** (MP — GI-tagged black meat, high iron!), **Aseel** (game bird). |
| **Honeybees (Apiculture)** | **4 Major Species:** ***Apis dorsata*** (Giant Rock bee — wild, highest honey per hive, cannot be hived), ***Apis cerana indica*** (Indian hive bee), ***Apis mellifera*** (European/Italian bee — **best for commercial beekeeping!**), ***Apis florea*** (Little bee). **Royal jelly** feeds the Queen! |
| **Composite Fish Culture** | 6 compatible carp species sharing **3 pond zones** with zero food competition: **Surface feeders** (*Catla*, *Silver carp*), **Column/Mid feeders** (*Rohu*), **Bottom feeders** (*Mrigal*, *Common carp*), **Macro-vegetation feeder** (*Grass carp*). |

#### 2. Essential ICAR National Institutes & Headquarters Master Chart

| Institute Acronym & Name | Headquarters | Primary Mandate |
|---|---|---|
| **ICAR** (Est. 16 July 1929) & **IARI** ("Pusa Institute") | **New Delhi** | Apex agricultural research council & premier crop institute |
| **ICAR-IVRI** (Indian Veterinary Research Institute) | **Izatnagar, Bareilly (UP)** | Animal health, vaccines & veterinary science |
| **ICAR-NDRI** (National Dairy Research Institute) | **Karnal, Haryana** | Dairy production, cloning & milk processing |
| **ICAR-CSSRI** (Central Soil Salinity Research Institute) | **Karnal, Haryana** | Saline & alkali (sodic) soil reclamation |
| **ICAR-NRRI** (National Rice Research Institute) | **Cuttack, Odisha** | Rice improvement & submerged-soil agronomy |
| **ICAR-IIWBR** (Indian Inst. of Wheat & Barley Research) | **Karnal, Haryana** | Wheat & barley breeding |
| **ICAR-CPRI** (Central Potato Research Institute) | **Shimla, Himachal Pradesh** | Potato varieties & seed plot technique |
| **ICAR-CRIDA** (Central Research Inst. for Dryland Agri.) | **Hyderabad, Telangana** | Rainfed/dryland farming & contingency planning |
| **ICAR-NAARM** (Nat. Academy of Agri. Research Mgmt.) | **Hyderabad, Telangana** | Agricultural research leadership & capacity building |
| **ICAR-IISS** & **ICAR-CIAE** | **Bhopal, Madhya Pradesh** | Soil Science (**IISS**) & Agricultural Engineering (**CIAE**) |
| **ICAR-NBSS&LUP** & **ICAR-CICR** | **Nagpur, Maharashtra** | Soil Survey & Land Use Planning; Cotton Research (**CICR**) |
| **ICAR-IISR** (Sugarcane) & **ICAR-SBI** (Sugarcane Breeding) | **Lucknow (UP)** & **Coimbatore (TN)** | Sugarcane agronomy (Lucknow) & **Co-series breeding** (Coimbatore!) |
| **ICAR-CIPHET** (Post-Harvest Engg. & Tech.) | **Ludhiana, Punjab** | Post-harvest processing, storage & value addition |
| **ICAR-DWR** (Directorate of Weed Research) | **Jabalpur, Madhya Pradesh** | Weed management & biocontrol |
| **ICAR-IIHR** (Indian Inst. of Horticultural Research) | **Bengaluru, Karnataka** | Fruits, vegetables, flowers & protected cultivation |
| **ICAR-CAZRI** (Central Arid Zone Research Institute) | **Jodhpur, Rajasthan** | Arid desert agriculture & sand-dune stabilization |
| **ICAR-NBPGR** (Nat. Bureau of Plant Genetic Resources) | **New Delhi** | National Gene Bank, germplasm conservation & quarantine |
| **ICAR-CIFE** (Central Inst. of Fisheries Education) | **Mumbai, Maharashtra** | Premier deemed university for fisheries |
""",
    },
}

EXTRA_P04_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Agriculture foundations — crop families",
        "leafId": "P04.T00.S01",
        "stem": "Which crop belongs to the botanical family Fabaceae (Leguminosae) and fixes atmospheric nitrogen through Rhizobium root nodules?",
        "options": [
            {"label": "A", "text": "Mustard"},
            {"label": "B", "text": "Groundnut"},
            {"label": "C", "text": "Sunflower"},
            {"label": "D", "text": "Sesame"},
        ],
        "answer": "B",
        "explanation": "Groundnut (Arachis hypogaea) is a legume oilseed in Fabaceae. Mustard is Brassicaceae, Sunflower is Asteraceae, and Sesame is Pedaliaceae.",
    },
    {
        "topic": "Agronomy — critical irrigation stage",
        "leafId": "P04.T00.S02",
        "stem": "Which is the MOST critical stage for irrigation in irrigated wheat (typically 20–25 days after sowing)?",
        "options": [
            {"label": "A", "text": "Dough stage"},
            {"label": "B", "text": "Crown Root Initiation (CRI)"},
            {"label": "C", "text": "Ripening stage"},
            {"label": "D", "text": "Harvest maturity"},
        ],
        "answer": "B",
        "explanation": "Crown Root Initiation (CRI, 20–25 DAS) is the single most critical irrigation stage in wheat; missing it sharply cuts tillering and yield.",
    },
    {
        "topic": "Crop disorders — micronutrients",
        "leafId": "P04.T00.S02",
        "stem": "Match the crop physiological disorder correctly with its causal nutrient deficiency:",
        "options": [
            {"label": "A", "text": "Khaira of Rice — Boron; Whiptail of Cauliflower — Zinc"},
            {"label": "B", "text": "Khaira of Rice — Zinc; Whiptail of Cauliflower — Molybdenum"},
            {"label": "C", "text": "Blossom End Rot of Tomato — Nitrogen; Die-back of Citrus — Iron"},
            {"label": "D", "text": "White Bud of Maize — Potassium; Marsh Spot of Pea — Calcium"},
        ],
        "answer": "B",
        "explanation": "Khaira of rice (and White Bud of maize) are caused by Zinc deficiency; Whiptail of cauliflower is caused by Molybdenum deficiency; Blossom End Rot of tomato by Calcium; Die-back of citrus by Copper.",
    },
    {
        "topic": "Livestock — buffalo breeds",
        "leafId": "P04.T00.S03",
        "stem": "Which Indian buffalo breed is renowned for the HIGHEST milk fat percentage (12–14%), while Murrah is famous for highest milk yield?",
        "options": [
            {"label": "A", "text": "Surti"},
            {"label": "B", "text": "Bhadawari"},
            {"label": "C", "text": "Mehsana"},
            {"label": "D", "text": "Jaffarabadi"},
        ],
        "answer": "B",
        "explanation": "Bhadawari (copper-coloured coat, UP/MP) has the highest milk fat content (12–14%); Murrah (Haryana) leads in total milk yield.",
    },
    {
        "topic": "Apiculture & Fisheries",
        "leafId": "P04.T00.S03",
        "stem": "In composite Indian carp culture, which fish is a SURFACE feeder while Rohu is a COLUMN (mid-water) feeder?",
        "options": [
            {"label": "A", "text": "Mrigal"},
            {"label": "B", "text": "Common carp"},
            {"label": "C", "text": "Catla"},
            {"label": "D", "text": "Grass carp"},
        ],
        "answer": "C",
        "explanation": "Catla and Silver carp are surface feeders; Rohu is a column feeder; Mrigal and Common carp are bottom feeders; Grass carp feeds on aquatic weeds.",
    },
    {
        "topic": "ICAR Institutes",
        "leafId": "P04.T00.S03",
        "stem": "Where is the ICAR-Sugarcane Breeding Institute (famous for developing 'Co' series cane varieties) located?",
        "options": [
            {"label": "A", "text": "Lucknow, Uttar Pradesh"},
            {"label": "B", "text": "Coimbatore, Tamil Nadu"},
            {"label": "C", "text": "Cuttack, Odisha"},
            {"label": "D", "text": "Shimla, Himachal Pradesh"},
        ],
        "answer": "B",
        "explanation": "ICAR-SBI (breeding 'Co' varieties because coastal tropical climate allows sugarcane flowering!) is in Coimbatore, TN; ICAR-IISR (sugarcane agronomy) is in Lucknow, UP.",
    },
]

# Merge SSC-Lite & Deep Accessible Modules for P02, P03 & P04
EXTRA_P02_LEAVES.update(SSC_P02_LEAVES)
EXTRA_P02_LEAVES.update(DEEP_P02_LEAVES)
EXTRA_P02_MCQS.extend(SSC_P02_MCQS)
EXTRA_P02_MCQS.extend(DEEP_PAPER1_MCQS["P02"])
EXTRA_P02_REVISION_ROWS.extend(SSC_P02_REVISION_ROWS)
EXTRA_P02_REVISION_ROWS.extend(DEEP_PAPER1_REVISION_ROWS["P02"])

EXTRA_P03_LEAVES.update(SSC_P03_LEAVES)
EXTRA_P03_LEAVES.update(DEEP_P03_LEAVES)
EXTRA_P03_MCQS.extend(SSC_P03_MCQS)
EXTRA_P03_MCQS.extend(DEEP_PAPER1_MCQS["P03"])
EXTRA_P03_REVISION_ROWS: List[Dict[str, str]] = (
    list(SSC_P03_REVISION_ROWS) + list(DEEP_PAPER1_REVISION_ROWS["P03"])
)

EXTRA_P04_LEAVES.update(DEEP_P04_LEAVES)
EXTRA_P04_MCQS.extend(DEEP_PAPER1_MCQS["P04"])
EXTRA_P04_REVISION_ROWS: List[Dict[str, str]] = list(DEEP_PAPER1_REVISION_ROWS["P04"])
