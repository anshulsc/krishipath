"""Farm marketing, agri-business, prices, crop insurance and ICT written in full: P04.T03.S04, P04.T03.S05,
P04.T03.S07, U07.T02.S01-S03, and the added part of U07.T03.S01, U07.T03.S02.

Conventions: see full_diseases.py; "<<NAME>>" is a figure slot (see full_engineering.fill).
Sources: ICAR e-Course AECO242 lectures 1-3, 7, 8 (markets, integration, efficiency, price spread, warehousing,
administered prices, risk, hedging), AECO241 lectures 3, 4, 10 (credit, credit tests, crop insurance), AECO341
lectures 1, 14 (agribusiness), AEXT392 lecture 9 (cyber extension, Kisan Call Centre levels); tables kept from the
earlier short text (afo_social_engg, afo_more_3, afo_more_4). MSP figures: CCEA releases of 13 May and 30 September
2026, as already held in Unit 7.
Searched 2026-12-23: e-NAM 1,656 mandis, 1.80 crore farmers, 4,724 FPOs (PIB, March 2026); PMFBY wild-animal and
paddy-inundation cover from kharif 2026 (PIB, 18 November 2025); crop-loan interest terms for 2025-26, limit 3 lakh
(RBI circular, 13 January 2026).

From general knowledge, not from a lecture: the "why" sentences, kinds of middlemen, product life cycle, adverse
selection and moral hazard, Shanta Kumar Committee figures, buffer norm dates, NDVI values, Gyandoot, prices in the
worked examples (made up for the sums). The lecture calls the CACP a statutory body; it is an attached office of the
ministry, so the text says so.
"""
from full_engineering import fill

MARKET_IDEA = r"""
### What agricultural marketing is

**Agricultural marketing (कृषि विपणन)** is all the work that takes produce from the farm to the eater, and inputs from the factory to the farm. It starts **before sowing**, when the farmer decides **what will sell**. A crop grown first and "sold somehow" later usually sells badly.

**Marketing adds value, though it grows nothing.** Wheat in a Punjab field in May is of little use to a family in Kerala in December. Someone has to move it, keep it and grind it. Each step adds one kind of **utility** (use):

| Utility | Given by | Example |
|---|---|---|
| **Form** | Processing | Wheat into atta |
| **Place** | Transport | Punjab to Kerala |
| **Time** | Storage | May to December |
| **Possession** | Buying and selling | Trader to family |

| Function | Work |
|---|---|
| **Exchange** | Buying, selling, fixing price |
| **Physical** | Storage, transport, processing |
| **Facilitating** | Grading, finance, taking risk, market news |

### Why farm goods are hard to sell

- **Small lots from many farms.** Collecting them costs a lot.
- **Bulky for their value.** A truck of cabbage is worth little, a truck of phones is worth crores; the freight is the same.
- **Perishable.** The seller can't wait, so the buyer has the upper hand.
- **Seasonal.** All sell in the same month, but people eat all year.
- **Quality varies.** Every lot must be seen, so selling by phone or sample is hard.

So the marketing cost of farm goods is higher than that of factory goods, and the farmer gets a smaller share.

| Term | Meaning |
|---|---|
| **Marketable surplus** | What is **left** after family use, seed, feed and payment in kind |
| **Marketed surplus** | What is **really sold** |

**Exam trap:** marketed surplus can be **more** than marketable surplus. A poor farmer in need of cash sells even the family's food and buys it back later at a higher price. This is **distress sale**. A big farmer may sell less and hold stock.

"""

MARKET_KINDS = r"""
### Kinds of markets

| Basis | Kinds |
|---|---|
| **Place** | **Village** market; **primary** (farmers sell to traders); **secondary** wholesale (traders sell to wholesalers; district towns); **terminal** (goods are finally used or exported: Delhi, Mumbai); **seaboard** (ports) |
| **Time** | Short-period (fish, milk), periodic (weekly **haat**), long-period (grain), secular (machines) |
| **Volume** | Wholesale, retail |
| **Dealing** | **Spot** (goods and money now), **forward** (later) |
| **Control** | Regulated, unregulated |

| By competition | Sellers | Price |
|---|---|---|
| **Perfect competition** | Many, same goods | Seller is a price **taker** |
| **Monopolistic competition** | Many, different brands | Small control |
| **Oligopoly** | A few | They watch each other |
| **Monopoly** | **One** | Seller is a price **maker** |
| **Monopsony** | **One buyer** | Buyer fixes it; one sugar mill in an area |

A farmer is near to perfect competition when selling: one farmer's wheat can't change the price. This is why farmers gain by **joining together**.

"""

CHANNELS = r"""
### Middlemen and channels

A **marketing channel** is the path of goods from farmer to eater.

| Middleman | Work |
|---|---|
| **Merchant (wholesaler, retailer)** | **Buys** the goods and sells at a profit |
| **Agent (commission agent, arhatiya; broker)** | **Doesn't own** the goods; brings buyer and seller together for a fee |
| **Processor** | Rice mill, dal mill |
| **Facilitator** | Weighman, hamal (loader), transporter, bank |

| Produce | Usual channel |
|---|---|
| **Grain** | Farmer → village trader → wholesaler (arhatiya) → miller → retailer → eater |
| **Grain bought by government** | Farmer → FCI → fair price shop → eater |
| **Fruit** | Farmer → pre-harvest contractor → commission agent → retailer → eater |
| **Milk** | Farmer → **co-operative** → union → eater |
| **Farmers' market** | Farmer → eater |

- **Pre-harvest contractor:** buys the whole orchard at flowering. The farmer gets cash early and no risk, but a **lower price**.
- Middlemen are not all waste. If they are removed, someone still has to store, carry and lend. A **long chain with no real work** is the waste.

### Price spread and farmer's share

$$\text{Price spread} = \text{Consumer's price} - \text{Farmer's net price}$$

$$\text{Producer's share (\%)} = \frac{\text{Farmer's net price}}{\text{Consumer's price}} \times 100$$

The spread has two parts: **marketing cost** (freight, bags, fees, loss) and **margin** (profit of middlemen).

**Worked example (price spread):** The farmer sells at ₹2,000/q and pays ₹100 for transport. The eater pays ₹2,500.

- Farmer's net price is ₹1,900. Share is 1,900 / 2,500 × 100 = **76%**.
- Spread is ₹600: ₹300 is cost, and ₹300 is the trader's margin.

| Produce (DMI study, 1982-83) | Farmer's share, private trade (%) | Through co-operative or government (%) |
|---|---|---|
| **Paddy** | 65.0 | 66.0 |
| **Wheat** | 65.8 | 66.8 |
| **Groundnut** | 63.6 | **87.6** |
| **Apple** | 41.9 | 52.2 |
| **Onion** | 40.6 | 42.2 |

- Share is high in grain and **low in fruits and vegetables**, because they rot, need packing and pass through many hands.
- A high share is not always a high income. A farmer who sells raw tomato at 60% of ₹20 gets less than one who sells to a sauce maker at 30% of ₹100.

"""

