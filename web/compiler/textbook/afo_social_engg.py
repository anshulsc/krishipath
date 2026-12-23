"""AFO-book style chapters: farm economics (U07), extension (U08), agricultural engineering (U09) and
the Prelims lessons on machinery, business, institutions and laws (P04.T03 to P04.T05).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts AECO141, AECO241, AECO242, AECO341,
AECO342, FMP211, AEXT191, AEXT391, AEXT392, AENG151, AENG252, AENG352 (www.eagri.org), U07*, U08*, U09*,
GH* in book_build/01_sources/text, and for current official numbers the sourced figures of
book_build/04_chapters (support prices: PIB, 13 May 2026 and the RMS 2027-28 release).
"""
from afo_agronomy import FARMING_SYSTEMS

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

MARKETING = r"""
### Agricultural marketing

| Function | Work |
|---|---|
| **Exchange** | Buying, selling |
| **Physical** | Storage (**time** use), transport (**place** use), processing (**form** use) |
| **Facilitating** | Grading, finance, risk, news |

| Term | Meaning |
|---|---|
| **Marketable surplus** | Produce **left after** family needs |
| **Marketed surplus** | Produce **really sold**; can be more, less or equal |
| **Marketing margin** | Profit of middlemen |
| **Price spread** | Consumer price − farmer price |
| **Producer's share** | Farmer price ÷ consumer price × 100 |

$$\text{Marketing efficiency (Acharya)} = \frac{\text{net price to farmer}}{\text{marketing cost} + \text{margin}}$$

**Worked example (Farmer's share):** The farmer gets ₹12 per kg of tomato and the buyer pays ₹30. Farmer's share is 12 / 30 × 100 = 40%. Price spread is ₹18.

| Market | Sellers | Price |
|---|---|---|
| **Perfect competition** | Many, same goods | Taker |
| **Monopoly** | **One** | Maker |
| **Oligopoly** | A few | Watch each other |
| **Monopsony** | **One buyer** | |
| **Monopolistic competition** | Many, different brands | |

### Strategy

| Four Ps (**McCarthy**) | Farm example |
|---|---|
| **Product** | Graded, packed fruit |
| **Price** | MSP, premium for organic |
| **Place** | e-NAM, farmers' market |
| **Promotion** | Brand, GI tag |

| Reform | Year |
|---|---|
| **Agricultural Produce (Grading and Marking) Act: AGMARK** | **1937** |
| **DMI** (Directorate of Marketing and Inspection), Faridabad | **1935** |
| **Model APMC Act** | 2003 |
| **e-NAM** | **14 April 2016** |
| **Model APLM Act** | 2017 |
| **Contract Farming Model Act** | 2018 |
| **10,000 FPO scheme** | 2020 |

| Farmers' market | State |
|---|---|
| **Apni Mandi** | **Punjab** (first, 1987), Haryana |
| **Rythu Bazar** | Andhra Pradesh, Telangana |
| **Uzhavar Sandhai** | Tamil Nadu |
| **Shetkari Bazar** | Maharashtra |
| **Krushak Bazar** | Odisha |

### One-liners: marketing

- Storage gives **time** utility; transport gives **place** utility.
- Marketable surplus is what the farmer **can** sell.
- One buyer in a market is **monopsony**.
- Father of modern marketing: **Philip Kotler**.
- NIAM is at **Jaipur**.
"""

INTELLIGENCE = r"""
### Market intelligence

**Market information** is facts: price, arrival, stock. **Market intelligence** is those facts **studied and used** to decide what to grow, when to sell and where.

| Need | Source |
|---|---|
| **Daily mandi price** | **AGMARKNET** (2000), e-NAM |
| **Crop forecast** | Directorate of Economics and Statistics, **FASAL**, Mahalanobis National Crop Forecast Centre |
| **Futures price** | **NCDEX** (2003), **MCX** (2003) |
| **World price** | FAO Food Price Index, World Bank Pink Sheet |
| **Export need** | APEDA, DGFT |

| Quality of good information | Meaning |
|---|---|
| **Full** | Price, grade, arrivals |
| **Right** | True |
| **In time** | Before the sale |
| **Clear** | In the farmer's language |

| Forecast method | Use |
|---|---|
| **Moving average** | Smooths short ups and downs |
| **Seasonal index** | Shows cheap and dear months |
| **ARIMA** | Time series |
| **Regression** | Price on arrivals, rain, income |

$$\text{Weighted average price} = \frac{\sum (\text{quantity} \times \text{price})}{\sum \text{quantity}}$$

**Worked example (Weighted price):** 10 q sells at ₹2,000, 20 q at ₹2,100 and 30 q at ₹1,900. The average is (20,000 + 42,000 + 57,000) / 60 = ₹1,983 per q.

| Term | Meaning |
|---|---|
| **Spot market** | Goods and money change hands now |
| **Forward contract** | Private promise for a later date |
| **Futures contract** | Standard promise on an **exchange** |
| **Option** | Right, **not a duty**, to buy (call) or sell (put) |
| **Hedging** | Cuts the risk of price change |
| **Speculation** | Takes the risk for profit |
| **Basis** | **Spot price − futures price** |

- **SEBI** controls commodity exchanges since **2015**, when the Forward Markets Commission joined it.

### One-liners: market intelligence

- AGMARKNET gives **mandi prices**.
- Hedging **reduces** price risk.
- Basis = spot − **futures**.
- Option gives a **right**, not a duty.
"""

PRICE_CHANGE = r"""
### Why farm prices move

| Kind of change | Length | Cause | Example |
|---|---|---|---|
| **Short-term** | Hours, days | Arrivals, strike | Vegetables |
| **Seasonal** | Within a year | **Low at harvest**, high before the next one | Wheat, onion |
| **Cyclical** | Some years | Farmers follow last year's price | Potato, sugarcane, pigs |
| **Annual** | Year to year | Rain, area | Pulses |
| **Secular (trend)** | 10 years or more | Population, income | General rise |
| **Irregular** | Any time | Flood, war, virus | |

[[fig]]

- **Cobweb theorem** (**Nicholas Kaldor, 1934**) explains price cycles: this year's crop depends on **last year's price**.

| Cobweb | Slopes | Result |
|---|---|---|
| **Convergent** | Supply less elastic than demand | Settles |
| **Divergent** | Supply more elastic than demand | Swings grow |
| **Continuous** | Equal | Goes on; swings stay the same |

[[fig]]

### Cost of price swings

| Who | Loss |
|---|---|
| **Farmer** | Distress sale, debt |
| **Buyer** | Costly food |
| **Mill** | Unsure supply |
| **Country** | Inflation, more subsidy |

**Worked example (Storage decision):** Onion sells at ₹1,200 per q in April and ₹2,000 in August. Storage costs ₹200 and 20% is lost. From 1 q you sell 0.8 q for ₹1,600. Net is ₹1,400, so storing gains ₹200 per q.

[[fig]]

| Way to steady prices | Scheme |
|---|---|
| **Buffer stock** | FCI; NAFED for onion, pulses |
| **Support price** | MSP |
| **Price Stabilisation Fund** | 2014-15 |
| **Market Intervention Scheme** | Crops without MSP |
| **Storage loan** | e-NWR, warehouse receipt (**WDRA**, 2007 Act) |

### One-liners: price changes

- Farm prices are lowest just **after harvest**.
- Cobweb model fits **potato and sugarcane**.
- Demand for food is **inelastic**, so a small fall in supply raises the price a lot.
- CPI measures **retail** prices; WPI measures **wholesale** prices.
"""

COOPERATIVES = r"""
### Co-operatives

A **co-operative (सहकारी समिति)** is a free union of people who own and run a business together. The rule is **one member, one vote**. The first modern one was the **Rochdale Pioneers, England, 1844**.

| Year | Event in India |
|---|---|
| **1904** | **Co-operative Credit Societies Act** |
| **1912** | Second Act: also non-credit societies and unions |
| **1915** | Maclagan Committee |
| **1919** | Co-operation becomes a **state subject** |
| **1946** | **Anand (Amul)**: **Tribhuvandas Patel**, then **Verghese Kurien** |
| **1954** | All India Rural Credit Survey (**Gorwala**): "Co-operation has failed, but it must succeed" |
| **1958** | **NAFED** |
| **1963** | **NCDC** |
| **1965** | **NDDB**, Anand |
| **1967** | **IFFCO** |
| **1970** | **Operation Flood** |
| **1980** | **KRIBHCO** |
| **1982** | **NABARD** (**12 July**), on the advice of the **Sivaraman** Committee |
| **2002** | Multi-State Co-operative Societies Act (changed 2023) |
| **2011** | **97th Amendment**: right to form co-operatives, Articles 19(1)(c) and **43B** |
| **2021** | **Ministry of Co-operation** (6 July) |
| **2025** | **International Year of Co-operatives**; National Co-operation Policy; **Tribhuvan Sahkari University, Anand** |

| Short- and medium-term credit | Long-term credit |
|---|---|
| **State Co-operative Bank** (top) | State Co-operative Agriculture and Rural Development Bank |
| **District Central Co-operative Bank** | Primary bank or branch |
| **PACS** (village) | |

| Seven principles (ICA, 1995) |
|---|
| Open membership; democratic control; members' money; independence; education; co-operation among co-operatives; care for community |

| Type | Example |
|---|---|
| **Credit** | PACS |
| **Marketing** | NAFED, HAFED |
| **Dairy** | Amul (GCMMF) |
| **Input** | IFFCO, KRIBHCO |
| **Processing** | Sugar mills of Maharashtra |
| **Consumer** | NCCF |

- Raiffeisen model (**Germany**): unlimited liability, small village. **F. Nicholson** of Madras advised it in **1895**.
- **VAMNICOM** is at **Pune**. **Tribhuvan Sahkari University** is at **Anand** (2025).

### One-liners: co-operatives

- First Co-operative Act of India: **1904**.
- Father of the White Revolution: **Verghese Kurien**.
- One member has **one vote**, whatever the shares.
- NABARD began on **12 July 1982**.
- PACS works at the **village** level.
"""

