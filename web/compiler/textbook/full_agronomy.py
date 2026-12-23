"""Agronomy, cropping systems, dry farming, agroforestry and farming systems written in full.

Fills P04.T01.S01, S03, S05, P04.T03.S06 and the matching Mains lessons U02.T01.S03, S04, U05.T04.S01, S02, U07.T01.S04.
Conventions: see full_diseases.py. Sources: ICAR e-Course AGRO101 lectures 1, 3-7, 9-16; U05B-014 (A Textbook
of Rainfed Agriculture and Watershed Management, BUAT Banda); FRST201; facts and worked examples kept from
the earlier short text (the old afo_agronomy, afo_more_1, afo_more_2).

From general knowledge, not from a lecture: Conway's four properties of an agro-ecosystem; harvest index
(Donald 1962); black layer of maize; pod number in triangular planting; the parabolic and asymptotic yield
curves; Mitscherlich equation and Baule unit; cultivated land utilisation index; moisture-index classes;
Brandis and 1856; crop and tree spacings; Conservation Agriculture figures; most of the "why" sentences.
"""

INTRO = r"""
### What agronomy is

**Agronomy (सस्य विज्ञान)** comes from the Greek *agros* (field) and *nomos* (to manage). It is the branch of agriculture that deals with **field crops and the soil and water they need**, so that the farmer gets the best yield and income without spoiling the land.

A soil scientist studies the soil and a plant breeder makes the variety. The agronomist **puts all of it together in the field**: which crop, when to sow, how many plants, how much water and manure, and how to keep weeds down.

| Person | Known for |
|---|---|
| **Pietro de Crescenzi** (Italy) | *Ruralia commoda*, an early farm book (printed 1471); called father of agronomy |
| **Jethro Tull** (England) | Seed drill and horse hoe; *Horse-hoeing husbandry*, 1731; **father of tillage** |
| **Justus von Liebig** (Germany) | Law of the minimum; father of agricultural chemistry |
| **J. B. Lawes** and **Gilbert** (England) | Rothamsted station, 1843, the oldest field trials |

### Short history of farming in India

| Age or year | What happened |
|---|---|
| **Neolithic age** (about 7500 BC onward) | Man changed from hunter to farmer; wheat and barley at Mehrgarh |
| **Bronze age, Harappa** | Plough, canals and wheel; cotton grown first in the Indus valley |
| **Kautilya** (321 to 296 BC) | *Arthashastra*; head of agriculture called **Sitadhyaksha**; rain measured with a gauge |
| **Parashara** | *Krishi Parashara*, a book only on farming |
| **Surapala** | *Vrikshayurveda*, on plant health |
| **1880** | Famine Commission report, which led to agriculture departments |
| **1905** | Imperial (now Indian) Agricultural Research Institute at **Pusa, Bihar** |
| **1929** | ICAR started, after the Royal Commission of 1928 |
| **1957** | First All India Coordinated Project: **maize** |
| **1960s** | Semi-dwarf wheat from Mexico and rice (TN 1, IR 8): **Green Revolution** |

"""

ECOSYSTEM = r"""
### Agro-ecosystem

An **ecosystem** is a community of living things together with its soil, water and air. An **agro-ecosystem (कृषि पारितंत्र)** is an ecosystem that man has **changed to get food, fibre or fuel**. A rice field, an orchard and a pasture are agro-ecosystems.

**Parts.**

- **Producers:** crop plants, and also weeds and algae.
- **Consumers:** insects, birds, cattle and man.
- **Decomposers:** bacteria, fungi and earthworms that return plant food to the soil.
- **Non-living part:** sunlight, water, soil, temperature.
- **Man:** decides what grows. No natural ecosystem has this part.

**How it differs from a forest.**

| Point | Agro-ecosystem | Natural ecosystem |
|---|---|---|
| Number of species | Few, often **one crop** | Many |
| Genes within a species | Nearly the same | Varied |
| Energy | Sun **plus** fuel, fertiliser, labour | Sun only |
| Nutrient cycle | **Open**: food leaves with the harvest | Mostly closed |
| Stability | Low; needs man's care | High |
| Net production (harvestable) | **High** | Low to medium |
| Stage | Kept young each year | Moves to a climax |

**Why a crop field needs manure and a forest does not.** Leaves fall and rot in a forest, so the food goes back to the same soil. In a field, grain and straw are carted away. What goes out must be put back.

**Why pests spread faster in a crop.** Thousands of plants of the same variety stand together, and there are few natural enemies. More kinds of plants mean more safety.

**Four properties** by which an agro-ecosystem is judged (**Conway**):

| Property | Question it answers |
|---|---|
| **Productivity** | How much does it give per hectare? |
| **Stability** | Does it give the same each year? |
| **Sustainability** | Can it go on after a shock, for many years? |
| **Equitability** | Is the gain shared fairly? |

The rice-wheat system of Punjab is high in productivity but weak in sustainability, since ground water is falling. Mixed dry farming is low in productivity but safer.

"""

FACTORS = r"""
### Factors that decide crop growth

$$\text{Yield} = \text{variety} \times \text{environment} \times \text{management}$$

**Internal (genetic) factors:** yield power, duration, resistance to lodging, pests and drought, and grain quality.

**External factors:**

| Group | Factors |
|---|---|
| **Climatic** | Rain, temperature, humidity, light, wind, gases. Nearly **half** of the change in yield comes from climate |
| **Edaphic (soil)** | Soil water, air, temperature, minerals, humus, organisms, pH |
| **Biotic** | Weeds, insects, diseases, earthworms, bees, animals, man |
| **Physiographic** | Height, slope, direction of the slope |
| **Socio-economic** | Money, labour, market, education |

**Cardinal temperatures** are the lowest, best and highest temperatures at which a crop can grow.

| Crop | Minimum (°C) | Optimum (°C) | Maximum (°C) |
|---|---|---|---|
| **Rice** | 10 | 32 | 36 to 38 |
| **Wheat** | 4.5 | **20** | 30 to 32 |
| Maize | 8 to 10 | 20 | 40 to 43 |
| Sorghum | 12 to 13 | 25 | 40 |
| Tobacco | 12 to 14 | 29 | 35 |

**Three laws about limiting factors.**

| Law | Given by | Idea |
|---|---|---|
| **Law of the minimum** | **Liebig**, 1840 | The nutrient that is most short decides the yield |
| **Law of limiting factors** | **Blackman**, 1905 | When many factors act, the slowest one decides the speed |
| **Law of diminishing returns** | **Mitscherlich**, 1909 | Each extra dose adds less than the dose before |

Think of a wooden tub with staves of different heights: water stands only up to the **shortest** stave. If zinc is short, more urea will not raise the yield.

Mitscherlich wrote his law as an equation:

$$\frac{dy}{dx} = (A - y) \, c$$

The gain in yield from one more unit of a factor depends on how far the yield $y$ still is from the highest possible yield $A$. So the first bag of urea pays most and the last pays least.

**Memory aid:** **L**iebig = **l**owest nutrient; **B**lackman = **b**ottleneck factor; **M**itscherlich = **m**ore gives less.

"""

