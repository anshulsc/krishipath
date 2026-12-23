"""AFO-book style chapters: food science (U17), food security (U18), food microbiology and
technology (U20).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts HORT381, AENG252, AMBE101, BIC101
(www.eagri.org), U17*, U18*, U20* in book_build/01_sources/text, and for official numbers the
sourced figures of book_build/04_chapters/22_food_production_security_and_nutrition.md.
"""

FOOD_MAKEUP = r"""
### Exam facts: what food is made of

| Nutrient | Energy (kcal/g) |
|---|---|
| **Carbohydrate** | **4** |
| **Protein** | **4** |
| **Fat** | **9** |
| Alcohol | 7 |

| Vitamin | Chemical name | Lack causes |
|---|---|---|
| **A** | Retinol | **Night blindness, xerophthalmia** |
| **D** | Calciferol | **Rickets, osteomalacia** |
| **E** | Tocopherol | Weak fertility, broken red cells |
| **K** | Phylloquinone | Blood does not clot |
| **B₁** | Thiamine | **Beriberi** |
| **B₂** | Riboflavin | Cracks at the mouth, ariboflavinosis |
| **B₃** | Niacin | **Pellagra** (dermatitis, diarrhoea, dementia) |
| **B₆** | Pyridoxine | Anaemia, nerve trouble |
| **B₉** | Folic acid | **Megaloblastic anaemia**, neural tube defects |
| **B₁₂** | **Cobalamin** (has cobalt) | **Pernicious anaemia** |
| **C** | Ascorbic acid | **Scurvy** |

- **Fat-soluble** vitamins: **A, D, E, K**. **Water-soluble**: **B group and C**.
- **Cow milk** is yellow from **carotene**. **Milk sugar** is lactose; **milk protein** is casein.
- **Water activity** ($a_w$) is the water free for microbes.

$$a_w = \frac{p}{p_0} = \frac{\text{ERH}}{100}$$

| Microbe | Lowest $a_w$ |
|---|---|
| **Most bacteria** | **0.91** |
| **Most yeasts** | **0.88** |
| **Most moulds** | **0.80** |
| **Salt-loving bacteria** | 0.75 |
| **Dry-loving moulds** | 0.65 |
| **Sugar-loving yeasts** | 0.60 |
"""

PROCESSING = r"""
### Food processing

| Level | Meaning | Example |
|---|---|---|
| **Primary** | Makes raw produce fit to use | Cleaning, milling, dehusking |
| **Secondary** | Turns it into an ingredient or food | Flour to bread, oil refining |
| **Tertiary** | Ready-to-eat food | Noodles, frozen meals |

| Unit operation | Work |
|---|---|
| **Size reduction** | Grinding, cutting |
| **Mixing** | Dough, batter |
| **Separation** | Sieve, centrifuge, filter |
| **Heat transfer** | Blanching, pasteurising |
| **Mass transfer** | Drying, extraction |

[[fig]]

| Process | Heat | Kills |
|---|---|---|
| **Blanching** | 80 to 100 °C, 1 to 5 min | **Enzymes** |
| **Pasteurising** | 63 °C 30 min; 72 °C 15 s | Germs that harm |
| **UHT** | 135 to 150 °C, 1 to 5 s | Nearly all |
| **Canning (low-acid food)** | **121 °C, 15 psi**; 12-D | *C. botulinum* spores |

- **Peroxidase** is the test enzyme for blanching. **Phosphatase** is the test for milk pasteurising.
- **Louis Pasteur** gave pasteurising. **Nicolas Appert** (1810) is the father of canning.

| Kind | Work | Example |
|---|---|---|
| **Emulsifier** | Holds oil and water; **smooth ice-cream** | **Lecithin**, GMS |
| **Stabiliser** | Holds water, stops ice crystals | **Guar gum, CMC, gelatin** |
| **Preservative** | Stops microbes | **KMS, sodium benzoate, sorbic acid** |
| **Antioxidant** | Stops rancid fat | **BHA, BHT, TBHQ, vitamin E** |
| **Acidity** | Sour taste | Citric acid |
| **Sweetener** | No or low energy | **Saccharin (about 300 to 500 times sugar), aspartame (about 200), sucralose (about 600)**, stevia |
| **Anti-caking** | Free flow | Calcium silicate |
| **Colour** | Look | Only listed colours; **annatto, carotene** natural |
| **Flavour enhancer** | Taste | **MSG** |
| **Firming** | Crisp | Calcium chloride |
| **Humectant** | Holds water | Glycerol |

| New method | Point |
|---|---|
| **High pressure** | 100 to 600 MPa, cold |
| **Pulsed electric field** | Juice |
| **Irradiation** | **⁶⁰Co**; stops sprouting; logo is the **Radura** |
| **Ohmic heating** | Current through the food |
| **Microwave** | 2,450 MHz |
| **Extrusion** | Snacks, pasta |

### One-liners: food processing

- Emulsifiers make ice-cream **smooth**.
- Father of canning: **Appert**.
- HTST is **72 °C for 15 seconds**.
- Blanching is checked by the **peroxidase** test.
- **PMFME** and **PMKSY (Kisan Sampada)** are schemes of the Ministry of Food Processing Industries.
"""

PRESERVATION = r"""
### Food preservation

| Principle | Methods |
|---|---|
| **Keep microbes out** | Packing, clean handling |
| **Remove water** | **Drying, salt, sugar** |
| **Low temperature** | **Chilling, freezing** |
| **High temperature** | **Pasteurising, canning** |
| **Acid** | **Pickle, vinegar**, fermenting |
| **Chemicals** | Benzoate, SO₂ |
| **Radiation** | Gamma rays |

| Food by pH | Limit | Heat needed |
|---|---|---|
| **Low acid** | **Above 4.6** (4.5 in some books) | **121 °C** under pressure |
| **Acid** | 4.6 or below | 100 °C, boiling water |

| Way | Level that preserves |
|---|---|
| **Sugar** | **About 65 to 68%** |
| **Salt** | **15 to 20%** |
| **Acetic acid** | About **2%** |

[[fig]]

| Chemical | Best for | Limit in squash (ppm) |
|---|---|---|
| **Potassium metabisulphite** | Light-coloured juice; **SO₂** | 350 |
| **Sodium benzoate** | Coloured juice; best **below pH 4** | 600 (as benzoic acid) |

| Cold store | Temperature |
|---|---|
| **Chilling** | **0 to 10 °C** |
| **Freezing** | **-18 °C** or lower |
| **Quick freezing** | Zone of ice forming passed in **30 minutes**; small crystals, good quality |

| Dryer | Food |
|---|---|
| **Tray** | Vegetable, fruit |
| **Tunnel** | Large lots |
| **Fluid bed** | Peas, grain |
| **Drum** | Potato flakes, starch |
| **Spray** | Milk, coffee |
| **Freeze (lyophilisation)** | Coffee, mushroom, medicine; **best quality**, ice goes straight to vapour |
| **Osmotic** | Fruit in 60 to 70 °Brix syrup |
| **Sun, solar** | Raisin, chilli |

[[fig]]

### Packaging

| Material | Good at | Weak at |
|---|---|---|
| **Glass** | Everything; no reaction | Breaks, heavy |
| **LDPE** | **Water-proof**, seals | Lets **oxygen** in |
| **PP, BOPP** | Clear, hot fill | |
| **PET** | Gas barrier | |
| **EVOH, aluminium foil** | **Best barrier** | Cost |
| **CFB box** | Transport of fruit | Weak when wet |
| **Tin can** | Strong; **acid-resistant (AR)** lacquer for acid fruit, **sulphur-resistant (SR)** for peas, corn | |
| **Laminate (Tetra Pak)** | Paper + PE + aluminium foil; **aseptic** | |

| Pack | Gas |
|---|---|
| **MAP** | Air is changed once |
| **CAP** | Gas is kept fixed |
| **Vacuum pack** | Air removed |
| **Active pack** | Takes up oxygen or ethylene |
| **Edible film** | Wax, chitosan |

[[fig]]

### One-liners: preservation

- Water changes straight from ice to vapour in **freeze drying**.
- Canning started with **Nicolas Appert**.
- *Clostridium botulinum* cannot grow at pH **4.6 or lower**.
- Milk powder is made by **spray drying**.
- SO₂ is not used in **red** juice because it bleaches.
"""