PRICE_START = r"""
### Agricultural price policy

- **Agricultural Prices Commission** was set up in **January 1965** on the advice of the **L. K. Jha** Committee. First chairman: **M. L. Dantwala**. It became **CACP** in **1985**.
- **CACP** advises **MSP** for **22** crops and **FRP** for sugarcane. The **CCEA** approves it.

| Group | Crops with MSP |
|---|---|
| **7 cereals** | Paddy, wheat, maize, jowar, bajra, ragi, barley |
| **5 pulses** | Gram, tur, moong, urad, masur |
| **7 oilseeds** | Groundnut, mustard, soybean, sesame, sunflower, safflower, niger |
| **Commercial** | Cotton, copra, jute; **sugarcane has FRP** |

"""

# U07.T03.S01 has its own MSP and cost tables, so it leaves these out.
PRICE_TABLES = r"""| MSP, kharif 2026-27 (₹/q) | | MSP, rabi 2027-28 (₹/q) | |
|---|---|---|---|
| **Paddy (common)** | **2,441** | **Wheat** | **2,610** |
| Paddy (Grade A) | 2,461 | Barley | 2,286 |
| Maize | 2,410 | **Gram** | **5,958** |
| Bajra | 2,900 | Lentil | 7,390 |
| Ragi | 5,205 | **Mustard** | **6,613** |
| Tur | 8,450 | Safflower | 7,215 |
| **Moong** | **8,780** | | |
| Urad | 8,200 | | |
| Groundnut | 7,517 | | |
| Soybean | 5,708 | | |
| Cotton (medium) | 8,267 | | |

| Cost | Has |
|---|---|
| **A₁** | All paid-out costs and depreciation |
| **A₂** | A₁ + rent of leased land |
| **A₂ + FL** | A₂ + **family labour**; MSP is at least **1.5 times** this |
| **C₂** | All, with rent of own land and interest on own capital |

"""

PRICE_WORDS = r"""| Price word | Meaning |
|---|---|
| **MSP** | Floor price |
| **Procurement price** | Price for buying for the pool |
| **Issue price** | Price to states for PDS |
| **FRP** | Least price mills must pay for cane |
| **SAP** | State's own cane price (UP, Punjab, Haryana) |

- **PM-AASHA (2018)** has PSS, PDPS, PSF and MIS.

### One-liners: price policy

- MSP is **advised** by CACP and **approved** by CCEA.
- MSP is based on **A₂ + FL × 1.5**.
- Swaminathan Commission asked for **C₂ + 50%**.
- First MSP was for **wheat**, 1966-67.
"""

PRICE_POLICY = PRICE_START + PRICE_TABLES + PRICE_WORDS

INSURANCE = r"""
### Crop insurance facts

| Year | Scheme |
|---|---|
| **1972-73** | First trial: H-4 cotton, Gujarat (**V. M. Dandekar** is called the father of crop insurance in India) |
| **1979** | Pilot Crop Insurance Scheme |
| **1985** | **Comprehensive Crop Insurance Scheme (CCIS)** |
| **1999-2000** | **National Agricultural Insurance Scheme (NAIS)** |
| **2002** | **Agriculture Insurance Company of India** |
| **2007** | Weather-Based Crop Insurance |
| **2010** | Modified NAIS |
| **18 February 2016** | **Pradhan Mantri Fasal Bima Yojana**, from kharif 2016 |

| Farmer's share under PMFBY | % of sum insured |
|---|---|
| **Kharif** food and oilseed crops | **2** |
| **Rabi** food and oilseed crops | **1.5** |
| **Commercial and horticultural** crops | **5** |

- The rest is shared **50 : 50** by Centre and State; **90 : 10** in the North-East and Himalayan states.
- It has been **voluntary** for loan-taking farmers since **kharif 2020**.
- Loss is told within **72 hours**.

$$\text{Claim} = \frac{\text{threshold yield} - \text{actual yield}}{\text{threshold yield}} \times \text{sum insured}$$

**Worked example (Claim):** Threshold yield is 4.0 t/ha, actual yield is 3.0 t/ha and the sum insured is ₹60,000. The claim is (1.0 / 4.0) × 60,000 = ₹15,000.
"""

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

TRAINING = r"""
### Training of extension workers

| Kind | When |
|---|---|
| **Pre-service** | Before the job |
| **Induction (orientation)** | Just after joining |
| **In-service (refresher)** | During the job |
| **Foundation** | For new officers |
| **Career development** | For higher posts |

| Institute | Place | Trains |
|---|---|---|
| **MANAGE** (1987) | **Hyderabad** | Senior extension officers; PGDAEM, DAESI |
| **EEI** | **Nilokheri (1959), Rajendranagar, Anand, Jorhat** | Middle level |
| **SAMETI** | Each state | State staff |
| **ATMA** | District | Block teams, farmers |
| **KVK** | District | Farmers, youth, field staff |
| **NIRD&PR** | Hyderabad | Rural development staff |
| **Farmers' Training Centre** | District (1966-67) | Farmers in HYV |
| **RSETI** | District; led by banks | Rural youth, 10 to 45 days |
| **IGNOU** | Delhi | Distance courses |
| **ICAR-NAARM** (1976) | **Hyderabad** | Scientists |

| Step of training | Point |
|---|---|
| **1. Need study** | Gap = needed skill − present skill |
| **2. Aim** | Knowledge, skill, attitude |
| **3. Plan** | Topic, method, trainer |
| **4. Do** | More practice, less lecture |
| **5. Evaluate** | Kirkpatrick's four levels |

| Method | Best for |
|---|---|
| **Lecture** | Facts |
| **Method demonstration** | **Skill** |
| **Role play** | Attitude |
| **Case study** | Problem solving |
| **Brainstorming** (**Osborn**) | New ideas |
| **T-group (sensitivity)** | Working with others |
| **Buzz session (Phillips 66)** | 6 people, 6 minutes |

- **DAESI**: one-year diploma for **input dealers**, by MANAGE.
- **AC&ABC scheme** (**2002**): free training and bank loan with subsidy for farm graduates.
- **STRY**: skill training of rural youth, about 7 days.

### One-liners: training

- MANAGE is at **Hyderabad**.
- Best way to teach a skill: **method demonstration**.
- Training fills the gap between **what is** and **what should be**.
- Brainstorming was made by **Alex Osborn**.
"""

KVK = r"""
### Krishi Vigyan Kendra

| Fact | Answer |
|---|---|
| **First KVK** | **Puducherry, 1974**, under TNAU |
| **Committee** | **Mohan Singh Mehta** (1973) |
| **Number** | **731** (ICAR page, December 2026) |
| **Controlled by** | 11 **ATARIs** (Agricultural Technology Application Research Institutes) |
| **Money** | **100%** by the Government of India through ICAR |
| **Hosts** | Agricultural universities (most), ICAR institutes, NGOs, state departments |
| **Principle** | **Learning by doing, teaching by doing** |

| Work | What it does | Where |
|---|---|---|
| **On-farm testing (OFT)** | Finds what fits the place | Farmer's field |
| **Frontline demonstration (FLD)** | Shows the best yield of new technology | Farmer's field; **0.4 ha** each |
| **Training** | Farmers, women, **rural youth**, extension workers | KVK and village |
| **Seed, plants, fingerlings** | Good starting material | KVK farm |
| **Advice** | Phone, app, weather bulletins | |
| **Soil test** | Soil health cards | |

| Staff | Number |
|---|---|
| **Senior scientist and head** | 1 |
| **Subject matter specialists** | 6 |
| **Total** | **16** |

| Point | OFT | FLD |
|---|---|---|
| Aim | **Test** and refine | **Show** |
| Run by | Farmer with scientist | Scientist |
| Technology | Not yet proved there | Proved |

| Other first-line projects of ICAR | Year |
|---|---|
| **National Demonstration** | **1965** |
| **Operational Research Project** | 1974-75 |
| **Lab to Land** | 1979 |
| All joined to KVK | **1992** |

- **Farmer FIRST** (2016), **ARYA** (youth, 2015), **NICRA** (climate, 2011) and **CFLD** (pulses, oilseeds) also work through KVKs.

### One-liners: KVK

- First KVK: **Puducherry, 1974**.
- KVK teaches by **work experience**.
- KVKs are guided by **ATARI**.
- OFT **tests**; FLD **shows**.
"""

