"""Soil fertility, soil testing, fertilisers, INM and nitrogen written in full: U05.T02.S01-S07 and P04.T01.S04.

Conventions: see full_diseases.py. Sources: ICAR e-Course SSAC122 lectures 4-11, 13-20 (soil fertility) and
SSAC222 lectures 15, 17 (mixed fertilisers, biofertilisers); tables kept from the earlier short text
(afo_u05_u06, afo_more_1).

From general knowledge, not from a lecture: Parker's nutrient index limits, Baule unit, equivalent acidity,
Khaira found by Y. L. Nene, foliar strengths of urea, zinc and iron sprays, drip and band placement details,
redox order, most "why" sentences. The STCR worked example uses made-up figures and says so.
"""

import re

FERTILITY = r"""
### Fertile soil and productive soil

**Soil fertility (मृदा उर्वरता)** is the power of a soil to **supply nutrients** in right amounts, without any poison. **Soil productivity (उत्पादकता)** is its power to **give yield** under a set management.

**Exam trap:** Every productive soil is fertile, but every fertile soil is **not** productive. A waterlogged or very dry field may be rich in nutrients and still give nothing.

| Fertility | Productivity |
|---|---|
| Property of the **soil** alone | Result of soil, water, climate and care |
| Measured in the laboratory | Measured as yield per hectare |

**How the idea grew**

- **Van Helmont** (1577 to 1644) grew a willow in a tub and thought that plants are made of **water** only.
- **Justus von Liebig** (1840) said that plants feed on **minerals**. He is the father of **agricultural chemistry**.
- **J. B. Boussingault** made the first field trials with a balance sheet of nutrients.
- **Lawes and Gilbert** (1843) began the long experiments at **Rothamsted**, England. India's first such trial began at **Coimbatore in 1909**.

*What long trials show:* nitrogen alone lowers yield after some years. Without phosphorus the yield falls by half. **NPK with farmyard manure** gives the best and most steady yield, about 15 to 20% above NPK alone.

### Laws of plant food

**1. Law of the minimum (Liebig, 1862).** Growth is limited by the nutrient that is **shortest**, even if all others are plenty. Think of a barrel with one short plank: water stands only up to that plank. So urea on a zinc-poor field is wasted.

**2. Law of diminishing returns (Mitscherlich, 1909).** The first bag of fertiliser gives a big gain, the second a smaller gain, and the last almost none.

$$\log (A - Y) = \log A - c x$$

A is the highest possible yield, Y the yield got, x the dose and c a constant of the nutrient. A **Baule unit** is the dose that gives **half** of the highest yield.

*Lesson for the farmer:* the most **profitable** dose is always a little less than the dose for the highest yield.

"""

ESSENTIAL = r"""
### Essential nutrients

A plant holds more than 60 elements, but only **17** are essential. **Arnon and Stout (1939)** gave three tests:

1. Without it the plant **cannot finish its life cycle**.
2. **No other element** can take its place.
3. It takes part **directly** in the plant's life work.

{FIG1}| Group | Elements | Need |
|---|---|---|
| **From air and water** | C, H, O | About 94% of dry matter |
| **Primary** | **N, P, K** | Large |
| **Secondary** | **Ca, Mg, S** | Middle |
| **Micronutrients (8)** | **Fe, Mn, Zn, Cu, B, Mo, Cl, Ni** | Very small, but **equally essential** |
| **Beneficial** | Na, **Si** (rice, sugarcane), **Co** (nitrogen-fixing microbes), Se, V | Help some plants |

- **Nickel** was the last one added (1987). It is part of the enzyme **urease**.
- **D. J. Nicholas** gave the term *functional nutrient* for any element that does some work in the plant.

| Level in the plant | Meaning |
|---|---|
| **Deficient** | Low yield, with signs |
| **Hidden hunger** | Yield is lost but **no sign** is seen |
| **Critical level** | Below it the crop answers to fertiliser |
| **Sufficient** | More fertiliser gives no more yield |
| **Luxury consumption** | Plant takes more than it needs; common with **potassium** |
| **Toxic** | Growth is harmed |

"""

UPTAKE = r"""
### How nutrients reach the root and go in

| Way | What happens | Nutrients |
|---|---|---|
| **Mass flow** | Carried with water that the plant drinks | **N, Ca, Mg, S**, B |
| **Diffusion** | Moves from high to low concentration, a very short way: about 0.2 cm for K and 0.02 cm for P | **P, K** |
| **Root interception** | Root touches it while growing | Some Ca, Mg, Zn |

This table explains two field rules. Nitrate moves with water, so it can be **top-dressed**. Phosphorus hardly moves, so it must be **placed near the root**.

Inside the root, ions go between cells (**apoplast**) or through cells (**symplast**) to the xylem. Entry against concentration needs energy (**active uptake**). So a waterlogged root, short of oxygen, starves even in rich soil.

| Nutrient | Form taken up |
|---|---|
| Nitrogen | **NO₃⁻, NH₄⁺** |
| Phosphorus | **H₂PO₄⁻** (acid soil), **HPO₄²⁻** (alkaline soil) |
| Potassium | **K⁺** |
| Calcium, magnesium | Ca²⁺, Mg²⁺ |
| Sulphur | **SO₄²⁻** |
| Iron | **Fe²⁺** |
| Boron | **H₃BO₃**, taken **uncharged** |
| Molybdenum | **MoO₄²⁻** |

"""