QUALITY = r"""
### Food laws and standards

| Law or mark | Point |
|---|---|
| **Food Safety and Standards Act, 2006** | **FSSAI** (2008), New Delhi |
| **AGMARK** (**1937** Act) | **Farm produce**; DMI, Faridabad |
| **BIS / ISI** | Factory goods; BIS Act 2016 |
| **FPO** | Old mark for fruit products (1955); now under FSSAI |
| **Codex Alimentarius** (**1963**) | FAO + WHO, Rome |
| **ISO 22000** | Food safety management |

### HACCP

**Hazard Analysis and Critical Control Points** began at **Pillsbury with NASA** in about 1960. It has **seven** principles:

- 1 hazard analysis, 2 critical control points, 3 critical limits, 4 monitoring, 5 corrective action, 6 verification, 7 records.

### Food tests

| Test | Finds |
|---|---|
| **Kjeldahl** | Nitrogen; × **6.25** = crude protein |
| **Soxhlet** | Fat |
| **Muffle furnace, 550 °C** | Ash |
| **Refractometer** | **TSS (° Brix)** |
| **Gerber** | Milk fat |
| **Lactometer** | Milk density |

| Separation | Based on |
|---|---|
| **Thin-layer chromatography** | **Adsorption** (silica gel) |
| **Paper chromatography** | **Partition** |
| **Ion exchange** | Charge |
| **Gel filtration** | **Size** |
| **Affinity** | Special binding |
| **GC** | Volatile compounds |
| **HPLC** | Non-volatile: vitamins, sugars |

$$R_f = \frac{\text{distance moved by the compound}}{\text{distance moved by the solvent}}$$

| Adulterant | Food | Harm |
|---|---|---|
| **Argemone oil** | Mustard oil | **Epidemic dropsy** |
| *Lathyrus sativus* | Gram flour | **Lathyrism** (ODAP) |
| **Metanil yellow** | Turmeric, dal | Banned colour |
| **Papaya seed** | Black pepper | |
| **Urea, starch** | Milk | |

| Protein quality | Meaning |
|---|---|
| **BV** (biological value) | Nitrogen kept ÷ nitrogen absorbed; **egg about 94 to 100** |
| **PER** | Weight gain ÷ protein eaten |
| **NPU** | BV × digestibility |
| **PDCAAS** | Amino acid score × digestibility (FAO); highest is 1; milk, egg, soy near 1 |

### One-liners: quality control

- Thin-layer chromatography is **adsorption** chromatography.
- Epidemic dropsy comes from **argemone** oil.
- AGMARK is for **agricultural produce**.
- HACCP has **7** principles.
- Crude protein = nitrogen × **6.25**.
"""

CEREAL_FRUIT = r"""
### Cereal products

| Grain part (wheat) | Share (%) |
|---|---|
| **Endosperm** | About **83** |
| **Bran** | About 14 |
| **Germ** | About 2.5 |

| Wheat type | Gluten | Used for |
|---|---|---|
| **Hard** | High | **Bread** |
| **Soft** | Low | **Biscuit, cake** |
| **Durum** | High, yellow | **Pasta, macaroni, suji** |

| Rice milling | Share of paddy (%) |
|---|---|
| **Husk** | 20 to 22 |
| **Bran** | 5 to 8; oil 15 to 20% |
| **Head rice + brokens** | 65 to 70 |

[[fig]]

- **Parboiling** = **soak, steam, dry**. It cuts breakage and moves **B vitamins** into the grain.
- **Baking**: yeast (*Saccharomyces cerevisiae*) gives **CO₂**. Baking powder = soda + acid salt.
- **Staling** of bread is from **retrogradation** of starch.
- **Malting** (barley) = **steep, germinate, kiln**. It makes amylase.

| Corn product | How |
|---|---|
| **Corn starch** | **Wet milling**; steep in dilute SO₂ |
| **Corn flakes** | Roll and toast |
| **HFCS** | Enzymes: amylase, glucoamylase, **glucose isomerase** |

### Fruit products

[[fig]]

| Product | Point |
|---|---|
| **Juice** | Not fermented, 100% fruit |
| **Concentrate** | Water taken out |
| **Jam** | Pulp + sugar, **68.5% TSS** |
| **Jelly** | Clear; pectin, acid and sugar; test: **sheet (flake) test** |
| **Marmalade** | Jelly with **citrus peel** |
| **Candy** | Fruit soaked in heavy sugar, dried |
| **Wine** | Fermented; 7 to 14% alcohol |
| **Vinegar** | At least **4%** acetic acid; *Acetobacter* |

[[fig]]

### One-liners: cereal and fruit products

- Bread needs **hard** wheat; biscuits need **soft** wheat.
- Parboiling saves **vitamin B₁**.
- Marmalade has shreds of **peel**.
- Jelly forms best at pH about **3.0 to 3.2**.
"""

FUNCTIONAL = r"""
### Functional foods

A **functional food** gives a health gain beyond plain nutrition. The idea began in **Japan in the 1980s** (**FOSHU**, 1991). **Stephen DeFelice** made the word **nutraceutical** in **1989**.

| Kind | Meaning | Example |
|---|---|---|
| **Probiotic** | Live germs in enough number, about 10⁶ to 10⁹ per gram | *Lactobacillus acidophilus, L. rhamnosus, Bifidobacterium* |
| **Prebiotic** | Food of good germs | **Inulin, FOS, GOS** |
| **Synbiotic** | Both | Curd with inulin |
| **Postbiotic** | **Dead** cells or their parts | |

| Part | Food | Studied for |
|---|---|---|
| **Beta-glucan** | **Oat, barley** | Cholesterol; **3 g a day** |
| **Lycopene** | Tomato | Cell guard |
| **Lutein, zeaxanthin** | Marigold, maize, leaves | **Eyes** |
| **Resveratrol** | Grape skin | Heart |
| **Curcumin** | Turmeric | Swelling |
| **Isoflavones** | Soybean | Bones |
| **Lignans** | **Linseed** | |
| **Omega-3 (ALA, EPA, DHA)** | Linseed; **fish oil** | Heart, brain |
| **Phytosterols** | Seeds, oils | Cholesterol |
| **Glucosinolates** | *Brassica* | Cell guard |
| **Resistant starch** | Cooled rice, green banana | Gut |
| **Gamma-oryzanol** | **Rice bran oil** | Cholesterol |
| **Anthocyanin** | Black rice, jamun, purple wheat | Antioxidant |
| **Allicin** | **Garlic** | Blood pressure |
| **EGCG (catechin)** | **Green tea** | Antioxidant |
| **Sulforaphane** | Broccoli | Cancer guard |

### Better food through breeding and mixing

| Way | Example |
|---|---|
| **Fortification** | **Iodised salt**; rice with iron, folic acid, B₁₂; oil and milk with vitamins A and D |
| **Biofortification** | **CR Dhan 310** (protein rice), **Zinc wheat WB 02**, **HHB 299** (iron bajra), **Golden Rice** |

- India's fortified foods carry the **+F** logo.
- **Coarse grains** were named **nutri-cereals (Shree Anna)**. The UN kept **2023** as the **International Year of Millets**.

### One-liners: functional foods

- Live good microbes are **probiotics**; their food is a **prebiotic**.
- Word nutraceutical: **DeFelice**.
- Beta-glucan comes from **oat**.
- Probiotic yoghurt has **live** *Lactobacillus*.
"""