NGO_SHG = r"""
### NGOs

| NGO | Place | Known for |
|---|---|---|
| **BAIF** (Manibhai Desai, 1967) | Pune | Cattle breeding, wadi |
| **PRADAN** (1983) | New Delhi | SHGs, livelihoods |
| **MYRADA** (1968) | Bengaluru | **First SHGs, mid-1980s** |
| **SEWA** (**Ela Bhatt, 1972**) | Ahmedabad | Women workers |
| **MSSRF** (1988) | Chennai | Village knowledge centres |
| **AKRSP** | Gujarat | Water |
| **Digital Green** (2008) | | Farmer videos |

### Self-help groups

A **self-help group (स्वयं सहायता समूह)** has **10 to 20** members who save, lend to each other and then take a bank loan.

| Fact | Answer |
|---|---|
| **Model** | **Grameen Bank**, Bangladesh, **Muhammad Yunus** (1976; Nobel Peace Prize 2006) |
| **SHG-Bank Linkage** | **NABARD, 1992**; 500 groups at first |
| **Micro-finance** | Small loans without security |
| **NRLM (DAY-NRLM)** | **2011**; from SGSY (1999) |
| **Kudumbashree** | **Kerala, 1998** |
| **Lakhpati Didi** | ₹1 lakh a year per woman |

| Panchasutra (five rules) |
|---|
| Regular meetings, regular saving, regular lending, timely repayment, up-to-date books |

| Stage of a group (**Tuckman, 1965**) | Meaning |
|---|---|
| **Forming** | Meet |
| **Storming** | Quarrel |
| **Norming** | Make rules |
| **Performing** | Work well |
| **Adjourning** | End |

| Point | SHG | JLG |
|---|---|---|
| Size | 10 to 20 | **4 to 10** |
| Saving | Must | Not needed |
| Loan | To the group | To each member; **all stand guarantee** |

| Point | FPO | FIG |
|---|---|---|
| Form | Company or co-operative | Informal |
| Work | Bulk buying, selling | Shared interest in one crop |

### One-liners: NGOs and SHGs

- Father of micro-credit: **Muhammad Yunus**.
- SHG-bank linkage began in **1992** through **NABARD**.
- SHG has **10 to 20** members.
- Kudumbashree is in **Kerala**.
- SEWA was started by **Ela Bhatt**.
"""

ENGG_BASE = r"""
### Agricultural engineering at a glance

| Unit | Equal to |
|---|---|
| **1 metric hp** | **75 kg m/s = 735.5 W** |
| **1 British hp** | 746 W |
| **1 man** | About **0.1 hp** (75 W) |
| **1 bullock** | About **0.5 hp** |
| **1 ha** | 10,000 m² = 2.47 acres |

| Tillage | Implement |
|---|---|
| **Primary** | **Mouldboard plough, disc plough**, subsoiler, desi plough |
| **Secondary** | Harrow, cultivator, planker, rotavator |

| Machine | Work |
|---|---|
| **Seed drill** | Sows in lines |
| **Zero-till drill, Happy Seeder** | Sows wheat without ploughing; Happy Seeder sows into **straw** |
| **Combine** | Cuts, threshes and cleans |
| **Knapsack sprayer** | 12 to 16 L; carried on the back |
| **Biogas** | **50 to 65% methane** |

$$\text{Field capacity (ha/h)} = \frac{\text{width (m)} \times \text{speed (km/h)} \times \text{efficiency}}{10}$$

**Worked example (Field capacity):** A 2 m cultivator moves at 5 km/h with 80% efficiency. It covers 2 × 5 × 0.8 / 10 = 0.8 ha/h.

### One-liners: engineering

- Depth of ploughing is raised with the **three-point hitch**.
- PTO speed of a tractor: **540 or 1,000 rpm**.
- Biogas is mostly **methane**.
- ICAR-CIAE is at **Bhopal**.
- Tractor testing is done at **Budni (Madhya Pradesh)**.
"""

FARM_POWER = r"""
### Exam facts: farm power

| Point | Petrol engine (SI) | Diesel engine (CI) |
|---|---|---|
| **Firing** | **Spark plug** | **Heat of compression** |
| **Compression ratio** | **6 to 10 : 1** | **14 to 22 : 1** |
| **Fuel comes by** | Carburettor | **Injector** |
| **Thermal efficiency** | 25 to 32% | **32 to 38%** |
| **Made by** | **Nikolaus Otto, 1876** | **Rudolf Diesel, 1892** |

- **Four-stroke** order: **suction, compression, power, exhaust**. One power stroke comes in **two** turns of the crankshaft; in a two-stroke engine, in **one** turn.

$$\text{IHP} = \frac{P \, L \, A \, N \, n}{4500} \quad (N/2 \text{ for four-stroke}) \qquad \text{BHP} = \frac{2\pi N T}{4500}$$

$$\text{Mechanical efficiency} = \frac{BHP}{IHP} \times 100$$

| Part | Work |
|---|---|
| **Flywheel** | Keeps speed even |
| **Clutch** | Joins or parts engine and gearbox |
| **Differential** | Lets rear wheels turn at different speeds |
| **PTO** | Drives machines |
| **Governor** | Holds engine speed |
| **Radiator** | Cools |

| Power on Indian farms | Point |
|---|---|
| **Farm power, 2021-22** | About **3.05 kW/ha** |
| **Main source now** | **Tractor** |
| **First tractor made in India** | Eicher, 1959-60 |
| **Drawbar hp** | About 60 to 70% of engine hp |
"""

MACHINERY = r"""
### Farm machinery

| Plough part | Work |
|---|---|
| **Share** | Cuts |
| **Mouldboard** | Turns |
| **Landside** | Bears side push |
| **Frog** | Holds all three |
| **Coulter** | Cuts ahead |

| Mouldboard bottom | Soil |
|---|---|
| **General purpose** | Most soils |
| **Stubble** | Old cropped land |
| **Sod (breaker)** | Grass land |
| **Slat** | Sticky soil |

| Disc plough | Value |
|---|---|
| **Disc diameter** | 60 to 90 cm |
| **Disc angle** | **42 to 45°** (some books 47°) |
| **Tilt angle** | **15 to 25°** |

[[fig]]

| Task | Machine |
|---|---|
| **Levelling** | **Laser land leveller** |
| **Sowing** | Seed-cum-fertiliser drill, raised-bed planter, pneumatic planter |
| **Rice planting** | Transplanter, drum seeder |
| **Weeding** | Cono weeder, wheel hoe, power weeder |
| **Spraying** | Knapsack, power, boom, air-blast, **drone** |
| **Harvest** | Reaper, reaper-binder, combine |
| **Threshing** | Thresher: spike tooth, rasp bar, hammer mill |
| **Straw** | Happy Seeder, Super Seeder, baler, straw reaper |

| Seed metering | Fits |
|---|---|
| **Fluted roller** | Wheat, rice |
| **Cell or plate** | Maize, cotton |
| **Air suction** | Precise single seed |

**Worked example (Drill calibration):** A drill has 9 rows, 20 cm apart. Width is 1.8 m. The wheel is 1.2 m across, so one turn covers 3.77 m and 3.77 × 1.8 = 6.79 m². In 20 turns it drops 1.36 kg of seed over 135.7 m². Seed rate is 1.36 × 10,000 / 135.7 = 100 kg/ha.

$$\text{Draft (kgf)} = \text{width (cm)} \times \text{depth (cm)} \times \text{unit draft (kgf/cm}^2)$$

$$\text{Drawbar hp} = \frac{\text{draft (kgf)} \times \text{speed (m/s)}}{75}$$

### Design

- Points: strength, light weight, easy repair, safe, cheap, fit for women.
- **Factor of safety** = breaking stress ÷ working stress.
- Steps: need, drawing, prototype, test, change, make. Test codes come from **BIS**.

### One-liners: machinery

- Mouldboard plough **turns** the soil; disc plough suits **hard, dry, stony** land.
- Happy Seeder sows wheat into **standing rice straw**.
- Seed drill was made by **Jethro Tull, 1701**.
- Laser levelling saves about **20 to 25%** water.
"""

AUTOMATION = r"""
### Crop techniques and automation

| Technique | Gain |
|---|---|
| **Zero tillage** | Saves diesel, time (wheat a week or more early) |
| **Raised bed (FIRB)** | Saves **25 to 30%** water |
| **Direct-seeded rice** | Saves labour, less methane |
| **SRI** | 8 to 12-day seedlings, one per hill, 25 × 25 cm |
| **Laser levelling** | Even water |
| **Drip and fertigation** | Water and fertiliser saved |

| Tool | Use |
|---|---|
| **GPS / NavIC** | Finds place; auto-steer |
| **GIS** | Maps in layers |
| **Drone** | Spray, survey; 10 L tank covers about 0.4 ha in 7 to 10 min |
| **Sensor + IoT** | Soil water, weather, leaf colour |
| **Variable-rate machine** | Input by need |
| **Yield monitor** | Map of yield |
| **GreenSeeker** | **NDVI**: nitrogen need |
| **Robot** | Weeding, picking, milking |

$$NDVI = \frac{NIR - Red}{NIR + Red}$$

[[fig]]

| Scheme | Point |
|---|---|
| **SMAM** (2014-15) | Subsidy on machines, **custom hiring centres** |
| **Namo Drone Didi** (2023-24) | Drones for 15,000 women's groups; 80% subsidy, up to ₹8 lakh |
| **Digital Agriculture Mission** (2024) | AgriStack, Krishi Decision Support System |

- **Automation levels**: hand tool, animal, power machine, controlled machine, robot.

### One-liners: automation

- NDVI uses **red and near-infrared** light.
- India's own satellite navigation: **NavIC**.
- SRI began in **Madagascar**, by **Father Henri de Laulanié**, 1983.
- FIRB means **furrow-irrigated raised bed**.
"""

