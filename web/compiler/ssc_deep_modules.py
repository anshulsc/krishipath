"""
SSC-Style In-Depth Paper-I Companion Modules (Accessible Level, Textbook Depth)
-------------------------------------------------------------------------------
Adds 5 high-scoring, deeply structured lessons modeled on Lucent GK, Neetu Singh /
S.P. Bakshi English, Rakesh Yadav Arithmetic/Advance Math, and Nem Raj Sunda Agri
— written cleanly from zero at an accessible, lower-than-SSC-CGL-Tier-2 level:

  - P01.T02.S01D : SSC History Master Vault — 25 Landmark Battles, Governor-Generals/Viceroys & Freedom Timeline
  - P02.T01.S01D : Complete Tenses, Articles (a/an/the), Pronouns (231 Rule) & Superfluous Error Traps
  - P03.T01.S13  : Complete SSC Arithmetic Solved Playbook — 18 Step-by-Step Exam Models
  - P03.T03.S07  : Easy Geometry, Mensuration & Trigonometry Solved Playbook (Beginner-Friendly)
  - P04.T00.S04  : Indian Agriculture Data Vault — Revolutions, Origins, Seed Rates, Critical Stages & Schemes
"""

from typing import Any, Dict, List

DEEP_P01_LEAVES: Dict[str, Dict[str, Any]] = {
    "P01.T02.S01D": {
        "id": "P01.T02.S01D",
        "title": "SSC History Master Vault — 25 Landmark Battles, Governor-Generals/Viceroys & Freedom Movement Timeline",
        "hindi": "इतिहास मास्टर सारणी — प्रमुख 25 युद्ध, गवर्नर-जनरल/वायसराय एवं स्वतंत्रता आंदोलन कालक्रम",
        "visual": False,
        "searchTerms": [
            "important battles in Indian history Panipat Tarain Plassey Buxar Khanwa Talikota",
            "Governor Generals and Viceroys of India Bentinck Dalhousie Ripon Curzon Canning Mountbatten",
            "Indian National Congress sessions 1885 1907 1916 1929 1942",
            "Gandhi movements Champaran Kheda Non Cooperation Civil Disobedience Quit India",
            "प्रमुख युद्ध गवर्नर जनरल वायसराय कांग्रेस अधिवेशन",
        ],
        "markdown": r"""
In every SSC-pattern General Awareness paper, **Battles, Viceroys, and the 1885–1947 Freedom Struggle Timeline** account for nearly half of all History questions. Study these three crystal-clear chronological tables and you can answer almost any Indian History MCQ in under 10 seconds.

#### 1. Top 18 Landmark Battles of Indian History (Chronological Master Table)

| Battle & Year | Fought Between | Outcome & Why It Matters in Exams |
|---|---|---|
| **Battle of Hydaspes (326 BCE)** | Alexander the Great vs King Porus | Fought on the **Jhelum (Vitasta)** River; Porus's bravery won Alexander's respect. |
| **Kalinga War (261 BCE)** | Emperor Ashoka vs Kalinga (Odisha) | Huge bloodshed transformed Ashoka toward **Buddhism & Dhamma** (Rock Edict XIII). |
| **1st Battle of Tarain (1191)** | Prithviraj Chauhan vs Muhammad Ghori | **Prithviraj Chauhan won**. |
| **2nd Battle of Tarain (1192)** | Muhammad Ghori vs Prithviraj Chauhan | **Ghori won** → paved the way for Muslim rule / Delhi Sultanate in North India. |
| **1st Battle of Panipat (1526)** | **Babur** vs Ibrahim Lodi | **Babur won** (first large-scale gunpowder/artillery) → **founded Mughal Empire**. |
| **Battle of Khanwa (1527)** | Babur vs Rana Sanga (Mewar) | Babur consolidated Mughal control in northern India. |
| **Battle of Chausa (1539) & Kannauj (1540)** | **Sher Shah Suri** vs Humayun | Sher Shah defeated Humayun and ruled Delhi (built GT Road & silver *Rupiya*). |
| **2nd Battle of Panipat (1556)** | **Akbar** (Bairam Khan) vs Hemu | Restored and secured Mughal rule under Akbar. |
| **Battle of Talikota (1565)** | Deccan Sultanates vs Vijayanagara | Ended the glory of the **Vijayanagara Empire** (Hampi sacked). |
| **Battle of Haldighati (1576)** | Maharana Pratap vs Akbar's army (Man Singh) | Iconic Rajput resistance in Mewar (cheval **Chetak**). |
| **Battle of Plassey (23 June 1757)** | **Robert Clive (EIC)** vs Nawab Siraj-ud-Daulah | Mir Jafar's betrayal handed **Bengal political power** to the East India Company. |
| **Battle of Wandiwash (1760)** | British (Eyre Coote) vs French (Count de Lally) | Decisively ended **French political ambitions** in India! |
| **3rd Battle of Panipat (1761)** | Ahmad Shah Abdali vs **Marathas** | Shattered Maratha bid for pan-India sovereignty. |
| **Battle of Buxar (1764)** | British (Hector Munro) vs Mir Qasim + Shuja-ud-Daulah + Shah Alam II | Gave EIC **Diwani (revenue) rights** of Bengal, Bihar & Orissa via **Treaty of Allahabad (1765)**! |
| **4th Anglo-Mysore War (1799)** | British (Wellesley) vs **Tipu Sultan** | Tipu Sultan ("Tiger of Mysore") died defending **Seringapatam**; pioneered iron-cased rockets. |

#### 2. Key Governor-Generals & Viceroys Cheat-Sheet (Who Did What!)

| Officer | Title & Period | Signature Exam Reforms / Events |
|---|---|---|
| **Warren Hastings** | 1st Governor-General of **Bengal** (1773) | Regulating Act 1773; established Supreme Court at Calcutta (1774); Asiatic Society of Bengal (1784). |
| **Lord Cornwallis** | GG of Bengal (1786–93) | **Permanent Settlement (Zamindari, 1793)**; "Father of **Civil Services** in India". |
| **Lord Wellesley** | GG of Bengal (1798–1805) | **Subsidiary Alliance** (1st state to sign: **Nizam of Hyderabad**, 1798). |
| **Lord William Bentinck** | **1st Governor-General of INDIA** (1833) | **Abolished Sati (1829)** with Raja Ram Mohan Roy; suppressed Thuggee; English education (Macaulay Minute, 1835). |
| **Lord Dalhousie** | GG of India (1848–56) | **Doctrine of Lapse** (Satara 1st, Jhansi, Nagpur); **1st Railway line (1853, Bombay–Thane)**; Telegraph & Postal Act; **Widow Remarriage Act (1856)**. |
| **Lord Canning** | **1st Viceroy of India** (1858) | Revolt of **1857**; Crown took over from EIC (**Govt. of India Act 1858**); Universities of Calcutta, Bombay & Madras (1857). |
| **Lord Mayo** | Viceroy (1869–72) | India's **1st Census (1872)**; founded **Dept. of Revenue, Agriculture & Commerce (1871)**! |
| **Lord Ripon** | Viceroy (1880–84) | **"Father of Local Self-Government"** (1882); 1st complete **synchronous Census (1881)**; Ilbert Bill; repealed Vernacular Press Act. |
| **Lord Curzon** | Viceroy (1899–1905) | **Partition of Bengal (1905)** → sparked Swadeshi Movement; set up **Imperial Agricultural Research Institute (Pusa, Bihar, 1905 — precursor to IARI!)**. |
| **Lord Irwin** | Viceroy (1926–31) | Simon Commission (1928), **Dandi March (1930)**, **Gandhi–Irwin Pact (1931)**. |
| **Lord Linlithgow** | Viceroy (1936–43) | Longest-serving Viceroy; **Quit India Movement (1942)**; Cripps Mission (1942). |
| **Lord Mountbatten** | Last Viceroy / 1st GG of Free India | **Mountbatten Plan (3 June 1947)** → Independence & Partition. *(1st & only **Indian** GG of free India: **C. Rajagopalachari**!)* |

#### 3. Freedom Struggle & Iconic INC Sessions Timeline (1885–1947)
- **1885 (Bombay):** **Indian National Congress (INC)** founded by **A.O. Hume**; 1st President **W.C. Bonnerjee** (72 delegates). *(1st Muslim President: **Badruddin Tyabji**, 1887; 1st Woman President: **Annie Besant**, 1917; 1st **Indian** Woman President: **Sarojini Naidu**, 1925 Kanpur!)*
- **1905:** Partition of Bengal → **Swadeshi & Boycott Movement** (Lal-Bal-Pal: Lala Lajpat Rai, Bal Gangadhar Tilak — *"Swaraj is my birthright"* — Bipin Chandra Pal).
- **1907 (Surat):** **Surat Split** between Moderates and Extremists.
- **1916 (Lucknow):** **Lucknow Pact** reunited Moderates/Extremists & INC–Muslim League; **Home Rule League** (Tilak & Annie Besant).
- **1917–1918 (Gandhi's First 3 Satyagrahas — Memory Aid: `C-A-K` = *Cake*!):** **C**hamparan (1917 — Bihar indigo farmers, 1st Civil Disobedience), **A**hmedabad Mill Strike (1918 — 1st Hunger Strike), **K**heda (1918 — Gujarat tax remission for crop failure!).
- **13 April 1919:** **Jallianwala Bagh Massacre** (Amritsar, Gen. Dyer) → Rabindranath Tagore renounced Knighthood.
- **1920–1922:** **Non-Cooperation & Khilafat Movement** — called off after **Chauri Chaura incident (Feb 1922, Gorakhpur, UP)**.
- **1924 (Belgaum):** **Only INC session presided over by Mahatma Gandhi!**
- **1929 (Lahore):** Presided by **Jawaharlal Nehru** → declared ***Purna Swaraj*** (Complete Independence) and celebrated **26 January 1930** as first Independence Day (why Republic Day is 26 Jan!).
- **12 March – 6 April 1930:** **Dandi March (Salt Satyagraha)** — 240 miles from Sabarmati Ashram to Dandi with 78 followers → launched Civil Disobedience Movement.
- **23 March 1931:** Martyrdom of **Bhagat Singh, Sukhdev & Rajguru** (Lahore Conspiracy Case).
- **1932:** **Poona Pact** between Gandhi & Dr. B.R. Ambedkar (reserved seats for Depressed Classes within joint electorates).
- **8 August 1942:** **Quit India Movement (*Bharat Chhodo*)** from Gowalia Tank, Bombay — Gandhi's slogan ***"Do or Die" (करो या मरो)***.
- **1943:** **Netaji Subhas Chandra Bose** reorganized **INA (Azad Hind Fauj)** in Singapore (*"Give me blood, and I shall give you freedom"*, *"Delhi Chalo"*).
- **1946:** **Cabinet Mission Plan** → formed the **Constituent Assembly** (9 Dec 1946); **15 August 1947** → Independence!

**Exam trap:** Do NOT confuse **1st Woman INC President** (**Annie Besant**, 1917 Calcutta) with **1st Indian Woman INC President** (**Sarojini Naidu**, 1925 Kanpur). Similarly, **1st Governor-General of Bengal** = Warren Hastings (1773), **1st GG of India** = William Bentinck (1833), **1st Viceroy** = Lord Canning (1858)!
""",
    },
}