SUSTAIN_AI = r"""
### Sustainable food systems

| Measure | Meaning |
|---|---|
| **Carbon footprint** | Greenhouse gas per unit of food |
| **Water footprint** | Water used: **green** (rain), **blue** (river, well), **grey** (to dilute waste); **Hoekstra, 2002** |
| **Food miles** | Distance food travels |
| **LCA** | Life cycle assessment, ISO 14040 |
| **Virtual water** | Water hidden in traded food (**Tony Allan**) |

| Loss and waste | Point |
|---|---|
| **Food loss** | From harvest up to, but not including, retail |
| **Food waste** | At retail and home |
| **SDG 12.3** | **Halve food waste by 2030** |

| Waste | Product |
|---|---|
| **Rice bran** | Oil, oryzanol |
| **Rice husk** | Power, silica |
| **Whey** | Protein powder, drink |
| **Citrus peel** | Pectin, oil |
| **Mango kernel** | Starch, fat |
| **Tomato skin** | Lycopene |
| **Grape seed** | Oil, tannin |
| **Fish waste** | Meal, **collagen, chitosan** |
| **Bagasse** | Power, plates, paper |
| **Molasses** | Alcohol |

### AI in the food system

| Tool | Use |
|---|---|
| **Computer vision** | Sorts fruit by colour, size and defect |
| **Machine learning** | Yield and demand forecast |
| **Electronic nose, tongue** | Smell and taste |
| **Hyperspectral imaging** | Finds inner damage |
| **Blockchain** | **Traceability** |
| **IoT sensors** | Cold-chain watch |
| **Digital twin** | Computer copy of a plant |
| **Robot** | Picking, packing |

- Limits: poor data, high cost, wrong results on new crops, loss of privacy.

### One-liners: sustainable food systems

- Three water footprints: **green, blue, grey**.
- Target to halve food waste: **SDG 12.3**.
- Blockchain is mainly for **traceability**.
- International Day of Awareness of Food Loss and Waste: **29 September**.
"""

PRODUCTION_TRENDS = r"""
### India's food production

| Year | Foodgrains (million tonnes) |
|---|---|
| **1950-51** | **50.8** |
| 1970-71 | 108.4 |
| 1990-91 | 176.4 |
| 2010-11 | 244.5 |
| **2024-25** | **357.73**; yield **2,601 kg/ha** |

[[fig]]

| Revolution | Product | Linked with |
|---|---|---|
| **Green** | Wheat, rice | **Swaminathan**; Borlaug |
| **White** | **Milk** | **Verghese Kurien** |
| **Yellow** | **Oilseeds** | Sam Pitroda |
| **Blue** | **Fish** | Hiralal Chaudhuri, Arun Krishnan |
| **Golden** | **Fruits, honey** | Nirpakh Tutej |
| **Pink** | Meat, onion, prawn | Durgesh Patel |
| **Silver** | **Eggs** | |
| **Round** | **Potato** | |
| **Black** | Petroleum | |
| **Red** | Meat, tomato | |

- Horticulture output has been **more than foodgrains** since 2012-13.
- India is **first** in milk, pulses, millets, jute, banana, mango and spices.
- India became the largest **rice** producer in 2025 by USDA's estimate. China is first in wheat.

### Consumption

| HCES 2023-24 (per person per day) | Rural | Urban |
|---|---|---|
| **Energy (kcal)** | **2,212** | **2,240** |
| **Protein (g)** | **61.8** | **63.4** |

[[fig]]

- **Engel's law**: as income rises, the **share** spent on food falls.
- Cereals are falling in the diet. Milk, fruits, eggs and packed food are rising. This is **Bennett's law**.

### One-liners: production and consumption

- Foodgrains in 2024-25: **357.73 million tonnes**.
- Father of the White Revolution: **Verghese Kurien**.
- Share of food falls with income: **Engel's law**.
- Yellow Revolution is for **oilseeds**.
"""

FOOD_SECURITY = r"""
### Food security

The **World Food Summit, 1996** says: food security exists when **all people, at all times**, have physical and economic access to enough safe and nutritious food.

| Pillar | Question |
|---|---|
| **Availability** | Is there food? |
| **Access** | Can people buy it? |
| **Utilisation** | Can the body use it? |
| **Stability** | Is it so all the time? |

[[fig]]

| Idea | By |
|---|---|
| **Population grows geometrically, food arithmetically** | **Malthus, 1798** |
| **Entitlement: famine from loss of buying power** | **Amartya Sen**, *Poverty and Famines*, 1981 |

| Type of hunger | Meaning |
|---|---|
| **Chronic** | All year |
| **Seasonal** | Before harvest |
| **Hidden** | **Vitamins and minerals** are missing |

- India's population in **2011** was **121 crore**. India passed China in **2023** (UN).

### Vision 2020

[[fig]]

| Paper | Year | Body |
|---|---|---|
| **ICAR Vision 2020** | 1999 | ICAR |
| **India Vision 2020** | 2002 | Planning Commission (**S. P. Gupta** Committee) |

- Its main points: more yield per unit of land and water, crop diversification, less loss after harvest, more jobs outside farms.
- The later aim is **Viksit Bharat 2047**.

### One-liners: food security

- Four pillars: **availability, access, utilisation, stability**.
- World Food Day: **16 October** (FAO was founded that day in **1945**).
- SDG 2 is **Zero Hunger** by **2030**.
- Entitlement approach: **Amartya Sen**.
"""

GRAIN_SURPLUS = r"""
### Why India has a grain surplus

| Reason | Detail |
|---|---|
| **High-yielding seed** | Semi-dwarf wheat and rice from **1966** |
| **Irrigation** | Tube wells in Punjab, Haryana, western UP |
| **Fertiliser subsidy** | Cheap urea |
| **MSP with open-ended buying** | Safe price for **wheat and rice** |
| **Free or cheap power** | More pumping |
| **Research and extension** | ICAR, KVK |
| **Slow growth in demand for cereals** | Diets are changing |

| Buffer norm since 2015 (total with strategic reserve) | Lakh tonnes (10 lakh = 1 million) |
|---|---|
| **1 April** | **210.40** |
| **1 July** | **411.20** (highest) |
| **1 October** | 307.70 |
| **1 January** | 214.10 |

| Good side | Bad side |
|---|---|
| Food in drought or war | Storage cost, loss |
| Steady prices | Falling **water table** in Punjab |
| Export | Too much rice and wheat, few pulses and oilseeds |

- **Shanta Kumar Committee (2015)** advised FCI to cut its stocks and hand over work to states.
- **Dilemma**: grain stocks are high, yet many people are under-fed. The cause is weak **access**, not low production.

### One-liners: grain surplus

- Buffer stock is highest on **1 July**.
- FCI was set up on **14 January 1965**.
- Punjab and Haryana give most of the **wheat** for the central pool.
- Surplus grain is sold by the **Open Market Sale Scheme**.
"""

FOOD_POLICIES = r"""
### National food policies

| Step | Year |
|---|---|
| **Essential Commodities Act** | **1955** |
| **PL 480** wheat from the USA | 1956 |
| **Food Corporation of India** | **1965** |
| **Agricultural Prices Commission** (now **CACP**, 1985) | **1965** |
| **ICDS** | **1975** |
| **Mid-day meal** (now **PM POSHAN**) | 1995; new name 2021 |
| **Targeted PDS** | **1997** |
| **Antyodaya Anna Yojana** | **2000** |
| **National Food Security Mission** | **2007** |
| **National Food Security Act** | **2013** |
| **POSHAN Abhiyaan** | **2018** |
| **PM Garib Kalyan Anna Yojana** | 2020; free grain under NFSA since **January 2023** |

### National Food Security Act, 2013

| Point | Rule |
|---|---|
| **Cover** | Up to **75%** rural, **50%** urban, 67% in all: about **81.35 crore** people |
| **Priority household** | **5 kg** per person per month |
| **AAY household** | **35 kg** per family per month |
| **First prices** | Rice ₹3, wheat ₹2, coarse grain ₹1 per kg; **now free** |
| **Pregnant women** | Meal and at least **₹6,000** |
| **Child, 6 months to 14 years** | Free meals: 500 kcal + 12 to 15 g protein (to 6 years); 450 + 12 (Classes 1 to 5); 700 + 20 (6 to 8) |
| **Head of household** | **Eldest woman**, 18 or above |
| **If grain is not given** | **Food security allowance** |
| **Check** | State Food Commission, vigilance committee |

### International

| Body | Year | Seat | Work |
|---|---|---|---|
| **FAO** | **16 October 1945** | Rome | Knowledge, standards |
| **WFP** | 1961 | Rome | Food aid; **Nobel Peace Prize 2020** |
| **IFAD** | 1977 | Rome | Loans to poor farmers |
| **CFS** | 1974 | Rome | Right to food guidelines, 2004 |
| **UNICEF, WHO** | 1946, 1948 | New York, Geneva | Children, health |
| **IFPRI** | 1975 | Washington | *Global Food Policy Report* |
| **Codex** | 1963 | Rome | Food standards |
| **Global Hunger Index** | Each year | Welthungerhilfe and partners | Undernourishment, child stunting, child wasting, child deaths |

### One-liners: food policies

- National Food Security Act: **2013**.
- Right to food comes under **Article 21** and **Article 47**.
- FAO, WFP and IFAD are all in **Rome**.
- NFSA grain per person: **5 kg a month**.
"""