SWC_ENGG = r"""
### Soil and water conservation engineering

| Structure | Slope or rain | Key point |
|---|---|---|
| **Contour bund** | Up to 6%; below 600 to 700 mm rain | Stops run-off |
| **Graded bund** | 2 to 10%; more rain | Leads water away safely |
| **Bench terrace** | **16 to 33%** | Steps |
| **Broad-base terrace** | Up to 10% | Large farms |
| **Contour trench** | Hills, waste land | Trees |
| **Grassed waterway** | Outlet | Parabolic |
| **Check dam, drop spillway** | Gully | Drop up to 3 m |
| **Chute spillway** | Gully, 3 to 6 m drop | |
| **Drop-inlet (pipe) spillway** | Above 3 m, small flow | |

$$Q = \frac{C \, I \, A}{360}$$

- **Rational formula**: Q in m³/s, C run-off coefficient, I rain in mm/h, A area in ha.

**Worked example (Peak run-off):** C = 0.4, I = 90 mm/h and A = 20 ha. Q = 0.4 × 90 × 20 / 360 = 2 m³/s.

| Bund type | Vertical interval |
|---|---|
| **Ramser's formula** | VI = 0.3 (S/3 + 2) in metres |

$$HI = \frac{VI}{S} \times 100$$

**Worked example (Bund spacing):** Slope is 3%. VI = 0.3 × (3/3 + 2) = 0.9 m. HI = 0.9 × 100 / 3 = 30 m.

[[fig]]

| Survey tool | Measures |
|---|---|
| **Chain, tape** | Distance: Gunter's chain is **66 ft**, engineer's 100 ft, metric 20 or 30 m |
| **Compass** | Bearing |
| **Dumpy level** | **Height difference** |
| **Plane table** | Draws in the field |
| **Theodolite** | Angles |
| **Planimeter** | Area on a map |

| Slope class of gully | Depth |
|---|---|
| **Small** | Up to 1 m |
| **Medium** | 1 to 5 m |
| **Large** | Over 5 m |

### One-liners: conservation engineering

- Peak run-off: **rational formula**.
- Gunter's chain is **66 feet** long.
- Contour lines that are close show a **steep** slope.
- Bench terraces suit **steep** land.
"""

IRRIGATION_ENGG = r"""
### Irrigation and drainage engineering

| Pump | Point |
|---|---|
| **Centrifugal** | Most used; must be **primed**; suction lift about 6 m |
| **Submersible** | Motor and pump in the well; deep water |
| **Vertical turbine** | Deep wells |
| **Propeller** | Low head, large flow |
| **Jet** | Deep, small flow |
| **Reciprocating** | Hand pump |

$$\text{Water hp} = \frac{Q \, H}{75} \; (Q \text{ in L/s, } H \text{ in m}) \qquad \text{Brake hp} = \frac{\text{Water hp}}{\text{pump efficiency}}$$

**Worked example (Pump power):** 15 L/s is lifted 20 m with 60% efficiency. Water hp is 15 × 20 / 75 = 4. Brake hp is 4 / 0.6 = 6.7.

[[fig]]

| Pump law | Changes with speed N as |
|---|---|
| **Flow** | N |
| **Head** | N² |
| **Power** | N³ |

| Water measure | Fits |
|---|---|
| **V-notch weir (90°)** | **Small** flow: Q = 0.0138 H^2.5 (L/s, H in cm) |
| **Rectangular, Cipolletti weir** | Bigger flow; Cipolletti sides slope 1 : 4 |
| **Parshall flume** | Channels; small head loss |
| **Orifice** | Q = 0.61 × 10⁻³ × a × √(2gH) |
| **Current meter** | Rivers |

$$Q = A V \qquad V = \frac{1}{n} R^{2/3} S^{1/2}$$

- The second is **Manning's** formula. **Darcy's law** gives flow in soil: Q = K i A.

$$\text{Irrigation time: } q \times t = d \times A$$

- With q in ha-cm/h: **28 L/s ≈ 10 ha-cm/h**.

**Worked example (Time to irrigate):** A flow of 20 L/s must give 6 cm on 1 ha. Volume is 600 m³ = 6,00,000 L. Time is 6,00,000 / 20 = 30,000 s = 8.3 hours.

[[fig]]

| Drain | Point |
|---|---|
| **Tile** | Clay or PVC pipe, 1 to 1.5 m deep |
| **Mole** | Bullet-shaped tool in clay |
| **Interceptor** | Across a slope |
| **Relief** | Along the slope |

### One-liners: irrigation engineering

- Small flow is measured by the **V-notch**.
- Centrifugal pump must be **primed**.
- One cusec is **28.3 L/s**; one cumec is **1,000 L/s**.
- Darcy's law is for **flow through soil**.
"""

STRUCTURES = r"""
### Agricultural structures

| Structure | Point |
|---|---|
| **Farmstead** | On high, well-drained land near a road |
| **Cattle shed** | Tail-to-tail or head-to-head; long side **east-west** |
| **Poultry house** | Long side **east-west**; 1 to 2 sq ft per broiler |
| **Godown** | Damp-proof floor, rat-proof |
| **Silo pit, tower** | Silage |
| **Greenhouse** | Plastic film |

| Dairy cow needs | Cow | Buffalo |
|---|---|---|
| **Covered area (m²)** | **3.5** | 4.0 |
| **Open area (m²)** | **7.0** | 8.0 |
| **Manger length (cm)** | 60 to 75 | 60 to 75 |

[[fig]]

### Grain stores

| Store | Capacity | Point |
|---|---|---|
| **Kothi, bukhari, morai** | 1 to 25 t | Mud, straw, bamboo |
| **Metal bin** | 0.1 to 10 t | Rat-proof |
| **Pusa bin** | 1 to 3 t | Mud bricks with **700 gauge polythene** between |
| **Hapur tekka** | 2 to 10 t | Metal base, bamboo or cloth wall |
| **CAP** | About **150 t** a stack | Covered with polythene on a plinth |
| **Godown** | 2,000 to 10,000 t | Bags on wooden crates (dunnage) |
| **Silo** | 500 t to 12,500 t each | Loose grain; elevator; needs little land |
| **Hermetic bag, cocoon** | 50 kg to 300 t | Insects die without air |

- **Janssen's formula** gives side pressure in deep bins; **Rankine's** in shallow bins.
- A **deep** bin is one in which the line of rupture meets the opposite wall before the grain top.

| Material | Mix or use |
|---|---|
| **Cement concrete M15** | 1 : 2 : 4 |
| **M20** | 1 : 1.5 : 3 |
| **Curing** | Water for 7 to 14 days or more |

### One-liners: structures

- CAP means **cover and plinth**.
- Pusa bin was made at **IARI**.
- Cow needs **3.5 m²** covered and **7 m²** open space.
- Farm buildings face so that the **long side** runs east-west.
"""

FOOD_ENGG = r"""
### Food process engineering

| Step after harvest | Machine |
|---|---|
| **Cleaning** | Air-screen cleaner, cyclone, magnet |
| **Grading** | Specific gravity separator, indented cylinder, colour sorter |
| **Drying** | LSU dryer, tray, fluidised bed |
| **Dehusking** | **Rubber-roll sheller** |
| **Polishing** | Cone or horizontal polisher |
| **Size reduction** | Hammer, burr, roller, ball mill |
| **Moving** | **Bucket elevator** (up), belt, **screw conveyor**, pneumatic |

| Grain moisture word | Formula |
|---|---|
| **Wet basis** | Water ÷ total weight × 100 |
| **Dry basis** | Water ÷ dry matter × 100 |

$$M_d = \frac{M_w}{100 - M_w} \times 100$$

**Worked example (Moisture):** Grain at 20% wet basis has 20 / 80 × 100 = 25% dry basis.

[[fig]]

| Law | Energy depends on | Best for |
|---|---|---|
| **Rittinger** | **New surface** made | **Fine** grinding |
| **Kick** | **Size ratio** | **Coarse** crushing |
| **Bond** | Between the two; work index | Middle |

- **Fineness modulus** shows average particle size of flour.
- **Critical speed** is the speed at which the balls of a mill stick to the wall.

| Period | What happens |
|---|---|
| **Constant rate** | Water leaves the free surface |
| **Falling rate** | Water moves up slowly from inside; most grain dries here |

- **Equilibrium moisture content (EMC)** is the level at which grain neither gains nor loses water. Models: **Henderson**, BET, GAB.
- Seed is dried below **43 °C**; grain for food up to about 60 °C.

[[fig]]

| Milling system | Yield of rice (%) |
|---|---|
| **Huller** | 60 to 64; many brokens |
| **Sheller** | About 66 to 68 |
| **Modern mill** | **68 to 72** |

### One-liners: food engineering

- Grain is lifted by a **bucket elevator**.
- Angle at which heaped grain slides is the **angle of repose**.
- Rubber-roll sheller gives **fewer broken** grains.
- CIPHET is at **Ludhiana**.
"""