EFFICIENCY = r"""
### When firms join: market integration

| Kind | Meaning | Example |
|---|---|---|
| **Horizontal** | Firms at the **same stage** join | Ten grain traders; farmers in a co-operative |
| **Vertical, forward** | One firm takes the next step **towards the eater** | Flour mill opens a shop |
| **Vertical, backward** | One firm takes the step **towards the farm** | Flour mill buys from villages |
| **Conglomeration** | Unlike businesses under one roof | Soap, vegetables and cement |

- Horizontal joining of traders may hurt farmers (fewer buyers). Vertical joining usually cuts cost.
- **Ownership integration:** one firm buys the other. **Contract integration:** they only sign an agreement.

### Marketing efficiency

| Kind | Meaning |
|---|---|
| **Technical (operational)** | Same work at **lower cost** |
| **Pricing (allocative)** | Price shows the true demand and supply |

**How do we know that pricing is efficient?** The price gap between two **towns** should not be more than the **freight**. The rise from harvest to off-season should not be more than the cost of **storage**. The gap between paddy and rice should not be more than the cost of **milling**. A bigger gap means that someone has too much power.

$$\text{Shepherd's index} = \frac{\text{consumer's price}}{\text{total marketing cost}} \qquad \text{Acharya's index} = \frac{\text{farmer's net price}}{\text{cost} + \text{margin}}$$

**Worked example (Acharya's index):** With the figures above, 1,900 / (300 + 300) = **3.2**. If a direct market cuts cost and margin to ₹300 and the farmer gets ₹2,200, it is **7.3**. Higher is better.

"""

REFORM = r"""
### Troubles and reforms

**Old troubles:** false weights, secret bidding with fingers under a cloth, unlawful cuts (for charity, for sample), forced sale to the moneylender, no stores and no price news.

**Regulated market (नियमित मंडी).** A law puts the market under a committee (**APMC**) with farmers in it. Open auction, right weights, fixed charges and payment on the same day are its rules.

| Reform | Year |
|---|---|
| **First regulated market: Karanja (Berar)** | **1886** |
| Royal Commission on Agriculture asks for regulation | 1928 |
| **DMI** (Directorate of Marketing and Inspection), Faridabad | **1935** |
| **AGMARK**: Agricultural Produce (Grading and Marking) Act | **1937** |
| **Central Warehousing Corporation** | 1957 |
| **NAFED** (co-operative marketing) | 1958 |
| **Food Corporation of India** | 1965 |
| **Model APMC Act** | 2003 |
| **Warehousing (Development and Regulation) Act** | **2007** |
| **e-NAM** | **14 April 2016** |
| **Model APLM Act** | 2017 |
| **Contract Farming Model Act** | 2018 |
| **10,000 FPO scheme** | 2020 |

**New trouble.** In time, APMC markets became closed clubs: few licences, high fees, and a farmer could sell only in the notified yard. So newer laws allow **private markets, direct buying and one licence for the whole state**.

**e-NAM** joins mandis by computer. A buyer in another town can bid after seeing the laboratory report of the lot. By **March 2026** it had **1,656 mandis** in 23 states and 4 union territories, with **1.80 crore** farmers. It is run by **SFAC**.

| Farmers' market | State |
|---|---|
| **Apni Mandi** | **Punjab** (first, 1987), Haryana |
| **Rythu Bazar** | Andhra Pradesh, Telangana |
| **Uzhavar Sandhai** | Tamil Nadu |
| **Shetkari Bazar** | Maharashtra |
| **Krushak Bazar** | Odisha |

### Warehouse and the receipt loan

A farmer who sells at harvest gets the lowest price, but needs cash now. A **warehouse** solves this. The farmer keeps grain there, gets a **negotiable warehouse receipt**, and a bank lends about **75 to 80%** of the value on it. The grain is sold later at a better price. Receipts are now electronic (**e-NWR**), under **WDRA**.

| Warehouse | Point |
|---|---|
| **General** | Grain, fertiliser |
| **Special commodity** | Cotton, tobacco |
| **Refrigerated** | Fruits, fish |
| **Bonded** | At ports; imports stay till customs duty is paid |

### Grading and marks

| Mark | For |
|---|---|
| **AGMARK** | Farm produce; laboratory at **Nagpur**, head office **Faridabad** |
| **FSSAI** | All food (licence number) |
| **BIS (ISI)** | Goods |
| **Hallmark** | Gold |
| **Codex Alimentarius** | World food trade |

- **Agri-export zones** began in 2001; the **Agriculture Export Policy** came in **2018**.
- **Agriculture Infrastructure Fund** (2020, ₹1 lakh crore) gives cheaper loans for stores and pack houses. **One District One Product** helps a district make one thing well.

"""

STRATEGY = r"""
### Marketing strategy

A strategy answers three questions in order: **who** will buy, **what** do they want, and **how** will I reach them?

| Step | Meaning | Farm example |
|---|---|---|
| **Segment** | Divide buyers into groups | Hotels, families, juice makers |
| **Target** | Choose one or more | Hotels |
| **Position** | Give a clear image | "Cleaned, same-size potato every morning" |

| Four Ps (**McCarthy**) | Farm example |
|---|---|
| **Product** | Graded, packed fruit |
| **Price** | Premium for organic; lower for bulk |
| **Place** | e-NAM, farmers' market, home delivery |
| **Promotion** | Brand, **GI tag**, fair |

| Stage in the life of a product | What to do |
|---|---|
| **Introduction** | Tell people; profit is nil |
| **Growth** | Sell in more places |
| **Maturity** | Defend with quality or lower price |
| **Decline** | Change the product or leave |

- **SWOT:** **strength** and **weakness** are inside the business; **opportunity** and **threat** are outside.
- Ways for small farmers: join an **FPO**, sell direct, process a part of the crop, grow for a contract, store and wait.

"""