DEEP_P02_LEAVES: Dict[str, Dict[str, Any]] = {
    "P02.T01.S01D": {
        "id": "P02.T01.S01D",
        "title": "Complete Tenses, Articles (a/an/the), Pronouns (231 Rule) & Superfluous Error Traps",
        "hindi": "संपूर्ण काल (Tenses), आर्टिकल्स (a/an/the), सर्वनाम नियम एवं अनावश्यक शब्द त्रुटियाँ",
        "visual": False,
        "searchTerms": [
            "English tenses chart signal words since for already",
            "articles a an the rules zero article SSC English",
            "pronoun 231 rule 123 rule who whom each other one another",
            "little a little the little few a few the few",
            "superfluous expressions return back repeat again cousin brother",
            "अंग्रेजी काल आर्टिकल्स सर्वनाम नियम",
        ],
        "markdown": r"""
This single chapter gives you the **four highest-frequency SSC English error-spotting engines**: the complete **12-Tense Signal Grid**, **Articles (`a / an / the / Ø`)**, **Pronoun Order (`231` vs `123`)**, and **Superfluous (Redundant) Word Traps**.

#### 1. Complete Tenses Signal-Word Cheat Sheet (Spot the Right Tense in 3 Seconds!)

| Tense | Formula | Instant Exam Signal Words & Model Sentence |
|---|---|---|
| **Present Simple** | `V1 / V1+s` | *always, daily, usually, seldom, every day*, **universal truths**: *Rice **grows** well in alluvial soil.* |
| **Present Continuous** | `is/am/are + V-ing` | *now, right now, at present, currently, Look!* (*Note: stative verbs like **know, own, believe, love, seem** NEVER take `-ing`!*) |
| **Present Perfect** | `has/have + V3` | *just, already, yet, recently, so far, ever, never*: *She **has already finished** the chapter.* |
| **Present Perfect Cont.** | `has/have been + V-ing` | **`since`** (exact point: *since 2020, since Monday, since morning*) vs **`for`** (duration: *for 3 hours, for 5 years*): *It **has been raining** since morning.* |
| **Past Simple** | `V2` (did + V1) | *yesterday, ago, last year, in 1966*: *India **launched** the Green Revolution in the 1960s.* *(NEVER use `has/have` with `yesterday` or a past year!)* |
| **Past Perfect** | `had + V3` | **Earlier of TWO past actions** (`had + V3` before `V2`): *The rain **had stopped** before we **reached** the farm.* |
| **Future Simple** | `will/shall + V1` | *tomorrow, next week, soon*: *The committee **will release** the MSP soon.* |
| **Future Perfect** | `will have + V3` | **`by + future time`**: *By next month, she **will have revised** all 24 chapters.* |

#### 2. Articles (`a`, `an`, `the`, and Zero Article) — Zero-Confusion Rules
- **`a` vs `an` depends ONLY on SOUND (vowel sound *a, e, i, o, u*), NEVER spelling!**
  - Use **`an`**: ***an** hour, **an** honest officer, **an** heir, **an** M.Sc. student ("em"), **an** ICAR scientist ("ai"), **an** FIR ("ef"), **an** umbrella*.
  - Use **`a`**: ***a** university ("yoo"), **a** European ("yoo"), **a** one-rupee note ("wun"), **a** useful tool, **a** union*.
- **Always use `THE` before:**
  1. **Rivers, Seas, Oceans, Mountain Ranges, Deserts, Island groups:** *the Ganga, the Indian Ocean, the Himalayas, the Thar, the Andamans* — **NOT** before single peaks (*Mount Everest*, NOT *the Mount Everest*!) or single islands (*Sri Lanka*).
  2. **Superlatives & Ordinals:** *the highest peak, the first woman, the best crop*.
  3. **Unique things, Holy books, Newspapers, Musical instruments:** *the Sun, the Gita, the Hindu, she plays **the** sitar*.
  4. **Parallel Comparison:** ***The** higher you climb, **the** cooler it gets.*
  5. **Class representing all:** ***The** rich should help **the** poor.*
- **ZERO Article (NEVER put `the` before):**
  - **Languages, Meals, Games, Diseases, Subjects:** *She speaks **Hindi**; we eat **lunch**; he plays **cricket**; **Malaria** is protozoan; **Agronomy** is scoring.* *(Exceptions: **the** measles, **the** mumps, **the** rickets; **the** English = English people!)*
  - **Primary purpose of School / College / Hospital / Temple / Bed / Prison:** *Children go to **school** to study* (NO *the*) vs *Her father went to **the school** to meet the principal* (secondary purpose → use *the*!).

#### 3. Pronouns (`231` vs `123` Rule) & Quantifier Traps
- **Good / Neutral Sentence → `2–3–1` Order** (You → He/She → I): ***You, he and I** are preparing together.*
- **Guilt / Mistake / Confession (or all plural) → `1–2–3` Order:** ***I, you and he** must apologize for the mistake.* · ***We, you and they** will attend.*
- **`Each other`** = strictly **2** persons; **`One another`** = **3 or more** persons.
- **`Between` / `Let` / Prepositions always take OBJECT pronouns (`me, him, her, us, them`):** *Between you and **me*** (NEVER *between you and I*!) · *Let **him** and **me** try.*
- **Quantifier Precision (`Little` vs `Few`):**
  - **`Little / A little / The little`** → for **UNCOUNTABLE** nouns (*water, milk, time*): **little** = almost none (negative); **a little** = some (positive); **the little** = whatever small amount exists.
  - **`Few / A few / The few`** → for **COUNTABLE PLURAL** nouns (*books, farmers, days*): **few** = almost none; **a few** = some; **the few** = all the small number available.

#### 4. 20 Classic Superfluous (Redundant) Expressions — Guaranteed Error-Spotting Marks!

| WRONG (Redundant) | CORRECT (Clean English) | WRONG (Redundant) | CORRECT (Clean English) |
|---|---|---|---|
| *Return back / Revert back* | **Return / Revert** | *Repeat again / Reiterate again* | **Repeat / Reiterate** |
| *Cousin brother / Cousin sister* | **Cousin** | *Free gift* | **Gift** |
| *Final conclusion* | **Conclusion** | *Past history / Future plan* | **History / Plan** |
| *Mutual agreement* | **Agreement** (or *mutual friend*) | *Suppose if* | **Suppose** OR **If** |
| *Equally as good* | **As good as** | *Adequate enough / Sufficient enough* | **Adequate / Enough** |
| *Passing marks / Linking road* | **Pass marks / Link road** | *In my opinion, I think* | **In my opinion** OR **I think** |
| *Big blunder* | **Blunder** (already means big!) | *Exact same / True facts* | **Same / Facts** |
| *Reason is because* | **Reason is THAT** | *Comprises of / Despite of* | **Comprises / Despite** |
| *Cope up with* | **Cope with** | *Enter into a room / Discuss about* | **Enter a room / Discuss** |
| *Wait for await* | **Wait for** OR **Await** | *Kindly requested / Please kindly* | **Requested / Kindly** |

**Exam trap:** Never use **`has/have + V3`** when a past time word (`yesterday, last night, two days ago, in 2016`) is in the sentence! Wrong: *I **have met** him yesterday.* → Right: *I **met** him yesterday.*
""",
    },
}