RENEWABLE = r"""
### Renewable energy

| Source | Fact |
|---|---|
| **Sun** | India gets **4 to 7 kWh/m² a day**; solar constant about **1,361 W/m²** |
| **Wind** | Starts at about 3 to 4 m/s; power rises with the **cube** of speed; Betz limit **59.3%** |
| **Biogas** | **CH₄ 50 to 65%, CO₂ 30 to 40%**, a little H₂S |
| **Biodiesel** | **Transesterification** of oil: *Jatropha, Pongamia* |
| **Bioethanol** | Sugarcane juice, molasses, maize, straw |

[[fig]]

| Biogas plant | Dome type | Drum type |
|---|---|---|
| Model | **Janata, Deenbandhu** (AFPRO, 1984) | **KVIC** (1961) |
| Gas holder | Fixed masonry dome | **Moving steel drum** |
| Pressure | Changes | **Steady** |
| Cost | **Low** | High |

| Biogas fact | Value |
|---|---|
| **Gas from 1 kg fresh cattle dung** | About **0.04 m³** |
| **Mix of dung and water** | **1 : 1** |
| **Best temperature** | **30 to 40 °C** (35 to 38 is ideal) |
| **Best C : N** | **25 to 30 : 1** (some books 20 to 30) |
| **Best pH** | 6.8 to 7.5 |
| **Days in the digester** | 30 to 55 by region |
| **Heat value** | About 20 MJ/m³ (4,700 kcal) |
| **Need for cooking** | 0.24 m³ a person a day |

**Worked example (Biogas):** 5 cattle give 10 kg dung each a day. Gas is 50 × 0.04 = 2 m³ a day.

[[fig]]

| Way | Air | Product |
|---|---|---|
| **Combustion** | Plenty | Heat |
| **Gasification** | **Little** | **Producer gas**: CO 18 to 20%, H₂ 15 to 20%, CH₄ 1 to 5%; about 1,000 to 1,200 kcal/m³ |
| **Pyrolysis** | **None** | Charcoal, bio-oil, gas |
| **Briquetting** | | Solid blocks |

| Device | Heat reached or use |
|---|---|
| **Flat-plate collector** | Up to about **80 to 100 °C**; hot water |
| **Box cooker** | 100 to 140 °C |
| **Dish (parabolic) cooker** | 200 °C or more |
| **Solar dryer** | 40 to 60 °C; grapes, chillies |
| **Solar pond** | **Salt water** holds heat at the bottom; Bhuj, Gujarat |
| **PV cell** | **Silicon**; sunlight to **direct current**; **15 to 22%** efficient |
| **Solar still** | Clean water |

[[fig]]

| Scheme | Year | Point |
|---|---|---|
| **PM-KUSUM** | **2019** | **A** solar plants, **B** stand-alone pumps, **C** solarised grid pumps |
| **National Bioenergy Programme** | 2022, for 2021–26 | Biogas, biomass |
| **GOBARdhan** | 2018 | Dung to gas |
| **PM Surya Ghar** | 2024 | Rooftop solar, 300 units free |
| **International Solar Alliance** | 2015 | **Gurugram** |
| **SATAT** | 2018 | **Compressed biogas** |
| **Ethanol blending** | 2025 | **20%** reached |

### One-liners: renewable energy

- Main gas in biogas: **methane**.
- KVIC plant has a **floating drum**; Janata has a **fixed dome**.
- Wind power depends on the **cube** of wind speed.
- Burning without air is **pyrolysis**.
- PM-KUSUM is for **solar pumps**.
"""

ERGONOMICS = r"""
### Ergonomics

**Ergonomics** fits the work to the worker. The word comes from Greek *ergon* (work) and *nomos* (law); **Wojciech Jastrzębowski** used it in **1857**.

| Measure | Meaning |
|---|---|
| **Anthropometry** | Body sizes: height, reach, grip |
| **Heart rate** | Shows load |
| **Oxygen use, energy use** | Work cost |
| **Borg scale** | How hard the worker feels it |
| **OWAS, RULA, REBA** | Body posture |

| Work class | Heart rate (beats/min) | Energy (kJ/min) |
|---|---|---|
| **Light** | Up to 90 to 105 | 5 to 7.5 |
| **Moderately heavy** | 105 to 135 | 7.5 to 12.5 |
| **Very heavy** | Above 135 | More than 12.5 |

- Good working load for a full day is about **35 to 40%** of the body's highest oxygen use.
- Noise limit is **85 to 90 dB(A)** for 8 hours.

### Tools for women

- Women do much of the sowing, weeding, transplanting, harvesting and storing. Most tools are made for men's size and strength.

[[fig]]

| Tool | Work | Gain |
|---|---|---|
| **Cono weeder, twin wheel hoe** | Weeding | Standing work, 2 to 3 times faster |
| **Naveen (improved) sickle** | Harvest | Serrated, light |
| **Tubular maize sheller** | Shelling | Saves fingers |
| **Seed drill, naveen dibbler** | Sowing | No bending |
| **Drum seeder** | Wet rice | No transplanting |
| **Groundnut decorticator** | Shelling | 5 to 10 times faster |
| **Fruit harvester (net)** | Mango | No climbing |
| **Hanging grain cleaner** | Cleaning | Less dust |
| **Milking stool, revolving stand** | Dairy | Less knee strain |

- **ICAR-Central Institute for Women in Agriculture (CIWA)** is at **Bhubaneswar** (1996).
- **Mahila Kisan Diwas (Women Farmers' Day)** is **15 October**.
- The UN kept **2026** as the **International Year of the Woman Farmer**.

### One-liners: ergonomics

- Ergonomics fits the **job to the person**.
- Study of body sizes: **anthropometry**.
- CIWA is at **Bhubaneswar**.
- Women's grip and push are about **two-thirds** of men's.
"""

PHT = r"""
### Post-harvest technology

| Step | Point |
|---|---|
| **Harvest at right stage** | Cereals at 18 to 22% moisture (combine), then dry |
| **Thresh** | Below 2% broken |
| **Clean and grade** | Better price |
| **Dry** | **12 to 14%** for cereals, **8 to 9%** for oilseeds |
| **Store** | Cool, dry, closed |
| **Mill, process** | Rice, dal, oil |

[[fig]]

| Fruits and vegetables | Work |
|---|---|
| **Pre-cooling** | **Removes field heat**: hydro-cooling, forced air, vacuum |
| **Curing** | Heals skin: onion, potato, sweet potato |
| **Waxing** | Cuts water loss |
| **Degreening** | Ethylene for citrus |
| **Vapour heat treatment** | Kills **fruit fly** in export mango (about 47 to 48 °C, 20 to 30 min) |
| **Irradiation** | Mango to the USA: 400 Gy |

| Storage | Point |
|---|---|
| **Cold store** | 0 to 13 °C by crop, 85 to 95% humidity |
| **Controlled atmosphere** | O₂ 2 to 3%, CO₂ 1 to 5%: **apple** |
| **Zero-energy cool chamber** | Brick, sand, water; 10 to 15 °C cooler |
| **Hypobaric** | Low pressure |

[[fig]]

| Ripening group | Fruits |
|---|---|
| **Climacteric** | **Mango, banana, papaya, tomato, apple, guava, sapota** |
| **Non-climacteric** | **Citrus, grape, litchi, pineapple, pomegranate, strawberry** |

- Post-harvest loss (NABCONS, 2022): cereals about 4 to 6%, fruits 6 to 15%, vegetables 5 to 12%.

### One-liners: post-harvest

- Field heat is removed by **pre-cooling**.
- Banana and mango are **climacteric**.
- Safe moisture for storing wheat: **12%**.
- ICAR-CIPHET: **Ludhiana**.
"""

ICT = r"""
### Information technology in farming

| Tool | Point |
|---|---|
| **Kisan Call Centre** (**2004**) | **1800-180-1551**; 22 languages; 6 am to 10 pm |
| **mKisan** (2013) | SMS advice |
| **e-NAM** (**2016**) | Online mandi |
| **AGMARKNET** (2000) | Mandi prices |
| **Kisan Suvidha app** (2016) | Weather, price, dealers |
| **PUSA Krishi, Crop Insurance, Meghdoot, Damini** | Apps; **Damini** warns of lightning |
| **DD Kisan** (**26 May 2015**) | TV channel |
| **Kisan Sarathi** (2021) | Farmer to scientist |
| **e-Choupal** (**ITC, 2000**) | Village kiosk |
| **AgriStack** | Farmer ID, crop survey, village maps |
| **Kisan e-Mitra** (2023) | AI chat for PM-KISAN |
| **Bharat-VISTAAR** (17 February 2026) | AI advice in many languages |

| Term | Meaning |
|---|---|
| **GIS** | Maps in layers |
| **GPS** | Finds place |
| **IoT** | Sensors joined by the net |
| **Big data** | Volume, velocity, variety |
| **Blockchain** | Record that cannot be changed: traceability |
| **Machine learning** | Learns from data: pest photos, yield |
| **Expert system** | Rules of an expert on a computer |
| **Cloud** | Data kept on far computers |

- **Farmer IDs** made by 30 November 2026: **11.64 crore**.
- **National e-Governance Plan in Agriculture** began in **2010-11**.

| Limit | Answer |
|---|---|
| Poor network | Radio, IVRS |
| Low reading skill | Voice, video |
| Few women have phones | SHG, Krishi Sakhi |
| Data privacy | Digital Personal Data Protection Act, **2023** |

### One-liners: ICT

- Kisan Call Centre number: **1800-180-1551**.
- e-Choupal was started by **ITC**.
- DD Kisan began in **2015**.
- e-NAM is run by **SFAC**.
"""