ROLES = r"""
### Where the sign appears first

**Mobile** nutrients can be pulled out of old leaves and sent to new ones, so the **old** leaf suffers first. **Immobile** ones stay where they are, so the **young** leaf suffers first.

| Moves in plant | Nutrients | Sign first on |
|---|---|---|
| **Mobile** | **N, P, K, Mg** | **Old** leaves |
| Partly mobile | Zn, Mo | Middle or old leaves |
| **Immobile** | **Ca, B, Fe, Cu, Mn, S** | **Young** leaves, tip |

**Memory aid:** Mobile ones are **NPK Mg**.

### The primary nutrients

**Nitrogen (नाइट्रोजन)** builds **protein, chlorophyll** and nucleic acids. It gives leaf growth and dark green colour.

- *Short:* stunted plant; **old leaves turn yellow** in a V from the tip along the midrib; few tillers.
- *Too much:* soft, dark, leafy plant; **lodging**; late ripening; more pests; weak cotton fibre; less sugar in cane.

[[fig]]

**Phosphorus (फॉस्फोरस)** is in **ATP**, the energy coin of the cell, and in nucleic acids and phospholipids. It gives **early root growth**, flowering, seed (stored as **phytin**) and good nodules.

- *Short:* dull dark green or **purple** old leaves; thin stem; late ripening.
- *Too much:* brings **zinc and iron** shortage.

[[fig]]

**Potassium (पोटैशियम)** is not part of any compound. It works as a free ion. It opens and shuts **stomata**, moves sugar, and switches on about 60 enzymes. It gives strong stems and **resistance** to disease, cold and drought. For this it is called the *traffic policeman* of the plant.

- *Short:* **edges and tips of old leaves scorch**; weak stem; small, shrivelled grain.

### The secondary nutrients

| Nutrient | Work | Sign of shortage |
|---|---|---|
| **Calcium** | **Cell wall** (calcium pectate), root tip | **Growing tip dies**; young leaves stay folded; **blossom-end rot** of tomato; tip burn of cabbage; bitter pit of apple |
| **Magnesium** | **Centre of chlorophyll**; enzymes of ATP | Yellow **between veins of old** leaves; **reddening** of cotton leaves |
| **Sulphur** | Amino acids **methionine, cysteine, cystine**; oil; smell of onion and mustard | **Young** leaves turn yellow; tea yellows |

Sulphur is called the fourth major nutrient of **oilseeds and pulses**. Its shortage has grown as farmers moved from single superphosphate (which has sulphur) to DAP (which has none).

### The micronutrients

| Nutrient | Work | Sign of shortage |
|---|---|---|
| **Iron** | Makes chlorophyll; cytochrome, ferredoxin | Yellow between veins of **young** leaves; whole leaf turns white. Common in **lime-rich** soil and upland rice |
| **Zinc** | Makes **tryptophan**, so **auxin** | **Khaira of rice** (rusty spots), **white bud** of maize, **little leaf** and rosette of fruit trees |
| **Manganese** | **Splits water** in photosynthesis | **Grey speck** of oat, marsh spot of pea, **Pahala blight** of sugarcane |
| **Copper** | Respiration enzymes, lignin | **Dieback** of citrus; empty ears |
| **Boron** | **Pollen tube**, sugar movement, new cells | **Hollow stem and browning** of cauliflower; **heart rot** of beet; **fruit cracking**; poor seed set in sunflower |
| **Molybdenum** | **Nitrate reductase, nitrogenase** | **Whiptail** of cauliflower; poor nodules |
| **Chlorine** | Splits water, turgor | Rare |
| **Nickel** | **Urease** | Rare |

- **Zinc** is the micronutrient most often short in Indian soils. **Khaira** was found by **Y. L. Nene** at Pantnagar in 1966.
- *Cure:* **zinc sulphate 25 kg/ha** in soil, or spray 0.5% zinc sulphate with 0.25% lime. For iron, spray 0.5 to 1% ferrous sulphate.
- **Chelate** (Greek for *claw*) is an organic ring that holds a metal and keeps it soluble: **EDTA, DTPA, EDDHA**. EDDHA is best for iron in lime-rich soil.

| Soil pH | What becomes short |
|---|---|
| **Low (acid)** | P, Ca, Mg, **Mo**; aluminium and manganese may be toxic |
| **High (alkaline)** | P, **Fe, Zn, Mn, Cu, B** |
| **6.5 to 7.5** | Most nutrients freely available |

**Exam trap:** All micronutrients become **less** available as pH rises, except **molybdenum** (and chlorine).

"""

ONE_NUT = r"""
### One-liners: nutrients

- Essentiality: **Arnon and Stout, 1939**. Number: **17**.
- Law of the minimum: **Liebig**. Diminishing returns: **Mitscherlich**.
- N, Ca, Mg, S reach the root mostly by **mass flow**; P and K by **diffusion**.
- Khaira of rice: **zinc**. Whiptail of cauliflower: **molybdenum**.
- Blossom-end rot of tomato: **calcium**. Browning of cauliflower: **boron**.
- Magnesium is the centre of **chlorophyll**.
- Nickel is part of **urease**.
- Hidden hunger: shortage with **no sign**.
- Molybdenum becomes **more** available as pH rises.

"""