TILLAGE = r"""
### Tillage and tilth

**Tillage (भू-परिष्करण)** is the working of soil with tools so that seed can germinate and roots can grow. **Tilth** is the **condition** of the soil that results. Tillage is the work, tilth is the result.

**Why the farmer tills:**

1. To make a seedbed where seed touches moist soil.
2. To kill weeds, eggs and pupae.
3. To let rain and air enter.
4. To mix manure and stubble.
5. To break a hard layer below.
6. To level the field for even irrigation.

**When the soil is right for ploughing.** It should be at about **60% of field capacity**. A handful pressed to a ball should break when dropped. Too wet, the soil smears and later sets hard; too dry, it comes up in big clods.

**How deep.** Usually **12 to 20 cm**; 10 to 20 cm for shallow-rooted and 15 to 30 cm for deep-rooted crops.

**How fine.** Small seeds such as mustard, tobacco and lucerne need a **fine** tilth. Wheat needs a fine and firm bed. **Gram** likes a **rough, cloddy** seedbed, since its roots need much air.

### Kinds of tillage

| Kind | What is done | Tool or crop |
|---|---|---|
| **Primary** | Opens compact soil after harvest | Mould board plough (turns the slice), disc plough (hard, dry or sticky soil), country plough |
| **Secondary** | Breaks clods, levels, mixes manure | Harrow, cultivator, planker (*pata*) |
| **Inter-tillage** | Work in the standing crop | Hoe, weeder, ridger |
| **Off-season (summer)** | Opens the empty field in April to June | Stores rain, kills weeds and pests |
| **Subsoiling** | Breaks the hard pan **without turning** the soil, once in 4 to 5 years | Chisel plough |
| **Blind tillage** | After sowing but **before** the crop comes up | Sugarcane, potato |
| **Clean tillage** | Nothing green is left | Against weeds and soil-borne disease |
| **Wet tillage (puddling)** | Ploughing in standing water | Transplanted rice |

**Puddling, and why it is done.** The soil is ploughed again and again in 5 cm of water until it turns to soft mud. This breaks the soil structure and makes a **tight layer** below, so that less water is lost by percolation. It also buries weeds and makes planting easy. *Its cost:* the next crop, wheat, meets a hard layer and broken structure.

### Less tillage

Repeated heavy ploughing costs fuel, makes a hard pan, burns up humus and lets soil wash away. Herbicides made it possible to plough less.

| System | How | Good for |
|---|---|---|
| **Minimum tillage** | Only the work that is really needed: row-zone, plough-plant, wheel-track planting | Saves time and fuel |
| **Zero tillage** | Seed is put in **undisturbed soil** through a narrow slit; weeds killed by herbicide | **Wheat after rice** |
| **Stubble mulch** | Blades cut below; straw stays on top | Dry, windy areas |
| **Conservation tillage** | At least **30%** of the soil stays covered with residue | Sloping and dry land |

**Zero-till wheat after rice.** A drill opens a slit in the rice stubble and drops seed and fertiliser. Sowing can be done one or two weeks earlier, since three or four ploughings are saved. The first irrigation is lighter, the soil is not turned, and less *Phalaris minor* comes up. The **Happy Seeder** and **Super Seeder** can sow even where all the combine straw lies on the field, so the straw need not be burnt.

*Weak points of zero tillage:* perennial weeds may increase, more nitrogen is tied up at first, and rats and stubble pests can build up.

**Conservation agriculture** stands on **three principles**: least soil disturbance, soil always covered, and crop rotation.

**Exam trap:** Zero tillage alone is not conservation agriculture. All three principles are needed.

"""

SOWING = r"""
### Sowing: seed rate, depth and method

**Seed rate (बीज दर)** is the weight of seed for one hectare. It depends on how many plants are wanted, how heavy the seed is and how well it germinates.

$$\text{Seed rate (kg/ha)} = \frac{\text{plants per ha} \times \text{seeds per hill} \times \text{test weight (g)} \times 100}{1000 \times 1000 \times \text{germination (\%)}}$$

**Test weight** is the weight of **1000 seeds** in grams.

**Worked example (Seed rate of maize):** 83,333 plants per ha, one seed per hill, test weight 250 g, germination 90%.

1. Top line: 83,333 × 1 × 250 × 100 = 2,08,33,25,000.
2. Bottom line: 1000 × 1000 × 90 = 9,00,00,000.
3. Seed rate = **23.1 kg/ha**.

**Depth.** Sow at about **3 to 4 times** the seed's thickness. Most field crops go **3 to 5 cm** deep. A seed too deep uses up its food before it sees light; a seed too shallow dries up or is eaten by birds.

**Time.** A crop sown at the right time meets good weather at flowering. Wheat sown after November meets hot winds at grain filling and loses yield each day.

| Method | How it is done | Good and bad side | Example |
|---|---|---|---|
| **Broadcasting (छिटकवाँ)** | Seed is scattered by hand | Quick and cheap; uses more seed, uneven depth, no hoeing | Fodder, green manure |
| **Dibbling** | Seed is put in holes | Even stand, least seed; slow | Cotton, maize |
| **Kera** | Seed is dropped **by hand** in the furrow behind the plough | Depth 5 to 6 cm | Dry areas |
| **Pora** | Seed is dropped **through a tube** tied to the plough | Reaches deeper, moist soil | Dryland wheat, gram |
| **Drilling** | Machine places seed and fertiliser | Even depth and rows; costs more | Wheat, most crops |
| **Transplanting** | Seedlings are raised in a nursery and shifted | Saves field time and seed; much labour | Rice, tomato, tobacco |

**Nursery rules.** The nursery is about **one-tenth** of the field. Seedling age is about **one-fourth** of the crop's life: 3 weeks for a 3-month crop, 4 weeks for a 4-month crop. After shifting, seedlings stand still for 5 to 7 days (**transplanting shock**), because their roots were torn.

**Seed priming and hardening.** Seed is soaked in water for a fixed time (wheat about 12 hours), dried in shade and sown. The seed has already begun its first steps, so it comes up earlier.

### Plant population and spacing

**Plant population (पादप संख्या)** is the number of plants on one hectare.

$$\text{Plants per ha} = \frac{10000}{\text{row spacing (m)} \times \text{plant spacing (m)}}$$

**Worked example (Plant population):** Maize at 60 cm × 20 cm.

$$\frac{10000}{0.60 \times 0.20} = 83333 \text{ plants per ha}$$

| Crop | Spacing | Plants per ha |
|---|---|---|
| Rice, short duration | 15 × 10 cm | 6,66,666 |
| Rice, medium | 20 × 10 cm | 5,00,000 |
| Rice, long | 20 × 15 cm | 3,33,333 |
| Maize, variety | 60 × 20 cm | 83,333 |
| Cotton, medium | 60 × 30 cm | 55,555 |
| Cotton, hybrid | 120 × 45 cm | 18,518 |

**Why there is a best number.** With few plants each one is large, but much light and land is wasted. As plants increase, each becomes smaller, but the yield **per hectare** rises. After a point they fight so hard that the yield stops rising. This point is the **optimum population**.

- **Total dry matter** rises and then stays level (an asymptotic curve). This suits **fodder** crops.
- **Grain yield** rises and then **falls** (a parabolic curve). So grain crops must not be too thick.

**What changes the best number:**

- **Branching.** Pigeon pea and cotton fill gaps by branching; they give the same yield from 55,000 to 1,33,000 plants. This is **elasticity**. Maize and bajra cannot do it well.
- **Water.** Fewer plants in dry land, so that each gets enough water.
- **Fertility.** More plants in rich soil.
- **Late sowing.** More plants, because each stays small.

**Planting geometry** is the pattern in which plants stand.

| Pattern | Point |
|---|---|
| **Square** | Same distance both ways; even light; hoeing both ways. Coconut 7.5 × 7.5 m |
| **Rectangular** | Wide rows, close plants. Most field crops |
| **Triangular** | Plants of the next row stand in the gaps; about **15% more** plants. Coconut, mango |
| **Paired row** | Two rows are brought close; the wide gap takes an intercrop. Number of plants is the same |
| **Skip row** | One row is left out; dry land |

"""