ONE_MARKET = r"""
### One-liners: marketing

- Storage gives **time** utility; transport **place**; processing **form**.
- Marketable surplus is what the farmer **can** sell; marketed surplus is what is **really** sold.
- One buyer in a market is **monopsony**.
- An agent (arhatiya) **does not own** the goods.
- Same-stage firms joining is **horizontal** integration.
- First regulated market of India: **Karanja, 1886**.
- AGMARK Act: **1937**; DMI: **1935**.
- e-NAM started on **14 April 2016** and is run by **SFAC**.
- Father of modern marketing: **Philip Kotler**; four Ps: **McCarthy**.
- NIAM (National Institute of Agricultural Marketing) is at **Jaipur**.

"""

AGRIBIZ = r"""
### What agri-business is

**Agri-business (कृषि व्यवसाय)** covers all business that sells to farmers, farms, or buys from farmers. **John Davis** of Harvard used the word in **1955**, and he and **Ray Goldberg** made it known in their book of **1957**.

| Sector | Example |
|---|---|
| **Input** | Seed, fertiliser, machine, feed |
| **Farm** | Crop, milk, fish |
| **Product** | Processing, storage, retail, export |
| **Service** | Credit, insurance, soil testing, advice |

**Why one word for all these?** They rise and fall together. If monsoon fails, the tractor maker, the bank and the dal mill all suffer. As a country grows rich, the **farm** part becomes smaller and the **product** part bigger, because people buy bread and not wheat.

**How it differs from other business:** goods spoil, supply depends on weather, units are small, prices swing, and government has a hand in most prices.

| Idea | Meaning |
|---|---|
| **Supply chain** | **Movement** of goods from farm to buyer |
| **Value chain (Porter, 1985)** | **Value added** at each step; asks who earns how much |
| **Contract farming** | Price, quality and quantity are fixed **before sowing** |
| **FPO** | Company owned by farmers; idea from the **Y. K. Alagh** Committee, 2002 |
| **Franchise** | Using another firm's brand for a fee |
| **Start-up support** | RKVY-RAFTAAR agri-incubators; Agri-Clinics and Agri-Business Centres (training by **MANAGE**) |

**Contract farming.** *For the farmer:* sure price, good seed, advice. *Danger:* the company may reject the crop when market price is low. *For the company:* right quality on time. *Danger:* the farmer may sell outside when market price is high. A fair contract with quick settlement protects both.

**FPO.** Ten farmers can't bargain, but 500 can. The FPO buys inputs in bulk, sells in bulk and gives members the profit. About **4,724 FPOs** were on e-NAM by early 2026.

"""

PROJECT = r"""
### Starting a unit: is it worth the money?

**Break-even.** Below this output the unit loses money.

$$\text{Break-even output} = \frac{\text{fixed cost}}{\text{price} - \text{variable cost per unit}}$$

**Worked example (break-even):** A pickle unit has fixed cost of ₹1,20,000 a year. A jar costs ₹50 to make and sells at ₹90. Break-even is 1,20,000 / 40 = **3,000 jars**.

**Time value of money.** ₹100 today is better than ₹100 next year, because it can earn interest. So future money is **discounted** before adding.

| Test | Accept when |
|---|---|
| **Net present worth (NPW)** | More than **0** |
| **Benefit-cost ratio (BCR)** | More than **1** |
| **Internal rate of return (IRR)** | More than the bank's interest rate |

**Worked example (NPW):** ₹10,000 is spent now and brings ₹6,000 at the end of each of two years. Interest is 10%.

- Worth today: 6,000 / 1.10 = 5,455, and 6,000 / 1.21 = 4,959. Total is ₹10,414.
- NPW is 10,414 − 10,000 = **₹414**. BCR is **1.04**. The plan is just worth doing.
- Without discounting, the gain looked like ₹2,000.

[[end]]

- **SWOT** is a first look at any plan: **strength** and **weakness** inside, **opportunity** and **threat** outside.

"""

CREDIT = r"""
### Farm credit

**Credit (ऋण)** is the use of someone's money now for a promise to pay it back later. A farmer spends at sowing and earns at harvest, so credit fills the gap.

| Kind by time | Period | Use |
|---|---|---|
| **Short term** | 6 to 18 months | Seed, fertiliser, wages |
| **Medium term** | 2 to 5 years | Pump, cow, implements |
| **Long term** | More than 5 years, up to 25 | Well, tractor, land work |

| Kind by purpose | Use |
|---|---|
| **Production** | Raising a crop |
| **Investment (development)** | Lasting things |
| **Marketing** | Holding the crop for a better price |
| **Consumption** | Family needs |

| Security | Against |
|---|---|
| **Personal** | Trust only |
| **Collateral (chattel)** | Crop, cattle, warehouse receipt |
| **Mortgage** | Land |

**How a bank decides: the 3 Rs**

1. **Returns:** will the plan earn more than it costs?
2. **Repaying capacity:** after family needs, is enough left for the instalment?
3. **Risk-bearing ability:** if one crop fails, can the family still pay?

- **5 Cs:** character, capacity, capital, condition, common sense.
- **7 Ps:** productive purpose, personality, productivity, phased disbursement, proper utilisation, payment (repayment), protection.

| Institution or scheme | Point |
|---|---|
| **Kisan Credit Card (KCC)** | **1998**; 7% interest on crop loans up to ₹3 lakh, or **4%** if paid in time (terms of 2025-26) |
| **NABARD** | **12 July 1982**, Mumbai; top bank for rural credit |
| **Regional Rural Banks** | **2 October 1975**; shares 50 : 15 : 35 (Centre : State : sponsor bank) |
| **Lead Bank Scheme** | **1969** (Gadgil, Nariman) |
| **Priority sector for agriculture** | **18%** of bank credit |
| **MUDRA** | Up to ₹20 lakh (since 2024) |

"""