SOILTEST = r"""
### Soil testing

A leaf tells us of trouble after the harm is done. A **soil test (मृदा परीक्षण)** tells it **before sowing**. A soil test does not measure all the nutrient in soil. It measures the small **available** part, and gives an index of whether the crop will answer to fertiliser.

**Four steps:** collect the sample, extract and measure, interpret, recommend.

### Taking a soil sample

The laboratory uses 1 to 10 g of soil to judge a field that has two million kg per hectare in its top layer. So the sampling error is bigger than any laboratory error.

1. Divide the farm into **uniform units** by slope, colour, crop and past manuring. One sample for each.
2. Walk in a **zig-zag** path and stop at **15 to 20** spots.
3. Scrape off surface litter. Cut a **V-shaped** hole to **15 cm** and take a thin, even slice from its side.
4. Mix all slices on clean cloth.
5. **Quartering:** make a round heap, divide it into four, throw away two opposite quarters, mix the rest. Repeat till about **500 g** is left.
6. Dry in the **shade**, crush with a wooden mallet, pass through a **2 mm** sieve, and label.

| Crop or purpose | Depth |
|---|---|
| Field crops | **15 cm** |
| Deep-rooted crops | 30 cm |
| **Fruit trees** | Up to 90 cm or more, in layers |
| Salty soil | Surface crust apart, then 15 cm layers |

[[fig]]

**Do not sample** near bunds, trees, wells, paths or manure heaps, or just after fertiliser. For **micronutrients** use **stainless steel, plastic or wood**, since iron tools and galvanised pails spoil the result.

### Reading the result

| Test | Low | Medium | High | Method |
|---|---|---|---|---|
| **Organic carbon (%)** | Below 0.50 | 0.50 to 0.75 | Above 0.75 | **Walkley and Black** (chromic acid) |
| **Available N (kg/ha)** | Below **280** | 280 to 560 | Above **560** | **Alkaline permanganate** (Subbiah and Asija) |
| **Available P (kg/ha)** | Below **10** | 10 to 25 | Above **25** | **Olsen** (0.5 M NaHCO₃; neutral, alkaline soil); **Bray** (acid soil) |
| **Available K (kg/ha)** | Below **110** | 110 to 280 | Above **280** | Neutral normal **ammonium acetate**; **flame photometer** |

| Micronutrient | Critical level (mg/kg, **DTPA**) |
|---|---|
| **Zinc** | **0.6** |
| **Iron** | 4.5 |
| **Copper** | 0.2 |
| **Manganese** | 2.0 |
| **Boron** (hot water) | 0.5 |

| Soil pH | Class |
|---|---|
| Below 6.0 | Acid; needs lime |
| 6.0 to 8.5 | Normal to slightly alkaline |
| Above 8.5 | Sodic tendency; needs gypsum |

**Nutrient index (Parker)** sums up a village or district.

$$NI = \frac{(L \times 1) + (M \times 2) + (H \times 3)}{\text{total samples}}$$

L, M and H are the numbers of low, medium and high samples. Below **1.67** is low, 1.67 to 2.33 medium, above **2.33** high.

**Worked example (nutrient index):** Of 100 samples 60 are low, 30 medium and 10 high in N. NI = (60 + 60 + 30) ÷ 100 = **1.5**, so the village is low in nitrogen.

### Soil Health Card

The **Soil Health Card scheme** began on **19 February 2015** at **Suratgarh, Rajasthan**. The card has **12** parameters: N, P, K, S, Zn, Fe, Cu, Mn, B, pH, EC and organic carbon. One sample stands for **2.5 ha** of irrigated land or **10 ha** of rainfed land. The card also gives the dose for the farmer's crops.

{SHCFIG}"""

RECOMMEND = r"""
### Turning a test into a dose

| Approach | How | Point |
|---|---|---|
| **General (blanket) dose** | One dose for a crop and region, e.g. 120-60-60 | Easy; wastes or falls short |
| **Soil test rating** | Low: 25% more. High: 25% less | Simple |
| **Critical level (Cate and Nelson, 1965)** | Below the limit, apply; above it, do not | Good for P, K, micronutrients |
| **STCR, targeted yield** | Dose for a **chosen yield** | Most exact |
| **Maximum profit** | Dose where the last rupee of fertiliser returns one rupee | Economics |

**STCR (soil test crop response)** was started by ICAR in **1967**. **Truog (1960)** gave the idea of targeted yield and **B. Ramamoorthy** made it work in India with the **fertility gradient** method. Three things are measured: nutrient needed for one quintal of grain (NR), share of soil nutrient used (CS), and share of fertiliser used (CF).

$$FD = \frac{NR \times T}{CF} - \frac{CS}{CF} \times STV$$

FD is the fertiliser dose, T the target yield, and STV the soil test value.

[[fig]]

**Worked example (targeted yield, with figures chosen for practice):** Target 50 q/ha; NR 2.4 kg N per q; soil N 250 kg/ha; CS 20%; CF 40%.

- Crop needs 50 × 2.4 = 120 kg N.
- Soil gives 250 × 0.20 = 50 kg.
- Fertiliser must give 70 kg. As only 40% is used, the dose is 70 ÷ 0.40 = **175 kg N/ha**.

### Testing the plant

- **Eye:** quick, but late, and signs can mislead.
- **Tissue test:** sap is coloured with a reagent in the field.
- **Total analysis:** a fixed leaf at a fixed age is compared with the critical level.
- **DRIS** (Beaufils) compares **ratios** such as N/P and N/K, which change little with age.
- **Crop logging:** a graph of cane health kept through the season; **H. F. Clements**, Hawaii, for **sugarcane**.

| Biological test | Uses |
|---|---|
| **Neubauer** | 100 rye seedlings on 100 g soil; for P and K |
| *Aspergillus niger* | K, Cu, Mg |
| *Azotobacter* (Sackett and Stewart) | P and K |
| *Cunninghamella* | P |
| **Sunflower pot test** | Boron |

"""