CARE = r"""
### Care of the growing crop

**Interculture (अंतःकर्षण)** is all the work between sowing and harvest.

| Work | Meaning | Crop |
|---|---|---|
| **Thinning** | Extra plants are pulled out | Maize, bajra, cotton |
| **Gap filling** | Seeds or seedlings are put in gaps, within 7 to 15 days | Most crops |
| **Hoeing, weeding** | Loosens soil, removes weeds | Row crops |
| **Earthing up (मिट्टी चढ़ाना)** | Soil is raised around the base | Sugarcane, potato, maize |
| **Propping** | Canes are tied together to stop falling | Sugarcane |
| **Detrashing** | Old dry leaves are taken off | Sugarcane |
| **Nipping (खोंटना)** | Tip is plucked, so more branches come | Gram |
| **Topping** | Terminal bud is removed | Tobacco, cotton |
| **Desuckering** | Side buds are removed | Tobacco, banana |
| **Roguing** | Off-type plants are pulled | Seed crops |

**Manures and fertilisers.** Bulky manures such as farmyard manure and compost give little plant food but improve the soil. Fertilisers give much food quickly. The best plan uses both (**integrated nutrient management**). Phosphorus and potash go in at sowing, placed near the seed; nitrogen is given in **two or three splits**, because it is lost easily.

**Water.** Plants can use the water between **field capacity** (−0.01 to −0.03 MPa) and the **permanent wilting point** (−1.5 MPa). Some stages suffer most from a dry spell:

| Crop | Most critical stage |
|---|---|
| **Wheat** | **Crown root initiation**, about 21 days |
| **Rice** | Panicle initiation to flowering |
| **Maize** | Tasselling and silking |
| **Groundnut** | Flowering, pegging and pod growth |
| **Gram** | Late branching and pod filling |

### Harvest

**Physiological maturity** is the day when the grain has its **highest dry weight**; no more food moves in. **Harvest maturity** comes some days later, when it is dry enough to cut. In maize a **black layer** at the base of the grain shows physiological maturity.

If the farmer cuts too early, the grain shrivels. If too late, it shatters, lodges or sprouts. Rice is cut at about 20 to 22% moisture. Cereals are stored at **12% or less** and oilseeds at about **8%**.

$$\text{Harvest index (\%)} = \frac{\text{economic yield}}{\text{biological yield}} \times 100$$

**Worked example (Harvest index):** A rice crop gives 5 t of grain and 6 t of straw per ha. Biological yield is 11 t. Harvest index is 5 ÷ 11 × 100 = **45%**.

The dwarf wheats and rices of the Green Revolution did not make much more dry matter than the tall ones. They sent a **larger share of it to the grain**, and they did not fall over when given nitrogen.

"""

CROPPING = r"""
### Cropping system: the basic words

| Term | Meaning |
|---|---|
| **Cropping pattern** | Share and order of crops in a region or a year |
| **Cropping system** | The cropping pattern of a farm and **how it uses** land, water, labour and money |
| **Farming system** | Crops together with animals, fish, trees and the family |
| **Monoculture (एकल फसल)** | Same crop on the same land each year |
| **Multiple cropping** | Two or more crops on the same field in one year |
| **Crop rotation (फसल चक्र)** | Different crops in a planned order on the same land |

Land in India cannot increase. The only way to grow more is a higher yield per crop or **more crops per year**. Multiple cropping does the second in two ways: in **time** (one after another) and in **space** (side by side).

### Growing crops side by side: intercropping

**Intercropping (अंतःफसल)** is growing two or more crops together in a **definite row pattern**. **Mixed cropping (मिश्रित फसल)** is growing them together **without rows**.

| Point | Mixed cropping | Intercropping |
|---|---|---|
| Aim | **Safety** against failure | **More yield** from the same land |
| Rows | None | Fixed |
| Main crop | None; all are equal | One base crop |
| Fertiliser, spray | Same for all | Can be given to each |
| Harvest | Mostly together | Each at its own time |

**Kinds of intercropping**

| Kind | Meaning | Example |
|---|---|---|
| **Row** | At least one crop in rows | Maize + green gram 1:1 |
| **Strip** | Strips wide enough to be worked alone | Groundnut + pigeon pea 6:4 |
| **Relay** | The second crop is sown **before the first is cut** | Rice, then lentil or lathyrus (**paira, utera**) |
| **Mixed** | No rows | Wheat + mustard broadcast |
| **Multi-storey** | Plants of different heights | Coconut + pepper + cocoa + pineapple |
| **Alley** | Crops between tree hedges | Maize between subabul |

[[fig]]

**Why it gives more.** The best partners **do not want the same thing at the same time**. Sorghum grows fast and is cut in 100 days, with roots near the surface. Pigeon pea is slow at first, has deep roots, and uses the light and water left after sorghum is gone. The legume also adds nitrogen, and the soil is covered, so weeds are fewer. If the rain fails, one of the two may still give something.

**Rules for choosing partners:**

1. Different duration, height and root depth.
2. Peak demands at least 30 days apart.
3. A legume with a non-legume.
4. The intercrop must not carry the pests of the main crop.
5. The main crop should not lose more than a little.

| Relation | Meaning | Example |
|---|---|---|
| **Companion** | Each gives as much as when alone | Sugarcane + mustard or potato |
| **Parallel** | Different habits, little competition | Maize + black gram |
| **Synergistic** | Together they give more than alone | Autumn sugarcane + potato |

| Series | Main crop plants | Used in |
|---|---|---|
| **Additive** | **100%** of the main crop, and the second crop is added | **India** |
| **Replacement** | Some rows of the main crop are taken out | Western countries |

### Growing crops one after another: sequential cropping

| Name | Crops a year | Example |
|---|---|---|
| **Double** | 2 | Rice-wheat, soybean-wheat |
| **Triple** | 3 | Rice-potato-green gram |
| **Quadruple** | 4 | Green gram-maize-toria-wheat |
| **Ratoon** | Regrowth from stubble | Sugarcane, sorghum, banana |

**Relay cropping, or utera.** Seed of lentil, lathyrus or gram is thrown in standing rice 10 to 15 days before harvest, while the soil is still wet. No ploughing is done. *Utera* is the name in Chhattisgarh and Madhya Pradesh and *paira* in Bihar and West Bengal.

[[fig]]

**Crop rotation and its rules**

1. **Deep root after shallow root**, such as cotton after wheat, so that the whole soil is used.
2. **Legume before or after a cereal**, for nitrogen.
3. **Heavy feeders** (sugarcane, potato, maize) followed by **light feeders** (pulses).
4. **No two crops of one family** in a row, since they share pests.
5. Crops that leave the land bare after crops that cover it.
6. Fit it to the market, water and labour.

**Other crop roles**

| Name | Role | Example |
|---|---|---|
| **Catch crop** | Fills a short gap or replaces a failed crop | Green gram, toria |
| **Cover crop** | Protects the soil | Cowpea |
| **Trap crop** | Draws a pest away | Castor or marigold around cotton |
| **Nurse crop** | Shelters a young crop | Oats with lucerne |
| **Cash crop** | For sale | Cotton, sugarcane |
| **Guard (barrier) crop** | Protects the main crop at the edge | Safflower around gram |

| Region | Main system |
|---|---|
| **Indo-Gangetic plain** | **Rice-wheat**, about 10 million ha |
| East India and coasts | Rice-rice, rice-pulse |
| Black soils of central India | Soybean-wheat, soybean-gram, cotton |
| Dry Rajasthan | Pearl millet-fallow, guar |

**Problems of the rice-wheat system.** Ground water is falling, straw is burnt, *Phalaris minor* has become resistant, zinc and sulphur are short, and puddling hurts the wheat. The cures are direct-sown rice, laser levelling, zero-till wheat, a summer green gram and a change to maize, pulses or berseem in some years.

### Measuring a cropping system

$$\text{Cropping intensity (\%)} = \frac{\text{gross cropped area}}{\text{net sown area}} \times 100$$

**Worked example (Cropping intensity):** A 12 ha farm grows 7 + 6 + 5 = 18 ha of crops in the year. 18 ÷ 12 × 100 = **150%**.

India's cropping intensity is about **155 to 156%** (2021-22). It is highest in **Punjab**, near 190%.

$$LER = \frac{\text{intercrop yield of A}}{\text{sole yield of A}} + \frac{\text{intercrop yield of B}}{\text{sole yield of B}}$$

The **land equivalent ratio (LER)** tells how much land sole crops would need to give the same yields. Above 1, intercropping is better.

**Worked example (Land equivalent ratio):** Sorghum gives 2.0 t/ha as an intercrop and 2.5 t/ha alone. Pigeon pea gives 0.6 t/ha as an intercrop and 1.2 t/ha alone.

$$LER = \frac{2.0}{2.5} + \frac{0.6}{1.2} = 0.8 + 0.5 = 1.3$$

Sole crops would need 30% more land.

**Worked example (Rice equivalent yield):** Wheat gives 3,000 kg at ₹20 per kg; rice sells at ₹30. 3,000 × 20 ÷ 30 = **2,000 kg** of rice.

[[end]]

$$\text{Land use efficiency (\%)} = \frac{\text{days the field carries crops}}{365} \times 100$$

**Worked example (Land use efficiency):** Rice 120 days, wheat 140 days and green gram 65 days cover the field for 325 days. 325 ÷ 365 × 100 = **89%**.

| Index | Tells | By |
|---|---|---|
| **LER** | Land saved | Willey (1979) |
| **ATER** (area time equivalent ratio) | LER corrected for **time** | Hiebsch (1980) |
| **Relative crowding coefficient** | Which crop dominates | De Wit (1960) |
| **Aggressivity** | How much one crop gains over the other | McGilchrist (1965) |
| **Crop equivalent yield** | All crops as one crop, by price | |
| **Rotational intensity** | Number of crops ÷ years of rotation × 100 | |

"""