AGRIBUSINESS = r"""
### Agri-business

**Agribusiness** covers inputs, farming, processing and selling. **John Davis and Ray Goldberg** of Harvard gave the word in **1957** (Davis, 1955).

| Sector | Example |
|---|---|
| **Input** | Seed, fertiliser, machine, credit |
| **Farm** | Crop, milk, fish |
| **Product** | Processing, storage, retail, export |

| Idea | Meaning |
|---|---|
| **Value chain** (**Porter, 1985**) | Value added at each step |
| **Supply chain** | Movement of goods from farm to buyer |
| **Contract farming** | Price and quality fixed before sowing |
| **FPO** | Farmer-owned company; from **Y. K. Alagh** Committee, 2002 |
| **Start-up scheme** | RKVY-RAFTAAR agri-incubators |
| **SWOT** | Strength, weakness, opportunity, threat |

| Allied sector | Fact |
|---|---|
| **Dairy** | India is **first** in milk; about a quarter of the world's |
| **Eggs** | India is **second** or third |
| **Fish** | India is **second** |
| **Farm sector** | About **46%** of workers, near **18%** of the economy |

| Credit | Point |
|---|---|
| **Kisan Credit Card** | **1998**; interest 7%, or **4%** if paid in time |
| **NABARD** | **1982**, Mumbai |
| **Regional Rural Banks** | **2 October 1975**; shares 50 : 15 : 35 (Centre : State : sponsor bank) |
| **Lead Bank Scheme** | **1969** (Gadgil, Nariman) |
| **Priority sector for agriculture** | **18%** of bank credit |
| **MUDRA** | Up to ₹20 lakh (since 2024) |

$$\text{Break-even output} = \frac{\text{fixed cost}}{\text{price} - \text{variable cost per unit}}$$

| Social side | Point |
|---|---|
| **Village groups** | Primary (family), secondary (club) |
| **Social change** | Tractor, phone, school |
| **Migration** | Push: low income; pull: city jobs |
| **Women** | Do much of the work, own little land |

### One-liners: agri-business

- Word agribusiness: **Davis and Goldberg**.
- NABARD is the **top** bank for rural credit; head office **Mumbai**.
- KCC began in **1998**.
- 3 Rs of credit: **returns, repaying capacity, risk-bearing ability**.
- 5 Cs of credit: character, capacity, capital, condition, common sense.
"""

ICAR = r"""
### ICAR and the farm universities

| Year | Event |
|---|---|
| **1905** | **Imperial Agricultural Research Institute, Pusa, Bihar**; moved to **New Delhi in 1936** after the 1934 earthquake |
| **1929** | **Imperial Council of Agricultural Research**, **16 July**, on the advice of the **Royal Commission (Linlithgow), 1928** |
| **1946** | Renamed **Indian Council of Agricultural Research** |
| **1960** | **First State Agricultural University: Pantnagar** |
| **1965** | **B. P. Pal** becomes first Director-General |
| **1973** | **DARE** |
| **1973** | **ASRB** began (**1 November 1973**) |
| **1974** | First KVK |
| **1975** | **Agricultural Research Service (ARS)** |
| **1976** | **NAARM**, Hyderabad |

| Post or body | Fact |
|---|---|
| **President of the ICAR Society** | **Union Agriculture Minister** |
| **Director-General** | Also **Secretary, DARE** |
| **ICAR motto** | *Agrisearch with a human touch* |
| **ICAR Foundation Day** | **16 July** |
| **ASRB** | Hires scientists: NET, ARS |

| Commission or committee | Advice |
|---|---|
| **Royal Commission on Agriculture, 1926-28** | Council for research |
| **University Education Commission (Radhakrishnan), 1948-49** | **Rural universities** |
| **Cummings Committee, 1960** | State agricultural universities |
| **Parker Mission, 1963-64** | Reorganise ICAR |
| **Gajendragadkar Committee, 1972** | ASRB, new service |

| Institute | Place |
|---|---|
| **IARI** | New Delhi |
| **IVRI** (1889) | Izatnagar, Bareilly |
| **NDRI** (1923) | Karnal |
| **CIFE** (1961) | Mumbai |
| **NRRI** (1946) | Cuttack |
| **IIWBR** | Karnal |
| **IIPR** | Kanpur |
| **IIOR** | Hyderabad |
| **IIMR** (millets) | Hyderabad |
| **IIMR** (maize) | Ludhiana |
| **SBI** (1912) | Coimbatore |
| **CICR** | Nagpur |
| **CRIJAF** | Barrackpore |
| **CAZRI** (1959) | Jodhpur |
| **CRIDA** (1985) | Hyderabad |
| **CSSRI** (1969) | Karnal |
| **IISS** | Bhopal |
| **IIFSR** | Modipuram, Meerut |
| **NIASM** | Baramati |
| **DGR** | Junagadh |

- **Deemed universities of ICAR**: **IARI, IVRI, NDRI, CIFE**.
- **NAARM** trains new ARS scientists in **FOCARS**.
- Central agricultural universities: **Imphal, Jhansi (RLBCAU), Pusa (Dr RPCAU)**.

### One-liners: ICAR

- ICAR was set up on **16 July 1929**.
- First agricultural university: **Pantnagar, 1960**, on the **land-grant** model of the USA.
- NAARM is at **Hyderabad**.
- Three duties of an agricultural university: **teaching, research, extension**.
- Agriculture is a **State subject**.
"""

ITK = r"""
### Indigenous knowledge

**Indigenous technical knowledge (ITK)** is the local skill that farmers have built over many years. It passes on by mouth. **Robert Chambers** and **D. M. Warren** made the study known.

| Book | Author | Subject |
|---|---|---|
| **Krishi-Parashara** | Parashara (about 400 BC, date is argued) | Rain, ploughs, seed |
| **Vrikshayurveda** | **Surapala (about 1000 AD)** | Tree care, **kunapajala** |
| **Kashyapiya Krishisukti** | Kashyapa (about 800 AD) | Rice, irrigation |
| **Arthashastra** | **Kautilya** (300 BC) | Farm officer *Sitadhyaksha*, seed treatment, land tax |
| **Brihat Samhita** | **Varahamihira** | Weather, grafting |
| **Lokopakara** | Chavundaraya (1025 AD) | Farming, water |
| **Nuskha Dar Fanni-Falahat** | **Dara Shikoh** | Horticulture |

| Practice | Place or use |
|---|---|
| **Neem leaves in grain** | Storage pests |
| **Ash, mustard oil on pulses** | Pulse beetle |
| **Cow urine, neem spray** | Sucking pests |
| **Bird perches, scarecrow** | Caterpillars; birds |
| **Panchagavya** | Five cow products |
| **Beejamrit, Jeevamrit** | Natural farming |
| **Apatani rice-fish** | **Arunachal Pradesh** |
| **Zabo** | Nagaland |
| **Bamboo drip** | Meghalaya |
| **Kattudam, khadin, johad** | Water harvest |
| **Barah anaaja** | **Uttarakhand**: 12 crops together |
| **Kuttanad below-sea farming** | **Kerala** |
| **Pokkali rice** | Kerala |

| GIAHS sites of India (FAO) |
|---|
| **Koraput** (Odisha), **Kuttanad** (Kerala), **Saffron of Pampore** (Kashmir) |

| Weather sayings | Sign |
|---|---|
| **Ghagh and Bhaddari** | Rain, sowing |
| **Ants carry eggs up** | Rain is near |
| **Halo round the moon** | Rain is near |

| Law or body | Work |
|---|---|
| **TKDL** (CSIR, AYUSH; 2001) | Stops wrong patents |
| **Article 8(j) of CBD** | Respect for local knowledge |
| **National Innovation Foundation** (2000), **Honey Bee Network** (**Anil Gupta**) | Grass-roots inventions |

| Point | **ITK** | **Science** |
|---|---|---|
| Passed on by | Talk, practice | Books |
| Tested by | Long use | Trial |
| Fits | One place | Wide area |
| Cost | Low | High |
| Owner | Community | Person, company |

### One-liners: indigenous knowledge

- Vrikshayurveda was written by **Surapala**.
- Kunapajala is an old **liquid manure**.
- Barah anaaja belongs to **Uttarakhand**.
- TKDL guards against **biopiracy**.
"""