FERTS = r"""
### Fertilisers

A **fertiliser (उर्वरक)** is a factory-made or natural salt that carries plant food in **concentrated** form. A **manure (खाद)** is organic, bulky and weak, but it also feeds the soil.

- **Grade** is the guaranteed percentage of **N, P₂O₅, K₂O** in that order. DAP is 18-46-0.
- **Straight** fertiliser has one main nutrient. **Complex** has two or more in one grain. **Mixed** is a physical mixture.
- **Complete** fertiliser has N, P and K. **Filler** (sand, sawdust) makes up the weight.
- All are ruled by the **Fertiliser Control Order, 1985**, under the Essential Commodities Act.

| Nitrogen fertiliser | N (%) | Form | Point |
|---|---|---|---|
| **Urea** | **46** | Amide | Cheapest; needs urease; over 80% of N used in India |
| **Ammonium sulphate** | **20.6** | Ammonium | 24% S; strongly acid-forming; good for rice, tea |
| Ammonium chloride | 25 | Ammonium | Good for rice; not for tobacco or potato |
| **Calcium ammonium nitrate** | 25 to 26 | Both | **Neutral**; "Kisan Khad" |
| Calcium nitrate, sodium nitrate | 15.5, 16 | Nitrate | **Basic**; act at once; not for flooded rice |
| **Anhydrous ammonia** | **82** | Ammonia gas | Highest N; injected in soil |

| Phosphorus fertiliser | P₂O₅ (%) | Soluble in |
|---|---|---|
| **Single superphosphate (SSP)** | **16**; also 11 to 12% S, 19% Ca | **Water** |
| Triple superphosphate | 46 | Water |
| **DAP** | **46** (with 18% N) | Water |
| MAP | 52 (with 11% N) | Water |
| **Dicalcium phosphate** | 34 to 39 | **Citric acid** |
| **Basic slag** | 3 to 18 | Citric acid |
| **Rock phosphate, bone meal** | 20 to 40; 20 to 25 | **Strong acid only** |

| Potassium fertiliser | K₂O (%) | Point |
|---|---|---|
| **Muriate of potash (KCl)** | **60** | Cheapest; not for tobacco, potato, grapes (chlorine spoils quality) |
| **Sulphate of potash** | **50** | For **tobacco, potato**, fruits |
| Potassium nitrate | 44 (13% N) | Leaf spray, drip |
| **Schoenite** | 22 to 23 | Has Mg |

**Acid or basic?** Ammonium fertilisers leave **acid**, because nitrification gives H⁺. **Equivalent acidity** is the kg of calcium carbonate needed to undo 100 kg of the fertiliser: ammonium chloride **128**, ammonium sulphate **110**, urea about **80**.

**Mixing rules**

- Do **not** mix ammonium fertilisers with **lime, basic slag or rock phosphate**; ammonia escapes.
- Do **not** mix superphosphate with **lime**; soluble P turns insoluble.
- Do not **store** any mixture that has **urea or CAN**; it draws water and cakes. Mix and use the same day.

### Working out the dose

$$\text{Fertiliser (kg/ha)} = \frac{\text{nutrient dose (kg/ha)} \times 100}{\text{nutrient in fertiliser (\%)}}$$

**Worked example (Urea and DAP):** Dose is 120 kg N and 60 kg P₂O₅ per ha. Start with DAP, as it gives both.

- DAP for 60 kg P₂O₅: 60 × 100 ÷ 46 = **130 kg**. It also gives 130 × 0.18 = 23.5 kg N.
- Left: 120 − 23.5 = 96.5 kg N. Urea: 96.5 × 100 ÷ 46 = **210 kg**.

[[end]]

$$P = P_2O_5 \times 0.44 \qquad K = K_2O \times 0.83$$

$$P_2O_5 = P \times 2.29 \qquad K_2O = K \times 1.20$$

- Ideal N : P₂O₅ : K₂O use for India as a whole is taken as **4 : 2 : 1**.

### Right source, rate, time and place (4R)

| Method | How | Best for |
|---|---|---|
| **Broadcasting** | Spread by hand; *basal* before sowing, *top dressing* in the standing crop | Urea in close crops |
| **Band placement** | A line **5 cm to the side and 5 cm below** the seed | **Phosphorus**, potassium |
| **Plough sole** | Dropped behind the plough | Dry land |
| **Deep placement** | Pressed into the mud | N in flooded rice |
| **Ring** | In a circle under the canopy edge | Fruit trees |
| **Foliar spray** | 1 to 2% urea on leaves | Micronutrients, drought, late stage |
| **Fertigation** | With drip water | High-value crops; efficiency 80 to 90% |
| **Seed coating, root dip** | With small amounts | Zn, Mo, biofertiliser |

*Time:* **P and K** at sowing, as they do not move much and are needed early. **N in 2 to 4 splits**, at the stages of greatest need. **Do not** top-dress urea on wet leaves, before heavy rain, or on dry soil.

| Nutrient | Used by the first crop |
|---|---|
| **N** | 30 to 50% |
| **P** | **15 to 20%** |
| **K** | 60 to 80% |
| Zn and other micronutrients | 2 to 5% |

"""

ONE_TEST = r"""
### One-liners: soil testing and fertilisers

- Soil sample depth for field crops: **15 cm**; spots: **15 to 20**, zig-zag.
- Low available N is below **280 kg/ha**; low P below **10**; low K below **110**.
- Organic carbon: **Walkley and Black**. Available N: **alkaline permanganate**.
- Olsen's method: **phosphorus** in alkaline soil; **Bray** in acid soil.
- Flame photometer measures **potassium**; micronutrients by **DTPA**.
- Zinc critical level: **0.6 mg/kg**.
- STCR: **Ramamoorthy**. Crop logging: **Clements**, sugarcane.
- Urea has **46% N**; DAP has **18% N and 46% P₂O₅**; SSP has **16%** P₂O₅ with sulphur.
- Potash for tobacco: **sulphate of potash**.
- Soil Health Card: **2015**, **12** parameters.
- P is placed **5 cm** to the side and below the seed.

"""

NCYCLE = r"""
### Nitrogen in the soil

About **98%** of soil nitrogen is locked in **organic matter**. Plants cannot use it until microbes change it. Tropical soils hold only 0.03 to 0.1% total nitrogen, because heat burns humus fast.

[[fig]]

| Step | Change | Who does it |
|---|---|---|
| **Aminisation** | Protein to amino acids | Bacteria, fungi |
| **Ammonification** | Amino acids to NH₄⁺ | Many microbes |
| **Nitrification, step 1** | NH₄⁺ to **NO₂⁻** (nitrite) | *Nitrosomonas* |
| **Nitrification, step 2** | NO₂⁻ to **NO₃⁻** (nitrate) | *Nitrobacter* |
| **Denitrification** | NO₃⁻ to N₂ | *Pseudomonas, Bacillus, Paracoccus* |
| **Immobilisation** | NH₄⁺, NO₃⁻ to microbe protein | All microbes |

$$\text{Urea} + H_2O \xrightarrow{\text{urease}} 2NH_3 + CO_2$$

$$2NH_4^+ + 3O_2 \xrightarrow{\textit{Nitrosomonas}} 2NO_2^- + 2H_2O + 4H^+$$

$$2NO_2^- + O_2 \xrightarrow{\textit{Nitrobacter}} 2NO_3^-$$

$$NO_3^- \rightarrow NO_2^- \rightarrow NO \rightarrow N_2O \rightarrow N_2$$

- **Nitrification needs air**, 25 to 35 °C, moist soil and pH near neutral. It makes soil **acid** (see the 4H⁺).
- **Denitrification needs the absence of air**, nitrate, and carbon as food.

### C:N ratio: who gets the nitrogen?

Microbes eat carbon for energy but need nitrogen for their bodies. When straw is ploughed in, food is plenty but nitrogen is short, so microbes **take nitrogen from the soil** and the crop turns yellow for some weeks.

| C:N ratio of residue | What happens |
|---|---|
| **Below 20:1** | **Mineralisation**: nitrogen is set free |
| 20:1 to 30:1 | Neither gain nor loss |
| **Above 30:1** | **Immobilisation**: soil nitrogen is locked |

| Material | C:N ratio |
|---|---|
| Microbes | 4:1 to 9:1 |
| **Soil humus** | **10:1 to 12:1** |
| Legume green manure | 13:1 to 25:1 |
| Rotted farmyard manure | About 20:1 |
| **Wheat or rice straw** | **80:1 to 100:1** |
| **Sawdust** | **400:1** |

*Field rule:* plough straw in **3 to 4 weeks** before sowing, with a little urea.

"""