DEEP_P03_LEAVES: Dict[str, Dict[str, Any]] = {
    "P03.T01.S13": {
        "id": "P03.T01.S13",
        "title": "Complete SSC Arithmetic Solved Playbook — 18 Step-by-Step Exam Models (Zero-to-Fastest Method)",
        "hindi": "संपूर्ण SSC अंकगणित हल मार्गदर्शिका — 18 सर्वाधिक पूछे जाने वाले प्रश्न मॉडल (आसान ट्रिक सहित)",
        "visual": False,
        "searchTerms": [
            "SSC arithmetic solved examples number system unit digit trailing zeros",
            "percentage election price consumption shortcut",
            "profit loss dishonest shopkeeper same selling price loss trap",
            "simple compound interest doubling time ratio partnership averages",
            "time and work alternate days efficiency ratio",
            "अंकगणित हल उदाहरण ट्रिक्स",
        ],
        "markdown": r"""
Almost every SSC MTS / CHSL / ICAR Paper-I arithmetic question repeats one of **12 classic patterns**. Study these crystal-clear, step-by-step solved templates—each takes under **25 seconds** once you recognize the pattern!

#### 1. Number System Quick Models (Unit Digit, Trailing Zeros & Remainder)
- **Model 1 — Unit Digit Power Cycle:** Every digit's unit place repeats every **4 powers**. Divide the exponent by 4 and take the remainder (if remainder $= 0$, use power $4$)!
  - *Worked Example:* Find the unit digit of $7^{35}$. → $35 \div 4$ leaves remainder **$3$** → $7^3 = 34\mathbf{3}$ → Unit digit $= \mathbf{3}$!
  - *(Shortcut: numbers ending in `0, 1, 5, 6` ALWAYS keep the exact same unit digit for any positive power!)*
- **Model 2 — Trailing Zeros in $n!$:** Divide $n$ repeatedly by $5$ and add the quotients!
  - *Worked Example:* Trailing zeros in $50!$ → $\lfloor 50/5 \rfloor + \lfloor 10/5 \rfloor = 10 + 2 = \mathbf{12\text{ zeros}}$!
- **Model 3 — Sum Formulas:** First $n$ natural numbers $= \frac{n(n+1)}{2}$; First $n$ odd numbers $= n^2$; First $n$ even numbers $= n(n+1)$.

#### 2. Percentage Classics (Price–Consumption & Election Models)
- **Model 4 — Price Up, Keep Expenditure Same:** If fertilizer price rises by **25%** ($+\frac{1}{4}$), how much % must consumption drop so total bill stays unchanged?
  - Fraction trick: Price goes $4 \to 5$, so Consumption goes $5 \to 4$ → drop $= \frac{1}{5} = \mathbf{20\%}$! *(Always $\frac{x}{100+x}\times 100$!)*
- **Model 5 — Two-Candidate Election:** Winner gets 58% of valid votes and wins by 320 votes. Find total votes.
  - Loser gets $100\% - 58\% = 42\%$. Margin $= 58\% - 42\% = \mathbf{16\%} = 320 \implies 1\% = 20 \implies 100\% = \mathbf{2{,}000\text{ votes}}$!

#### 3. Profit, Loss & Discount Top 3 Exam Traps
- **Model 6 — Same SP, One $+x\%$ Profit & One $-x\%$ Loss:** Two sprayers are sold for ₹4,800 each — one at 20% profit and one at 20% loss. Net result?
  - **ALWAYS a net LOSS of $\frac{x^2}{100}\%$!** Here $\frac{20^2}{100} = \mathbf{4\%\text{ loss}}$ (you don't even need ₹4,800!).
- **Model 7 — Dishonest Shopkeeper (False Weight):** Uses 800 g instead of 1,000 g while claiming to sell at cost price.
  - $\text{Profit}\% = \frac{\text{Error}}{\text{True weight given}} \times 100 = \frac{200}{800} \times 100 = \mathbf{25\%}$!
- **Model 8 — Equivalent Single Discount** for two successive discounts $a\%$ and $b\%$: $D_{\text{eq}} = a + b - \frac{ab}{100}$.
  - *Example:* 20% followed by 10% → $20 + 10 - \frac{200}{100} = \mathbf{28\%}$ (NOT 30%!).

#### 4. Simple & Compound Interest Easy Models
- **Model 9 — SI Doubling/Tripling Shortcut:** Money becomes $n$ times in $t$ years → Rate $r = \frac{(n-1)\times 100}{t}\%$.
  - *Example:* A sum doubles ($n=2$) in 8 years at SI → $r = \frac{1\times 100}{8} = \mathbf{12.5\%}$. How long to triple ($n=3$)? Needs $2\times$ the interest → **$16$ years**!
- **Model 10 — CI Doubling Shortcut:** In CI, money multiplies by the **same factor in equal time blocks**!
  - *Example:* Doubles ($\times 2$) in 5 years → becomes $8$ times ($2^3$) in $3 \times 5 = \mathbf{15\text{ years}}$!

#### 5. Averages, Ratio, Partnership & Time–Work Models
- **Model 11 — Average Replacement Shortcut:** Average weight of 10 bags increases by 1.5 kg when a 40 kg bag is replaced by a new bag. New bag weight?
  - $\text{New} = \text{Old} + (\text{Count} \times \text{Rise}) = 40 + (10 \times 1.5) = \mathbf{55\text{ kg}}$!
- **Model 12 — Combining Two Ratios:** Given $A:B = 2:3$ and $B:C = 4:5$, find $A:B:C$.
  - Make $B$ equal ($\text{LCM}(3,4)=12$): multiply first by 4 ($8:12$) and second by 3 ($12:15$) → **$A:B:C = 8:12:15$**!
- **Model 13 — Partnership Profit Split:** $\text{Profit Ratio} = (\text{Capital}_1 \times \text{Time}_1) : (\text{Capital}_2 \times \text{Time}_2)$.
- **Model 14 — Time & Work (Alternate Days):** A finishes a plot in 6 days, B in 12 days. Working on alternate days starting with A, how many days total?
  - Work $= \text{LCM}(6,12) = 12$ units. $A = 2/\text{day}$, $B = 1/\text{day}$. In **2 days (1 cycle)** they do $2+1 = 3$ units → 4 full cycles $= \mathbf{8\text{ days}}$!
- **Model 15 — Efficiency Ratio:** If A is **twice as efficient** as B ($A:B = 2:1$), time taken is the **inverse ratio** ($1:2$)! Together efficiency $= 3$; if together they take 8 days, total work $= 3\times 8 = 24$, so B alone takes $\frac{24}{1} = \mathbf{24\text{ days}}$!

**Exam trap:** In **Model 6**, when **Cost Price (CP)** is identical for two items (+20% and −20%), the net result is **No Profit, No Loss (0%)**! The $\frac{x^2}{100}\%$ loss formula applies ONLY when **Selling Price (SP)** is identical!
""",
    },

    "P03.T03.S07": {
        "id": "P03.T03.S07",
        "title": "Easy Geometry, Mensuration & Trigonometry Solved Playbook — Beginner-Friendly SSC Advance Math",
        "hindi": "सरल ज्यामिति, क्षेत्रमिति एवं त्रिकोणमिति — आसान हल उदाहरण एवं त्वरित नियम",
        "visual": False,
        "searchTerms": [
            "easy geometry triangles centres centroid incentre circumcentre orthocentre",
            "regular polygon interior exterior angle formula diagonals",
            "circle chord tangent cyclic quadrilateral theorems SSC",
            "2D 3D mensuration percentage change area melting recasting sphere cone cylinder",
            "trigonometry complementary angles heights and distances easy problems",
            "ज्यामिति क्षेत्रमिति त्रिकोणमिति आसान हल",
        ],
        "markdown": r"""
Many beginners skip Geometry, Mensuration, and Trigonometry out of fear—yet in lower-level SSC / ICAR papers, **these questions are 1-formula direct substitutions** that take 15 seconds once you see the clean rules!

#### 1. Geometry Made Visual & Direct (Zero Proofs Needed!)
- **Lines & Angles:** Complementary angles sum to **$90^\circ$**; Supplementary angles sum to **$180^\circ$**; Vertically opposite angles are equal; Exterior angle of a triangle $=$ sum of the two opposite interior angles!
- **The 4 Centres of a Triangle (Favorite SSC Direct MCQ!):**

| Centre | Formed By Intersection Of | #1 Exam Property |
|---|---|---|
| **Centroid ($G$)** | **Medians** (vertex to midpoint of opposite side) | Divides every median in ratio **$2:1$** (vertex side = 2); balances the triangle! |
| **Incentre ($I$)** | **Internal Angle Bisectors** | Equidistant from all 3 **sides**; $\angle BIC = \mathbf{90^\circ + \frac{\angle A}{2}}$! |
| **Circumcentre ($O$)** | **Perpendicular Bisectors** of sides | Equidistant from all 3 **vertices**; $\angle BOC = \mathbf{2\angle A}$! (In right triangle: midpoint of **hypotenuse**!) |
| **Orthocentre ($H$)** | **Altitudes** (perpendicular heights) | $\angle BHC = \mathbf{180^\circ - \angle A}$! (In right triangle: sits right at the **$90^\circ$ vertex**!) |

- **Regular Polygons ($n$ sides — 3 Must-Know Formulas):**
  1. **Sum of all interior angles** $= (n - 2) \times 180^\circ$.
  2. **Each exterior angle** $= \frac{360^\circ}{n}$ *(and Interior $+$ Exterior $= 180^\circ$!)*.
  3. **Number of diagonals** $= \frac{n(n - 3)}{2}$.
  - *Worked Example:* Each exterior angle of a regular polygon is $45^\circ$. How many sides? → $n = \frac{360}{45} = \mathbf{8\text{ sides (Octagon)}}$!
- **Top 4 Circle Theorems:**
  1. Angle in a **semicircle** is always **$90^\circ$**.
  2. Angle at the **centre** $= 2 \times$ angle at the **circumference** on the same arc.
  3. **Cyclic Quadrilateral** (all 4 corners on circle): opposite angles sum to **$180^\circ$** ($\angle A + \angle C = 180^\circ$).
  4. **Tangent** meets radius at **$90^\circ$**, and two tangents drawn from an external point to a circle have **equal length**!

#### 2. 2D & 3D Mensuration: Two Fastest Exam Tricks
- **Trick 1 — Area % Change:** If a square's side (or circle's radius) increases by **$x\%$**, its area increases by **$2x + \frac{x^2}{100}\%$**!
  - *Worked Example:* Radius of a circular sprinkler field increases by 10%. Area increase? → $10 + 10 + \frac{100}{100} = \mathbf{21\%}$!
- **Trick 2 — Melting & Recasting 3D Solids:** **Total Volume stays CONSTANT!**
  - *Worked Example:* A solid metallic cylinder ($r=6\text{ cm}, h=8\text{ cm}$) is melted into cones of the same radius $r=6\text{ cm}$ and height $h=8\text{ cm}$. How many cones?
  - Since $V_{\text{cylinder}} = \pi r^2 h$ and $V_{\text{cone}} = \frac{1}{3}\pi r^2 h$, **1 cylinder ALWAYS makes exactly 3 equal cones**!
- **Quick 2D Area Reminders:** Equilateral triangle area $= \frac{\sqrt{3}}{4}a^2$ (height $= \frac{\sqrt{3}}{2}a$); Rhombus area $= \frac{1}{2}d_1 d_2$; Trapezium area $= \frac{1}{2}(a+b)\times h$; Circle circumference $= 2\pi r$, Area $= \pi r^2$.

#### 3. Easy Trigonometry & Heights–Distances Shortcuts
- **Complementary Angle Rule** (when $A + B = 90^\circ$):
  - $\sin A = \cos B$, $\tan A = \cot B$, $\sec A = \csc B$ → therefore **$\frac{\sin 37^\circ}{\cos 53^\circ} = 1$** and **$\tan 20^\circ \cdot \tan 70^\circ = 1$**!
- **Algebraic Shortcut:** If $\sin\theta + \csc\theta = 2$, then **$\sin\theta = 1$**, so $\sin^n\theta + \csc^n\theta = \mathbf{2}$ for ANY power $n$! (Same for $\tan\theta + \cot\theta = 2 \implies \tan\theta = 1$!)
- **Heights & Distances 10-Second Worked Example:** The shadow of a 15 m flagpole is $15\sqrt{3}\text{ m}$ long. Find the Sun's angle of elevation $\theta$.
  - $\tan\theta = \frac{\text{Height}}{\text{Shadow}} = \frac{15}{15\sqrt{3}} = \frac{1}{\sqrt{3}} \implies \theta = \mathbf{30^\circ}$!
""",
    },
}