SOCIO = r"""
### Allied sectors and social side

| Sector | Fact |
|---|---|
| **Dairy** | India is **first** in milk; about a quarter of the world's |
| **Eggs** | India is **second** or third |
| **Fish** | India is **second** |
| **Farm sector** | About **46%** of workers, near **18%** of the economy |

**Read the last row again.** Nearly half the workers share less than a fifth of the income. This is the root of rural poverty. The answers are higher yield per person, more value added in villages, and jobs outside farming.

- **Why allied sectors matter:** a crop pays once or twice a year, but milk and eggs pay **every day**. Landless families can also keep goats and hens.

| Social side | Point |
|---|---|
| **Village groups** | Primary (family), secondary (club, co-operative) |
| **Migration** | **Push**: low income, drought. **Pull**: city jobs |
| **Women** | Do much of the work and own little land, so they find it hard to get loans |
| **Social change** | Tractor, phone, school, road |

### One-liners: agri-business

- First regulated market: **Karanja, 1886**; e-NAM: **14 April 2016**, run by **SFAC**.
- Word agribusiness: **Davis (1955), Davis and Goldberg (1957)**.
- Value chain: **Porter, 1985**.
- NPW must be above **0** and BCR above **1**.
- 3 Rs of credit: **returns, repaying capacity, risk-bearing ability**.
- KCC began in **1998**. NABARD's head office: **Mumbai**.
- Regional Rural Banks: **2 October 1975**.
- FPO idea: **Y. K. Alagh** Committee.

"""

INTEL = r"""
### What market intelligence is

**Market intelligence (बाज़ार आसूचना)** is price, arrival, stock, demand and policy news that is **collected, checked, studied and given in time**, so that a farmer can decide where and when to sell.

| Step | Example |
|---|---|
| **Data** | Onion arrival: 5,000 q |
| **Information** | Arrival is 20% below last week |
| **Intelligence** | Price may rise; hold the stock for a week |

**Why it matters.** The trader knows the price in ten mandis, and the farmer knows one. The one who knows less always loses the bargain. This is called **information asymmetry**.

- Test of good intelligence, **FAROUT**: **Forward-looking, Accurate, Resource-efficient, Objective, Useful, Timely**.

| Question of the farmer | Needs |
|---|---|
| **What to sow?** | Area sown elsewhere, last years' prices, stock |
| **Where to sell?** | Today's price in nearby mandis, less freight |
| **When to sell?** | Usual price by month, cost of storage |

**Worked example (which mandi?):** Mandi A pays ₹2,100/q and freight is ₹40. Mandi B pays ₹2,200 and freight is ₹170. Net is ₹2,060 in A and ₹2,030 in B. So the **lower** price pays better.

### Where the news comes from

| Source | Gives |
|---|---|
| **AGMARKNET (2000)** | Daily price and arrivals; run by **DMI and NIC** |
| **e-NAM** | Live bids |
| **Directorate of Economics and Statistics** | Area, yield, crop estimates |
| **FASAL; Mahalanobis National Crop Forecast Centre** | Crop forecast by satellite |
| **CACP** | Support-price reports |
| **APEDA, DGFT, DGCIS** | Exports, trade rules |
| **NCDEX (2003), MCX (2003)** | Futures |
| **NHB, NHRDF** | Fruits, vegetables; onion and garlic |
| **FAO Food Price Index** | World prices; base **2014–16 = 100** |
| **AMIS** | G20 market watch (2011) |
| **DEMIC, TNAU** | Price forecast before sowing |
| **Kisan Call Centre** | **1800-180-1551** |

"""

PRICE_STUDY = r"""
### Studying prices

A price moves for four reasons at the same time: **trend** (years), **season** (months), **cycle** (a few years) and **chance**. Study means taking them apart.

$$\text{Weighted average price} = \frac{\sum (\text{quantity} \times \text{price})}{\sum \text{quantity}}$$

**Worked example (weighted price):** 10 q sells at ₹2,000, 20 q at ₹2,100 and 30 q at ₹1,900.

- Total is 20,000 + 42,000 + 57,000 = ₹1,19,000 for 60 q.
- Mean is **₹1,983/q**. The plain average, ₹2,000, is wrong because most grain sold at the low price.

$$\text{Seasonal index} = \frac{\text{Mean price of the month}}{\text{Mean price of the year}} \times 100$$

**Worked example (seasonal index):** Onion is ₹1,200/q in May and the year's mean is ₹2,000. The index is **60**. In October it is ₹3,000, index **150**. If storage and loss cost less than ₹1,800/q, storing pays.

| Method | Use |
|---|---|
| **Moving average** | Smooths small ups and downs; shows the trend |
| **Regression** | Price from arrivals, rain, income |
| **ARIMA (Box and Jenkins)** | Short forecast from past prices |
| **Co-integration** | Do two mandis move together? |

| Index | Base year | Made by |
|---|---|---|
| **WPI** (wholesale) | **2011-12** | Office of the Economic Adviser |
| **CPI (combined)** (retail) | **2012**; new series with base 2024 | NSO |
| **CPI-AL, CPI-RL** | 1986-87; new base 2019 | Labour Bureau |

"""