CONSTRAINTS = r"""
### Limits in production, buying and distribution

| Stage | Trouble | Way out |
|---|---|---|
| **Production** | Small farms, half the land rain-fed, poor soil, late inputs | Irrigation, FPO, seed, credit |
| **Procurement** | Mostly wheat and rice; a few states; late payment | Decentralised buying, PM-AASHA |
| **Storage** | Open (CAP) storage, rats, damp | **Silos**, warehouses |
| **Transport** | Long rail routes, spillage | Rail-side silos |
| **Distribution** | **Leakage, ghost cards**, poor grain | **Aadhaar, ePoS, ONORC** |

| Term | Meaning |
|---|---|
| **MSP** | Price at which the State promises to buy **22** crops (sugarcane has FRP); told **before sowing** |
| **Procurement price** | Price paid for grain for the pool |
| **Issue price** | Price at which FCI gives grain to states |
| **Economic cost** | **MSP + buying cost + moving, storing, giving** |
| **Food subsidy** | **Economic cost − issue price** |
| **Decentralised buying (DCP)** | Since 1997-98: states buy and store |

$$\text{Food subsidy per quintal} = \text{economic cost} - \text{central issue price}$$

**Worked example (Subsidy):** If the economic cost of rice is ₹4,000 per quintal and it is given free, the subsidy is ₹4,000 per quintal.

| Error | Meaning |
|---|---|
| **Inclusion error** | A non-poor family gets the card |
| **Exclusion error** | A poor family is left out |

- **Decentralised procurement** began in **1997-98**: the state buys, stores and gives out the grain.
- **Central Warehousing Corporation**: **1957**.

### One-liners: constraints

- MSP is announced **before sowing**.
- Food subsidy is economic cost minus **issue price**.
- ONORC lets a family draw grain **anywhere in India**.
- CAP means **cover and plinth**.
"""

AVAILABILITY = r"""
### Net availability of foodgrain

$$\text{Net availability} = \text{Net production} + \text{net imports} - \text{change in stocks}$$

- **Net production** is gross production minus **12.5%** for seed, feed and waste.

$$\text{Per person per day (g)} = \frac{\text{net availability (g)}}{\text{population} \times 365}$$

**Worked example (Availability):** Net availability is 207.6 kg per person per year (2023). Per day it is 207.6 × 1,000 / 365 = 569 g.

[[fig]]

| Year | Foodgrain per person per day (g) |
|---|---|
| **1951** | **394.9** |
| 1961 | 468.7 |
| 1971 | 468.8 |
| 1991 | 510.1 |
| 2023 | About 569 |

### Money spent on food

| Survey | Village | Town |
|---|---|---|
| **1972-73** | 72.9 | 64.5 |
| **1993-94** | 63.2 | 54.7 |
| **2004-05** | 55.0 | 42.5 |
| **2011-12** | 52.9 (48.6 by the older method) | 42.6 (38.5) |
| **2022-23** | 46.4 | 39.2 |
| **2023-24** | **47.0** | **39.7** |

[[fig]]

- Average monthly spending in HCES 2023-24: **₹4,122** rural and **₹6,996** urban.
- Share of **cereals** has fallen; share of milk, fruit, drinks and packed food has risen.
- **Availability is not intake**: it does not show who eats how much.

### One-liners: availability

- Allowance for seed, feed and waste: **12.5%**.
- Survey that finds consumption: **HCES**, by the **NSO**.
- Poor families spend a **larger share** on food.
"""

POVERTY = r"""
### Poverty in India

| Committee | Year | Point |
|---|---|---|
| **Dadabhai Naoroji** | 1867–68; book 1901 | First estimate, from jail diet: ₹16 to 35 a year; *Poverty and Un-British Rule in India* |
| **Dandekar and Rath** | 1971 | **2,250 kcal** |
| **Alagh** | 1979 | **2,400 kcal rural, 2,100 kcal urban** |
| **Lakdawala** | 1993 | State-wise lines |
| **Tendulkar** | **2009** | Left the calorie base; added health and education |
| **Rangarajan** | **2014** | **₹32 rural, ₹47 urban** per day; 29.5% poor in 2011-12 |

| Year (Tendulkar) | Poor (%) |
|---|---|
| **1993-94** | 45.3 |
| **2004-05** | **37.2** |
| **2009-10** | **29.8** |
| **2011-12** | **21.9** (rural 25.7, urban 13.7) |

[[fig]]

- Tendulkar line for 2011-12: **₹816** rural and **₹1,000** urban per person per month.

### Multidimensional poverty

- NITI Aayog's index has **three** equal parts: **health, education, standard of living**; **12** indicators.

$$MPI = H \times A$$

- H is the share of poor people. A is how deep their poverty is. A person is poor if the score is **33.33%** or more.

| Survey | Multidimensionally poor (%) |
|---|---|
| **2015-16** | **24.85** (25.01 in the first report) |
| **2019-21** | **14.96** |

[[fig]]

| Scheme | Year |
|---|---|
| **NRLM (Aajeevika)** | 2011 |
| **PMAY-Gramin** | 2016 |
| **PM-KISAN** | 2019 |

- **Lorenz curve** and **Gini coefficient** measure inequality. Gini 0 is full equality; 1 is full inequality.

### One-liners: poverty

- Poverty in 2011-12 (Tendulkar): **21.9%**.
- Calorie line: **2,400 rural, 2,100 urban**.
- Multidimensional index: **NITI Aayog**.
- Bihar has the highest multidimensional poverty; **Kerala** has the lowest.
"""

PDS = r"""
### Exam facts: public distribution

| Year | Step |
|---|---|
| **1939-42** | Rationing in Bombay and other cities; Bengal famine 1943 |
| **1960s** | PDS becomes a national system |
| **1992** | **Revamped PDS** in 1,775 backward blocks |
| **June 1997** | **Targeted PDS**: BPL and APL |
| **December 2000** | **Antyodaya Anna Yojana** |
| **2013** | **NFSA** |
| **2019** | **One Nation One Ration Card** begins |
| **January 2023** | Grain is **free** under PMGKAY |

- **Fair price shops** number about **5.4 lakh**.
- The **Centre** buys, stores and moves grain. The **State** finds the families and runs the shops.
- **Sugar and kerosene** were also sold under PDS.
"""

GLOBALISATION = r"""
### Food policy in a global market

| Step | Year |
|---|---|
| **New Economic Policy**: liberalisation, privatisation, globalisation | **1991** |
| **WTO** | **1995** |
| **Peace clause (Bali)** | **2013** |
| **Agriculture Export Policy** | **2018** |

| Tool | Point |
|---|---|
| **Tariff** | High limits; raised or cut for edible oil, pulses, wheat |
| **Public stock** | MSP for rice went over the **10%** amber limit; **peace clause (Bali 2013)** till a lasting answer |
| **Export limits** | Wheat (May 2022), broken and white rice (2022 to 2024) |
| **Special safeguard** | India has none; asks for **SSM** |
| **Green box** | Research, cash help; free food if bought at market price |
| **SPS** | Safe food; **Codex**; pesticide residues can stop exports |

| Gain | Loss |
|---|---|
| Wider market for **rice, spices, buffalo meat, marine products** | Price shocks come in from abroad |
| New technology and money | Small farmers face big firms |
| More choice for buyers | Junk food, more obesity |

- India is the **largest exporter of rice**, with about 40% of world trade.
- India imports more than half of its **edible oil**: **palm** (Indonesia, Malaysia), soybean, sunflower.
- Export and import bodies: **APEDA** (1986), **MPEDA** (1972), **DGFT**.

### One-liners: globalisation

- Economic reforms began in **1991**.
- Biggest food import by value: **edible oil**.
- Permanent answer on public stockholding is **still pending** at the WTO.
"""