SUSTAIN = r"""
### Sustainable agriculture

**Sustainable agriculture (टिकाऊ कृषि)** feeds people today **without spoiling the land for those who come later**. It must pass three tests: it is good for the soil and water, it pays the farmer, and society accepts it.

**Its parts:** soil and water conservation, careful irrigation, crop rotation with legumes, integrated nutrient management, integrated pest and weed management, and trees and animals on the farm.

**Its weak side.** Yield may drop in the first years, and it needs more knowledge and labour.

"""

ONE_AGRO = r"""
### One-liners: agronomy

- *Agros* means field and *nomos* means to manage.
- *Ruralia commoda*: **Pietro de Crescenzi**. Father of tillage: **Jethro Tull**.
- Nutrient cycle of an agro-ecosystem is **open**.
- Tillage is the work; **tilth** is the result.
- Best soil moisture for ploughing: **60% of field capacity**.
- Rough, cloddy seedbed suits **gram**.
- Puddling is **wet tillage**; subsoiling is done with a **chisel plough**.
- Zero tillage suits **wheat after rice**. Conservation agriculture has **three** principles.
- Test weight: **1000 seeds**.
- Seed dropped by hand in the furrow: **kera**; through a tube: **pora**.
- Maize at 60 × 20 cm: **83,333** plants per ha.
- Triangular planting holds about **15%** more plants than square.
- Nipping: **gram**. Topping: **tobacco**. Propping: **sugarcane**.
- Critical stage of wheat for water: **crown root initiation**.
- Harvest index = economic yield ÷ biological yield.
- Liebig: minimum. Blackman: limiting factors. Mitscherlich: diminishing returns.

"""
ONE_CROPPING = r"""
### One-liners: cropping systems

- Mixed cropping is for **safety**; intercropping is for **more yield**.
- Paira or utera is **relay cropping**.
- Additive series keeps **100%** of the main crop.
- LER of 1.3 means **30%** more land would be needed under sole crops.
- LER was made popular by **Willey**; ATER adds **time**.
- Highest cropping intensity: **Punjab**.
- Companion crops of autumn sugarcane: **mustard, potato**.
- Largest cropping system of India: **rice-wheat**.

"""

DRY = r"""
### Farming without irrigation

About half of India's farmland has no irrigation. Farming there depends on rain alone. It is divided by **how much rain** falls:

| Point | **Dry farming** | **Dryland farming** | **Rainfed farming** |
|---|---|---|---|
| Rain in a year | Below **750 mm** | **750 to 1150 mm** | Above **1150 mm** |
| Growing season | Less than 75 days | 75 to 120 days | More than 120 days |
| Region | Arid | Semi-arid | Humid, sub-humid |
| Crop failure | Common | Less common | Rare |
| Main need | **Save water** | Save water; drain black soils | **Drain** extra water |
| Crops | One crop | One crop or intercrop | Two crops |

**Exam trap:** Some books use only one line at 750 mm: dryland below it, rainfed above it. The United Nations body ESCAP uses 800 mm. The three-part table is asked most often.

**How much and what.**

- Rainfed land is about **51%** of the net sown area, about 7.08 crore ha (ICAR-CRIDA, January 2025). Older books say 70%: 101 of 143 million ha.
- It gives about **40 to 42%** of the foodgrain, about 90% of pulses, 75% of oilseeds, nearly all millets and 70% of cotton.
- It feeds about 40% of the people and 60% of the livestock.

| Year | Event |
|---|---|
| **1923** | First dry farming station, **Manjri** near Pune |
| 1933 to 1935 | Stations at Solapur, Bijapur, Hagari, Raichur, Rohtak |
| **1970** | All India Coordinated Research Project for Dryland Agriculture |
| **1972** | **ICRISAT**, Patancheru, Hyderabad |
| **1985** | **CRIDA**, Hyderabad |
| **2006** | National Rainfed Area Authority |
| **2011** | NICRA, ICAR's project on climate-resilient farming |

The arid-zone institute **CAZRI** is at **Jodhpur**.

### Why yields are low in dry land

**1. The rain.** Most of the year's rain falls in 75 to 90 days, and more than half of it in only 3 to 5 heavy days. The soil cannot take in water so fast, so it **runs off** and carries soil with it. Four things go wrong:

- the monsoon comes **late**;
- it **breaks** for more than 15 days, often at flowering;
- it **stops early**, when grain is filling;
- it varies much from year to year. The less the rain, the less sure it is.

**2. The soil.**

| Soil | Trouble |
|---|---|
| **Red (Alfisol)** | Shallow, holds little water, forms a **crust** that seedlings cannot break |
| **Black (Vertisol)** | Holds much water, but sticky when wet, hard when dry and waterlogged in heavy rain |
| **Alluvial (Entisol, Inceptisol)** | Easy to work but holds little |

Dry soils are said to be both **thirsty and hungry**: short of water and also of nitrogen, phosphorus, sulphur and zinc.

**3. The farmer.** Small plots, no cash, little credit, high risk. One who may lose the crop does not dare to buy fertiliser, and so the yield stays low even in a good year.

**4. The market.** All grow the same crop and sell on the same day, so the price falls.

### Growing period decides the cropping

The **length of growing period** is the number of days in which the soil has enough water for a crop.

| Rain and moist weeks | Cropping |
|---|---|
| 350 to 600 mm, less than 20 weeks | **One crop**, kharif or rabi |
| 650 to 750 mm, 20 to 30 weeks | **Intercropping** |
| **More than 750 mm**, over 30 weeks | **Double cropping** |

$$\text{Moisture index} = \frac{P - PET}{PET} \times 100$$

*P* is the rain and *PET* the water that the air could take up (Thornthwaite and Mather, 1955).

| Moisture index | Climate |
|---|---|
| Below −66.7 | **Arid** |
| −66.7 to −33.3 | **Semi-arid** |
| −33.3 to 0 | Dry sub-humid |
| 0 to 20 | Moist sub-humid |
| 20 to 100 | Humid |

**Worked example (Moisture index):** A place gets 600 mm of rain and its PET is 1500 mm. (600 − 1500) ÷ 1500 × 100 = **−60**. The place is semi-arid.

"""