FUTURES = r"""
### Risk in marketing

| Risk | Example | Protection |
|---|---|---|
| **Physical** | Fire, rats, rot | Good store, insurance |
| **Price** | Price falls after buying | Hedging, contract, MSP |
| **Institutional** | Sudden export ban, new tax | News, spreading sales |

### Futures and options

| Word | Meaning |
|---|---|
| **Spot** | Goods and money change hands now |
| **Forward** | **Private** promise for a later date; either side may break it |
| **Futures** | **Standard** promise on an **exchange**; low risk, as both sides keep margin money |
| **Option** | A right, **not a duty**. **Call**: to **buy**. **Put**: to **sell** (useful to farmers) |
| **Basis** | **Spot price − futures price** |
| **Contango, backwardation** | Futures **above** spot; futures **below** spot |
| **Bull, bear** | One who expects a **rise**; one who expects a **fall** |

**Hedging** is taking an **opposite** position in the futures market. Spot and futures prices move together, so loss in one is met by gain in the other.

**Worked example (hedging by a farmer):** In January a farmer has wheat in the field and sells futures at ₹2,600/q. At harvest both prices have fallen by ₹200.

- In the mandi the farmer gets ₹200 less than hoped.
- The farmer buys back futures at ₹2,400 and gains ₹200. The two cancel.
- If prices had risen, the farmer would lose on futures and gain in the mandi. So hedging gives a **sure price, not a high price**.

| Point | **Hedging** | **Speculation** |
|---|---|---|
| Aim | **Cut** risk | **Take** risk for profit |
| Has the goods? | Yes | Usually not |

- A good futures crop is **storable, easy to grade, grown and bought by many**. So wheat and guar seed fit; tomato doesn't.
- **SEBI** controls commodity exchanges since **2015**, when the Forward Markets Commission joined it. The older law was the Forward Contracts (Regulation) Act, 1952.

### One-liners: market intelligence

- AGMARKNET is run by the **DMI with NIC**.
- Hedging **reduces** price risk; speculation takes it.
- Basis = spot − **futures**.
- Put option is the right to **sell**.
- Base year of WPI: **2011-12**. FAO Food Price Index: **2014–16**.
- WPI measures **wholesale** prices; CPI **retail** prices.

"""

FLUCT = r"""
### Why farm prices swing so much

The price of a shirt hardly moves, but onion can go from ₹10 to ₹80 in a few months. Three facts together cause it:

1. **Supply can't change after sowing.** If price rises in October, new onion comes only months later.
2. **Demand hardly changes with price.** People eat about the same whether food is cheap or dear. Demand is **inelastic**.
3. **Weather changes output** every year.

So a **small** change in supply makes a **big** change in price.

$$E_d = \frac{\%\ \text{change in quantity}}{\%\ \text{change in price}}$$

| Good | Price elasticity |
|---|---|
| Salt | Near **0** |
| **Cereals** | **Below 1** (inelastic) |
| Fruits, meat | Near or above 1 |
| Luxury food | Above 1 |

**Worked example (bumper crop):** Elasticity for potato is 0.4. Supply rises 10%. Price must fall 10 / 0.4 = **25%** to sell it all. A farmer's income goes from 100 to 1.10 × 0.75 = **82.5**. So **all farmers together earn less from a good crop**.

[[end]]

- **King's law (Gregory King, 17th century)** says the same from the other side: a **10%** short crop raised the wheat price by about **30%**.
- **Engel's law (Ernst Engel, 1857):** as income grows, the **share** spent on food falls.
- **Giffen good:** a cheap food bought more when its price rises. **Veblen good:** costly and bought for show.

### Kinds of price change

| Kind | Length | Cause | Example |
|---|---|---|---|
| **Short-term** | Hours, days | Arrivals, strike | Vegetables |
| **Seasonal** | Within a year | **Low at harvest**, high before the next one | Wheat, onion |
| **Annual** | Year to year | Rain, area | Pulses |
| **Cyclical** | Some years | Farmers follow last year's price | Potato, sugarcane, pigs |
| **Secular (trend)** | 10 years or more | Population, income | General rise |
| **Irregular** | Any time | Flood, war, virus | |

### The cobweb theorem

Farmers decide this year's area by **last year's price**. Price is high, so all plant potato. Next year there is too much and price crashes, so all give up potato. Then it is short, and price jumps again. On a graph the path looks like a spider's web. **Nicholas Kaldor (1934)** gave the name.

<<COBWEB>>

| Cobweb | Slopes | Result |
|---|---|---|
| **Convergent** | Supply **less** elastic than demand | Settles |
| **Divergent** | Supply **more** elastic than demand | Swings grow |
| **Continuous** | Equal | Goes on the same |

- *How to escape it:* look at **area sown**, not last year's price. Do the opposite of the crowd.

### The cost of price swings

| Who | Cost |
|---|---|
| **Farmer** | Distress sale, debt, wrong crop next year |
| **Eater** | Costly onion, tomato, pulses |
| **Mill** | Idle plant, dear raw material |
| **Government** | Storage, subsidy, imports |

<<SWING>>

$$\text{Coefficient of variation} = \frac{\text{Standard deviation}}{\text{Mean}} \times 100$$

This number compares how much two prices swing. A crop with mean ₹2,000 and SD ₹200 (10%) is safer than one with mean ₹1,000 and SD ₹300 (30%).

**Worked example (store or sell?):** Onion sells at ₹1,200/q in April and ₹2,000 in August. Storage costs ₹200 and 20% is lost.

- From 1 q you sell 0.8 q for ₹1,600. Net is ₹1,400.
- Storing gains **₹200 per q**. If 30% is lost, net is ₹1,200 and there is **no gain**.

### Tools to steady prices

| Tool | How it works |
|---|---|
| **Support price (MSP)** | Puts a floor |
| **Buffer stock** | Buy when cheap, release when dear: FCI for grain, NAFED and NCCF for onion and pulses |
| **Price Stabilisation Fund (2014-15)** | Pays for that stock of onion, potato, pulses |
| **Market Intervention Scheme** | Perishables without MSP |
| **Operation Greens (2018)** | **TOP**: tomato, onion, potato; later all fruits and vegetables |
| **Open Market Sale Scheme** | FCI sells wheat and rice |
| **Essential Commodities Act, 1955** | Stock limits on traders |
| **Export and import duty** | Quick, but hurts trust of foreign buyers |
| **Warehouse receipt loan** | Farmer can wait |

<<PULSES>>

### One-liners: price changes

- Farm prices are lowest just **after harvest**.
- Demand for food is **inelastic**, so a small fall in supply raises the price a lot.
- Cobweb theorem: **Kaldor, 1934**; it fits **potato and sugarcane**.
- When supply is more elastic than demand the cobweb is **divergent**.
- Share of income spent on food falls as income grows: **Engel's law**.
- Operation Greens is for **tomato, onion, potato**.

"""

