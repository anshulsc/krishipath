"""AFO-book style chapters: farm economics (U07), extension (U08), agricultural engineering (U09) and
the Prelims lessons on machinery, business, institutions and laws (P04.T03 to P04.T05).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts AECO141, AECO241, AECO242, AECO341,
AECO342, FMP211, AEXT191, AEXT391, AEXT392, AENG151, AENG252, AENG352 (www.eagri.org), U07*, U08*, U09*,
GH* in book_build/01_sources/text, and for current official numbers the sourced figures of
book_build/04_chapters (support prices: PIB, 13 May 2026 and the RMS 2027-28 release).
"""

ECON_BASE = r"""
### Exam facts: farm management

| Term | Meaning |
|---|---|
| **Father of economics** | **Adam Smith**, *The Wealth of Nations*, **1776** |
| **Scarcity definition** | **Lionel Robbins, 1932** |
| **Welfare definition** | **Alfred Marshall, 1890** |
| **Microeconomics** | One person, farm or firm |
| **Macroeconomics** | The whole country (**Keynes, 1936**) |
| **Farm management** | Decides what, how and how much to grow for the **highest continuous profit** |

| Law | By or point |
|---|---|
| **Diminishing marginal utility** | **Gossen** (first law), Marshall |
| **Law of demand** | Price up, demand down |
| **Engel's law** | Food **share** falls as income rises |
| **Law of diminishing returns** | Each added unit of input gives less extra output |
| **Giffen goods** | Demand rises with price |

| Elasticity | Value |
|---|---|
| **Perfectly elastic** | Infinite |
| **Unitary** | 1 |
| **Inelastic** (foodgrain, salt) | Below 1 |
| **Perfectly inelastic** | 0 |

| Principle | Used to decide |
|---|---|
| **Law of variable proportions** (factor-product) | **How much** input |
| **Factor-factor (substitution)** | **How** to produce at least cost |
| **Product-product** | **What** to produce |
| **Equi-marginal returns** | Where to put **limited** money |
| **Opportunity cost** | Value of the **next best** use |
| **Comparative advantage** (**Ricardo**) | What each region should grow |

| Stage of production | Mark |
|---|---|
| **I** | Up to the highest **average product** |
| **II** | From there to **marginal product = 0**; the **rational** stage |
| **III** | Marginal product is **negative** |

$$\text{Best input level: } MVP = MFC \quad\text{or}\quad MPP = \frac{P_x}{P_y}$$
"""

PLANNING = r"""
### Farm planning and budgeting

A **farm plan** is a programme of the whole farm for the coming season. A **farm budget** puts it in money.

| Budget | Covers | Used when |
|---|---|---|
| **Enterprise budget** | One crop, per ha | Compare crops |
| **Partial budget** | Only what **changes** | Small change: new variety, hire or buy |
| **Complete budget** | **Whole farm** | New farm, big change |
| **Cash-flow budget** | Money in and out by month | Loan need |

| Partial budget: gain side | Loss side |
|---|---|
| Added returns | Added costs |
| Reduced costs | Reduced returns |

**Worked example (Partial budget):** Line sowing saves ₹800 of seed and adds ₹3,000 of grain per ha. The extra labour is ₹1,500. Net gain is (3,000 + 800) − 1,500 = ₹2,300 per ha. So the change pays.

### Best use of resources

$$\frac{MVP_1}{P_1} = \frac{MVP_2}{P_2} = \frac{MVP_3}{P_3}$$

- **Linear programming** finds the best plan under limits of land, water and money. **G. B. Dantzig** made it in **1947**.
- **Risk** can be measured; **uncertainty** cannot (**Frank Knight, 1921**).
- Ways to face risk: many crops, insurance, forward contract, reserve.

| Cost | Meaning |
|---|---|
| **Fixed** | Does not change with output: rent, tax, depreciation |
| **Variable** | Seed, fertiliser, labour |
| **Marginal** | Cost of one more unit |
| **Sunk** | Already spent |

| Depreciation method | Formula |
|---|---|
| **Straight line** | (Cost − junk value) ÷ life |
| **Diminishing balance** | A fixed % of the value left |
| **Sum of digits** | (Cost − junk) × years left ÷ sum of years |

**Worked example (Depreciation):** A pump costs ₹50,000, lasts 10 years and has ₹5,000 junk value. Yearly depreciation is 45,000 / 10 = ₹4,500.

| Efficiency measure | Formula |
|---|---|
| **Gross income** | Yield × price |
| **Net income** | Gross income − total cost (C₂) |
| **Farm business income** | Gross income − Cost A₁ (A₂ for a tenant) |
| **Family labour income** | Gross income − Cost B₂ |
| **Benefit-cost ratio** | Gross return ÷ cost |
| **Farm investment income** | Farm business income − family labour value |

| Record | Shows |
|---|---|
| **Balance sheet (net worth)** | Assets and liabilities on **one day** |
| **Income statement** | Profit over a **period** |

$$\text{Current ratio} = \frac{\text{current assets}}{\text{current liabilities}}$$

| Project test | Accept if |
|---|---|
| **NPV** | Above **0** |
| **BCR** | Above **1** |
| **IRR** | Above the interest rate |
| **Payback** | Short (ignores time value) |

### One-liners: farm planning

- Small change on a farm needs a **partial** budget.
- Best plan under limits is found by **linear programming**.
- Balance sheet is for a **point of time**.
- Accept a project if NPV is **positive**.
- Opportunity cost is the **next best** use given up.
"""