DROUGHT = r"""
### Drought

**Drought (सूखा)** is a shortage of water that lasts long enough to harm crops, animals or people. A **rainy day** is a day with **2.5 mm** or more of rain. **Effective rainfall** is the part of the rain that the crop can use; the rest runs off or sinks too deep. The **aridity index** compares the rain with the water that the air could take up: rain ÷ PET. The lower it is, the drier the place.

| Body | When it calls it a drought |
|---|---|
| **India Meteorological Department** | Seasonal rain **26% or more below normal**; severe when more than 50% below |
| **Irrigation Commission** | Rain below **75%** of normal |

**By what is short (National Commission on Agriculture, 1976):**

| Kind | Shortage of |
|---|---|
| **Meteorological** | Rain |
| **Hydrological** | Water in rivers, tanks and wells |
| **Agricultural (soil)** | Soil moisture for the crop |
| **Atmospheric** | Moist air: hot, dry wind makes plants droop at noon though the soil is wet |

They come in this order: first the rain fails, then the soil dries, then tanks and wells go down.

**By time (Thornthwaite):** **permanent** (desert), **seasonal** (each dry season), **contingent** (a sudden failure) and **invisible** (rain is frequent but a little less than needed, so yield falls and nobody notices).

**Physiological drought:** the soil is wet, but salts hold the water so strongly that roots cannot take it in. It is seen in saline soils.

**What drought does in the plant.** Cells lose their firmness, stomata close, less CO₂ enters and growth stops. **Abscisic acid** rises and cytokinin falls. The most harm is at **panicle formation and flowering**: pollen dries and grains do not form. Drought before flowering delays maturity; after flowering it hastens it.

**How plants face it**

| Way | Meaning | Example |
|---|---|---|
| **Escape** | Finishes its life before the dry spell | Green gram, early pearl millet |
| **Avoidance** | Keeps its tissue wet: **deep roots**, rolled or waxy leaves, closed stomata | Pigeon pea, castor, sorghum |
| **Tolerance** | Lives though the tissue is dry | Resurrection plants, some millets |

**Sorghum** is called the **camel crop**: it rolls its leaves, stops growing in a dry spell and starts again after rain.

"""

MOISTURE = r"""
### Holding rain where it falls

The first aim in dry land is that every drop goes **into the soil** and stays there. This is **in-situ moisture conservation**.

| Practice | How it is made | Where |
|---|---|---|
| **Summer ploughing** | Plough across the slope before the rains | All soils |
| **Ridges and furrows** | Furrows 30 to 45 cm wide, across the slope | Deep black and red soils; cotton, maize |
| **Tied ridges** | Small bunds join the ridges every 2 to 3 m, so each furrow becomes a row of tiny basins | Red soils |
| **Broad bed and furrow (BBF)** | Beds of 90 to 120 cm, furrows of 60 cm, slope 0.6% | **Black soils with over 750 mm**; made by **ICRISAT** |
| **Compartmental bunding** | Field divided into boxes of 6 × 6 to 10 × 10 m by 15 cm bunds | Black soils for a rabi crop |
| **Dead furrows** | An empty furrow 20 cm deep after every 6 to 8 rows | Red soils |
| **Scoops** | Small pits in the surface; run-off falls by half | Sloping land |
| **Zingg (bench) terrace** | The lower one-third of the plot is levelled and gets run-off from the upper two-thirds | Low rain; the lower part gives a sure crop |

**Why BBF suits black soil.** Heavy rain leaves black soil waterlogged, and then it cracks and dries. On the bed the roots stand above the water, while the furrow carries off the extra water slowly to a pond.

**On longer slopes, bunds are built:**

| Structure | Rain | Work |
|---|---|---|
| **Contour bund** | Below **600 mm**, slope up to 6%, open soils | **Holds** water |
| **Graded bund** | Above **600 mm**, or tight black soils | **Leads out** extra water safely to a grassed waterway |
| **Bench terrace** | Hills with 16 to 33% slope | Turns the slope into steps |
| **Vegetative barrier** | Gentle slopes | **Khus (vetiver)** in contour rows |

**Exam trap:** Contour bunds **fail in deep black soils**, because they crack in summer and hold standing water in the rains. Use graded bunds.

### Keeping water in the soil

**Mulch (पलवार)** is a cover on the soil. It shades the surface, so less water evaporates; it also stops crusts, weeds and erosion.

| Mulch | Material |
|---|---|
| **Dust (soil) mulch** | A loose dry top layer made by hoeing; breaks the fine tubes through which water climbs |
| **Straw, stubble** | 5 t/ha or so of residue |
| **Plastic** | Black film against weeds |
| **Live mulch** | A low cover crop |
| **Vertical mulch** | Stalks set in trenches in black soil |

**Anti-transpirants** cut the water lost from leaves. About 99% of the water that a plant takes up goes out through the leaves.

| Type | How it works | Example |
|---|---|---|
| **Stomata closing** | Closes the stomata | **PMA** (phenyl mercuric acetate), low dose of atrazine |
| **Film forming** | Thin film on the leaf | Mobileaf, hexadecanol, silicone |
| **Reflecting** | Sends light back and cools the leaf | **Kaolin** 5%, lime wash |
| **Growth retardant** | Less shoot, more root | **CCC (cycocel)** |

They are costly, and when stomata close, CO₂ also cannot enter. So they are used only to save a crop in trouble.

### Catching run-off for later

**Water harvesting (जल संचयन)** means collecting run-off and storing it. Of the rain in dry areas, **10 to 40%** runs off, and at least 30% of this can be saved. Every system has three parts: a **catchment**, a **store** and a **command area** where the water is used.

| Structure | Point |
|---|---|
| **Farm pond** | Dug pit at the low corner; 15 × 15 × 2.5 m is a small one; side slope 1.5:1; lined with soil-cement or plastic in red soil |
| **Percolation tank** | Water sinks and raises the level of wells |
| **Check dam** | Slows a gully |
| **Micro-catchment** | Small basin around each tree |
| **Tanka, nadi, khadin** | Old systems of **Rajasthan**: a covered tank, a village pond, and a field that gets water from rocky land |

**Life-saving irrigation.** One watering of 3 to 5 cm at the critical stage can double the yield of a dying crop. The rule is to **spread little water over more land** rather than much over a small part.

$$\text{Volume (m}^3) = \text{depth (mm)} \times 10 \times \text{area (ha)}$$

**Worked example (Farm pond):** Run-off of 25 mm from 2 ha fills 25 × 10 × 2 = **500 m³**. A 50 mm irrigation of 0.4 ha needs 50 × 10 × 0.4 = **200 m³**.

"""