DEEP_P04_LEAVES: Dict[str, Dict[str, Any]] = {
    "P04.T00.S04": {
        "id": "P04.T00.S04",
        "title": "Indian Agriculture Master Data Bank — Revolutions, Crop Origins, Seed Rates, Spacing, Schemes & Agri-Days",
        "hindi": "भारतीय कृषि मास्टर डेटा बैंक — कृषि क्रांतियाँ, फसल उत्पत्ति, बीज दर, प्रमुख योजनाएँ एवं कृषि दिवस",
        "visual": False,
        "searchTerms": [
            "agricultural revolutions India Green White Blue Yellow Golden Pink Silver Grey Round",
            "crop centre of origin wheat rice maize potato groundnut cotton sugarcane",
            "recommended seed rate spacing rice wheat maize chickpea mustard cotton",
            "major agricultural schemes PM-KISAN PMFBY Soil Health Card e-NAM PKVY MIDH KCC",
            "important agriculture days World Soil Day World Food Day Kisan Diwas",
            "कृषि क्रांतियाँ बीज दर कृषि योजनाएँ कृषि दिवस",
        ],
        "markdown": r"""
This one-stop **General Agriculture Master Fact Sheet** consolidates the five single-most-repeated static tables in ICAR T-3/T-4 Prelims & Mains: **Agricultural Revolutions, Crop Centres of Origin, Seed Rates & Spacing, Flagship Government Schemes, and Important Agricultural Days**.

#### 1. All Major Agricultural Revolutions of India (कृषि क्रांतियाँ)

| Revolution | Commodity / Focus | Key Pioneer / Fact |
|---|---|---|
| **Green Revolution** | Foodgrains (Wheat & Rice) | Dr. **M.S. Swaminathan** (India) & **Norman Borlaug** (World, 1970 Nobel); started 1966–67. |
| **White Revolution (Operation Flood)** | **Milk & Dairy** | Dr. **Verghese Kurien** (NDDB, Anand, 1970); made India **#1 milk producer** globally! |
| **Blue Revolution** | **Fisheries & Aquaculture** | Dr. Hiralal Chaudhuri & Dr. Arun Krishnan (induced carp breeding). |
| **Yellow Revolution** | **Oilseeds** (especially Mustard & Sunflower) | Sam Pitroda (Technology Mission on Oilseeds, 1986). |
| **Golden Revolution** | **Horticulture (Fruits) & Honey** | Nirpakh Tutej (1991–2003); *Note: **Golden Fibre** = **Jute**!* |
| **Silver Revolution** | **Eggs & Poultry** | Indira Gandhi era; *Note: **Silver Fibre** = **Cotton**!* |
| **Pink Revolution** | **Onion, Prawn & Pharmaceuticals** | Durgesh Patel. |
| **Red Revolution** | **Tomato & Meat** | Vishal Tewari. |
| **Round Revolution** | **Potato** | Central Potato Research Institute (CPRI, Shimla). |
| **Grey Revolution** | **Fertilizers** | Expanding balanced NPK fertilizer production. |
| **Brown Revolution** | **Leather, Cocoa & Non-conventional energy** | Tribal/plantation value addition. |
| **Evergreen Revolution** | **Sustainable productivity without ecological harm** | Coined by Dr. **M.S. Swaminathan**! |

#### 2. Major Crops — Centre of Origin, Seed Rate & Ideal Spacing

| Crop | Centre of Origin | Recommended Seed Rate (kg/ha) | Standard Spacing (Row × Plant) |
|---|---|---|---|
| **Rice (Transplanted)** | Indo-Burma (SE Asia) | **30–40 kg/ha** (Hybrids: 15 kg; SRI: **5–8 kg!**; Direct seeded: 80–100 kg) | $20 \times 10\text{ cm}$ (SRI: $25 \times 25\text{ cm}$) |
| **Wheat (Normal timely)** | SW Asia (Fertile Crescent) | **100 kg/ha** (Late/Broadcast: 125 kg; Dibbling: 25–30 kg) | $22.5\text{ cm}$ row-to-row |
| **Maize (Composite / Hybrid)** | **Mexico (Central America)** | **18–20 kg/ha** (Hybrid: 20–25 kg; Fodder: 40–50 kg) | $60 \times 20\text{–}25\text{ cm}$ |
| **Chickpea / Gram (Desi)** | SW Asia | **75–80 kg/ha** (Kabuli bold: 90–100 kg) | $30 \times 10\text{ cm}$ |
| **Pigeonpea (Arhar)** | **India** | **12–15 kg/ha** | $60\text{–}75 \times 20\text{ cm}$ |
| **Mustard (Rapeseed)** | China / Eurasia | **4–5 kg/ha** | $30\text{–}45 \times 10\text{–}15\text{ cm}$ |
| **Groundnut (Bunch / Spreading)** | **Brazil (South America)** | **100–120 kg** kernels (Bunch) / 80–100 kg (Spreading) | $30 \times 10\text{ cm}$ / $45 \times 15\text{ cm}$ |
| **Soybean** | **China** | **70–80 kg/ha** | $45 \times 5\text{ cm}$ |
| **Cotton (Bt Hybrid / Desi)** | India / Tropical Americas | **Bt Hybrid: 1.5–2.5 kg/ha** (Desi/American: 12–18 kg) | $90\text{–}120 \times 60\text{ cm}$ |
| **Sugarcane** | New Guinea / India | **35,000–40,000 three-bud setts/ha** (~6–8 t cane) | $75\text{–}90\text{ cm}$ row |
| **Potato (Tubers)** | **Peru (South America)** | **25–30 quintals/ha** (True Potato Seed TPS: **100–150 g/ha!**) | $60 \times 20\text{ cm}$ |

#### 3. Flagship Indian Agricultural Schemes (Launch Year & Exact Exam Fact)
- **Kisan Credit Card (KCC — 1998):** Short-term crop loans with interest subvention (effective **4% p.a.** for prompt repayment); now extended to Dairy & Fisheries!
- **Soil Health Card (SHC — 19 Feb 2015, Suratgarh, Rajasthan):** Tests **12 soil parameters** (pH, EC, OC; N, P, K; S; Zn, Fe, Cu, Mn, B) every 2–3 years; slogan *"Swasth Dharaa, Khet Haraa"*.
- **Paramparagat Krishi Vikas Yojana (PKVY — 2015):** Cluster-based **organic farming** with PGS-India certification (**Sikkim** became India's 1st 100% organic state in 2016!).
- **PM Krishi Sinchayee Yojana (PMKSY — July 2015):** *"Har Khet Ko Pani"* & **"Per Drop More Crop"** (drip & sprinkler micro-irrigation).
- **Pradhan Mantri Fasal Bima Yojana (PMFBY — Feb 2016):** Uniform farmer premium cap — **2% Kharif**, **1.5% Rabi**, **5% Commercial/Horticultural crops**!
- **e-NAM (14 April 2016):** Pan-India electronic trading portal linking APMC mandis (*"One Nation, One Market"*).
- **PM-KISAN (24 Feb 2019, Gorakhpur):** **₹6,000/year** direct income support in **3 equal instalments of ₹2,000** every 4 months via DBT.
- **National Mission on Natural Farming (NMNF) & Digital Agriculture Mission (AgriStack):** Promoting chemical-free natural farming and farmer digital IDs (*Kisan Ki Pehchaan*).

#### 4. High-Frequency Agricultural & Environmental Days
- **28 Feb:** National Science Day · **21 Mar:** International Day of Forests · **22 Mar:** World Water Day · **22 Apr:** Earth Day · **20 May:** World Bee Day · **22 May:** International Biodiversity Day · **1 June:** World Milk Day · **5 June:** World Environment Day · **16 July:** **ICAR Foundation Day (1929)** · **16 Oct:** **World Food Day (FAO)** · **26 Nov:** National Milk Day (Dr. Kurien's birthday) · **5 Dec:** **World Soil Day** · **23 Dec:** **Kisan Diwas (National Farmers' Day — Chaudhary Charan Singh)**.

**Exam trap:** **Golden Revolution** = Horticulture & Honey, whereas **Golden Fibre Revolution** = **Jute**! Similarly **Silver** = Eggs/Poultry, whereas **Silver Fibre** = **Cotton**! And PMFBY farmer premium is **2% Kharif / 1.5% Rabi / 5% Horticulture** (never swap Kharif and Rabi!).
""",
    },
}