SYSTEM_ECON = r"""
### Economics of farming systems

| Measure | Formula |
|---|---|
| **Rice-equivalent yield** | Yield × price of the crop ÷ price of rice |
| **Land equivalent ratio** | Sum of (mixed yield ÷ sole yield) |
| **System profit per day** | Net return ÷ 365 |
| **Employment** | Man-days per ha |

**Worked example (Rice-equivalent yield):** Gram gives 2 t/ha at ₹58 per kg. Rice sells at ₹24 per kg. Rice-equivalent yield is 2 × 58 / 24 = 4.83 t/ha.

| System | Strong point | Weak point |
|---|---|---|
| **Crops only** | Simple | Income once or twice a year |
| **Crop + dairy** | **Daily income**, manure | Labour, fodder |
| **Crop + poultry** | Quick return | Disease, price fall |
| **Rice + fish** | Pest control, extra protein | Needs water |
| **Crop + fruit** | Good income later | Long wait |
| **Mushroom, bee** | Little land | Skill, market |

| Relation between enterprises | Meaning | Example |
|---|---|---|
| **Complementary** | One **helps** the other | Pulse before cereal; crop and dairy |
| **Supplementary** | Uses spare time, no harm | Small poultry, bees |
| **Competitive** | One grows **at the cost** of the other | Wheat and gram |
| **Joint product** | Come together | Grain and straw |

| Economy | Meaning |
|---|---|
| **Economies of scale** | Cost per unit falls as size grows |
| **Economies of scope** | Many products together cost less |

- **Inverse relation**: small farms often give more yield per ha, as **A. K. Sen (1962)** noted.

### One-liners: economics of systems

- Dairy gives **regular** income.
- Grain and straw are **joint products**.
- Compare systems by **equivalent yield**.
- Bees are a **supplementary** and also a helpful enterprise.
"""

# U07.T03.S01 has its own MSP and cost tables, so it leaves these out.