POLICY = r"""
### Why government steps into farm prices

At harvest every farmer sells and price falls. Before the next harvest price climbs. Left alone, both the farmer and the poor eater get hurt. **Agricultural price policy (कृषि मूल्य नीति)** tries to help both:

- the **farmer**, by a price that covers cost and leaves a profit;
- the **eater**, by food at a price that a poor family can pay;
- the **country**, by making farmers grow what is needed (more pulses, less paddy).

These pull against each other. A high wheat price helps the farmer and hurts the buyer. The gap is filled by **subsidy**.

| Price word | Meaning |
|---|---|
| **MSP (न्यूनतम समर्थन मूल्य)** | **Floor** price, told **before sowing** |
| **Procurement price** | Price at which government buys for the pool; now the same as MSP |
| **Issue price** | Price at which grain goes to states for ration shops |
| **FRP** (Fair and Remunerative Price) | Least price mills must pay for **sugarcane**. Before 2009-10 it was the statutory minimum price |
| **SAP** | State's own, higher cane price (UP, Punjab, Haryana) |

"""

CACP = r"""
### Who fixes the MSP

1. **CACP** (Commission for Agricultural Costs and Prices) studies and **advises**.
2. States and ministries give their views.
3. **CCEA** (Cabinet Committee on Economic Affairs) **approves**.
4. **FCI**, **NAFED**, NCCF, Cotton Corporation and state agencies **buy**.

- It began as the **Agricultural Prices Commission** in **January 1965**, on the advice of the **L. K. Jha** Committee. First chairman: **M. L. Dantwala**. It became CACP in **1985**. (One lecture book links the change with 1980.)

**Exam trap:** the CACP is **not a statutory body**. It is an office of the Agriculture Ministry, and it only **advises**. MSP itself has **no law** behind it. FRP of sugarcane **has** (Sugarcane Control Order, 1966).

**What the CACP looks at:** cost of production, change in input prices, demand and supply, market price at home and abroad, balance between crops, effect on industry and on cost of living, and **terms of trade** (prices farmers get against prices they pay).

| Group | Crops with MSP (22) |
|---|---|
| **7 cereals** | Paddy, wheat, maize, jowar, bajra, ragi, barley |
| **5 pulses** | Gram, tur, moong, urad, masur |
| **7 oilseeds** | Groundnut, mustard, soybean, sesame, sunflower, safflower, niger |
| **3 commercial** | Cotton, copra, jute. **Sugarcane has FRP** |

"""

COSTS = r"""
### Which cost?

| Cost | Has |
|---|---|
| **A₁** | All paid-out costs and depreciation |
| **A₂** | A₁ + rent of leased land |
| **A₂ + FL** | A₂ + **family labour**. MSP is at least **1.5 times** this (Budget 2018-19) |
| **C₂** | All, with rent of own land and interest on own capital |

The **National Commission on Farmers (M. S. Swaminathan)** asked for **C₂ + 50%**. The government pays **1.5 × (A₂ + FL)**. This gap is the heart of the MSP debate.

**Worked example (the two ways):** For a crop A₂ + FL is ₹1,600/q and C₂ is ₹2,100/q.

- Present rule: 1.5 × 1,600 = **₹2,400**.
- Swaminathan's way: 1.5 × 2,100 = **₹3,150**.

| MSP, kharif 2026-27 (₹/q) | | MSP, rabi 2027-28 (₹/q) | |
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

"""

BUFFER = r"""
### Buying, storing, giving: the food chain of government

| Step | Point |
|---|---|
| **Procurement** | **FCI (1965)** and states buy wheat and rice at MSP |
| **Buffer stock** | Kept for bad years and for the ration. Norms are checked on **1 January, April, July, October**; the highest is on **1 July** (411.2 lakh t), just after the wheat harvest |
| **Public distribution** | **NFSA, 2013**: 5 kg a person a month; 35 kg a family under Antyodaya |
| **Open market sale** | Extra stock is sold to cool prices |

**Economic cost** is MSP + buying, storage and transport. The gap between it and the issue price is the **food subsidy**.

**PM-AASHA (2018)** was made because MSP for pulses and oilseeds stayed only on paper:

| Part | How |
|---|---|
| **PSS** (Price Support Scheme) | NAFED, NCCF **buy** pulses, oilseeds, copra at MSP |
| **PDPS** (Price Deficiency Payment) | **No buying**. The gap between MSP and market price is paid to the farmer, up to 15% of MSP |
| **PSF** (Price Stabilisation Fund) | Buffer of onion, pulses to help **eaters** |
| **MIS** (Market Intervention) | Perishables without MSP |

**Good and bad of MSP**

- *Good:* it gave farmers courage to buy new seed and fertiliser in the Green Revolution, and it filled the stores.
- *Bad:* it works mainly for **wheat and rice in a few states**. So Punjab grows paddy, and its water table falls. The **Shanta Kumar Committee (2015)** found that only about **6%** of farmers sold at MSP.

"""

ONE_PRICE = r"""
### One-liners: price policy

- MSP is **advised** by CACP and **approved** by CCEA.
- MSP covers **22** crops; it is at least **1.5 × (A₂ + FL)**.
- Swaminathan Commission asked for **C₂ + 50%**.
- First MSP was for **wheat**, 1966-67.
- Price paid without buying the crop: **PDPS**.
- Sugarcane has **FRP**; it has the force of law.
- Highest buffer norm: **1 July**.

"""

INSURE_IDEA = r"""
### The idea of crop insurance

**Crop insurance (फसल बीमा)** doesn't stop hail or drought. It **shares the loss**. Many farmers pay a little, and the few who are hit get a lot.

**Worked example (sharing):** 100 farmers each risk ₹50,000. In a usual year 4 lose everything. The total loss is ₹2,00,000. If each pays ₹2,000, the fund can pay all four in full.

**Why is it so hard to run?**

| Trouble | Meaning |
|---|---|
| **Covariate risk** | Drought hits **all** at once, so the fund goes empty. A fire hits one house. This is why government must share the cost |
| **Adverse selection** | Only farmers on risky land join |
| **Moral hazard** | Once insured, a farmer may take less care |
| **Finding the loss** | Lakhs of small fields must be checked |

| Approach | How | Good and bad |
|---|---|---|
| **Individual** | Each farm's own loss is seen | Fair, but very costly |
| **Area** | Yield of the whole village unit is found by **crop-cutting experiments**; all get the same rate | Cheap; no cheating. But your field may fail and the village not |
| **Weather index** | Payment when rain or heat crosses a fixed limit | Quick; no field visit. But the station may be far |

"""