PROCESSING_LIMITS = r"""
### Processing limits and grain productivity

| Limit | Effect | Way out |
|---|---|---|
| **Small, scattered supply** | Plants run below capacity | FPO, contract farming |
| **Weak cold chain** | Fruits and vegetables rot | Cold store, reefer vans |
| **Old mills** | Broken rice | Modern rubber-roll sheller |
| **Few testing labs** | Export is turned back | NABL labs |
| **High cost of credit** | Few new units | Agriculture Infrastructure Fund |
| **Wrong varieties** | Poor juice, poor chips | Processing varieties: **Kufri Chipsona** |

| Post-harvest loss (NABCONS, 2022) | % |
|---|---|
| **Cereals** | 3.9 to 5.9 |
| **Pulses** | 5.7 to 6.7 |
| **Fruits** | **6.0 to 15.1** |
| **Vegetables** | 4.9 to 11.6 |

| Scheme | Year | Point |
|---|---|---|
| **PM Kisan Sampada Yojana** | 2017 | Mega food parks, cold chain |
| **PM-FME** | 2020 | Small units; **One District One Product** |
| **Agriculture Infrastructure Fund** | 2020 | ₹1 lakh crore |
| **PLI for food** | 2021 | Rewards on sales |
| **Operation Greens (TOP)** | 2018-19 | Tomato, onion, potato |

### Productivity

- India's rice and wheat yields are below those of China. Pulses are the weakest at about **0.9 t/ha**.
- **Yield gap** is the difference between what a field can give and what the farmer gets.
- Closing it needs good seed, timely sowing, balanced fertiliser, water and weed control.

### One-liners: processing limits

- TOP stands for **tomato, onion, potato**.
- Highest loss after harvest is in **fruits** (guava).
- PM-FME works on **One District One Product**.
"""

DIET_GUIDES = r"""
### Balanced diet and guidelines

The **ICMR-National Institute of Nutrition** is at **Hyderabad**. Its **2024** guide has **17** guidelines.

| My Plate for the Day (2,000 kcal) | Amount |
|---|---|
| **Cereals and millets** | **250 g** |
| **Pulses, eggs, flesh foods** | **85 g** |
| **Milk or curd** | **300 ml** |
| **Vegetables** | **400 g** (leafy 100, roots 50, others 250) |
| **Fruits** | **100 g** |
| **Nuts and seeds** | 35 g |
| **Fats and oils** | 27 g |

[[fig]]

| Person (ICMR-NIN 2020) | Energy (kcal/day) | Protein RDA (g/day) |
|---|---|---|
| **Man, 65 kg, sedentary** | **2,110** | **54** |
| **Man, moderate work** | 2,710 | 54 |
| **Man, heavy work** | 3,470 | 54 |
| **Woman, 55 kg, sedentary** | **1,660** | **46** |
| **Woman, moderate work** | 2,130 | 46 |
| **Pregnant woman** | **+350** | +9.5 to +22 |
| **Breast-feeding woman** | **+600** (first 6 months) | +17 |

- Safe protein is about **0.83 g per kg** body weight a day.
- **Salt**: up to **5 g** a day. **Sugar**: below 25 g a day (NIN 2024).
- **Breast milk only** for the first **6 months**. First milk is **colostrum**.

$$BMI = \frac{\text{weight (kg)}}{\text{height (m)}^2}$$

| BMI | Class (WHO) |
|---|---|
| Below **18.5** | Underweight |
| **18.5 to 24.9** | Normal |
| 25 to 29.9 | Overweight |
| **30** or more | Obese |

### Food groups

| Group | Foods |
|---|---|
| **Energy-giving** | Cereals, sugar, fat |
| **Body-building** | Pulses, milk, egg, meat |
| **Protective** | Fruits, vegetables |

[[fig]]

### One-liners: diet guidelines

- NIN is at **Hyderabad**.
- ICMR-NIN 2024 has **17** guidelines.
- BMI below **18.5** is underweight.
- Reference man weighs **65 kg**; reference woman **55 kg**.
- National Nutrition Week: **1 to 7 September**.
"""

FOOD_BASED = r"""
### Food-based ways to end hunger

| Way | Example |
|---|---|
| **Dietary diversity** | Millets, pulses, eggs, leafy vegetables |
| **Kitchen garden (Nutri-garden)** | Drumstick, amaranth, papaya |
| **Biofortified crops** | Zinc wheat, iron bajra, **orange sweet potato (Bhu Sona)** |
| **Fortified food** | Iodised salt, fortified rice |
| **Cereal + pulse** | Lysine and methionine balance each other |
| **Germination, fermentation** | More vitamin C and B; less phytate |
| **Small animals and fish** | Eggs, small fish eaten whole |

| Biofortified variety | Rich in |
|---|---|
| **CR Dhan 310, 311** (rice) | Protein; zinc |
| **DRR Dhan 45** (rice) | **Zinc** |
| **WB 02, HPBW 01** (wheat) | Zinc, iron |
| **Pusa Vivek QPM 9 Improved** (maize) | Provitamin A, lysine |
| **HHB 299, AHB 1200** (bajra) | **Iron** |
| **Pusa Ageti Masoor** (lentil) | Iron |
| **Bhu Sona** (sweet potato) | Beta-carotene |
| **Bhu Krishna** (sweet potato) | Anthocyanin |

| Programme | Food given |
|---|---|
| **ICDS** (**1975**), now Saksham Anganwadi and Poshan 2.0 | Children below 6, mothers |
| **PM POSHAN** | School meal: 450 kcal, 12 g protein (primary); 700 kcal, 20 g (upper primary) |
| **Take-home ration** | Mothers, small children |
| **Anaemia Mukt Bharat** (2018) | Iron and folic acid |

### One-liners: food-based approaches

- Vitamin C helps the body take up **iron**; tea **blocks** it.
- Orange sweet potato gives **vitamin A**.
- Bhu Sona is a **sweet potato**.
- Fermenting makes **vitamin B₁₂ and B-group** vitamins more available.
"""

PEM = r"""
### Protein energy malnutrition

| Point | Marasmus | Kwashiorkor |
|---|---|---|
| **Short of** | **Energy** (all food) | **Protein** |
| **Age** | Below **1** year | **1 to 4** years |
| **Swelling (oedema)** | **No** | **Yes** |
| **Look** | Skin and bones, **old man's face** | **Moon face**, pot belly |
| **Hair** | Little change | **Flag sign**, thin, pale |
| **Fatty liver** | No | **Yes** |
| **Hunger** | Good | Poor |
| **Mind** | Alert | Dull |

[[fig]]

- **Cicely Williams (1933)** first wrote about **kwashiorkor** in Ghana. The word means the sickness of the older child when the next is born.

| Measure | Shows | Name if low |
|---|---|---|
| **Height for age** | **Long** hunger | **Stunting** |
| **Weight for height** | **Recent** hunger | **Wasting** |
| **Weight for age** | Both | **Underweight** |
| **Mid-upper arm below 11.5 cm** | Severe recent hunger | **Severe acute malnutrition** (6 to 59 months) |

- A child below **-2 SD** is malnourished; below **-3 SD** is severe.

[[fig]]

| Measure | NFHS-4 (%) | NFHS-5 (%) |
|---|---|---|
| **Stunted** | 38.4 | **35.5** |
| **Wasted** | 21.0 | **19.3** |
| **Underweight** | 35.8 | **32.1** |
| **Severely wasted** | 7.5 | 7.7 |

[[fig]]

- **Treatment in 10 steps (WHO)**: first treat low sugar, low temperature and dehydration; then feed with **F-75**, then **F-100** or RUTF.
- **Gomez**, **Waterlow** and **IAP** are ways to grade malnutrition.
- **UNICEF framework**: immediate causes are poor diet and disease; basic causes are poverty and policy.

### One-liners: PEM

- Swelling is seen in **kwashiorkor**.
- Marasmus is from lack of **energy and protein** both.
- Stunting shows **long-term** hunger.
- First 1,000 days are from conception to **2 years**.
"""