EXTENSION_FACTS = r"""
### Exam facts: agricultural extension

| Fact | Answer |
|---|---|
| Word extension | From Latin *extendere*: *tensio* (stretch), *ex* (out) |
| First use | **Cambridge, 1873**; **James Stuart** is the father of university extension |
| Father of extension in the USA | **Seaman A. Knapp**; Smith-Lever Act, **1914** |
| Father of extension in India | **K. N. Singh**; also **Y. P. Singh** in some books |
| Father of demonstration | **Seaman A. Knapp** |

| Early Indian work | Person | Year |
|---|---|---|
| **Sevagram** | **M. K. Gandhi** | 1920 (Wardha, 1936) |
| **Sriniketan** | **Rabindranath Tagore**, L. K. Elmhirst | **1921** |
| **Marthandam** | **Spencer Hatch** (YMCA) | **1921** |
| **Gurgaon** | **F. L. Brayne** | **1920-27** |
| **Baroda** | **V. T. Krishnamachari** | 1932 |
| **Firka** (Madras) | **T. Prakasam** | **1946** |
| **Nilokheri** (**Mazdoor Manzil**) | **S. K. Dey** | **1948** |
| **Etawah pilot project** | **Albert Mayer** | **1948** |
| **Grow More Food Campaign** | | **1942-43** |

| Programme | Year |
|---|---|
| **Community Development Programme** | **2 October 1952** |
| **National Extension Service** | **2 October 1953** |
| **Panchayati Raj** (**Balwant Rai Mehta**, 1957) | **2 October 1959**, Nagaur, Rajasthan |
| **IADP** (package programme) | **1960-61** |
| **IAAP** | **1964-65** |
| **HYVP** | **1966-67** |
| **SFDA, MFAL** | 1971 |
| **Training and Visit (T&V)** | **1974**; **Daniel Benor** |
| **KVK** | **1974** |
| **TRYSEM** | **1979** |
| **Lab to Land** | **1979** |
| **IRDP** | 1978-79; all blocks 2 October 1980 |
| **DWCRA** | 1982 |
| **NATP, ATMA** | 1998; ATMA in all states 2005-06 |
| **Kisan Call Centre** | **21 January 2004**; **1800-180-1551** |

| Diffusion of innovations (**E. M. Rogers**) | % |
|---|---|
| **Innovators** | **2.5** |
| **Early adopters** | **13.5** |
| **Early majority** | **34** |
| **Late majority** | **34** |
| **Laggards** | **16** |

- **Adoption stages**: awareness, interest, evaluation, trial, adoption. **Memory aid:** **AIETA**.
- **Teaching steps** (**Wilson and Gallup**): attention, interest, desire, conviction, action, satisfaction.
- **Communication model**: SMCR (**Berlo, 1960**): source, message, channel, receiver.
- **Cone of experience**: **Edgar Dale**.

| Method | Kind |
|---|---|
| **Farm visit, office call, letter** | **Individual** |
| **Demonstration, group talk, field day** | **Group** |
| **Radio, TV, newspaper, fair** | **Mass** |
| **Method demonstration** | How to do: "**learning by doing**" |
| **Result demonstration** | Shows the **worth**: "**seeing is believing**" |
"""

EVALUATION = r"""
### Exam facts: evaluation

- **Evaluation** finds how far the aims of a programme were met. **Monitoring** is a watch kept **during** the work.

| Type | When |
|---|---|
| **Ex-ante** | Before |
| **Formative (concurrent)** | During |
| **Summative (terminal)** | At the end |
| **Impact (ex-post)** | Some time after |

| Tool | Point |
|---|---|
| **Bennett's hierarchy (1975)** | Seven steps: inputs, activities, participation, reactions, KASA change, practice change, end results |
| **Logical framework** | Goal, purpose, output, activity |
| **SWOT** | Strength, weakness, opportunity, threat |
| **PERT, CPM** | Time of tasks |
| **Kirkpatrick** | Training: reaction, learning, behaviour, results |

| Scale | By |
|---|---|
| **Equal-appearing intervals** | **Thurstone, 1929** |
| **Summated rating** | **Likert, 1932** |
| **Cumulative scale** | **Guttman** |
| **Semantic differential** | **Osgood** |
| **Sociometry** | **Moreno** |

- **Validity**: it measures what it should. **Reliability**: it gives the same result again.
- **PRA** and **RRA**: **Robert Chambers**. Tools: transect walk, social map, Venn diagram, matrix ranking.
"""