LOSSES = r"""
### Ways nitrogen is lost

Of 100 kg nitrogen given, the crop often takes only 30 to 50 kg. The rest goes in five ways.

{LOSSFIG}**1. Ammonia volatilisation (वाष्पीकरण).** Urea on the soil surface turns to ammonia gas and flies away. It is high when **pH is above 7**, soil is limy or sandy, and the day is hot and windy. *Stop it:* mix urea into soil, or irrigate just after.

**2. Leaching (निक्षालन).** Nitrate is a **negative** ion, and so are clay particles. They do not hold each other, so nitrate goes down with water. It is high in **sandy soil and heavy rain**. It also spoils wells: water with more than **45 mg nitrate per litre** harms babies (**blue baby disease**). *Stop it:* small doses, ammonium form, deep-rooted crops.

**3. Denitrification.** In waterlogged soil microbes take oxygen from nitrate and set free **N₂ and N₂O**. N₂O also warms the earth. *Stop it:* drain, and keep nitrate out of flooded soil.

**4. Run-off and erosion.** Carries 8 to 15 kg N/ha in a year. *Stop it:* bunds, cover crop.

**5. Ammonium fixation.** NH₄⁺ gets caught between the layers of **illite and vermiculite**. This is a slow store more than a loss.

### Ways to cut the loss

| Kind | How it works | Names |
|---|---|---|
| **Nitrification inhibitor** | Checks *Nitrosomonas*; N stays as ammonium | **N-Serve (nitrapyrin)**, AM, **DCD**, neem cake (nimin), karanjin |
| **Urease inhibitor** | Slows change of urea to ammonia | **NBPT**, hydroquinone, PPD |
| **Coated or slow-release** | Dissolves slowly | **Sulphur-coated urea**, neem-coated urea, lac-coated urea, IBDU, urea-form, CDU |
| **Deep placement** | Keeps N where air does not reach | Urea super granules |
| **Split doses** | Little at a time | 2 to 4 splits |

- All urea sold in India has been **neem-coated** since **2015**. It is slower to change, saves about 10% N, and cannot be misused in industry.

"""

ONE_LOSS = r"""
### One-liners: nitrogen loss

- *Nitrosomonas* makes **nitrite**; *Nitrobacter* makes **nitrate**.
- Nitrate **leaches** because it is a negative ion.
- Denitrification needs **no oxygen**; nitrification needs oxygen and makes soil **acid**.
- Ammonia loss is highest at **high pH** with surface urea.
- **N-Serve** is a nitrification inhibitor; **NBPT** a urease inhibitor.
- C:N ratio of humus: **10:1 to 12:1**. **Immobilisation** above **30:1**.

"""

RICE = r"""
### Two layers of a flooded rice soil

When a field is flooded, water fills the pores and air cannot enter. In a day or two microbes use up the oxygen. Only a thin skin on top still gets oxygen from the water. So the soil splits into two layers.

| Layer | Condition | Nitrogen |
|---|---|---|
| **Thin surface layer** (about 1 to 10 mm) | **Oxidised**, brown | NH₄⁺ changes to NO₃⁻ |
| **Below it** | **Reduced**, blue-grey | NH₄⁺ is stable; NO₃⁻ is lost as N₂ |

[[fig]]

### What happens to urea in a flooded field

1. Urea on the water changes to ammonium in **2 to 4 days**.
2. Algae take CO₂ from the water by day, so its pH rises to **8 to 9**. Ammonia gas then escapes.
3. Ammonium in the top layer changes to **nitrate**.
4. Nitrate moves down to the layer without air and is lost as **N₂ and N₂O**.

This chain, **nitrification then denitrification**, is why nitrogen use efficiency of rice is only **30 to 40%**.

**Two rules follow.** Use **ammonium or urea**, never nitrate. Put it **deep, in the reduced layer**, where ammonium is safe.

### Order of change after flooding

Microbes that have no oxygen breathe with other things, one after another.

| Step | Changes to | Redox potential (mV, approx.) |
|---|---|---|
| O₂ | H₂O | +380 to +320 |
| **NO₃⁻** | **N₂** | +280 to +220 |
| Mn⁴⁺ | Mn²⁺ | +220 to +180 |
| **Fe³⁺** | **Fe²⁺** (soil turns grey-blue) | +180 to +150 |
| SO₄²⁻ | **H₂S** (rotten egg smell) | −120 to −180 |
| CO₂ | **CH₄** | −200 to −280 |

- **pH** moves to **6.5 to 7**, in both acid and alkaline soil.
- **Freed:** P, Fe, Mn, Si. **Lowered:** **Zn** and S. So **Khaira** is common in wet rice.

### Forms and time of nitrogen for rice

| Form | Point |
|---|---|
| **Urea super granule (USG)** | 1 to 3 g ball; pressed **5 to 10 cm** deep, one for every **four hills**, about a week after planting. Not for sandy soil |
| **Neem-coated urea** | Slow; saves about 10% N |
| **Sulphur-coated urea** | Slow; gives S |
| **Nano urea (liquid)** | IFFCO, 2021; leaf spray at **2 to 4 mL per litre** |
| **Mudball** | Old Japanese way to put N deep |

| Stage | Share |
|---|---|
| **Basal** (puddled in) | One-half |
| **Active tillering** (about 21 days after planting) | One-fourth |
| **Panicle initiation** (about 45 to 50 days) | One-fourth |

- **Leaf colour chart (LCC):** match the **youngest fully open leaf**, in shade. Give N when the colour is below **panel 4** (panel 3 for Basmati).
- **SPAD meter** limit for transplanted rice: **35**.

### Working out efficiency

[[fig]]

| Name | Formula | It tells |
|---|---|---|
| **Agronomic efficiency** | (Yield with N − yield without N) ÷ N applied | Extra grain per kg N |
| **Apparent recovery (%)** | (N taken with − N taken without) ÷ N applied × 100 | Share that entered the crop |
| **Physiological efficiency** | Extra yield ÷ extra N taken | How well the plant uses it |
| **Partial factor productivity** | Yield ÷ N applied | Easy, but counts soil N too |

**Worked example (rice):** Yield is 4,000 kg/ha without N and 4,800 kg/ha with 80 kg N. N taken up is 50 and 78 kg.

- Agronomic efficiency: 800 ÷ 80 = **10 kg grain per kg N**.
- Recovery: 28 ÷ 80 × 100 = **35%**.
- Physiological efficiency: 800 ÷ 28 = **28.6**.
- Partial factor productivity: 4,800 ÷ 80 = **60**.

### One-liners: rice nitrogen

- Nitrogen recovery in rice: **30 to 40%**.
- Best form: **ammonium**; best place: the **reduced** layer.
- USG: one for **four hills**, 5 to 10 cm deep.
- LCC limit: **panel 4**; SPAD limit: **35**.
- After oxygen, **nitrate** is reduced first, then Mn, then **iron**.
- Flooding brings pH near **7** and frees **phosphorus**.

"""