DRYCROPS = r"""
### Crops and practices for dry land

**Choose the crop to fit the water**, not the wish.

| Trait | Crops |
|---|---|
| Short life | Green gram, black gram, cowpea, pearl millet |
| Deep root | Pigeon pea, castor, safflower |
| Hardy | Sorghum, pearl millet, guar, moth bean |

**Practices**

1. **Sow early**, with the first good rain; dry seeding just before the rains is possible in black soils.
2. **Seed hardening:** soak seed in water, or in 1 to 2% KCl or CaCl₂, dry it and sow.
3. **Fewer plants and wider rows.**
4. **Place fertiliser** in the furrow, 4 to 5 cm below the seed. On the surface it lies in dry soil and is of no use.
5. **Weed within 30 days**; weeds are the fastest thieves of water.
6. **Intercrop**, mostly a cereal with a legume.

| Intercrop | Row ratio |
|---|---|
| **Sorghum + pigeon pea** | **2:1** |
| **Groundnut + pigeon pea** | 4:1 to 6:1 |
| Pearl millet + pigeon pea or green gram | 2:1 |
| **Gram + mustard** | 4:1 to 6:1 |
| Soybean + pigeon pea | 4:2 |
| Cotton + black gram or green gram | 1:1 to 1:2 |

### When the rain fails: contingency plan

**Contingency cropping (आकस्मिक फसल योजना)** is growing another suitable crop when the usual one cannot be sown. A **mid-season correction** is a change made in a crop that is already standing.

| Weather | What to do | Why |
|---|---|---|
| **Rain 2 weeks late** | Same crops, short-duration varieties, a little more seed | Season is shorter |
| **Rain 4 weeks late** | Change to **green gram, black gram, cowpea, pearl millet, sesame, castor, sunflower** | Long crops would dry at the end |
| **Dry spell after sowing** | Resow or fill gaps; hoe to make a dust mulch | Poor stand |
| **Dry spell in the middle** | **Thin** every third row, strip lower leaves, spray **2% urea** or KNO₃ after rain, one life-saving irrigation | Less leaf area, less demand |
| **Dry spell in sorghum or pearl millet** | **Cut and ratoon** | New tillers come after rain |
| **Rain stops early** | Cut for fodder; sow **toria, gram or safflower** on stored water, 8 to 10 cm deep | Save something |

ICAR-CRIDA has made such plans for the districts. Farmers get weather advice twice a week through **Gramin Krishi Mausam Sewa**.

### Other uses of dry land

Not all dry land should be ploughed. **Alternate land use** gives income even in a bad year:

- **Agri-horticulture:** ber, aonla, custard apple or pomegranate with green gram between.
- **Silvi-pasture:** trees with *Cenchrus* grass and *Stylosanthes*.
- **Ley farming:** some years of legume pasture, then a crop; the soil gets back its nitrogen.
- **Animals:** goats and sheep can be sold when the crop fails.

"""

AGROFOREST = r"""
### Agroforestry: trees on the farm

**Agroforestry (कृषि वानिकी)** is growing trees with crops or animals **on the same land**, at the same time or one after the other, so that they help each other. It is not the same as a forest or a plain orchard: the farmer gets food from below the trees every year.

[[fig]]

**What the trees give**

- Fuel, fodder, fruit and timber. If wood is burnt in the stove, dung goes to the field.
- **Deep roots** bring up food from below, and fallen leaves put it on top (**nutrient pumping**).
- Nitrogen from legume trees.
- Less wind, less erosion, and cooler air.
- Money in one lump when timber is sold, like a savings account.
- Carbon stored in wood.

**What they may take away.** Shade, water and food near the trunk; birds; and allelopathy, as from *Eucalyptus* and walnut. The farmer reduces this by **pruning**, by planting rows **east to west** so that shade falls between the rows, by cutting side roots with a trench, and by choosing the right tree.

**A good agroforestry tree** grows fast, has a straight stem and a **light crown**, **deep roots**, fixes nitrogen, bears lopping and has a market.

### Systems of agroforestry

**By what grows together**

| System | Parts | Example |
|---|---|---|
| **Agri-silviculture** | Crop + tree | Poplar + wheat |
| **Silvi-pasture** | Tree + grass + animals | Khejri + *Cenchrus* + sheep |
| **Agri-silvi-pasture** | Crop + tree + animals | Kerala home garden |
| **Agri-horticulture** | Crop + fruit tree | Mango + turmeric |
| **Horti-pasture** | Fruit tree + grass | Aonla + *Stylosanthes* |
| **Aqua-silviculture** | Fish + tree | Mangrove + prawn |

**Common practices**

- **Shifting cultivation (झूम):** forest is cut and burnt, crops are grown for 1 to 3 years, then the land rests. The oldest system. It was safe when the rest lasted 15 to 20 years; now it is 3 to 5 years, and the soil is lost.
- **Taungya:** farmers grow crops between **young forest trees** for the first 2 to 3 years, and in return look after the trees. It began in **Burma (Myanmar)** in 1856 under **Dietrich Brandis**. *Taung* means hill and *ya* means cultivation.
- **Alley cropping (hedgerow intercropping):** rows of **subabul** or *Gliricidia* 4 to 6 m apart, with crops in the alleys. The hedge is cut low before sowing and several times later, and the cuttings are spread as green manure.
- **Shelterbelt and windbreak:** one or more rows of trees across the wind. They protect land up to about **15 to 20 times the height** of the trees on the sheltered side. The row should let some wind through; a solid wall makes the air swirl.
- **Home garden:** three or four storeys around the house: coconut and areca on top, then jackfruit and mango, then banana and pepper, then ginger and vegetables. Famous in **Kerala**.
- **Boundary planting:** poplar or *Eucalyptus* on field bunds. The slogan is **"Har Medh Par Ped"**.

| Region | Tree |
|---|---|
| **Rajasthan** | **Khejri** (*Prosopis cineraria*); crops grow better under it |
| Punjab, Haryana, western UP | **Poplar** (*Populus deltoides*), cut in 6 to 8 years |
| Central India | Teak, *Acacia nilotica* |
| South | *Casuarina*, *Melia dubia*, subabul |
| Himalaya | *Grewia*, oak |

| Institution or policy | Fact |
|---|---|
| **ICRAF** (World Agroforestry) | **Nairobi, Kenya** |
| **ICAR-Central Agroforestry Research Institute** | **Jhansi** |
| **National Agroforestry Policy** | **2014**; India was the first country to have one |

"""