DEEP_PAPER1_MCQS: Dict[str, List[Dict[str, Any]]] = {
    "P01": [
        {
            "topic": "History — Landmark battles",
            "leafId": "P01.T02.S01D",
            "stem": "Which battle of 1764 granted the British East India Company the Diwani (revenue collection) rights of Bengal, Bihar and Orissa?",
            "options": [
                {"label": "A", "text": "Battle of Plassey"},
                {"label": "B", "text": "Battle of Buxar"},
                {"label": "C", "text": "Battle of Wandiwash"},
                {"label": "D", "text": "Third Battle of Panipat"},
            ],
            "answer": "B",
            "explanation": "Following victory at the Battle of Buxar (1764), the Treaty of Allahabad (1765) granted Diwani rights of Bengal, Bihar and Orissa to the Company.",
        },
        {
            "topic": "History — Governor-Generals & Viceroys",
            "leafId": "P01.T02.S01D",
            "stem": "Who is celebrated as the 'Father of Local Self-Government' in India (1882 resolution)?",
            "options": [
                {"label": "A", "text": "Lord Dalhousie"},
                {"label": "B", "text": "Lord Curzon"},
                {"label": "C", "text": "Lord Ripon"},
                {"label": "D", "text": "Lord Cornwallis"},
            ],
            "answer": "C",
            "explanation": "Lord Ripon (1880–84) introduced the 1882 Local Self-Government resolution, completed the first synchronous Census (1881), and repealed the Vernacular Press Act.",
        },
        {
            "topic": "History — INC Sessions",
            "leafId": "P01.T02.S01D",
            "stem": "Who was the FIRST INDIAN WOMAN to preside over an annual session of the Indian National Congress (Kanpur, 1925)?",
            "options": [
                {"label": "A", "text": "Annie Besant"},
                {"label": "B", "text": "Sarojini Naidu"},
                {"label": "C", "text": "Sucheta Kripalani"},
                {"label": "D", "text": "Vijaya Lakshmi Pandit"},
            ],
            "answer": "B",
            "explanation": "Sarojini Naidu was the first Indian woman INC President (Kanpur 1925); Annie Besant (Calcutta 1917) was the first woman overall.",
        },
    ],
    "P02": [
        {
            "topic": "Articles — Sound Rule",
            "leafId": "P02.T01.S01D",
            "stem": "Fill in the blanks: 'She is _____ M.Sc. scholar studying at _____ university in Punjab.'",
            "options": [
                {"label": "A", "text": "a; an"},
                {"label": "B", "text": "an; a"},
                {"label": "C", "text": "an; an"},
                {"label": "D", "text": "a; a"},
            ],
            "answer": "B",
            "explanation": "'M.Sc.' starts with the vowel sound 'em' → 'an M.Sc.'; 'university' starts with the consonant sound 'yoo' → 'a university'.",
        },
        {
            "topic": "Pronouns — 231 Order & Object Case",
            "leafId": "P02.T01.S01D",
            "stem": "Choose the grammatically CORRECT sentence:",
            "options": [
                {"label": "A", "text": "Between you and I, the exam was very fair."},
                {"label": "B", "text": "I, you and he are going to the library today."},
                {"label": "C", "text": "You, he and I are going to the library today."},
                {"label": "D", "text": "She returned back to the hostel before dusk."},
            ],
            "answer": "C",
            "explanation": "Positive/neutral sentences follow 2-3-1 pronoun order ('You, he and I'). 'Between' takes object case ('you and me'), and 'return back' is redundant.",
        },
        {
            "topic": "Tenses — Past Simple vs Present Perfect",
            "leafId": "P02.T01.S01D",
            "stem": "Identify the CORRECT sentence:",
            "options": [
                {"label": "A", "text": "I have visited the ICAR campus yesterday."},
                {"label": "B", "text": "She has been studying Agronomy since three hours."},
                {"label": "C", "text": "The train had left before we reached the station."},
                {"label": "D", "text": "This farmer is owning five hectares of irrigated land."},
            ],
            "answer": "C",
            "explanation": "Past Perfect ('had left') precedes Past Simple ('reached'). Never pair Present Perfect with 'yesterday', use 'for three hours' (duration), and 'own' is stative (no -ing).",
        },
    ],
    "P03": [
        {
            "topic": "Number System — Unit digit cycle",
            "leafId": "P03.T01.S13",
            "stem": "What is the unit digit of 7³⁵?",
            "options": [
                {"label": "A", "text": "1"},
                {"label": "B", "text": "3"},
                {"label": "C", "text": "7"},
                {"label": "D", "text": "9"},
            ],
            "answer": "B",
            "explanation": "Powers of 7 repeat every 4 cycles. 35 ÷ 4 gives remainder 3 → 7³ = 343 → unit digit is 3.",
        },
        {
            "topic": "Profit & Loss — Same SP trap",
            "leafId": "P03.T01.S13",
            "stem": "A dealer sells two pumps for ₹5,000 each — one at 10% profit and the other at 10% loss. What is the overall gain or loss percentage?",
            "options": [
                {"label": "A", "text": "No profit, no loss"},
                {"label": "B", "text": "1% loss"},
                {"label": "C", "text": "1% profit"},
                {"label": "D", "text": "2% loss"},
            ],
            "answer": "B",
            "explanation": "When two items share the SAME selling price with +x% and −x%, there is always a net loss of x²/100% = 10²/100% = 1% loss.",
        },
        {
            "topic": "Geometry — Regular polygon sides",
            "leafId": "P03.T03.S07",
            "stem": "If each exterior angle of a regular polygon measures 40°, how many sides does the polygon have?",
            "options": [
                {"label": "A", "text": "8"},
                {"label": "B", "text": "9"},
                {"label": "C", "text": "10"},
                {"label": "D", "text": "12"},
            ],
            "answer": "B",
            "explanation": "Each exterior angle = 360° / n → n = 360° / 40° = 9 sides (Nonagon).",
        },
        {
            "topic": "Mensuration — Circle area % change",
            "leafId": "P03.T03.S07",
            "stem": "If the radius of a circular sprinkler irrigation plot is increased by 20%, by what percentage does its irrigated area increase?",
            "options": [
                {"label": "A", "text": "20%"},
                {"label": "B", "text": "40%"},
                {"label": "C", "text": "44%"},
                {"label": "D", "text": "48%"},
            ],
            "answer": "C",
            "explanation": "Area scales with r² → successive change = 20 + 20 + (20×20)/100 = 44%.",
        },
    ],
    "P04": [
        {
            "topic": "Agricultural Schemes — PMFBY premium",
            "leafId": "P04.T00.S04",
            "stem": "Under the Pradhan Mantri Fasal Bima Yojana (PMFBY), what are the maximum uniform premium rates payable by farmers for Kharif, Rabi, and Annual Commercial/Horticultural crops respectively?",
            "options": [
                {"label": "A", "text": "1.5%, 2%, and 5%"},
                {"label": "B", "text": "2%, 1.5%, and 5%"},
                {"label": "C", "text": "3%, 2%, and 6%"},
                {"label": "D", "text": "2%, 2%, and 4%"},
            ],
            "answer": "B",
            "explanation": "PMFBY caps farmer premium at 2% for Kharif crops, 1.5% for Rabi crops, and 5% for annual commercial/horticultural crops.",
        },
        {
            "topic": "Agricultural Revolutions",
            "leafId": "P04.T00.S04",
            "stem": "Match the revolution correctly: 'Golden Fibre Revolution' relates to _____, whereas 'Silver Fibre Revolution' relates to _____.",
            "options": [
                {"label": "A", "text": "Honey; Eggs"},
                {"label": "B", "text": "Jute; Cotton"},
                {"label": "C", "text": "Cotton; Jute"},
                {"label": "D", "text": "Oilseeds; Milk"},
            ],
            "answer": "B",
            "explanation": "Golden Fibre = Jute; Silver Fibre = Cotton. (Golden without 'Fibre' = Horticulture & Honey; Silver without 'Fibre' = Eggs & Poultry.)",
        },
        {
            "topic": "Seed Rate — SRI Rice",
            "leafId": "P04.T00.S04",
            "stem": "Approximately how much seed rate per hectare is required in the System of Rice Intensification (SRI), compared to 30–40 kg/ha in normal transplanted paddy?",
            "options": [
                {"label": "A", "text": "5–8 kg/ha"},
                {"label": "B", "text": "25–30 kg/ha"},
                {"label": "C", "text": "60–75 kg/ha"},
                {"label": "D", "text": "100 kg/ha"},
            ],
            "answer": "A",
            "explanation": "SRI transplants single young seedlings (8–12 days old) at wide square spacing (25×25 cm), drastically cutting seed rate to just 5–8 kg/ha.",
        },
    ],
}