FIXATION = r"""
### Biological nitrogen fixation

Air is 78% nitrogen, yet plants starve for it. The two atoms of N₂ are held by a **triple bond** that no plant can break. Some bacteria can.

$$N_2 + 8H^+ + 8e^- + 16ATP \rightarrow 2NH_3 + H_2 + 16ADP + 16P_i$$

The **Haber-Bosch** factory does the same work with great heat and pressure. Bacteria do it at field temperature.

**Nitrogenase, the enzyme**

| Part | Metal |
|---|---|
| **Fe protein** (dinitrogenase reductase) | Iron |
| **Mo-Fe protein** (dinitrogenase) | **Molybdenum and iron** |

**Its great weakness: oxygen kills it.** Each fixer has its own shield.

| Fixer | Shield |
|---|---|
| **Legume nodule** | **Leghaemoglobin**, which holds oxygen and makes the nodule **pink** |
| **Blue-green algae** | Thick-walled **heterocyst** |
| *Azotobacter* | Very fast breathing |

| Type | Microbe | N fixed (kg/ha in a year or season) |
|---|---|---|
| **Symbiotic, legume** | *Rhizobium, Bradyrhizobium* | **50 to 200**; lucerne 150 to 250 |
| **Symbiotic, non-legume** | *Frankia* in *Casuarina* and *Alnus* | 40 to 150 |
| **Symbiotic, fern** | *Anabaena azollae* in *Azolla* | 30 to 105 |
| **Associative** | *Azospirillum* | 20 to 40 |
| **Endophytic** | *Gluconacetobacter diazotrophicus* in **sugarcane** | |
| **Free-living, aerobic** | *Azotobacter, Beijerinckia* | 20 to 30 |
| **Free-living, anaerobic** | *Clostridium pasteurianum* | Small |
| **Photosynthetic** | Blue-green algae, *Rhodospirillum* | 20 to 30 |

[[fig]]

### How a root nodule forms

1. The root gives out **flavonoids**. *Rhizobium* gathers around.
2. Its **nod genes** make the **Nod factor**. The root hair **curls** and traps bacteria.
3. An **infection thread** carries them into the cortex.
4. Cells divide and a nodule grows. Bacteria change to **bacteroids** and begin to fix nitrogen.
5. The plant gives **sugar**; the bacteroid gives **ammonia**. It leaves the nodule as **amide** or **ureide**.

[[fig]]

| Nodule export | Crops |
|---|---|
| **Amides** (asparagine, glutamine) | Pea, gram, lentil, lucerne (cool season) |
| **Ureides** (allantoin) | Soybean, cowpea, moong, arhar (warm season) |

**How to know a working nodule:** cut it. **Pink** is active, **green** is old, **white** is not yet working or useless.

**What helps:** right strain, **Mo, Co, Fe, P, Ca**, near-neutral soil, air. **What stops it:** much **urea**, acid soil, waterlogging, drought. So pulses get only **15 to 20 kg N/ha** as a starter dose.

- Fixing genes are **nif genes**; *Klebsiella pneumoniae* has about 20.
- Activity is measured by the **acetylene reduction test**: acetylene changes to **ethylene**.

| Scientist | Work |
|---|---|
| **Hellriegel and Wilfarth (1886–88)** | Legumes fix nitrogen in nodules |
| **Beijerinck (1888; 1901)** | *Rhizobium*; *Azotobacter* |
| **Winogradsky (1893)** | *Clostridium pasteurianum* |
| **Döbereiner** | *Azospirillum* in grasses; *associative symbiosis* |
| **P. K. De (1939)** | Blue-green algae feed Indian rice fields |

### One-liners: nitrogen fixation

- Nitrogenase needs **16 ATP** for one molecule of N₂ and has **Mo and Fe**.
- Active nodules are **pink** because of **leghaemoglobin**.
- *Frankia* fixes nitrogen in **Casuarina**.
- *Clostridium* is an **anaerobic** free-living fixer.
- Heterocyst is the N-fixing cell of **blue-green algae**.
- Test: **acetylene reduction**.

"""