HRD = r"""
### Human resource development in research

| Level | Way |
|---|---|
| **Entry** | **NET** (for teaching), **ARS** exam by **ASRB** |
| **New scientists** | **FOCARS** at **NAARM**, Hyderabad, about 3 months |
| **Later** | **Summer and winter schools** (21 days), CAFT, refresher courses |
| **Leaders** | Management development programmes |
| **Abroad** | Netaji Subhas ICAR International Fellowship |

| Post in ARS | Next |
|---|---|
| **Scientist** | Senior Scientist |
| **Senior Scientist** | Principal Scientist |

| Project | Years | Point |
|---|---|---|
| **NARP** | 1979 | Zonal research stations |
| **AHRDP** | 1995 | Agricultural Human Resource Development Project |
| **NATP** | 1998-2005 | Research and ATMA |
| **NAIP** | 2006-14 | Innovation groups |
| **NAHEP** | 2017-23 | **Farm universities**; World Bank and India, 50 : 50 |

| Theory | By |
|---|---|
| **Hierarchy of needs**: body, safety, love, esteem, self-actualisation | **Maslow, 1943** |
| **Two factors**: hygiene, motivator | **Herzberg, 1959** |
| **Theory X and Y** | **McGregor, 1960** |
| **Need for achievement** | **McClelland** |
| **Expectancy** | **Vroom, 1964** |
| **14 principles of management** | **Henri Fayol** |
| **Scientific management** | **F. W. Taylor** |

| POSDCORB (**Gulick, 1937**) |
|---|
| Planning, Organising, Staffing, Directing, Co-ordinating, Reporting, Budgeting |

| Leader | Way |
|---|---|
| **Autocratic** | Decides alone |
| **Democratic** | Decides with the group |
| **Laissez-faire** | Leaves it to the group |

- **Student READY** (**2015**; includes **RAWE**): final-year work for skill and business.
- **Fifth Deans' Committee**: 2016. **Sixth Deans' Committee**: 2024, in line with NEP 2020.

### One-liners: HRD

- Training academy of ICAR: **NAARM**.
- Need hierarchy: **Maslow**.
- POSDCORB: **Luther Gulick**.
- ICAR's scientists are hired by **ASRB**.
"""

NEP = r"""
### National Education Policy 2020

| Fact | Answer |
|---|---|
| **Passed** | **29 July 2020** |
| **Chairman of the committee** | **K. Kasturirangan** |
| **Earlier policies** | **1968, 1986** (changed 1992) |
| **School plan** | **5 + 3 + 3 + 4** in place of 10 + 2 |
| **Spending aim** | **6% of GDP** |
| **College enrolment (GER)** | **50% by 2035** |
| **School enrolment (GER)** | **100% by 2030** |
| **Ministry's new name** | **Ministry of Education** |

| Stage | Ages | Classes |
|---|---|---|
| **Foundational (5)** | 3 to 8 | 3 years pre-school (Anganwadi) + 1, 2 |
| **Preparatory (3)** | 8 to 11 | 3 to 5 |
| **Middle (3)** | 11 to 14 | 6 to 8; **vocational work from Class 6** |
| **Secondary (4)** | 14 to 18 | 9 to 12 |

| Point | Rule |
|---|---|
| **Teaching language** | **Mother tongue** at least up to Class 5 |
| **Degree with exits** | 1 year certificate, 2 diploma, 3 degree, 4 honours or research |
| **Academic Bank of Credits** | Stores marks as credit |
| **HECI** | One body for colleges, except law and medicine |
| **NRF** | Research fund; **Anusandhan NRF Act, 2023** |
| **PARAKH** | Sets standards of school tests |
| **NIPUN Bharat** (2021) | Reading and numbers by Class 3, by 2026-27 |
| **M.Phil.** | Stopped |
| **Teacher training** | 4-year B.Ed. by 2030 |

### Farm education in NEP

- Clause **20.3**: farm and allied subjects must be brought back to life. Farm universities are about 9% of universities but have **less than 1%** of students.
- Aim: skilled graduates who know local and new knowledge, falling land yield and **climate change**.
- **Agricultural Technology Parks** should link universities with villages.
- Farm universities should grow into **multi-subject** universities.

### One-liners: NEP 2020

- NEP committee was led by **Kasturirangan**.
- School plan is **5 + 3 + 3 + 4**.
- College GER target: **50% by 2035**.
- Vocational teaching starts in **Class 6**.
"""

SEED_LAW = r"""
### Seeds Act, 1966

| Fact | Answer |
|---|---|
| **Passed** | **29 December 1966**; in force 2 October 1969 |
| **Aim** | Control the **quality** of seed that is **sold** |
| **Sections** | 25 |
| **Section 5** | **Notifies** kinds and varieties |
| **Section 6** | Least germination and purity; label |
| **Section 7** | Rule for **sale** of notified seed |
| **Section 8** | **Certification agency** |
| **Section 13, 14** | Seed inspector and powers |
| **Section 19** | Fine: **₹500** first time; **6 months** jail or ₹1,000 later |
| **Section 24** | A farmer's **own seed** without a brand is **free** from the Act |

| Body | Work |
|---|---|
| **Central Seed Committee** | Advises the government |
| **Central Seed Laboratory** | NSRTC, **Varanasi** |
| **State seed testing laboratory** | Tests samples |
| **Seeds Rules** | **1968** |
| **Seeds (Control) Order** | **1983**: dealer's licence |

### PPV&FR Act, 2001

| Fact | Answer |
|---|---|
| **Aim** | Rights of **breeders, farmers, researchers** |
| **Authority** | New Delhi, **11 November 2005** |
| **Varieties covered** | **New, extant, farmers', essentially derived** |
| **Test** | **DUS**; new variety must also be **novel** |
| **Term** | **18** years trees and vines; **15** years others |
| **Section 39** | **Farmers' rights** |
| **Section 30** | **Researchers' rights** |
| **Section 45** | **National Gene Fund** |
| **Award** | Plant Genome Saviour Community Award |

| Point | Seeds Act | PPV&FR Act |
|---|---|---|
| About | **Quality** | **Ownership** |
| Needed for | Selling notified seed | Rights over a variety |
| Certification | Optional | Not linked |

**Exam trap:** Certification is **voluntary**; labelling of notified seed is **compulsory**.

### One-liners: seed laws

- Seeds Act: **1966**. Seeds Rules: **1968**.
- Farmer's right to save and sell seed: **Section 39** of PPV&FR Act.
- Farmers may not sell **branded** seed of a protected variety.
- PPV&FR Act follows **TRIPS** in India's own way.
"""

BIODIVERSITY_LAW = r"""
### Biological Diversity Act, 2002

| Fact | Answer |
|---|---|
| **Came from** | **CBD, Rio, 1992**; in force **29 December 1993** |
| **Aims** | **Conserve, use wisely, share gains fairly** |
| **Rules** | **2004**; new Rules **2024** |
| **Three levels** | **NBA** (Chennai, 2003), **State Biodiversity Boards**, **Biodiversity Management Committees** |
| **People's Biodiversity Register** | Made by the **BMC** |
| **Section 3** | Foreigners need **NBA approval** |
| **Section 6** | Approval for a patent (IPR) |
| **Section 7** | Indian firms tell the State Board |
| **Section 37** | **Biodiversity Heritage Sites** |
| **Section 40** | Normally traded goods are free |

- First Biodiversity Heritage Site: **Nallur Tamarind Grove, Karnataka, 2007**.

### Amendment, 2023 (in force 1 April 2024)

| Change | Detail |
|---|---|
| **AYUSH doctors, cultivated medicinal plants** | Free from benefit sharing |
| **Offences** | **Not a crime** now; **fine** of ₹1 lakh to ₹50 lakh, and up to ₹1 crore more if it goes on |
| **Foreign-controlled firm** | As in the Companies Act |
| **IPR** | Indians **register** with NBA before grant |
| **Codified traditional knowledge** | Free from benefit sharing |

| Treaty | About | Year |
|---|---|---|
| **CBD** | Biodiversity | **1992** |
| **Cartagena Protocol** | **Living modified organisms** | **2000**; in force 2003 |
| **Nagoya Protocol** | **Access and benefit sharing** | **2010**; in force 2014 |
| **Kunming-Montreal Framework** | **30 by 30** | 2022 |
| **ITPGRFA** | Plant genes for food | 2001 |

| India's hotspots |
|---|
| **Himalaya, Indo-Burma, Western Ghats and Sri Lanka, Sundaland** (Nicobar) |

- **Norman Myers (1988)** gave the idea of a **hotspot**: at least **1,500** endemic plants and **70%** of the habitat lost.

### One-liners: biodiversity law

- NBA is at **Chennai**.
- International Biodiversity Day: **22 May**.
- People's Biodiversity Register is kept by the **BMC**.
- India has **4** of the world's **36** hotspots.
"""