INSURE_HISTORY = r"""
### How it grew in India

| Year | Scheme | Lesson |
|---|---|---|
| **1972-73** | H-4 cotton, Gujarat; **individual** approach | Only 3,110 farmers; claims were 8 times the premium |
| **1979** | **Pilot scheme**; **area** approach of Prof. **V. M. Dandekar** (called the father of crop insurance in India) | Area approach works |
| **1985** | **Comprehensive Crop Insurance Scheme (CCIS)** | **Compulsory** for farmers with crop loans |
| **1999-2000** | **National Agricultural Insurance Scheme (NAIS)** | Open to farmers without loans too |
| **2002** | **Agriculture Insurance Company of India** | |
| **2007** | Weather-Based Crop Insurance | Weather index |
| **2010** | Modified NAIS | Private companies join |
| **18 February 2016** | **Pradhan Mantri Fasal Bima Yojana (PMFBY)**, from kharif 2016 | One nation, one scheme |

"""

PMFBY = r"""
### PMFBY

| Farmer's share | % of sum insured |
|---|---|
| **Kharif** food and oilseed crops | **2** |
| **Rabi** food and oilseed crops | **1.5** |
| **Commercial and horticultural** crops | **5** |

- The company charges the full (**actuarial**) premium. The rest is paid by Centre and State **50 : 50**; **90 : 10** in the North-East and Himalayan states.
- It has been **voluntary** for loan-taking farmers since **kharif 2020**. **Tenants and sharecroppers** can join.

**Worked example (premium):** Sum insured is ₹50,000 for kharif paddy and full premium is 10%.

- Full premium is ₹5,000. The farmer pays 2% of 50,000 = **₹1,000**.
- Centre and State pay ₹2,000 each.

| Loss | How it is judged |
|---|---|
| **Standing crop**: drought, flood, pests | **Area** yield |
| **Sowing not possible** | Up to **25%** of sum insured |
| **Local calamity**: hail, landslide, cloudburst, fire | **Each farm**; tell within **72 hours** |
| **After harvest**: crop drying in the field | Each farm; up to **14 days** |
| **New from kharif 2026** | **Wild animal attack** (add-on, where the state notifies the animals) and **paddy under water** in flood-prone and coastal areas |

- **Not covered:** war, theft, riots, own carelessness.

$$\text{Claim} = \frac{\text{threshold yield} - \text{actual yield}}{\text{threshold yield}} \times \text{sum insured}$$

**Threshold yield** is the mean of the **best 5 of the last 7** years × indemnity level (70, 80 or 90%).

**Worked example (claim):** Threshold yield is 4.0 t/ha, the area's actual yield is 3.0 t/ha and sum insured is ₹60,000.

- Claim is (4.0 − 3.0) / 4.0 × 60,000 = **₹15,000**.
- A farmer in this area whose own yield was 4.5 t also gets ₹15,000. A farmer who got nothing gets no more. This is the **area approach**.

| Tool | Work |
|---|---|
| **YES-TECH** | Yield from satellite and weather data |
| **WINDS** | Net of weather stations |
| **CROPIC** | Photos of the crop |
| **DigiClaim** | Claims paid direct to the bank |
| **Krishi Rakshak helpline** | **14447** |

- **RWBCIS** is the weather-index scheme that runs beside PMFBY, mostly for fruits and vegetables.

### One-liners: crop insurance

- Father of crop insurance in India: **V. M. Dandekar**.
- First trial: **H-4 cotton, 1972-73**.
- PMFBY: **18 February 2016**; farmer pays **2, 1.5 and 5%**.
- Local loss is told within **72 hours**.
- Threshold yield uses the best **5 of 7** years.
- Risk that hits all together: **covariate** risk.

"""

ICT_IDEA = r"""
### What ICT does for a farmer

**Information and communication technology (ICT, सूचना एवं संचार प्रौद्योगिकी)** is every tool that makes, keeps, moves and shows information: radio, TV, phone, computer, satellite, sensor.

An input like urea can be bought. But **when** to give it is information, and it costs nothing to copy. The same good advice can reach one farmer or one crore farmers. This is why ICT is powerful where extension workers are few. Teaching through the net is called **e-extension** or **cyber extension**.

| Time | The farmer asks | ICT gives |
|---|---|---|
| **Before sowing** | Which crop and seed? | Price trend, soil card, seed stock |
| **Growing** | Rain tomorrow? Which pest is this? | Weather message, photo diagnosis |
| **Harvest** | When and where to sell? | Mandi price, e-NAM |
| **After** | Was it worth it? | Farm accounts, insurance claim |

**A message works only if every link holds:** checked fact → own language → right medium → understood → action → **feedback**. A perfect message that comes after the rain is useless.

| Kind | Examples | Good | Bad |
|---|---|---|---|
| **One-way** | Radio, TV, SMS | Reaches crores cheaply | No question can be asked |
| **Two-way** | Call centre, video call, chat | Answers **your** problem | Needs experts and network |

"""

ICT_MEDIA = r"""
### Media, old and new

| Medium | Fact |
|---|---|
| **Farm radio** | Rural programmes since **1935–36**; **Radio Rural Forum: Pune, 1956**; Farm and Home units 1966 |
| **Television** | **Krishi Darshan: 26 January 1967**, 80 villages near Delhi |
| **SITE** | **1975-76**, satellite TV to **2,400 villages** in six states |
| **DD Kisan** | **26 May 2015** |
| **Community radio** | First at Anna University, 2004 |
| **Kisan Call Centre** | **21 January 2004** |
| **Common Service Centre** | 2006 |

### Kisan Call Centre: how a call is answered

The number is **1800-180-1551**, free, **6 am to 10 pm**, in **22 languages**, from 17 centres.

| Level | Who answers |
|---|---|
| **1** | A farm **graduate** who knows the local language. Most calls end here |
| **2** | A **subject expert** in a university, KVK or institute |
| **3** | A **special cell** studies the hard question and sends the answer later |

All questions are saved. If 500 farmers of one district ask about the same leaf spot in a week, the state knows that a disease is spreading.

### Early village projects

| Project | Lesson |
|---|---|
| **MSSRF information villages**, Puducherry (1998) | News in the local language, run by village women |
| **Warana wired village**, Maharashtra | A sugar co-operative joined 70 villages |
| **Gyandoot**, Dhar, Madhya Pradesh (2000) | Village kiosks for land records and prices |
| **e-Choupal** (**ITC, 2000**) | A trained farmer (**sanchalak**) runs a computer; farmers see the price at home and sell direct to ITC |
| **Digital Green** | Farmers learn from **videos of their own neighbours** |

- *Common lesson:* the machine is the easy part. A **trusted local person** makes it work.

"""