SURVEYS = r"""
### Socio-economic surveys

| Survey | Body | Point |
|---|---|---|
| **Agriculture Census** | Ministry of Agriculture | Every **5 years** since **1970-71**; land **holdings** |
| **Situation Assessment Survey** | **NSO** (77th round, 2019) | Farm families: income, debt |
| **AIDIS** | NSO | Debt and investment |
| **HCES** | NSO | Spending on goods |
| **PLFS** | NSO, since 2017 | Jobs |
| **Population Census** | Registrar General | Cultivators, farm labourers |
| **SECC** | 2011 | Social and caste data |
| **NAFIS** | NABARD, 2016-17 and 2021-22 | Rural finance |

| SAS 2019 (July 2018 to June 2019) | Value |
|---|---|
| **Monthly income per farm family** | **₹10,218** (₹8,337 if own inputs and family labour are also costed) |
| From **wages** | ₹4,063 |
| From **crops** | ₹3,798 |
| From animals | ₹1,582 |
| **Families in debt** | **50.2%** |
| **Average loan** | **₹74,121** |

- A **farm household** in SAS 2019 is one with produce worth more than **₹4,000** a year and one member self-employed in farming.

### Steps of a survey

| Step | Work |
|---|---|
| **1. Aim** | What to find |
| **2. Population and sample** | Who |
| **3. Schedule or questionnaire** | How to ask |
| **4. Pre-test** | Try it on a few |
| **5. Field work** | Collect |
| **6. Code, study, report** | Use |

| Sampling | How |
|---|---|
| **Simple random** | Each has the same chance |
| **Stratified** | Split into groups first |
| **Systematic** | Every k-th unit |
| **Cluster, multistage** | District, block, village, family |
| **Purposive, snowball, quota** | **Non-random** |

- **Schedule** is filled by the **interviewer**; **questionnaire** by the **person** asked.
- **Primary data** is fresh. **Secondary data** is taken from others.

| Landless labourer: law or scheme | Year |
|---|---|
| **Minimum Wages Act** | 1948 (now Code on Wages, 2019) |
| **Bonded Labour System (Abolition) Act** | 1976 |
| **MGNREGA** | 2005; **VB-G RAM G Act** from 1 July 2026 |
| **e-Shram** | 2021 |

### One-liners: surveys

- Agriculture Census counts **operational holdings**.
- Half of India's farm families are **in debt** (SAS 2019).
- Biggest source of income of farm families in 2018-19: **wages**.
- Socio-economic status scale for villages: **Pareek and Trivedi, 1964**.
"""

FARMER_STATUS = r"""
### Farmers by size of land

| Class | Size (ha) | Share of holdings, 2015-16 (%) | Share of area (%) | Average size (ha) |
|---|---|---|---|---|
| **Marginal** | **Below 1** | **68.5** | 24.0 | **0.38** |
| **Small** | **1 to 2** | 17.6 | 22.9 | 1.40 |
| **Semi-medium** | **2 to 4** | 9.6 | 23.8 | 2.69 |
| **Medium** | **4 to 10** | 3.8 | 20.2 | 5.72 |
| **Large** | **10 and above** | **0.6** | 9.1 | **17.07** |
| **All** | | 100 | 100 | **1.08** |

[[fig]]

- **Small and marginal** farmers hold about **86%** of holdings and **47%** of the area.
- Holdings: about **14.65 crore**. Average size fell from **2.28 ha** (1970-71) to **1.08 ha**.

| Group | Number |
|---|---|
| **Cultivators** | 11.88 crore |
| **Agricultural labourers** | **14.43 crore**, about **55%** of farm workers |
| All farm workers | 26.31 crore, **54.6%** of all workers |

| Problem of small farmers | Answer |
|---|---|
| Little land, many pieces | **Consolidation (chakbandi)**, group farming |
| Little credit | **Kisan Credit Card (1998, R. V. Gupta)** |
| Weak bargaining | **FPO**, co-operatives |
| Risk | PMFBY |
| Low income | **PM-KISAN**: ₹6,000 a year in 3 parts (from **December 2018**) |
| Old age | PM Kisan Maandhan: ₹3,000 a month after 60 |

| Land reform | Point |
|---|---|
| **Zamindari abolition** | 1950s |
| **Tenancy reform** | **Operation Barga**, West Bengal, 1978 |
| **Land ceiling** | 1960s, 1972 |
| **Bhoodan** | **Vinoba Bhave, 18 April 1951, Pochampally** |

### One-liners: farmer groups

- Marginal farmer has less than **1 ha**; small farmer **1 to 2 ha**.
- Average holding in India: **1.08 ha**.
- PM-KISAN gives **₹6,000** a year.
- Bhoodan movement: **Vinoba Bhave**.
"""

AFO_REPLACE = {
    "U07.T01.S02": PLANNING,
    "U07.T01.S03": SYSTEM_ECON,
    "U08.T02.S01": SURVEYS,
    "U08.T02.S02": FARMER_STATUS,
}
AFO_APPEND = {
    "U07.T01.S01": ECON_BASE,
    "U08.T01.S01": EXTENSION_FACTS,
    "U08.T01.S02": EVALUATION,
}