MANURES = r"""
### Integrated nutrient management

**Integrated nutrient management, INM (एकीकृत पोषक तत्व प्रबंधन)** means feeding the crop from **chemical fertiliser, organic manure, crop residue, green manure and biofertiliser together**.

**Why together?** Fertiliser gives food fast, but alone it leaves the soil hard and short of zinc and sulphur. Manure gives little food, but it feeds microbes, holds water and carries micronutrients. A common plan is **75% of the dose from fertiliser and 25% from manure**.

### Organic manures

| Manure | N (%) | P₂O₅ (%) | K₂O (%) |
|---|---|---|---|
| **Farmyard manure (FYM)** | **0.5** | **0.2 to 0.25** | **0.5** |
| Rural compost | 0.5 | 0.2 | 0.5 |
| Town compost | 1.4 | 1.0 | 1.4 |
| **Vermicompost** | 1.5 to 3.0 | 1.0 | 1.5 |
| **Poultry manure** | **3.0** | **2.6** | 1.4 |
| Sheep and goat dung | 3.0 | 1.0 | 2.0 |

- Spread FYM **3 to 4 weeks before sowing** and mix it the same day. Heaps left in the sun lose their ammonia.
- The first crop gets about 30% of its N, 60 to 70% of its P and 75% of its K. The rest helps later crops.

| Oil cake (concentrated manure) | N (%) | P₂O₅ (%) | K₂O (%) |
|---|---|---|---|
| **Groundnut cake** | **7.3** | 1.5 | 1.3 |
| **Neem cake** (not eaten by cattle) | 5.2 | 1.0 | 1.4 |
| Castor cake (not eaten by cattle) | 4.3 | 1.8 | 1.3 |
| Mahua cake (not eaten by cattle) | 2.5 | 0.8 | 1.2 |
| Mustard cake | 5.2 | 1.8 | 1.2 |
| **Blood meal** | **10 to 12** | 1 to 2 | 1.0 |
| Bone meal, raw | 3 to 4 | **20 to 25** | Nil |

**Green manuring (हरी खाद)** is ploughing in a green crop, best at **flowering**, when it has most nitrogen and is still soft. After that it turns woody and rots slowly.

| Crop | Scientific name | Age (days) | N added (kg/ha) |
|---|---|---|---|
| **Sunhemp (सनई)** | *Crotalaria juncea* | 60 | 134 |
| **Dhaincha (ढैंचा)** | *Sesbania aculeata* | 60 | 133 |
| *Sesbania rostrata* | **Stem nodules**; from West Africa | 50 | 96 |
| Pillipesara | *Vigna trilobata* | 60 | 102 |
| Cowpea | *Vigna unguiculata* | 60 | 74 |

- These are high figures of good crops. Many books give **75 to 90 kg/ha** for dhaincha and sunhemp.
- Dhaincha suits **salty and wet** soil; sunhemp suits **well-drained** soil.
- Green **leaf** manure is cut from trees: *Gliricidia*, *Pongamia*, **neem, subabul**.

**Worked example (N from residue):** 1,000 kg dry residue has 2.0% N, so total N is **20 kg**. If 25% is released in the first season, the crop gets 20 × 0.25 = **5 kg**.

"""

BIOFERT = r"""
### Biofertilisers

A **biofertiliser (जैव उर्वरक)** is a carrier with **living microbes** that fix nitrogen or free phosphorus. It is not food itself; it is a worker that brings food.

| Biofertiliser | Crop | Work |
|---|---|---|
| *Rhizobium* | Legumes | **Symbiotic**; 50 to 200 kg N/ha |
| *Azotobacter* | Wheat, cotton, vegetables | **Free-living**, aerobic; 20 to 30 kg N; also gives growth hormones |
| *Azospirillum* | Rice, maize, sorghum, millets | **Associative**; 20 to 40 kg N; makes roots branch |
| *Gluconacetobacter* | **Sugarcane** | Lives **inside** cane |
| **Blue-green algae** (*Anabaena, Nostoc*) | Rice | 20 to 30 kg N |
| *Azolla* | Rice | 30 to 60 kg N; also feed |
| **PSB** (*Bacillus megaterium, Pseudomonas striata*) | All crops | **Dissolves** fixed phosphorus with acids |
| **Mycorrhiza (VAM)** | Most crops, not mustard family | **Carries** phosphorus, zinc and water; its threads reach where roots cannot |

**Exam trap:** PSB **dissolves** phosphorus. Mycorrhiza **moves** it to the root.

{INMFIG}**Cross-inoculation groups.** A strain works only on its own group of legumes.

| Microbe | Group | Crops |
|---|---|---|
| *R. leguminosarum* bv. *viciae* | **Pea** | Pea, lentil |
| *R. leguminosarum* bv. *phaseoli* | Bean | Rajma |
| *R. leguminosarum* bv. *trifolii* | Clover | Berseem |
| *Sinorhizobium meliloti* | **Alfalfa** | Lucerne, methi |
| *Bradyrhizobium japonicum* | **Soybean** | Soybean |
| *Bradyrhizobium* sp. | **Cowpea** | Cowpea, moong, urad, arhar, groundnut |
| *Mesorhizobium ciceri* | Chickpea | Gram |
| *Azorhizobium caulinodans* | Stem nodules | *Sesbania rostrata* |

- *Rhizobium* grows **fast** (doubles in 2 to 4 hours). *Bradyrhizobium* grows **slowly**.

| Way of use | Dose |
|---|---|
| **Seed treatment** | **200 g packet for 10 kg seed**, with jaggery or gum; dry in the **shade** |
| Seedling root dip | 1 to 2 kg in 40 L water, 15 to 30 minutes |
| Soil | 4 to 5 kg/ha mixed with 50 kg fine manure |
| **Blue-green algae** | **10 kg/ha**, one week after transplanting rice |
| **Azolla** | 0.5 to 1.0 t/ha as seed |

**Caution:** Treat seed with **F**ungicide first, **I**nsecticide next and **R**hizobium last (**FIR**). Never mix biofertiliser with chemical fertiliser or keep it in the sun. The carrier is **lignite or peat**.

### One-liners: INM

- *Azotobacter* is **free-living**; *Azospirillum* is **associative**; *Rhizobium* is **symbiotic**.
- Biofertiliser of sugarcane: *Gluconacetobacter*.
- Mycorrhiza mainly helps in **phosphorus** uptake.
- *Sesbania rostrata* bears nodules on its **stem**.
- Seed dose of *Rhizobium*: **200 g for 10 kg seed**. Order: **FIR**.
- Highest N among oil cakes: **groundnut cake (about 7%)**. Not eaten by cattle: **neem, castor, mahua**.
- Soybean needs *Bradyrhizobium japonicum*.

"""