MICRONUTRIENTS = r"""
### Micronutrient deficiencies

| Nutrient | Need a day (man; woman) | Lack | Best foods |
|---|---|---|---|
| **Iron** | 19; **29 mg** | **Anaemia, spoon nails** | Bajra, garden cress, leaves, liver |
| **Vitamin A** | 1,000; 840 µg | **Night blindness → Bitot's spots → keratomalacia** | Carrot, papaya, mango, leaves, liver, milk |
| **Iodine** | **140 µg** (150 WHO) | **Goitre, cretinism** | Iodised salt, sea fish |
| **Zinc** | 17; 13 mg | **Slow growth, poor healing** | Meat, nuts, whole grain |
| **Calcium** | 1,000 mg | Weak bones | Milk, ragi, sesame |
| **Vitamin D** | 600 IU | **Rickets (child), osteomalacia (adult)** | Sun, egg, fish oil |
| **Folate** | 300; 220 µg (**570 in pregnancy**) | **Large-cell anaemia; neural tube defects** | Leaves, pulses |
| **B₁₂** | About 2.2 µg | **Large-cell (pernicious) anaemia**, nerve harm | **Animal foods only**: milk, egg, meat |
| **Vitamin C** | 80; 65 mg | **Scurvy** | Aonla, guava |
| **B₁** | 1.4; 1.4 mg (light work) | **Beri-beri** | Whole grain |
| **B₃** | 14; 11 mg | **Pellagra: diarrhoea, dermatitis, dementia** | Groundnut |
| **Fluoride** | More than 1.5 mg/L in water is harmful | Low: tooth decay. High: **fluorosis**, brown teeth, bent bones | Nalgonda method cleans water |
| **Selenium** | | **Keshan disease** | Cereals, fish |

[[fig]]

| Group | Haemoglobin below this is anaemia (g/dL) |
|---|---|
| **Child, 6 to 59 months** | **11** |
| **Non-pregnant woman** | **12** |
| **Pregnant woman** | **11** |
| **Man** | **13** |

| NFHS-5 (2019-21) | Anaemic (%) |
|---|---|
| **Children, 6 to 59 months** | **67.1** |
| **Women, 15 to 49 years** | **57.0** |
| **Pregnant women** | 52.2 |
| **Teen girls** | 59.1 |
| **Men, 15 to 49 years** | **25.0** |

[[fig]]

| CNNS 2016-18, children 1 to 4 years | % |
|---|---|
| **Vitamin A deficiency** | **17.6** |
| **Vitamin D deficiency** | **13.8** |
| **Zinc deficiency** | **18.9** |

- These come from **blood tests**. Food surveys can't show them.

[[fig]]

| Programme | Dose |
|---|---|
| **Vitamin A** | 1 lakh IU at 9 months, then **2 lakh IU every 6 months** up to 5 years; 9 doses |
| **Anemia Mukt Bharat (2018)** | **6 × 6 × 6** plan; pregnant: **60 mg iron + 500 µg folic acid for 180 days** |
| **Weekly iron-folic acid (WIFS)** | 100 mg iron (60 mg now) + 500 µg folic acid for adolescents |
| **Iodised salt** | **30 ppm** at factory, **15 ppm** at home |
| **National Goitre Control Programme** | **1962**; renamed **NIDDCP** in 1992 |

- **Phytate, tannin and oxalate** block iron, zinc and calcium. **Vitamin C** helps iron.

### One-liners: micronutrients

- Bitot's spots show lack of **vitamin A**.
- Goitre is from lack of **iodine**.
- Vitamin made by sunlight: **D**.
- Vitamin only in animal foods: **B₁₂**.
- Hidden hunger means lack of **micronutrients**.
"""

WORK_CAPACITY = r"""
### Micronutrients, human resources and work

| Lack of | Effect on work and learning |
|---|---|
| **Iron** | **Less oxygen in blood**, quick tiredness; poor attention at school |
| **Iodine** | **Lower IQ** (by up to 10 to 15 points) |
| **Vitamin A** | Night blindness, more illness |
| **Zinc** | Stunting, more diarrhoea |
| **Folate** | Birth defects |

- **Human resource development (HRD)** means better health, knowledge and skill. Good food in childhood is its base.

| Life-cycle chain | What happens |
|---|---|
| **1. Under-fed girl** | Grows short and anaemic |
| **2. Under-fed mother** | Baby below **2.5 kg** |
| **3. Low birth weight** | Stunting, poor learning |
| **4. Adult** | Less work, less pay |

| Group | Why at risk |
|---|---|
| **Women, 15 to 49** | Menstrual loss, eats last |
| **Pregnant women** | High need; anaemia leads to maternal death |
| **Children below 5** | Fast growth, infections |
| **Adolescent girls** | Growth spurt |

| Answer | Example |
|---|---|
| **Supplement** | Iron-folic acid tablets |
| **Fortify** | Salt, rice, oil |
| **Diversify** | Nutri-garden, eggs, millets |
| **Deworm** | **Albendazole**, 10 February and 10 August |
| **Educate** | POSHAN Maah in September |

- Harvard step test and haemoglobin are used to judge **work capacity**.

### One-liners: work capacity

- Low birth weight is below **2.5 kg**.
- Commonest lack in Indian women: **iron**.
- Iodine lack in pregnancy leads to **cretinism**.
- Iron treatment **raises** the output of anaemic workers.
"""

MICROBIOLOGY = r"""
### Exam facts: food microbiology

| Scientist | Work |
|---|---|
| **Leeuwenhoek** | First saw bacteria |
| **Louis Pasteur** | Germ theory, fermentation, pasteurising |
| **Robert Koch** | Koch's postulates; anthrax, TB |
| **Alexander Fleming** | Penicillin, 1928 |
| **Joseph Lister** | Antiseptic surgery |

| Group | Best temperature (°C) |
|---|---|
| **Psychrophile** | Below 15 |
| **Psychrotroph** | 20 to 30; grows in the fridge |
| **Mesophile** | **30 to 40** |
| **Thermophile** | **50 to 60** |

| Fermented food | Microbe |
|---|---|
| **Curd** | *Lactobacillus bulgaricus, Streptococcus thermophilus* |
| **Bread, beer, wine** | *Saccharomyces cerevisiae* |
| **Idli, dosa** | *Leuconostoc mesenteroides*, *Streptococcus faecalis* |
| **Sauerkraut** | *Leuconostoc*, then *Lactobacillus plantarum* |
| **Vinegar** | *Acetobacter aceti* |
| **Tempeh** | *Rhizopus oligosporus* |
| **Soy sauce** | *Aspergillus oryzae* |
| **Roquefort cheese** | *Penicillium roqueforti* |
| **Swiss cheese (holes)** | *Propionibacterium* |
| **Citric acid** | *Aspergillus niger* |
| **Single-cell protein** | *Spirulina*, *Candida utilis* |

| Spoilage | Microbe |
|---|---|
| **Bread mould** | *Rhizopus stolonifer* |
| **Ropy bread** | *Bacillus subtilis* |
| **Flat sour of cans** | *Bacillus stearothermophilus, B. coagulans* |
| **Swollen can** | *Clostridium* |
| **Red bread** | *Serratia marcescens* |
| **Blue milk** | *Pseudomonas* |

- **D value**: time to kill **90%** at one temperature. **z value**: rise in °C that cuts D to one-tenth. **F value**: time at 121 °C for a set kill.
"""

FOOD_CHEM = r"""
### Food chemistry

| Reaction | Needs enzyme? | Example |
|---|---|---|
| **Enzymatic browning** | **Yes: polyphenol oxidase** | Cut apple, brinjal, potato |
| **Maillard reaction** (**L. C. Maillard, 1912**) | No | **Amino acid + reducing sugar**; bread crust, roasted coffee |
| **Caramelisation** | No | Sugar above about 160 °C |
| **Ascorbic acid browning** | No | Citrus juice |

- Stop enzymatic browning by **blanching, acid, SO₂, salt water or keeping air out**.

[[fig]]

| Change | Meaning |
|---|---|
| **Gelatinisation** | Starch swells in hot water: rice 65 to 78 °C, wheat 58 to 64 °C, maize 62 to 72 °C |
| **Pasting** | Thick paste |
| **Retrogradation** | Chains join again on cooling: **stale bread** |
| **Dextrinisation** | Dry heat: toast |

| Change in fat | Meaning |
|---|---|
| **Hydrolytic rancidity** | Lipase frees **butyric acid** in butter |
| **Oxidative rancidity** | Oxygen attacks double bonds; free radicals; **peroxide value** |
| **Hydrogenation** | Oil to vanaspati, **nickel** catalyst; makes **trans fat** |
| **Reversion** | Beany smell of soybean oil |
| **Winterisation** | Removes waxes by cold |

| Change in protein | Meaning |
|---|---|
| **Denaturation** | Shape is lost by heat or acid; boiled egg |
| **Coagulation** | Solid clot: curd, paneer |
| **Gluten** | Forms when flour is wetted and kneaded |

| Taste or smell | Compound |
|---|---|
| **Bitter** | Naringin (grapefruit), limonin, caffeine |
| **Umami** | **Monosodium glutamate** (**Ikeda, 1908**) |
| **Banana** | Isoamyl acetate |
| **Onion** | Allyl propyl disulphide; tears: propanethial-S-oxide |
| **Vanilla** | Vanillin |

- Trans fat limit in India: **2%** of oils and fats since **January 2022**.

### One-liners: food chemistry

- Brown crust of bread: **Maillard reaction**.
- Cut apple turns brown by **polyphenol oxidase**.
- Catalyst for vanaspati: **nickel**.
- Stale bread comes from **starch retrogradation**.
- Umami taste was found by **Ikeda**.
"""