PEST_LAW = r"""
### Insecticides Act, 1968

| Fact | Answer |
|---|---|
| **Passed / in force** | **2 September 1968**; **1 August 1971** |
| **Rules** | **1971** |
| **Reason** | Kerala and Tamil Nadu food poisoning by parathion, **1958** |
| **Central Insecticides Board** | Advises (Section 4) |
| **Registration Committee** | **Registers** pesticides (Section 5) |
| **Section 9** | Registration: 9(3) regular, 9(3B) provisional, 9(4) "me-too" |
| **Section 13** | Licence to make or sell |
| **Central Insecticides Laboratory** | **Faridabad** |
| **Label** | Colour triangle; poison sign for red |

- Colours by poison: **red, yellow, blue, green** (most to least).
- The Act covers insecticides, **fungicides, weedicides**, rat poisons and growth regulators.

### Plant Quarantine Order, 2003

| Fact | Answer |
|---|---|
| **Full name** | Plant Quarantine (Regulation of Import into India) Order, **2003** |
| **Under** | **DIP Act, 1914** |
| **In force** | **1 January 2004** |
| **Needs** | **Import permit**, **phytosanitary certificate**, pest risk analysis |
| **Schedule IV** | **Banned** imports |
| **Schedule V** | Restricted |
| **Schedule VI** | Allowed with extra declaration |
| **Schedule VII** | Allowed for use as food |

| Year | Law |
|---|---|
| **1914** | Destructive Insects and Pests Act |
| **1955** | Essential Commodities Act |
| **1957/1985** | **Fertiliser (Control) Order** |
| **1968** | Insecticides Act |
| **1986** | **Environment (Protection) Act** |

- Wood packing must carry the **ISPM-15** mark (heat 56 °C for 30 minutes).

### One-liners: pest laws

- Insecticides Act was passed in **1968**.
- DIP Act: **1914**.
- Pesticides are registered by the **CIB&RC**, Faridabad.
- Plant Quarantine Order stands on the **DIP Act**.
"""

AUTHORITIES = r"""
### Three national bodies

| Point | NBA | PPV&FR Authority | DPPQ&S |
|---|---|---|---|
| **Full name** | National Biodiversity Authority | Protection of Plant Varieties and Farmers' Rights Authority | Directorate of Plant Protection, Quarantine and Storage |
| **Set up** | **1 October 2003** | **11 November 2005** | **1946** |
| **Place** | **Chennai** | **New Delhi** | **Faridabad** |
| Law | **Biological Diversity Act, 2002** | **PPV&FR Act, 2001** | DIP Act 1914, PQ Order 2003, Insecticides Act 1968 |
| **Ministry** | **Environment** | **Agriculture** | **Agriculture** |
| **Head** | Chairperson | Chairperson | Plant Protection Adviser |
| Guards | Wild and farm species, folk knowledge | New and farmers' varieties | Crops from foreign pests |

| Body | Main work |
|---|---|
| **NBA** | Approves use of Indian biological resources by foreigners; **benefit sharing**; stops wrong patents |
| **PPV&FR Authority** | **Registers varieties**; DUS tests; Gene Fund; awards |
| **DPPQ&S** | Quarantine, **locust warning** (Jodhpur), IPM centres, pesticide registration, pest watch |

| Under DPPQ&S | Place |
|---|---|
| **NIPHM** | **Hyderabad** (autonomous) |
| **Locust Warning Organisation** (1939) | Jodhpur, Faridabad |
| **Central IPM Centres** | In most states |
| **Regional Plant Quarantine Stations** | Amritsar, Chennai, Kolkata, Mumbai, New Delhi |

| Level | Body |
|---|---|
| **Centre** | NBA |
| **State** | State Biodiversity Board |
| **Village, town** | **Biodiversity Management Committee**, which writes the **People's Biodiversity Register** |

### One-liners: national bodies

- India's plant protection body for the world (**NPPO**) is **DPPQ&S**.
- NBA works under the **Environment** Ministry.
- Varieties are registered by the **PPV&FR Authority**.
- Locust warning centre: **Jodhpur**.
"""

CGIAR = r"""
### International farm research centres

**CGIAR** began in **1971** (Washington; now Montpellier, France). It is a group of research centres.

| Centre | Full name | Head office | Year | Crops |
|---|---|---|---|---|
| **IRRI** | International **Rice** Research Institute | **Los Baños, Philippines** | **1960** | Rice |
| **CIMMYT** | International Maize and Wheat Improvement Centre | **Texcoco, Mexico** | 1966 | **Maize, wheat**, triticale |
| **IITA** | International Institute of Tropical Agriculture | **Ibadan, Nigeria** | 1967 | Cassava, yam, cowpea, banana, maize |
| **CIAT** | International Centre for Tropical Agriculture (now with Bioversity) | **Palmira (Cali), Colombia** | 1967 | Bean, cassava, forage, rice |
| **ICRISAT** | International Crops Research Institute for the Semi-Arid Tropics | **Patancheru, Hyderabad, India** | 1972 | Sorghum, pearl and finger millet, gram, pigeon pea, groundnut |
| **CIP** | International **Potato** Centre | **Lima, Peru** | **1971** | Potato, sweet potato |
| **ICARDA** | International Centre for Agricultural Research in the Dry Areas | **Beirut, Lebanon** (was Aleppo, Syria) | 1977 | Barley, lentil, faba bean, durum wheat |
| **IWMI** | International **Water** Management Institute | **Colombo, Sri Lanka** | **1984-85** | Water |
| **AfricaRice** | (was WARDA) | **Abidjan, Côte d'Ivoire** | 1971 | Rice |
| **ILRI** | International **Livestock** Research Institute | **Nairobi, Kenya** | 1994 | Animals |
| **ICRAF** | World **Agroforestry** | **Nairobi, Kenya** | 1978 | Trees |
| **CIFOR** | Centre for International **Forestry** Research | **Bogor, Indonesia** | 1993 | Forests |
| **WorldFish** | | **Penang, Malaysia** | 1977 | Fish |
| **IFPRI** | International Food Policy Research Institute | **Washington DC, USA** | 1975 | Policy; *Global Food Policy Report* |
| **Bioversity** | (was IBPGR) | **Rome, Italy** | 1974 | Plant genes |

- **CIAT and Bioversity** joined as one alliance in **2019-20**. **CIFOR and ICRAF** also work together since 2019.
- **Outside CGIAR**: **AVRDC (World Vegetable Center)**, **Taiwan**, 1971; **icipe**, Nairobi, insects.

| Known for | Centre |
|---|---|
| **IR 8, "miracle rice" (1966)** | **IRRI** |
| **Semi-dwarf wheat, Borlaug** | **CIMMYT** |
| **ICPH 8, first pigeon pea hybrid** | **ICRISAT** |

- **IRRI South Asia Regional Centre**: **Varanasi**, 2018. CIMMYT's **Borlaug Institute for South Asia (BISA)** is at Ludhiana, Jabalpur and Samastipur.

**Memory aid:** Both **ILRI** and **ICRAF** are in **Nairobi**.

### One-liners: international centres

- ICRISAT is the only CGIAR head office in **India**.
- IRRI is in the **Philippines**; CIMMYT in **Mexico**.
- Potato centre CIP is in **Lima**.
- IWMI is in **Colombo**.
- Food policy centre: **IFPRI, Washington**.
"""

AFO_REPLACE = {
    "U07.T01.S02": PLANNING,
    "U07.T01.S03": SYSTEM_ECON,
    "U07.T01.S04": FARMING_SYSTEMS,
    "U07.T02.S01": MARKETING,
    "U07.T02.S02": INTELLIGENCE,
    "U07.T02.S03": PRICE_CHANGE,
    "U07.T02.S04": COOPERATIVES,
    "U08.T02.S01": SURVEYS,
    "U08.T02.S02": FARMER_STATUS,
    "U08.T02.S03": TRAINING,
    "U08.T03.S01": KVK,
    "U08.T03.S02": NGO_SHG,
    "U09.T00.S01": ENGG_BASE,
    "U09.T01.S02": MACHINERY,
    "U09.T01.S03": AUTOMATION,
    "U09.T02.S01": SWC_ENGG,
    "U09.T02.S02": IRRIGATION_ENGG,
    "U09.T02.S03": STRUCTURES,
    "U09.T02.S04": FOOD_ENGG,
    "U09.T02.S05": RENEWABLE,
    "P04.T03.S01": ENGG_BASE + MACHINERY + RENEWABLE,
    "P04.T03.S02": ERGONOMICS,
    "P04.T03.S03": PHT,
    "P04.T03.S04": ICT,
    "P04.T03.S05": AGRIBUSINESS,
    "P04.T03.S06": FARMING_SYSTEMS,
    "P04.T03.S07": PRICE_POLICY + INSURANCE,
    "P04.T04.S01": ICAR,
    "P04.T04.S02": ITK,
    "P04.T04.S03": KVK + NGO_SHG,
    "P04.T04.S04": HRD,
    "P04.T04.S05": COOPERATIVES,
    "P04.T04.S06": NEP,
    "P04.T05.S01": SEED_LAW,
    "P04.T05.S02": BIODIVERSITY_LAW,
    "P04.T05.S03": PEST_LAW,
    "P04.T05.S04": AUTHORITIES,
    "P04.T05.S05": CGIAR,
}
AFO_APPEND = {
    "U07.T01.S01": ECON_BASE,
    "U07.T03.S01": PRICE_START + PRICE_WORDS,
    "U07.T03.S02": INSURANCE,
    "U08.T01.S01": EXTENSION_FACTS,
    "U08.T01.S02": EVALUATION,
    "U09.T01.S01": FARM_POWER,
}