PK = r"""
### Phosphorus in the soil

A soil may hold 1,000 kg of phosphorus per hectare and yet the crop starves. Nearly all of it is **fixed**, that is, locked in insoluble salts. Its first source is the mineral **apatite**.

| Form | Point |
|---|---|
| **H₂PO₄⁻** | Main form in **acid** soil; taken most easily |
| **HPO₄²⁻** | Main form in **alkaline** soil |
| Organic P | 20 to 80% of the total: **phytin**, nucleic acid, phospholipid |

**Why it gets fixed**

| Soil | Phosphorus is locked as |
|---|---|
| **Acid soil** (below 5.5) | **Iron and aluminium** phosphate |
| **Alkaline or limy soil** (above 7.5) | **Calcium** phosphate |

It is most available at pH **6.5 to 7.5** (some books give 5.5 to 6.5). Clay soils, red soils with iron oxides, and **1:1 clays (kaolinite)** fix most. **Organic matter** lowers fixation: its acids free P and it coats iron and aluminium. **Flooding** frees P by changing Fe³⁺ to Fe²⁺.

*Is fixation bad?* It keeps phosphorus from washing away. The next crops use a part of it. That is why wheat is given phosphorus and the following rice may do without.

**Three pools.** Phosphorus in soil water is the **intensity**. The part that can quickly refill it is the **labile pool**, or quantity. The rest is **non-labile**. Larsen's **L value** measures the labile pool with ³²P.

**How to use it well**

- Give the **full dose at sowing**, in a **band 5 cm to the side and 5 cm below** the seed. A band touches less soil, so less is fixed.
- Only **15 to 20%** is used by the first crop.
- **Water-soluble** types (SSP, DAP) for short crops and neutral or alkaline soil.
- **Rock phosphate** for **acid** soil and long crops such as tea, rubber and coffee. Soil acid dissolves it. India's mines: **Jhamarkotra (Udaipur)** and **Mussoorie**.
- Use **PSB** and **mycorrhiza**.

### Potassium in the soil

| Form in soil | Share | For the crop |
|---|---|---|
| **Mineral** (feldspar, mica) | 90 to 98% | Not available |
| **Fixed** between clay layers | 1 to 10% | Slowly available |
| **Exchangeable and in solution** | 1 to 2% | **Available** |

These are in balance. When the crop takes K⁺ from soil water, clay gives more, and then the fixed store opens slowly.

**Potassium fixation.** K⁺ and NH₄⁺ just fit into the holes between layers of **illite and vermiculite** (2:1 clays). When the soil dries, they are trapped. Kaolinite does not fix K. Fixation saves K from leaching.

- **Q/I (quantity-intensity) curve** by **Beckett (1964)** measures the K-supplying power of soil.
- **Black and alluvial soils** are mostly rich in K. **Red, laterite and sandy soils** are poor.
- Crops that need much K: **banana, potato, tobacco, sugarcane, tapioca**.
- Give K at sowing. **Split** it in sandy soil and for long crops.
- **Straw** holds most of the crop's K, so returning straw returns potassium.
- India imports **all** its potash.

### Fertilisers of P and K

| Fertiliser | Nutrient (%) | Point |
|---|---|---|
| **SSP** | **16** P₂O₅ | Also 11 to 12% S, 19% Ca; best for oilseeds and pulses |
| Triple superphosphate | 46 P₂O₅ | No sulphur |
| **DAP** | **46** P₂O₅, 18 N | Most used |
| **Dicalcium phosphate, basic slag** | 34 to 39; 3 to 18 | Soluble in **citric acid**; slightly acid soil |
| **Rock phosphate** | 20 to 40 | **Insoluble**; acid soil |
| **Muriate of potash** | **60** K₂O | Cheapest; not for tobacco, potato, grapes |
| **Sulphate of potash** | **50** K₂O | For quality crops |

**Worked example (conversion):** 20 kg P is 20 × 2.29 = **45.8 kg P₂O₅**. And 25 kg K₂O is 25 × 0.83 = **20.75 kg K**.

| Right | Phosphorus | Potassium |
|---|---|---|
| **Source** | Soluble type in neutral soil; rock phosphate in acid soil | KCl for most; sulphate for quality crops |
| **Rate** | By soil test (Olsen P low below 10 kg/ha) | By soil test (low below 110 kg/ha) and crop removal |
| **Time** | **Full dose at sowing** | At sowing; split in sandy soil |
| **Place** | **Band** near the seed | Near the row |

### One-liners: P and K

- Acid soil fixes phosphorus as **iron and aluminium** phosphate; limy soil as **calcium** phosphate.
- Phosphorus is **immobile in soil** but **mobile in the plant**.
- Rock phosphate is best for **acid soil**.
- Luxury consumption is linked with **potassium**.
- **Illite and vermiculite** fix potassium.
- Q/I relation: **Beckett**. L value: **Larsen**.
- P × **2.29** = P₂O₅; K × **1.20** = K₂O.

"""

FIG = "[[fig]]\n\n"
NOFIG = lambda t: t.replace(FIG, "")
fill = lambda t, **k: re.sub(r"\{([A-Z0-9]+)\}", lambda m: k.get(m.group(1), ""), t)

AFO_REPLACE = {
    "U05.T02.S01": fill(ESSENTIAL, FIG1=FIG) + UPTAKE + ROLES + ONE_NUT,
    "U05.T02.S02": FERTILITY + fill(SOILTEST) + RECOMMEND + FERTS + ONE_TEST,
    "U05.T02.S03": MANURES + fill(BIOFERT),
    "U05.T02.S04": NCYCLE + fill(LOSSES, LOSSFIG=FIG) + ONE_LOSS,
    "U05.T02.S05": RICE,
    "U05.T02.S06": FIXATION,
    "U05.T02.S07": PK,
    # the Prelims lesson has one figure: the Soil Health Card
    "P04.T01.S04": NOFIG(FERTILITY + fill(ESSENTIAL) + UPTAKE + ROLES + ONE_NUT) + fill(NOFIG(SOILTEST), SHCFIG=FIG)
                   + NOFIG(RECOMMEND + FERTS + ONE_TEST + NCYCLE + fill(LOSSES) + ONE_LOSS + MANURES + fill(BIOFERT)),
}
AFO_APPEND = {}