ONE_DRY = r"""
### One-liners: dry farming

- Dry farming: rain below **750 mm**; rainfed farming: above **1150 mm**.
- CRIDA: **Hyderabad**, 1985. CAZRI: **Jodhpur**. First dry farming station: **Manjri**, 1923.
- A rainy day has at least **2.5 mm** of rain.
- IMD drought: rain **26% or more** below normal.
- Camel crop: **sorghum**.
- Wet soil but salts hold the water: **physiological drought**.
- Double cropping needs more than **750 mm** of rain.

"""
ONE_MOIST = r"""
### One-liners: saving moisture

- Broad bed and furrow is for **black soils**, from **ICRISAT**.
- Contour bund: below **600 mm**. Graded bund: above **600 mm**.
- Plant for vegetative barriers: **vetiver (khus)**.
- PMA **closes stomata**; kaolin **reflects light**; cycocel **slows growth**.
- Tanka, nadi and khadin belong to **Rajasthan**.
- Row ratio of sorghum and pigeon pea: **2:1**.
- Very late monsoon: **green gram, castor, sesame**.
- NICRA began in **2011**.

"""
ONE_FOREST = r"""
### One-liners: agroforestry

- Taungya began in **Burma**, 1856.
- Alley-cropping tree: **subabul** (*Leucaena leucocephala*).
- Agroforestry policy: **2014**. Institute: **Jhansi**. ICRAF: **Nairobi**.
- Khejri: *Prosopis cineraria*. Oldest system: **shifting cultivation**.
- Tree rows should run **east to west**.

"""

IFS = r"""
### What a farming system is

A **farming system (कृषि प्रणाली)** is the whole farm seen as one unit: crops, animals, trees, fish, the family, its labour and its money. A change in one part changes the others. If a farmer sells the cow, there is also no dung for the field.

An **integrated farming system (IFS, समेकित कृषि प्रणाली)** joins crops with two or more other enterprises **in such a way that the waste of one becomes the food of another**.

**Exam trap:** Having a few hens and a field is not IFS. The enterprises must be **linked** by recycling. And **mixed cropping** is two crops in one field, while **mixed farming** is crops with animals.

**Why it is needed.** Most farms in India are smaller than 1 hectare. Grain alone from so little land cannot support a family, it gives money only twice a year, and it gives work for only about half the year. Milk, eggs, fish and vegetables give money every day.

[[fig]]

### How the parts are linked

| From | Gives | To |
|---|---|---|
| Crops | Straw, bran, green fodder | Cattle, goats |
| Crops | Broken grain | Poultry, ducks |
| Cattle | Dung | **Biogas**, compost, fish pond |
| Biogas plant | Gas; **slurry** | Kitchen; fields, fish pond |
| Poultry | Droppings, rich in N and P | Fish pond, crops |
| Fish pond | Silt and rich water | Crops |
| Straw | Bed | **Mushroom**, whose spent bed goes to compost |
| Bees | Pollination | Mustard, sunflower, fruit |

**How a pond joins in.** Droppings of hens kept above the pond feed tiny green plants (plankton). Fish eat the plankton. The pond water and its silt then manure the vegetables on the bank. So the fish need almost no bought feed.

### How enterprises stand to each other

| Relation | Meaning | Example |
|---|---|---|
| **Complementary (पूरक)** | One **helps** the other | Cow and crop; legume and cereal |
| **Supplementary (अनुपूरक)** | Neither helps nor harms; uses idle time | A few hens; bees |
| **Competitive (प्रतिस्पर्धी)** | More of one means **less** of the other | Two kharif crops on the same land |

A good IFS has many complementary and supplementary pairs and few competitive ones.

### Systems for different land

| Land | System |
|---|---|
| **Wetland** | Rice + fish + duck or poultry; rice + *Azolla*; mushroom on straw |
| **Irrigated upland** | Crops + dairy + biogas; sericulture |
| **Dryland** | Crops + goat or sheep + trees; ber, *Cenchrus* |
| **Hills** | Crops + fruit + pig or poultry |
| **Coast** | Coconut + spices + fish + ducks |

### Building a one-hectare unit

1. **List what is there:** land, water, labour, cattle, market.
2. **Keep the main crop** that feeds the family.
3. **Give 10 to 15% of the land to fodder.**
4. **Add one enterprise at a time**, first the one with a sure market, mostly a cow or two.
5. **Close the loops:** every waste must have a use.
6. **Keep accounts** for each part.

| Part for 1 ha | Size |
|---|---|
| **Fish pond** | 0.04 to 0.10 ha, **1 to 1.5 m** deep |
| Fish seed | 5,000 to 8,000 fingerlings per ha of water: surface 40%, middle 30%, bottom 30% |
| **Poultry over the pond** | 500 to 600 layers per ha of water |
| **Ducks** | 200 to 300 per ha of water |
| **Pigs** | 40 to 50 per ha of water |
| **Goats** | 20 females and 1 male |
| **Biogas** | 2 m³ plant from 3 to 4 cattle |
| **Bees** | 4 to 5 hives |

| Fish | Feeds at |
|---|---|
| **Catla**, silver carp | **Surface** |
| **Rohu**, grass carp | **Middle**; grass carp eats weeds |
| **Mrigal**, common carp | **Bottom** |

**Why six kinds together.** Each eats at its own depth, so all the food in the pond is used. This is **composite fish culture**.

**Rice with fish.** A trench 0.5 m deep on about 10% of the field shelters the fish when the water is low. They eat insects, algae and weeds, and their droppings feed the rice. No insecticide can be sprayed.

[[fig]]

### Gains, proof and hurdles

| Gain | Reason |
|---|---|
| More produce per hectare | Same land is used in layers and all year |
| Lower cost | Less bought fertiliser and feed |
| **Daily income** | Milk, eggs, vegetables |
| **Work all year** | 200 to 400 more man-days per ha |
| Better food | Grain, milk, egg, fish, fruit |
| Less risk | All parts rarely fail together |
| Less pollution | Waste is used |

In a Tamil Nadu trial, crop with fish and dairy earned a net **₹25,215 per ha** against **₹12,662** from rice farming alone.

**Hurdles:** more skill and daily care, more money at the start, animal disease, and weak markets for milk and fish. Under **Rainfed Area Development** the government gives help for IFS units, and **ICAR-IIFSR at Modipuram (Meerut)** has made models for each zone.

[[fig]]

"""

TYPES = r"""
### Types of farming by share of income

| Type | Rule | Good and bad side |
|---|---|---|
| **Specialised** | One enterprise gives **50% or more** of the income | High skill and good market; high risk |
| **Diversified (general)** | No single enterprise gives 50% | Safe; steady work; less skill in each |
| **Mixed** | Crops with animals; livestock gives **10 to 49%** of the income | Recycling; the usual Indian farm |
| **Ranching** | Animals graze on open land | Australia, Tibet; little labour |
| **Dry farming** | Rain below 750 mm | Risky |

**Worked example (Type of a farm):** A farm earns ₹60,000 from sugarcane, ₹25,000 from milk and ₹15,000 from vegetables. Sugarcane is 60% of the total. The farm is **specialised**.

"""

ONE_IFS = r"""
### One-liners: farming systems

- The key idea of IFS is **recycling** between enterprises.
- Mixed farming joins **crops and livestock**; livestock gives at least **10%** of income.
- Specialised farm: one enterprise gives **50% or more**.
- Surface feeder: **catla**. Middle: **rohu**. Bottom: **mrigal**.
- Bees and crops are **supplementary**; cow and crop are **complementary**.
- ICAR-IIFSR: **Modipuram, Meerut**.
- Rice-fish trench: about **10%** of the field.

"""