ICT_TECH = r"""
### New tools and how they work

| Tool | In simple words |
|---|---|
| **GPS (GNSS)** | Satellites tell **where** you are |
| **GIS** | Maps in **layers**: soil, water, crop. Put one over the other and see the answer |
| **Remote sensing** | Seeing the crop **without touching** it |
| **Internet of Things (IoT)** | Sensors in the field send readings by themselves; a pump can start when soil is dry |
| **Big data** | Volume, velocity, variety |
| **Artificial intelligence, machine learning** | The computer **learns from examples**: shown lakhs of leaf photos, it can name the disease |
| **Expert system** | Rules of an expert put in a computer |
| **Decision support system** | Shows "if you do this, that will happen", for example the **DSSAT** crop model |
| **Blockchain** | A record that **cannot be changed**: buyer can trace a mango to its orchard |
| **Cloud** | Data kept on far computers |
| **Bandwidth** | Speed at which a line carries data |
| **Drone** | Pictures and spraying |

**NDVI: how a satellite sees health.** A green leaf **takes in red** light for photosynthesis and **throws back near-infrared (NIR)**.

$$NDVI = \frac{NIR - Red}{NIR + Red}$$

**Worked example (NDVI):** A healthy field reflects 50% NIR and 8% red: 42 / 58 = **0.72**. A sick field reflects 30% and 15%: 15 / 45 = **0.33**. Bare soil is near 0.1 to 0.2, and water is below 0.

[[end]]

- **Limit:** NDVI tells **that** something is wrong, not **what**. Someone must still go and look.

"""

ICT_INDIA = r"""
### Services in India

| Need | Service |
|---|---|
| **Weather** | **Meghdoot, Mausam, Damini** (lightning) apps |
| **Price, sale** | **AGMARKNET** (2000), **e-NAM** (2016) |
| **Pest** | **NPSS (National Pest Surveillance System, 2024)**, Plantix |
| **Soil** | Soil Health Card portal |
| **Seed** | **SATHI** portal |
| **Insurance** | PMFBY app, YES-TECH, WINDS |
| **Machines** | FARMS app |
| **Land** | **Bhulekh, SVAMITVA** (drone maps of village homes) |
| **Advice** | **mKisan** SMS (2013), **Kisan Suvidha** (2016), **Kisan Sarathi** (2021), PUSA Krishi |
| **AI chat** | **Kisan e-Mitra** (2023) for PM-KISAN; **Bharat-VISTAAR** (17 February 2026) |
| **Studies** | **AgriDIKSHA, e-Krishi Shiksha, Krishikosh, CeRA (J-Gate)** |

### Digital Agriculture Mission (2 September 2024, ₹2,817 crore)

| Part | Work |
|---|---|
| **AgriStack** | **Farmer ID**, village maps, **crop sown registry** |
| **Krishi Decision Support System** | Weather, soil, satellite data in one place |
| **Soil profile maps** | 1:10,000 scale for 142 million ha |
| **Digital Crop Survey** | Phone survey of each plot |

**Why a farmer ID?** Today a farmer shows the same papers for loan, insurance, seed and MSP. One ID joined to land and crop can end this. **11.64 crore** IDs were made by 30 November 2026. *Worry:* tenants, who have no land papers, may be left out.

- **National e-Governance Plan in Agriculture** began in **2010-11**.

### Limits and answers

| Limit | Answer |
|---|---|
| **Digital divide**: some have access, some don't | Village centres, helpers |
| Poor network or power | Radio, **IVRS** (recorded voice), offline apps |
| Low reading skill | Voice, video, local language |
| Few women have phones | SHG, **Krishi Sakhi** |
| Wrong or old advice, fake news | Name of source and date on each message |
| Data misuse | **Digital Personal Data Protection Act, 2023** |

### One-liners: ICT

- Kisan Call Centre: **21 January 2004**, **1800-180-1551**, three levels.
- Krishi Darshan began on **26 January 1967**; DD Kisan in **2015**.
- SITE reached **2,400** villages in **1975-76**.
- Radio Rural Forum began at **Pune, 1956**.
- e-Choupal was started by **ITC**; e-NAM is run by **SFAC**.
- Lightning warning app: **Damini**.
- Digital Agriculture Mission: **2 September 2024**.
- NDVI uses **red and near-infrared** light.

"""

AFO_REPLACE = {
    "P04.T03.S04": ICT_IDEA + ICT_MEDIA + ICT_TECH + ICT_INDIA,
    "P04.T03.S05": AGRIBIZ + PROJECT + CREDIT + MARKET_IDEA + CHANNELS + EFFICIENCY + REFORM + SOCIO,
    "P04.T03.S07": POLICY + CACP + COSTS + BUFFER + ONE_PRICE + INSURE_IDEA + INSURE_HISTORY + PMFBY,
    "U07.T02.S01": MARKET_IDEA + MARKET_KINDS + CHANNELS + EFFICIENCY + REFORM + STRATEGY + ONE_MARKET,
    "U07.T02.S02": INTEL + PRICE_STUDY + FUTURES,
    "U07.T02.S03": fill(FLUCT, COBWEB=1, SWING=2, PULSES=3),
}
AFO_APPEND = {
    "U07.T03.S01": POLICY + CACP + BUFFER + ONE_PRICE,
    "U07.T03.S02": INSURE_IDEA + INSURE_HISTORY + PMFBY,
}