FOOD_SCIENCE = r"""
### Principles of food science

| State of food | Dispersed part in main part | Example |
|---|---|---|
| **Emulsion, oil in water** | Oil in water | **Milk, mayonnaise** |
| **Emulsion, water in oil** | Water in oil | **Butter** |
| **Foam** | Gas in liquid | Whipped egg white |
| **Solid foam** | Gas in solid | Bread, ice-cream |
| **Gel** | Liquid in solid | Jelly, curd |
| **Sol** | Solid in liquid | Starch paste |
| **Suspension** | Large solids in liquid | Tomato juice |

| Factor for microbes in food | Kind |
|---|---|
| **pH, water activity, nutrients, redox potential** | **Intrinsic** |
| **Temperature, humidity, gas** | **Extrinsic** |

- **Hurdle technology (Leistner)** joins several mild barriers: a little acid, salt, cold and packing.

| Milk | Fat (%) | SNF (%) |
|---|---|---|
| **Cow** | 3.2 (3.5 to 4.5 common) | 8.3 (8.5 in older rule) |
| **Buffalo** | 5 to 6 | 9.0 |
| **Toned** | **3.0** | **8.5** |
| **Double toned** | **1.5** | **9.0** |
| **Standardised** | **4.5** | **8.5** |
| **Full cream** | **6.0** | **9.0** |
| **Skimmed** | Below 0.5 | 8.7 |

| Sense | Test |
|---|---|
| **9-point hedonic scale** | How much people like it |
| **Triangle test** | Which of three is different |
| **Duo-trio, paired** | Difference tests |

- **Rheology** is the study of flow. Honey is **Newtonian**; ketchup is **shear-thinning**.

### One-liners: food science

- Butter is a **water-in-oil** emulsion; milk is **oil-in-water**.
- Hurdle technology: **Leistner**.
- Toned milk has **3% fat**.
- Liking is scored on a **9-point** hedonic scale.
"""

FOOD_TECH = r"""
### Fundamentals of food technology

| Term | Meaning |
|---|---|
| **Food science** | Why food changes |
| **Food technology** | Use of science to process and store it |
| **Food engineering** | Machines and plants |
| **Shelf life** | Time food stays safe and good |

| Heat transfer | Example |
|---|---|
| **Conduction** | Solid food in a can |
| **Convection** | Juice, soup |
| **Radiation** | Grill, microwave |

| Machine | Use |
|---|---|
| **Plate heat exchanger** | Milk pasteurising |
| **Autoclave, retort** | Canning, 121 °C, 15 psi |
| **Homogeniser** | Breaks fat globules |
| **Cream separator** | Centrifuge |
| **Hammer mill** | Grinding |
| **Roller mill** | Wheat flour |
| **Extruder** | Pasta, snacks |
| **Pulper, hydraulic press** | Fruit |

$$Q = m \times C_p \times \Delta T$$

**Worked example (Heat):** Heat needed to warm 100 kg of milk (Cp = 3.9 kJ/kg °C) from 4 to 72 °C is 100 × 3.9 × 68 = 26,520 kJ.

**Worked example (Moisture balance):** 100 kg of potato at 80% water is dried to 10% water. Dry matter is 20 kg, so the product is 20 / 0.90 = 22.2 kg. Water removed is 77.8 kg.

| Institute | Place |
|---|---|
| **CSIR-CFTRI** (1950) | **Mysuru** |
| **NIFTEM** | Kundli; Thanjavur |
| **DFRL** | Mysuru |
| **ICAR-NDRI** | **Karnal** |
| **ICAR-CIPHET** (1989) | **Ludhiana** |

### One-liners: food technology

- CFTRI is at **Mysuru**.
- CIPHET is at **Ludhiana**.
- Homogenising stops **cream** from rising.
- Slowest-heating place in a can is the **cold point**.
"""

PRODUCTION_TECH = r"""
### From raw food to product

| Food | Main steps |
|---|---|
| **Rice** | Clean, husk, whiten, polish, grade |
| **Wheat flour** | Clean, temper (15 to 17% water), break rolls, purify, reduction rolls |
| **Dal** | Clean, pit, oil or water, dry, split |
| **Oil** | Clean, crush, expel (ghani, expeller) or **hexane**, refine |
| **Sugar** | Crush, clarify (lime, SO₂), boil, centrifuge |
| **Bread** | Mix, ferment, knock back, prove, bake (about 220 °C) |
| **Cheese** | Milk, starter, **rennet**, cut, drain, press, ripen |
| **Paneer** | Heat milk to about 85 to 90 °C, add citric acid, press |

[[fig]]

| Refining of oil | Removes |
|---|---|
| **Degumming** | Phospholipid (gum) |
| **Neutralising** | **Free fatty acid**, by alkali |
| **Bleaching** | Colour, by earth |
| **Deodorising** | Smell, by steam under vacuum |

| Product | Standard |
|---|---|
| **Butter** | **80%** fat |
| **Ghee** | **99.5%** fat |
| **Ice-cream** | **10%** fat, overrun up to 100% |
| **Paneer** | 50% fat on dry matter; 60% water at most |
| **Condensed milk** | 8% fat, 40% sugar at least |
| **Skimmed milk powder** | Below 1.5% fat |
| **Cream** | 25% fat |

$$\text{Overrun (\%)} = \frac{\text{volume of ice-cream} - \text{volume of mix}}{\text{volume of mix}} \times 100$$

### One-liners: production techniques

- Solvent for oil extraction: **hexane**.
- Enzyme for cheese: **rennet (chymosin)**.
- Butter has at least **80%** fat.
- Pearling and polishing remove **bran** and vitamin B₁.
"""

FOOD_SAFETY = r"""
### Food safety

| Kind | Examples | Control |
|---|---|---|
| **Biological** | Bacteria, virus, worms | Heat, cold, clean hands |
| **Chemical** | Pesticide, metal, toxin, cleaner | Tests, good suppliers |
| **Physical** | Glass, stone, hair | Sieve, magnet, metal detector |
| **Allergen** | **Milk, egg, peanut, soy, wheat, fish, shellfish, tree nuts** | Label, separate line |

| Illness | Microbe | Food | Time to start |
|---|---|---|---|
| **Botulism** (nerve) | *Clostridium botulinum* | Badly canned food | 12 to 36 h |
| **Staph poisoning** | *Staphylococcus aureus* | Cream, sweets | **1 to 6 h** |
| **Salmonellosis** | *Salmonella* | **Egg, poultry** | 6 to 72 h |
| *B. cereus* | *Bacillus cereus* | **Fried rice** | 1 to 6 h, or 8 to 16 h |
| **Perfringens** | *Clostridium perfringens* | Meat, gravy | 8 to 16 h |
| **Listeriosis** | *Listeria monocytogenes* | Soft cheese; grows in the **fridge** | Days to weeks |
| **Cholera** | *Vibrio cholerae* | Water | Hours to 5 days |
| **Shiga-toxin** | *E. coli* **O157:H7** | Under-cooked beef | 2 to 5 days |

- **Infection**: the live germ makes you ill (*Salmonella*). **Intoxication**: its **toxin** in the food does (*Staphylococcus*, botulism).

| Toxin | Mould | Food | Limit in India |
|---|---|---|---|
| **Aflatoxin (B₁ worst)** | *Aspergillus flavus, A. parasiticus* | **Groundnut, maize**; harms the **liver** | 10 to 15 µg/kg |
| **Aflatoxin M₁** | From feed | **Milk** | **0.5 µg/kg** |
| **Ochratoxin** | *A. ochraceus* | Coffee, grain | |
| **Patulin** | *Penicillium expansum* | **Apple juice** | 50 µg/kg |
| **Fumonisin, DON** | *Fusarium* | Maize, wheat | |
| **Ergot** | *Claviceps* | Bajra, rye | |

| Danger zone | **5 to 60 °C** |
|---|---|
| **Cook to** | 75 °C at the centre |
| **Chill at** | Below 5 °C |
| **Hold hot at** | Above 60 °C |

- WHO's **five keys**: keep clean, separate raw and cooked, cook well, keep at safe temperature, use safe water.
- World Food Safety Day: **7 June**.

### One-liners: food safety

- Most deadly food toxin: **botulinum**.
- Aflatoxin is found in **groundnut** and made by *Aspergillus flavus*.
- Fastest food poisoning: **staphylococcal**.
- Food-borne microbe that grows in a fridge: *Listeria*.
"""