FARM_TYPES = r"""
### Two ways to name a farm

A farm can be named by **what it grows** (type of farming) or by **who owns and runs it** (system of farming). A tea estate is *specialised* by type and *capitalistic* by system.

### Types of farming: by what is grown

| Type | Rule | Where |
|---|---|---|
| **Specialised (विशिष्ट)** | One enterprise gives **50% or more** of the income | Tea, sugarcane, dairy near a city |
| **Diversified (विविध)** | No single enterprise gives 50% | Most small farms |
| **Mixed (मिश्रित)** | Crops with animals; livestock gives **10 to 49%** of the income | Punjab, Haryana, western UP |
| **Ranching** | Animals graze on open, mostly public land; no crops | Australia, Tibet, western USA |
| **Dry farming** | Crops with 750 mm of rain or less | Rajasthan, Deccan |

**Worked example (Type of a farm):** A farm earns ₹60,000 from sugarcane, ₹25,000 from milk and ₹15,000 from vegetables. Sugarcane gives 60% of the total, so the farm is **specialised**.

**Specialised or diversified?**

| Point | Specialised | Diversified |
|---|---|---|
| Skill and machines | High, for one work | Spread over many |
| Market | Large lots, better price | Small lots |
| Risk | **High**: one bad price or disease ruins the year | **Low** |
| Work and income | At one season | Through the year |
| Soil | Tired by one crop | Kept by rotation |
| By-products | Often wasted | Used on the farm |

Specialised farming needs a good road, a sure market and credit. Where these are missing, the farmer is wise to diversify.

### Systems of farming: by who owns and runs it

| System | Who owns the land | Who manages | Who gets the gain |
|---|---|---|---|
| **Peasant (family)** | The farmer | The farmer | The farmer |
| **Capitalistic (estate)** | A company or rich owner | A paid manager | The owner |
| **State** | The government | Officers | The State |
| **Collective** | The society; members give up land and stock | An elected body | Members, **by work done** |
| **Co-operative** | Members **keep the title** | An elected body | Members, by land and work |

- **Peasant farming** is the main system of India. The family works with care, but the plot is small and money is short.
- **Capitalistic:** tea, coffee and rubber estates; sugar-mill farms.
- **State:** the farm at **Suratgarh, Rajasthan (1956)**.
- **Collective:** **Kolkhoz** of the former USSR and **Kibbutz** of Israel.

**Four kinds of co-operative farming.** Ask two questions: who owns the land, and who works it?

| Kind | Ownership | Work |
|---|---|---|
| **Better farming** | Single | Single; only seed, water and sale are joint |
| **Joint farming** | **Single** | **Joint**; land is pooled |
| **Tenant farming** | **Joint** (the society) | **Single**; the member is a tenant |
| **Collective farming** | Joint | Joint |

**Exam trap:** In **joint** farming the member keeps the title. In **collective** farming the member gives it up.

### Intensive and extensive farming

| Point | Intensive (गहन) | Extensive (विस्तृत) |
|---|---|---|
| Land | Little | Much |
| Labour and money per ha | High | Low |
| Yield **per hectare** | **High** | Low |
| Yield **per worker** | Low | **High** |
| Where | India, China, Japan, Netherlands | USA, Canada, Australia |

People use most freely what they have in plenty. In India labour is plenty and land is scarce, so farming is intensive.

### Subsistence and commercial farming

| Point | Subsistence (जीविका) | Commercial (व्यावसायिक) |
|---|---|---|
| Aim | Food for the family | Profit from sale |
| Crops | Many food crops | One or a few cash crops |
| Inputs | Mostly from the farm | Bought |
| Risk from price | Small | Large |

**Plantation farming** is commercial farming of one long-lived crop, such as tea or rubber, on a large estate with its own factory.

### Shifting cultivation

**Shifting cultivation (झूम)**, or **slash and burn**, means that a patch of forest is cut and burnt, crops are grown for 1 to 3 years, and then the family moves to a new patch. The ash feeds the first crop. When people were few, the land rested for 15 to 20 years and the forest came back. Now it rests for only 3 to 5 years, so the soil washes away.

| Name | Place |
|---|---|
| **Jhum** | North-East India |
| **Podu** | Andhra Pradesh, Odisha |
| **Kumari** | Western Ghats |
| **Bewar, dahiya** | Madhya Pradesh |
| **Ladang** | Indonesia |
| **Milpa** | Mexico |

### What decides the type of farming

**1. Physical factors** set the limit of what *can* be grown.

- **Climate:** apples need cold winters; coconut needs warmth all year.
- **Soil:** cotton on black soil, groundnut on light soil.
- **Slope and water:** rice on flat, wet land; tea on slopes.

**2. Economic factors** decide what *pays*.

- **Market and transport:** milk, flowers and vegetables are grown near cities, since they spoil and are heavy. Grain can come from far.
- **Relative price:** if sugarcane pays more than wheat, area moves to it.
- **Land value:** dear land is used for vegetables, cheap land for grazing.
- **Labour and capital:** cotton and vegetables need many hands; machines need money.
- **Competition between enterprises** for the same land in the same season.
- **A factory nearby**, such as a sugar mill or a milk plant.

**3. Social and personal factors:** food habits, religion, custom, the farmer's skill and liking, and the size of the family.

**4. Policy:** support price, subsidy, credit, irrigation and import rules. MSP and sure purchase made Punjab a rice-wheat State although its own food was maize and gram.

**Memory aid:** nature says what **can** grow, market says what **pays**, society says what is **liked**, and policy says what is **safe**.

### Size of holding and its troubles

- **Economic holding:** gives a family a fair living and full work.
- **Fragmentation (विखंडन):** a farmer's land lies in many small, separate plots, because it is divided among the heirs. It wastes time and bunds, and no tube well pays.
- **Consolidation (चकबंदी):** scattered plots are exchanged for one block of equal value. Punjab, Haryana and western UP did it best.
- **Contract farming:** a company agrees before sowing on price and quality, and often gives seed and advice. **PepsiCo with tomato and potato in Punjab** is the first well-known case. The farmer gets a sure price; the danger is that the company refuses the produce on quality.

### One-liners: types and systems of farming

- Specialised farm: **50% or more** from one enterprise.
- Mixed farming: livestock share **10 to 49%**.
- Kolkhoz: **USSR**. Kibbutz: **Israel**. State farm: **Suratgarh**.
- In co-operative **joint** farming each member keeps the land title.
- Indian farming is **intensive**; yield per worker is low.
- Slash and burn: **jhum** in the north-east, **podu** in Andhra Pradesh.
- Cure for fragmentation: **chakbandi**.

"""

FIG = "[[fig]]\n\n"
NOFIG = lambda t: t.replace(FIG, "")

AFO_REPLACE = {
    "P04.T01.S01": NOFIG(INTRO + ECOSYSTEM + FACTORS + TILLAGE + SOWING + CARE + CROPPING + SUSTAIN + ONE_AGRO + ONE_CROPPING),
    "P04.T01.S03": NOFIG(DRY + DROUGHT + MOISTURE + DRYCROPS) + AGROFOREST + ONE_DRY + ONE_MOIST + ONE_FOREST,
    "P04.T01.S05": IFS + TYPES + ONE_IFS,
    "U02.T01.S03": CROPPING + SUSTAIN + ONE_CROPPING,
    "U02.T01.S04": IFS + TYPES + ONE_IFS,
    "P04.T03.S06": FARM_TYPES,
    "U07.T01.S04": FARM_TYPES,
    "U05.T04.S01": DRY + DROUGHT + ONE_DRY,
    "U05.T04.S02": MOISTURE + DRYCROPS + ONE_MOIST,
}
AFO_APPEND = {}