DEEP_PAPER1_REVISION_ROWS: Dict[str, List[Dict[str, str]]] = {
    "P01": [
        {
            "focus": "Landmark Battles & Viceroys Vault",
            "recall": "Panipat I(1526 Babur), II(1556 Akbar), III(1761 Abdali vs Marathas); Plassey(1757), Wandiwash(1760 French out), Buxar(1764 Diwani); Bentinck=Sati(1829)/1st GG India; Dalhousie=Railways(1853)/Lapse; Ripon=Local Self-Govt; Curzon=Bengal Partition(1905) & Pusa IARI.",
            "caution": "1st Woman INC Pres = Annie Besant (1917); 1st INDIAN Woman INC Pres = Sarojini Naidu (1925); Gandhi presided ONLY at Belgaum (1924).",
        },
    ],
    "P02": [
        {
            "focus": "Tenses, Articles, 231 Rule & Superfluous Errors",
            "recall": "'a/an' follows SOUND (an hour, an M.Sc., a university); 'since'=point vs 'for'=duration; Good/neutral pronouns = 2-3-1 (You, he & I), confession = 1-2-3; 'each other'=2, 'one another'=3+; drop redundant words (return back, repeat again, cousin brother, cope up with).",
            "caution": "Never pair Present Perfect ('has/have + V3') with 'yesterday' or a past year; never say 'between you and I' (always 'you and me').",
        },
    ],
    "P03": [
        {
            "focus": "SSC Arithmetic & Advance Math Playbook",
            "recall": "Unit digit repeats every 4 powers; Same SP (+x%, −x%) = ALWAYS x²/100% loss; Equiv discount = a+b−ab/100; Polygon ext angle = 360°/n, diagonals = n(n−3)/2; Circle area % rise = 2x+x²/100; 1 cylinder = 3 equal cones; sinA = cos(90°−A).",
            "caution": "Same CP (+x%, −x%) = 0% (no profit/loss), whereas Same SP = x²/100% LOSS! Centroid divides medians 2:1; Incentre = 90° + A/2.",
        },
    ],
    "P04": [
        {
            "focus": "Agri Revolutions, Schemes & Seed Rates",
            "recall": "Green=Foodgrains (Swaminathan), White=Milk (Kurien), Blue=Fish, Yellow=Oilseeds, Golden Fibre=Jute, Silver Fibre=Cotton; PMFBY=2% Kharif / 1.5% Rabi / 5% Horti; PM-KISAN=₹6,000/yr; SHC=12 soil parameters; SRI rice=5–8 kg/ha; Wheat=100 kg/ha.",
            "caution": "ICAR Foundation Day = 16 July; World Food Day = 16 Oct; World Soil Day = 5 Dec; Kisan Diwas = 23 Dec.",
        },
    ],
}