FOOD_EPIDEMIOLOGY = r"""
### Epidemiology of food-borne disease

| Term | Meaning |
|---|---|
| **Outbreak** | Two or more people ill from the same food |
| **Incidence** | **New** cases in a time |
| **Prevalence** | **All** cases at a time |
| **Incubation period** | From eating to first sign |
| **Vehicle** | Food that carries the germ |
| **Carrier** | Spreads the germ without being ill: **Typhoid Mary** |
| **Zoonosis** | Passes from animals to people |

$$\text{Attack rate (\%)} = \frac{\text{people ill}}{\text{people who ate the food}} \times 100$$

$$\text{Relative risk} = \frac{\text{attack rate in those who ate}}{\text{attack rate in those who did not}}$$

**Worked example (Finding the food):** Of 50 people who ate the salad, 40 fell ill (80%). Of 50 who did not, 5 fell ill (10%). Relative risk is 80 / 10 = 8. The salad is the likely source.

[[fig]]

| Steps to study an outbreak |
|---|
| 1. Confirm the disease and the outbreak |
| 2. Define and count cases |
| 3. Sort by **time, place, person** |
| 4. Make a guess and test it |
| 5. Test food, water and stool samples |
| 6. Control and report |

| Study | Goes | Gives |
|---|---|---|
| **Cohort** | **Exposure → sickness** | **Relative risk**; good for a **wedding meal** |
| **Case-control** | **Sickness → exposure** | **Odds ratio**; good for wide or rare illness |
| **Cross-sectional** | One time | **Prevalence** |
| **Trial** | We give or hold back | Proof |

[[fig]]

| Curve of cases | Source |
|---|---|
| **One sharp peak** | **Point source**: one meal |
| **Flat, long** | Continuous source: water |
| **Several rising peaks** | Person to person |

- **John Snow** traced cholera to the **Broad Street pump**, London, in **1854**. He is called the father of modern epidemiology.
- India's network is the **Integrated Disease Surveillance Programme (IDSP)**, since **2004**.

### One-liners: food epidemiology

- Incidence is **new** cases; prevalence is **all** cases.
- Father of epidemiology: **John Snow**.
- Attack rate is a kind of **incidence**.
- Case-control studies give the **odds ratio**.
"""

FOOD_BUSINESS = r"""
### Engineering in the food business

| Plant need | Point |
|---|---|
| **Site** | Near raw material, water, power, road |
| **Layout** | Raw and finished food must **not cross** |
| **Material** | **Stainless steel** SS 304, SS 316 |
| **Cleaning** | **CIP** (clean in place): rinse, alkali, rinse, acid, rinse |
| **Waste** | Effluent plant: cut **BOD, COD** |
| **Energy** | Steam, heat recovery, solar |

[[fig]]

| Layout | Good for | Example |
|---|---|---|
| **Product (line)** | **One product, large lots** | Milk plant, mango pack house |
| **Process (function)** | Many products, small lots | Bakery, jam unit |
| **Fixed place** | Very big thing | Silo, large fermenter |
| **Group (cell)** | Like products | |

| Cost | Example |
|---|---|
| **Fixed** | Building, machines, licence |
| **Variable** | Raw material, power, packing |

$$\text{Break-even quantity} = \frac{\text{fixed cost}}{\text{price per unit} - \text{variable cost per unit}}$$

**Worked example (Break-even):** Fixed cost is ₹2,00,000 a year. Jam sells at ₹80 a jar and costs ₹40 to make.

$$\frac{200000}{80 - 40} = 5000 \text{ jars}$$

[[fig]]

| Need | Body |
|---|---|
| **Food licence** | **FSSAI**: basic registration, State or Central licence |
| **Export** | APEDA, EIC |
| **Trademark** | Controller General of Patents, Designs and Trade Marks |
| **Loan and grant** | PM-FME: 35% subsidy, up to ₹10 lakh |

### One-liners: food business

- Food-grade steel is **SS 304 or 316**.
- CIP means **clean in place**.
- At the break-even point, profit is **zero**.
- FSSAI licence number has **14** digits.
"""

FOOD_OVERVIEW = r"""
### Food microbiology and processing at a glance

| Question | Answer |
|---|---|
| Milk test for pasteurising | **Phosphatase** |
| Raw milk quality test | **Methylene blue reduction (MBRT)** |
| Curd bacterium | *Lactobacillus* |
| Bread yeast | *Saccharomyces cerevisiae* |
| Test organism for canning | *Clostridium botulinum* |
| Temperature of autoclave | **121 °C, 15 psi, 15 min** |
| Water activity of fresh food | **0.95 to 1.00** |
| Sugar in jam | **65% or more** |
| Milk sugar and protein | **Lactose, casein** |

| Process | Heat and time | Checked by |
|---|---|---|
| **LTLT (batch)** | **63 °C, 30 minutes** | **Phosphatase: negative** |
| **HTST (flow)** | **72 °C, 15 seconds** | Phosphatase: negative |
| **UHT** | 135 to 150 °C, 2 to 4 s | Turbidity test |
| **Blanching** | 80 to 100 °C, 1 to 5 min | **Peroxidase** |
| **Canning** | **121.1 °C, 15 psi** | *C. botulinum* 12-D |

### One-liners: food overview

- HACCP finds and controls **hazards** before they reach the buyer.
- Souring of milk is due to **lactic acid**.
- Freezer temperature for food: **-18 °C**.
- Food laws of India are under **FSSAI**.
"""

AFO_REPLACE = {
    "U17.T01.S02": PROCESSING,
    "U17.T01.S03": PRESERVATION,
    "U17.T02.S01": QUALITY,
    "U17.T02.S02": CEREAL_FRUIT,
    "U17.T02.S03": FUNCTIONAL,
    "U17.T02.S04": SUSTAIN_AI,
    "U18.T01.S01": PRODUCTION_TRENDS,
    "U18.T01.S02": FOOD_SECURITY,
    "U18.T01.S03": GRAIN_SURPLUS,
    "U18.T01.S04": FOOD_POLICIES,
    "U18.T01.S05": CONSTRAINTS,
    "U18.T01.S06": AVAILABILITY,
    "U18.T01.S07": POVERTY,
    "U18.T01.S09": GLOBALISATION,
    "U18.T01.S10": PROCESSING_LIMITS,
    "U18.T02.S01": DIET_GUIDES,
    "U18.T02.S02": FOOD_BASED,
    "U18.T02.S03": PEM,
    "U18.T02.S04": MICRONUTRIENTS,
    "U18.T02.S05": WORK_CAPACITY,
    "U20.T00.S01": FOOD_OVERVIEW,
    "U20.T01.S02": FOOD_CHEM,
    "U20.T01.S03": FOOD_SCIENCE,
    "U20.T01.S04": FOOD_TECH,
    "U20.T02.S01": PRODUCTION_TECH,
    "U20.T02.S02": PRESERVATION,
    "U20.T02.S03": FOOD_SAFETY,
    "U20.T02.S04": FOOD_EPIDEMIOLOGY,
    "U20.T03.S01": FOOD_BUSINESS,
}
AFO_APPEND = {
    "U17.T01.S01": FOOD_MAKEUP,
    "U18.T01.S08": PDS,
    "U20.T01.S01": MICROBIOLOGY,
}
