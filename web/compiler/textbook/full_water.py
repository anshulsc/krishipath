"""Soil and water engineering written in full: U05.T03.S03, U05.T03.S04, U06.T01.S03, U06.T01.S04, U06.T02.S02,
U09.T02.S01, U09.T02.S02.

Conventions: see full_diseases.py; "<<NAME>>" is a figure slot (see full_engineering.fill).
Sources: ICAR e-Course AENG151 lectures 1-15 (survey, erosion, bunds, terraces, run-off, USLE, rainwater harvesting,
farm pond, aquifers, pumps), AGRO103 lectures 9, 13, 14, 18 (efficiency, command area, drainage, irrigation methods);
tables kept from the earlier short text (afo_u05_u06, afo_social_engg, afo_more_1, afo_more_4).

From general knowledge, not from a lecture: the "why" sentences, effect of doubled water speed, ways to stop wind
erosion by speed, weir constants, float method, suction-lift explanation, electricity cost and pond sums (sizes
made up for the sum), oxygen moving about 10,000 times slower in water than in air, year of the command area programme. The lecture gives a smaller farm-pond volume rule (trapezoidal);
the prismoidal rule is used here.
"""
from full_engineering import fill

EROSION = r"""
### What soil erosion is

**Soil erosion (मृदा अपरदन)** is the wearing away of topsoil by water, wind or gravity. It takes hundreds of years to make one centimetre of soil, and one bad storm can take it away. The top layer goes first, and it holds most of the humus and plant food. So the farmer loses fertility before losing land.

**It has three steps:** **detachment** (a grain is broken loose), **transport** (it is carried), **deposition** (it settles, often in a dam or canal).

| Kind | Meaning |
|---|---|
| **Geologic (normal)** | Slow and natural. Soil is formed as fast as it is lost |
| **Accelerated** | Fast; caused by **people**: cutting trees, overgrazing, ploughing down the slope |

- India loses about **16.35 t of soil per ha a year**.
- Permissible loss is about **4.5 to 11.2 t/ha a year**. Soil can be renewed at this speed.

| Two words often mixed | Meaning |
|---|---|
| **Erosivity** | Power of the **rain** to erode: drop size, speed, energy |
| **Erodibility** | Weakness of the **soil**: texture, structure, humus |

**Memory aid:** erosi**V**ity is the **V**iolence of rain; erodi**B**ility is the soil's **B**ody.

### Why some fields erode more

| Factor | Why |
|---|---|
| **Rain** | It is **intensity** that harms, not total rain. Slow rain soaks in; a cloudburst runs off |
| **Slope** | A steeper and longer slope makes water run faster and gather more |
| **Soil** | **Silt and fine sand** erode most. Clay sticks together; coarse sand is heavy and drinks water |
| **Cover** | Leaves break the fall of drops; roots hold soil. This is the factor we can change most |
| **People** | Bare fallow, up-and-down ploughing, cattle tracks |

**Speed of water matters most.** When speed is doubled, its cutting power rises about **4 times**, and it can carry about **32 times** more soil. So every method of control has one aim: make running water **walk**.

### Erosion by water

| Stage | What is seen |
|---|---|
| **1. Splash** | A raindrop hits bare soil like a small bomb and throws grains up to 60 cm high. **The first stage** |
| **2. Sheet** | A thin, even layer goes from the whole field. **Hard to see, and so most harmful** |
| **3. Rill** | Small channels; ordinary **ploughing removes** them |
| **4. Gully** | Rills join and deepen; ploughing **cannot** remove them |
| **5. Ravine** | A net of deep gullies: **Chambal, Yamuna** |
| **Stream bank, landslide** | River sides; hills |

[[fig]]

"""

WIND = r"""
### Erosion by wind

It happens on dry, loose, bare, flat land, as in western Rajasthan.

| Movement | Size (mm) | Share |
|---|---|---|
| **Saltation**: grains **jump** | 0.1 to 0.5 | **50 to 75%** |
| **Suspension**: dust **floats** far away | Below 0.1 | 3 to 40% |
| **Surface creep**: grains **roll** | 0.5 to 1.0 | 5 to 25% |

- **Why is saltation the key?** A jumping grain falls back and knocks others loose. It sets off both the dust and the rolling. Stop saltation and you stop wind erosion.
- *Cure:* slow the wind and cover the soil: **shelterbelts** (rows of trees across the wind; protect land up to about 15 to 20 times their height), **stubble mulch**, strip crops, rough ridges, keeping soil moist.
- **Sand dunes** are fixed by grass and shrubs planted in small squares of brushwood.

"""

USLE = r"""
### How much soil is lost: the USLE

$$A = R \times K \times LS \times C \times P$$

This is the **Universal Soil Loss Equation (USLE)** of **Wischmeier and Smith**. A is soil lost in t/ha a year.

| Letter | Factor | Point |
|---|---|---|
| **R** | Rain **erosivity** | Rain energy × highest 30-minute intensity (**EI₃₀**) |
| **K** | Soil **erodibility** | Loss per unit R from a bare standard plot |
| **LS** | Slope length and steepness | Is **1** for the standard plot: **22 m long, 9% slope** |
| **C** | Crop cover | Bare fallow = 1; thick grass near 0 |
| **P** | Conservation practice | Up-and-down ploughing = 1 |

| Slope (%) | P, contour farming | P, contour strip cropping |
|---|---|---|
| 1 to 2 | 0.60 | 0.30 |
| **2 to 7** | **0.50** | **0.25** |
| 7 to 12 | 0.60 | 0.30 |
| 12 to 18 | 0.80 | 0.40 |
| 18 to 24 | 0.90 | 0.45 |

See how contour farming works best on gentle slopes and does little on steep ones.

**Worked example (USLE):** R = 400, K = 0.03, LS = 1.2, C = 0.20, P = 0.50.

- A = 400 × 0.03 × 1.2 × 0.20 × 0.50 = **1.44 t/ha a year**. This is below the permissible loss, so the field is safe.
- If the same field lies bare and is ploughed down the slope, C and P are 1. The loss is 400 × 0.03 × 1.2 = **14.4 t/ha**, ten times more.

[[end]]

- *Limits:* it gives a **long-term average**, not the loss of one storm. It counts only **sheet and rill** erosion, not gullies.

"""

AGRO = r"""
### Control by crops (agronomic measures)

These are cheap and come first. Structures are added only when they are not enough.

| Measure | How it works |
|---|---|
| **Contour farming** | Plough and sow **across** the slope. Each furrow is a small dam. Good up to **2%** slope |
| **Strip cropping** | Strips of an erosion-**permitting** crop (maize, cotton, tobacco) between strips of an erosion-**resisting** crop (groundnut, moth bean, grass), which catch the soil |
| **Cover crop** | Cowpea, groundnut spread fast and hide the soil |
| **Mulch** | Straw takes the blow of the drop and slows water |
| **Mixed crops, rotation with legumes** | Soil is never bare; more humus |
| **Grass barrier** | **Vetiver (khus)** rows hold soil and slowly make a terrace |
| **Less tillage** | Stubble stays on top |

"""

BUNDS = r"""
### Control by structures (mechanical measures)

A long slope is **cut into short ones**, so that water never gathers speed.

| Slope (%) | Structure |
|---|---|
| Up to 2 | **Contour farming** |
| **2 to 6** | **Contour bund** (rain below 600 to 800 mm, light soil) |
| **2 to 10** | **Graded bund** (rain above 600 to 800 mm, clay soil) |
| Up to 10 | Broad-base terrace |
| 10 to 16 | Contour stone wall |
| **16 to 33** | **Bench terrace** |
| Above 33 | **Trenches and trees**, no crops |

**Contour bund or graded bund?**

- A **contour bund** lies level. It **stops** water, which then soaks in. This is right where rain is little and soil is open.
- A **graded bund** has a small fall of **0.1 to 0.4%**. It **leads** extra water slowly to a grassed waterway. This is right where rain is heavy or clay will not drink. A level bund there would hold water, drown the crop and break.
- For single fruit trees on a slope a **half-moon (crescent) terrace** is enough.

### Spacing of bunds

**Vertical interval (VI)** is the fall in height from one bund to the next. **Horizontal interval (HI)** is the distance along the ground.

$$VI\ (\text{m}) = 0.3\left(\frac{S}{a} + 2\right) \qquad HI = \frac{VI}{S} \times 100 \qquad \text{Length per ha} = \frac{10000}{HI}$$

S is slope in percent; a is **3** for medium and heavy rain (**Ramser's formula**) and **2** for low rain.

**Worked example (bund spacing):** Slope is 3% in a medium-rain area.

- VI is 0.3 × (3/3 + 2) = **0.9 m**.
- HI is 0.9 / 3 × 100 = **30 m**.
- Length of bund is 10,000 / 30 = **333 m per ha**.

| Soil | Bottom (m) | Top (m) | Height (m) |
|---|---|---|---|
| Gravel | 1.2 | 0.3 | 0.6 |
| Red | 2.1 | 0.3 | 0.6 |
| Shallow black | 2.4 | 0.45 | 0.75 |
| Deep black | 3.3 | 0.6 | 0.675 |

- About **20%** extra height is added as **freeboard**, so water never goes over the top.

### Bench terraces

A hill is cut into **steps**: soil is dug from the upper half of each step and filled in the lower half.

| Type | Where |
|---|---|
| **Level (table-top)** | **Paddy**; medium rain |
| **Inward sloping** | **Heavy rain**; potato in the **Nilgiris**. Water runs to a drain at the inner side, away from the loose filled edge |
| **Outward sloping** | Low rain, shallow or open soil |
| **Puertorican (California)** | Made slowly over years by ploughing soil down to a grass barrier |

<<BENCH>>

$$W = \frac{100\,D}{S}$$

W is width of the bench and D is vertical interval in metres (for a vertical cut).

**Worked example (bench terrace):** Slope is 20% and vertical interval 2 m.

- Width is 100 × 2 / 20 = **10 m**. Length per ha is 10,000 / 10 = **1,000 m**.
- Earth moved: ½ × 5 × 1 × 1,000 = **2,500 m³ per ha**. This is why terraces are costly.

### Trenches

On slopes above 33% and on spoiled land, **contour trenches** or **staggered trenches** (short, in broken rows) are dug. Rain stands in them and soaks in, and trees are planted on the dug-out soil.

<<TRENCH>>

"""

GULLY = r"""
### Gullies and how to cure them

| Stage of a gully | What happens |
|---|---|
| **1. Initiation** | Bed is cut slowly |
| **2. Development** | The head falls back like a small **waterfall**; it gets deep and wide fast. Most soil is lost now |
| **3. Healing** | Plants begin to grow in it |
| **4. Stabilisation** | Slope is safe; new topsoil forms |

| Shape | Where |
|---|---|
| **U-shaped** | Plains with soft subsoil (**alluvial**); the sides fall in |
| **V-shaped** | Hills, or where the **subsoil is hard** |

| Size | Indian ravine classes | Another book |
|---|---|---|
| **Small** | Up to **3 m** deep (G1) | Up to 1 m |
| **Medium** | 3 to 9 m (G2) | 1 to 5 m |
| **Large** | More than 9 m (G3, G4) | Over 5 m |

**Order of work:** first treat the **land above**, so that less water comes. Then turn water away from the gully **head**. Then build dams in the bed. A dam alone in the bed will be washed away.

| Kind | Structure | Where |
|---|---|---|
| **Temporary** | Brushwood dam, loose rock dam, **gabion** (wire box full of stones) | Small gullies; they hold until plants grow |
| **Permanent** | **Drop spillway** | Fall up to **3 m** |
| | **Chute spillway** | Fall 3 to 6 m |
| | **Drop-inlet (pipe) spillway** | High fall, small flow |
| **Stream** | Nala bund, percolation tank | Recharges wells |
| **Hill foot** | Diversion drain | Keeps hill water off the fields |

$$\text{Distance between check dams} = \frac{\text{height of dam}}{\text{slope of bed} - \text{slope wanted}}$$

**Worked example (check dams):** Dams are 1 m high, the bed slopes 5% and 1% is wanted. Distance is 1 / (0.05 − 0.01) = **25 m**.

[[end]]

- The foot of an upper dam should be level with the top of the next lower one.
- The dam is keyed 30 to 60 cm into both banks, or water goes round it. An **apron** of stone below stops the falling water from digging. It is tested against **overturning, sliding and scour**.
- **Grassed waterway:** the safe road for water to leave the field. Shape is **parabolic**; safe speed is **1.5 to 1.8 m/s** with good grass.

<<DAMS>>

"""

RUNOFF = r"""
### Peak run-off

A structure must be strong enough for the **worst** flow. The worst flow comes when water from the whole area reaches the outlet at the same time.

**Rational formula:**

$$Q = \frac{C\,I\,A}{360}$$

Q is peak flow in m³/s, C the run-off coefficient, I rain in **mm/hour** and A area in **hectares**. (If I is in cm/hour, divide by 36.) It is for small watersheds.

| C value | Cultivated | Pasture | Forest |
|---|---|---|---|
| Sandy | 0.29 | 0.15 | 0.10 |
| Loam | 0.40 | 0.35 | 0.30 |
| Clay, shallow | 0.50 | 0.45 | 0.40 |

- **Time of concentration** is the time water takes from the **farthest point** to the outlet. Rain intensity is taken for this time. **Kirpich's formula** gives it:

$$T_c\,(\text{min}) = 0.02\,L^{0.77}\,S^{-0.385}$$

**Worked example (mixed watershed):** 25 ha has 15 ha crops (C 0.5), 5 ha forest (0.4) and 5 ha grass (0.45). Rain is 175 mm/hour for the time of concentration.

- Average C is (15 × 0.5 + 5 × 0.4 + 5 × 0.45) / 25 = **0.47**.
- Q is 0.47 × 175 × 25 / 360 = **5.7 m³/s**.

### Depth of run-off: the curve number

$$S = \frac{25400}{CN} - 254 \qquad Q = \frac{(P - 0.2S)^2}{P + 0.8S}$$

This is the **SCS curve number** method. CN goes up to 100 (a wet road). A high CN means **more run-off**.

**Worked example (curve number):** CN is 80 and rain 100 mm. S is 317.5 − 254 = 63.5 mm. Q is (100 − 12.7)² / (100 + 50.8) = **50.5 mm**. So half the rain runs off.

"""

SURVEY = r"""
### Surveying: measuring land

| Tool | Use |
|---|---|
| **Chain**: Gunter's (**66 ft**, 100 links), engineer's (100 ft), metric (20, 30 m) | Length |
| **Cross staff** | Right angles |
| **Prismatic compass** | **Bearing**: angle from north |
| **Plane table with alidade** | Map is **drawn in the field**; no book to keep |
| **Dumpy level and staff** | **Height difference** |
| **Theodolite, total station** | Angles; total station also distance |
| **Planimeter** | Area on a map |

- **Chain and cross-staff survey:** a long base line is laid through the field. Distances from it to each corner (**offsets**) cut the field into triangles and trapezoids, and these are added.
- **Plane table methods:** **radiation** (one station sees all corners), **intersection** (two stations; good for places you can't reach), **traversing**, **resection**.

**Levelling words**

| Word | Meaning |
|---|---|
| **Bench mark** | A point of known height |
| **Back sight** | First reading, on the known point |
| **Fore sight** | Last reading before the level is moved |
| **Height of collimation** | Known height + back sight |
| **Reduced level (RL)** | Height of collimation − staff reading |

**Worked example (levelling):** Bench mark is 100.00 m. Back sight is 1.50 and fore sight 2.30.

- Height of collimation is 100.00 + 1.50 = 101.50 m.
- RL of the new point is 101.50 − 2.30 = **99.20 m**. A **bigger** staff reading means a **lower** point.

**Area from offsets**

$$\text{Trapezoidal: } A = \frac{d}{2}\left[O_1 + O_n + 2(\text{others})\right]$$

$$\text{Simpson: } A = \frac{d}{3}\left[O_1 + O_n + 4(\text{even}) + 2(\text{odd})\right]$$

**Worked example (area):** Offsets at 10 m are 0, 3, 5, 4 and 0 m.

- Trapezoidal: 10 / 2 × 2 × 12 = **120 m²**.
- Simpson: 10 / 3 × (4 × 7 + 2 × 5) = **126.7 m²**. Simpson needs an **odd number of offsets**.

[[end]]

- A **contour** joins points of equal height. **Close lines show a steep slope.** Contour lines **never cross**, except at an overhanging cliff.

"""

ONE_SWC = r"""
### One-liners: conservation engineering

- Peak run-off: **rational formula**; run-off depth: **curve number**.
- Bench terraces are for slopes of **16 to 33%**; contour bunds for up to **6%**.
- Best shape for a grassed waterway: **parabolic**.
- Gully in alluvial plains: **U-shaped**.
- Drop spillway: fall up to **3 m**.
- Gunter's chain is **66 feet** long.
- Instrument for height difference: **dumpy level**.
- Close contour lines show a **steep** slope.
- Wire box filled with stones: **gabion**.

"""

ONE_EROSION = r"""
### One-liners: erosion

- First stage of water erosion: **splash**. Most harmful to fields: **sheet**.
- Power of rain is **erosivity**; weakness of soil is **erodibility**.
- Most of the soil blown by wind moves by **saltation**.
- USLE: **Wischmeier and Smith**; standard plot is **22 m** long with **9%** slope.
- USLE does not count **gully** erosion.
- Chambal valley is known for **ravines**.
- Best grass for a live barrier: **vetiver**.

"""

WATERSHED = r"""
### What a watershed is

A **watershed (जलसंभर)** is an area of land whose rain water drains to **one common outlet**. Its edge is the **ridge line**: rain on this side goes to our stream, rain on the other side to another. It is also called a **catchment** or drainage basin.

**Why work by watershed and not by village or field?** Water does not know village borders. If the hill above is bare, no bund below can hold its water. If the hill is treated, wells below fill by themselves. **Integrated watershed management** treats land, water, plants, animals and people in it together.

| Unit | Area (ha) |
|---|---|
| **Mini-watershed** | 1 to 100 |
| **Micro-watershed** | 100 to 1,000 |
| **Milli-watershed** | 1,000 to 10,000 |
| Sub-watershed | 10,000 to 50,000 |
| Watershed | 50,000 to 2,00,000 |

<<GIS>>

### Steps of a watershed plan

1. Mark the boundary with a **toposheet** or satellite image.
2. Survey soil, slope, water, crops and families.
3. Find the problems with the villagers (**PRA**, participatory rural appraisal).
4. Choose works by **land capability class**.
5. Prepare the **detailed project report**, with costs.
6. Form a **watershed committee** and user groups.
7. Do the work from **ridge to valley**, then keep it in repair.

**Why ridge to valley?** If a check dam is built first, soil from the bare hill fills it in two or three rains. When the top is treated first, clean and slow water comes down.

| Part of the watershed | Work |
|---|---|
| **Ridge (upper)** | Trees, grass, trenches, no grazing |
| **Middle slope** | Bunds, terraces, dryland crops, fruit trees |
| **Valley (lower)** | Farm ponds, check dams, percolation tanks, irrigated crops |

- **People** decide success. Landless families get less from bunds, so goats, fishery and small trades are added for them. Users pay a part and manage the repair fund.

### Land capability classes

| Class | Use |
|---|---|
| **I to IV** | **Fit for crops**; I is the best, IV needs great care |
| **V to VII** | Grass and trees |
| **VIII** | Only wildlife and recreation |

- Subclasses show the trouble: **e** erosion, **w** wetness, **s** soil, **c** climate.

"""

PROGRAMMES = r"""
### Programmes and model villages

| Programme | Year |
|---|---|
| Drought Prone Areas Programme (DPAP) | 1973-74 |
| Desert Development Programme (DDP) | 1977-78 |
| **NWDPRA** (National Watershed Development Project for Rainfed Areas) | 1990-91 |
| Integrated Watershed Management Programme | 2009-10 |
| Watershed part of **PMKSY** | 2015-16 |

| Village | Lesson |
|---|---|
| **Sukhomajri** (Haryana) | Villagers stopped grazing on the hill because they got a **share of the dam water** |
| **Ralegan Siddhi** (Maharashtra) | **Anna Hazare**; trenches, tanks, ban on free grazing |
| **Hiware Bazar** (Maharashtra) | Water budget each year; no deep bore wells for irrigation |

### One-liners: watershed

- Watershed work goes from **ridge to valley**.
- Land capability classes are **eight**; **I to IV** are for crops.
- Micro-watershed: **100 to 1,000 ha**.
- Soil loss from a watershed is found by the **USLE** of **Wischmeier and Smith**.
- Bench terraces are for slopes of **16 to 33%**; inward-sloping ones suit **heavy rain**.
- Ralegan Siddhi is linked with **Anna Hazare**.
- Indian Institute of Soil and Water Conservation: **Dehradun**.

"""

SURFACE = r"""
### Surface irrigation: water led over the land

Water flows by gravity over the soil and soaks in as it goes. It costs little, and most of India's irrigated land uses it. **The basic trouble** is that the upper end gets water for a longer time than the lower end. So the top gets too much and the tail too little. Every improvement below tries to make both ends wet for the **same time**.

| Method | How | Suits | Slope |
|---|---|---|---|
| **Flood** | Water is let loose | Rice, pasture; most waste | Level |
| **Check basin** | Small level plots with bunds; **most common in India** | Wheat, groundnut, fodder; clay to loam | Almost level |
| **Border strip** | Long strips; a thin sheet of water moves down | **Wheat, barley, fodder**; not rice | **0.2 to 0.5%** |
| **Furrow** | Water in channels between rows | **Maize, sugarcane, cotton, potato** | 0.05 to 0.5% |
| **Corrugation** | Small shallow furrows | Close crops on rolling clay loam | 1 to 4% |
| **Contour furrow** | Furrows across the slope | Row crops | Up to 5 to 8% |
| **Ring basin** | Water around the tree only | Fruit trees | Level |
| **Sub-surface** | Water table is kept 30 to 75 cm deep; water rises by capillary action | Special flat land; danger of salt | Level |

**Check basin.** *Good:* rain is caught, and salts can be washed down. *Bad:* bunds take land and stop machines; more labour; crops that hate wet stems suffer.

**Border strip.** Strips are **3 to 15 m wide**. Length depends on the soil, because water sinks fast in sand:

| Soil | Length (m) |
|---|---|
| Sandy loam | 60 to 120 |
| Loam | 100 to 180 |
| Clay | 150 to 300 |

**Furrow.** Only **1/5 to 1/2** of the surface gets wet, so less water dries off. The stem stays dry, which saves potato from rot.

| Furrow trick | Water saved |
|---|---|
| **Alternate furrow**: odd ones now, even ones next time | About **25 to 35%** |
| **Skip furrow**: some never get water; an intercrop grows there | 30 to 35% |
| **Paired row**: one furrow for two rows | Furrows are fewer |
| **Surge**: water goes **on and off** | Wet soil seals a little in the "off" time, so the next pulse runs faster to the tail; efficiency 85 to 90% |

"""

LOSSES = r"""
### Where irrigation water is lost

| Loss | How to cut |
|---|---|
| **Seepage**: 20 to 40% in unlined channels | Brick, concrete or plastic lining; **underground pipe** |
| **Deep percolation** below the roots | Shorter runs, bigger stream, puddling in rice |
| **Run-off at the tail** | **Cut-back**: reduce the stream when water has gone three-fourths of the length; collect tail water and use it again |
| **Evaporation** | Mulch, night irrigation, drip |
| **Uneven wetting** | **Laser land levelling**: saves 20 to 25% water, yield 10 to 15% higher |

$$\text{Conveyance efficiency} = \frac{\text{water reaching the farm}}{\text{water taken from the source}} \times 100$$

$$\text{Application efficiency} = \frac{\text{water stored in the root zone}}{\text{water reaching the farm}} \times 100$$

**Worked example (two efficiencies):** A canal takes 100 m³. The farm gets 70 m³. The root zone holds 42 m³.

- Conveyance efficiency is **70%**. Application efficiency is 42 / 70 = **60%**.
- For the whole system it is 0.70 × 0.60 = **42%**. More than half the water never helped the crop.

**Exam trap:** *application* efficiency is about the **field**; *conveyance* is about the **channel**.

- **Command area development** (CADA, 1974-75) builds field channels, levels land and starts **rotational water supply (warabandi)**, so that tail-end farmers also get their turn.

### Pressurised methods

| Point | **Sprinkler** | **Drip (trickle)** |
|---|---|---|
| Water given as | Rain from a nozzle | Drops at the root |
| Pressure | 2 to 4 kg/cm² | **1 to 1.5 kg/cm²** |
| Efficiency | 70 to 80% | **90 to 95%** |
| Water saved | 25 to 40% | **40 to 60%** |
| Suits | Sandy, uneven land; wheat, tea, coffee, groundnut | **Wide-spaced fruits, vegetables**, sugarcane, cotton |
| Not for | Strong wind, salty water, rice | Close cereals (costly) |
| First worked on by | USA | **Simcha Blass, Israel** |

- A dripper gives **2 to 8 litres an hour**. It **blocks** easily: use **acid** for lime and **chlorine** for algae.

### One-liners: surface irrigation

- Most common surface method in India: **check basin**.
- Border method suits **wheat**; furrow suits **potato and sugarcane**.
- On-off flow in furrows: **surge** irrigation.
- Lining a channel cuts **seepage**.
- Best method for undulating sandy land: **sprinkler**. Laser levelling makes water spread **evenly**.
- Drip was developed in **Israel** by **Simcha Blass**.

"""

HARVEST = r"""
### What rainwater harvesting is

**Rainwater harvesting (वर्षा जल संचयन)** means catching rain where it falls, or leading its run-off to a store, for later use. India gets most of its rain in about 100 days. The rest of the year depends on how much of it was kept.

**Two ways:** hold it **in the soil** (cheapest), or hold it **in a store** (pond, tank or the ground below).

| Kind | Examples |
|---|---|
| **In situ** (in the field) | Contour ploughing, tied ridges, **broad bed and furrow**, compartment bunds, mulch |
| **Micro-catchment** | Half-moon and V-shaped basins around a tree |
| **Run-off farming** | **Khadin** |
| **Storage (ex situ)** | Farm pond, tank, check dam, nala bund |
| **Recharge** | Percolation tank, recharge pit, dug well |
| **Rooftop** | Pipes to a tank or pit |

"""

ROOF = r"""
### How much water a roof gives

$$\text{Litres} = \text{roof area (m}^2) \times \text{rain (mm)} \times \text{run-off coefficient}$$

One mm of rain on one m² is **1 litre**.

| Surface | Run-off coefficient |
|---|---|
| **Tiles** | 0.8 to 0.9 |
| **Metal sheet** | 0.7 to 0.8 |
| Concrete | 0.6 to 0.8 |
| Brick paving | 0.5 to 0.6 |
| Farmland | 0.2 to 0.5 |
| Forest | 0.1 to 0.3 |

**Worked example (roof water):** A roof of 100 m² gets 800 mm of rain; the coefficient is 0.8.

- Water is 100 × 800 × 0.8 = **64,000 litres**.
- A family of 5 drinking and cooking with 10 litres each uses 50 litres a day. This lasts more than **three years**.

**A roof system**

1. **Gutter and pipe** bring water down.
2. **First-flush valve** throws away the first rain, which washes dust and bird droppings.
3. **Filter**: sand on top, gravel in the middle, pebbles below.
4. **Tank**, closed and dark so that algae and mosquitoes don't grow; or a **recharge pit** of about 1 × 1 × 1 m filled with broken brick and sand.

"""

POND = r"""
### The farm pond

| Kind | Water comes from |
|---|---|
| **Dug-out** | Run-off or ground water; must be pumped out |
| **Surface (embankment)** | Run-off stopped by a small dam across a hollow |
| **Spring- or creek-fed** | A spring |
| **Off-stream** | A seasonal stream beside it |

**Choosing the site:** the lowest part of the farm; clay soil; near the crop; a **narrow and deep** place. A wide, shallow pond loses more by drying and fills with weeds.

| Point | Value |
|---|---|
| Share of the farm | About **1 to 3%**; 10% in dry rice areas |
| Usual size for 1 ha | 10 × 10 × 2.5 m, about 250 m³ |
| Side slope | 1 : 1 to 1.5 : 1 |
| **Seepage control** | **500 micron film**, bentonite, soil-cement |
| **Evaporation control** | Shade net, floating cover, **cetyl alcohol** film |
| **Emergency spillway** | Lets a flood pass so that the bank is not broken |

$$V = \frac{D}{6}\left(A_{top} + 4A_{middle} + A_{bottom}\right)$$

**Worked example (pond volume):** The bottom is 10 × 10 m, depth 3 m and side slope 1 : 1.

- Top is 16 × 16 = 256 m². Middle is 13 × 13 = 169 m². Bottom is 100 m².
- Volume is 3/6 × (256 + 676 + 100) = **516 m³**.
- One irrigation of 5 cm on one ha needs 500 m³. So this pond gives **one life-saving irrigation** to one ha.

[[end]]

- **Life-saving (supplemental) irrigation** at a critical stage is worth more than many irrigations at the wrong time.

"""

AQUIFER = r"""
### Water under the ground

| Word | Meaning |
|---|---|
| **Aquifer** | A layer of sand or broken rock that **holds and gives** water |
| **Aquiclude** | A tight clay layer that lets no water pass |
| **Unconfined aquifer** | Its top is the **water table**; water in a well stands at this level |
| **Confined (artesian) aquifer** | Lies between two tight layers; water is **under pressure** and rises in the well, sometimes by itself above the ground |
| **Perched aquifer** | A small pool above the main water table, held by a patch of clay |

- **Piezometric level** is the height to which water of a confined aquifer would rise.
- If more is pumped each year than rain puts back, the water table falls. This is **over-exploitation**.

"""

LOCAL = r"""
### Old systems of India

<<KHADIN>>

| System | State |
|---|---|
| **Tanka, kund, khadin** | **Rajasthan** |
| **Johad** | Rajasthan (Alwar; **Rajendra Singh**, "waterman of India") |
| **Baoli, stepwell (vav)** | Rajasthan, Delhi, Gujarat |
| **Virda** | Gujarat (**Kutch**) |
| **Ahar-pyne** | **Bihar** |
| **Zing** | **Ladakh** |
| **Kul (kuhl)** | Himachal Pradesh, Spiti |
| **Naula** | Uttarakhand |
| **Zabo** | **Nagaland** |
| **Bamboo drip** | **Meghalaya** |
| **Dong** | Assam (Bodo people) |
| **Phad, bandhara** | Maharashtra |
| **Eri (tank)** | **Tamil Nadu** |
| **Kere** | Karnataka |
| **Surangam** | Kerala, Karnataka |
| **Katta** | Odisha, Madhya Pradesh |
| **Dighi** | Delhi |

- **Khadin:** a long earth bund at the foot of a rocky slope holds run-off for a few weeks. The soil drinks it, and gram or wheat is then grown on this stored moisture with no more rain.
- **Jal Shakti Abhiyan: Catch the Rain** and **Mission Amrit Sarovar (2022)** build and repair such stores.

### One-liners: rainwater harvesting

- Khadin and tanka belong to **Rajasthan**; ahar-pyne to **Bihar**; zabo to **Nagaland**; virda to **Kutch**.
- Bamboo drip irrigation is from **Meghalaya**.
- One mm of rain on one m² gives **1 litre**.
- Broad bed and furrow is **in situ** harvesting.
- Water under pressure between two tight layers: **artesian** aquifer.
- Film for lining a farm pond: **500 micron**.

"""

DRAIN_WHY = r"""
### Waterlogging: what it is and what it does

A field is **waterlogged (जलभराव)** when the pores of the root zone stay full of water. Many Indian norms call land waterlogged when the water table is within **2 m** of the surface.

**The harm is lack of air, not too much water.** Rice in a pot with air bubbled in the water grows well. Oxygen moves about 10,000 times slower in water than in air, so roots and microbes use up what is there in a day or two.

| Change | Effect |
|---|---|
| **Oxygen** falls below **10%** in soil air | Roots stop breathing, so they **cannot absorb water**. The plant wilts while standing in water |
| **Nitrate** is lost by **denitrification** | Leaves turn yellow |
| **Fe²⁺, Mn²⁺, H₂S**, butyric acid rise | Poison to roots |
| **Ethylene** builds up | Leaves droop (**epinasty**); new roots come from the stem |
| **Salt** climbs with rising water | White crust on top |
| Soil stays cold and wet | Late sowing, root rot, no work with machines |

| Crop | Stand against waterlogging |
|---|---|
| **Tolerant** | **Rice, jute** (*capsularis*), sugarcane, dhaincha |
| **Sensitive** | **Maize, cotton, tobacco**, pulses, sesame |

- **Why can rice stand it?** It has air tubes (**aerenchyma**) that carry oxygen from leaf to root.

### Causes

- Heavy rain on flat land; blocked natural drains.
- Seepage from **canals**.
- Too much irrigation, as canal water is cheap.
- A hard pan, or a high water table.

"""

DRAIN_HOW = r"""
### Ways to drain

**Drainage (जल निकास)** takes away **free (gravitational) water** only. Water held by the soil stays, so drainage does not dry out the crop.

| Point | **Surface** | **Subsurface** |
|---|---|---|
| Removes | Water standing on top | Water inside the root zone |
| Works | Land smoothing, open drains, **bedding** | **Tile, perforated PVC pipe, mole** |
| Takes land | Yes | **No** |
| First cost | Low | High |
| Salt | Little effect | **Washes salt out** |

<<DRAINS>>

| Surface system | Where |
|---|---|
| **Random** | Scattered wet spots |
| **Parallel field** | Flat, regular land |
| **Bedding** | Heavy clay with very slow drainage |
| **Cross slope (diversion)** | Sloping land, up to 4% |

| Subsurface kind | Point |
|---|---|
| **Tile drain** | Clay or PVC pipes with small gaps, laid with a fall; gravel around as filter |
| **Mole drain** | A bullet-shaped steel plug is pulled through the soil and leaves a round hole. Only in **clay**, as the hole falls in sand; lasts a few years |
| **Vertical drain** | Tube wells lower the water table; good if the water is sweet and can be used |
| **Bio-drainage** | Thirsty trees: *Eucalyptus*, *Casuarina*, *Acacia nilotica*, bamboo |

| Layout of tile drains | Shape |
|---|---|
| **Natural (random)** | Follows wet patches |
| **Herringbone** | Laterals join the main from **both sides** at about 45°, like fish bones |
| **Gridiron** | Laterals from **one side** at right angles; flat, regular fields |
| **Interceptor** | One drain **across the slope**, to catch water coming from above |
| **Relief** | Drains **along the slope**, to lower a high water table |

### Design of drains

- **Drainage coefficient:** depth of water to be taken away in **24 hours**. It is **1 to 2 mm/day** in arid and 1 to 3 in semi-arid areas (ICAR-CSSRI).
- **Depth:** 0.9 to 1.2 m with free outlet; 1.2 to 1.8 m if pumped.

| Soil | Spacing of drains (m) |
|---|---|
| **Light** | **100 to 150** |
| **Medium** | 50 to 100 |
| **Heavy** | 30 to 50 |

**Why closer in clay?** Water moves slowly in clay, so it must not have to go far.

$$L^2 = \frac{8K_1dh + 4K_2h^2}{q}$$

This is **Hooghoudt's equation**: L is spacing, K hydraulic conductivity, d the equivalent depth below the drain, h water height midway between drains and q the drainage coefficient.

**Worked example (drainage pump):** A 2 ha block has a coefficient of 2 mm/day.

- 1 mm on 1 ha is 10 m³. So water is 2 × 10 × 2 = **40 m³ a day**.
- If the pump runs 8 hours, it must lift 40,000 / (8 × 3,600) = **1.39 L/s**.

"""

ONE_DRAIN = r"""
### One-liners: drainage

- Mole drainage suits **clay** soil.
- Tree for bio-drainage: **Eucalyptus**.
- Drainage coefficient is for **24 hours**.
- Spacing of drains: **Hooghoudt's equation**.
- Laterals on both sides: **herringbone**; on one side: **gridiron**.
- Open drains take away **land**; tile drains do not.
- Maize and pulses **cannot** stand waterlogging; rice can, through **aerenchyma**.

"""

MEASURE = r"""
### Measuring irrigation water

You can't save what you don't measure. The basic rule is flow = area × speed.

$$Q = A\,V \qquad V = \frac{1}{n} R^{2/3} S^{1/2}$$

The second is **Manning's formula** for speed in a channel: n is roughness, R is area ÷ wet perimeter and S is slope.

| Unit | Value |
|---|---|
| **1 cusec** | 1 cubic foot a second = **28.3 L/s** |
| **1 cumec** | 1 m³/s = 1,000 L/s |
| **1 ha-cm** | 100 m³ = 1,00,000 L |
| **1 ha-mm** | 10 m³ |

| Device | Fits | Formula (Q in L/s; H, L in cm) |
|---|---|---|
| **V-notch (90°)** | **Small** flow | $Q = 0.0138\,H^{2.5}$ |
| **Rectangular weir** | Bigger flow | $Q = 0.0184\,L H^{1.5}$ (no end contraction) |
| **Cipolletti weir** | Bigger flow; sides slope 1 : 4 | $Q = 0.0186\,L H^{1.5}$ |
| **Parshall flume** | Flat channels; **small loss of head**; silt passes | From a table |
| **Orifice** | Under water or free | Q = 0.61 × 10⁻³ × a × √(2gH) |
| **Current meter** | Rivers, canals | Turns of a wheel |
| **Float** | Rough check | Surface speed × **0.85** |

- *Why V-notch for small flow?* A small change in flow makes a big change in height, so it is easy to read.

**Worked example (V-notch):** Water stands 10 cm above the notch. Q is 0.0138 × $10^{2.5}$ = 0.0138 × 316 = **4.4 L/s**.

### How long to irrigate

$$q \times t = d \times A$$

**Worked example (time to irrigate):** A flow of 20 L/s must give 6 cm on 1 ha.

- Volume is 6 × 1,00,000 = 6,00,000 L.
- Time is 6,00,000 / 20 = 30,000 s = **8.3 hours**.

[[end]]

- Quick rule: a flow of **28 L/s** gives about **10 ha-cm in an hour**.

"""

PUMPS = r"""
### Pumps

**Why can't a pump on the ground suck water from 15 m?** A pump doesn't pull water. It makes a vacuum, and **air pressure** outside pushes the water up. Air can push only 10.3 m at sea level, and in practice about **6 m**. For deeper water the pump itself must go **down into** the water.

| Pump | How it works | Use |
|---|---|---|
| **Reciprocating** | Piston and valves | Hand pump; high head, small flow |
| **Centrifugal** | A spinning wheel (**impeller**) throws water outward; the empty centre draws more in | **Most used**; rivers, shallow wells |
| **Vertical turbine** | Many impellers in the well; motor on the ground; long shaft | Deep wells |
| **Submersible** | Motor and pump both **under water**; no long shaft | Deep bore wells, even crooked ones; hard to repair |
| **Propeller** | Like a ship's screw | **Low head, large flow**: canals, drainage |
| **Jet** | Part of the water is sent back down through a nozzle and pulls more up | When suction lift is too much; low efficiency |
| **Air-lift** | Air bubbles make water light, so it rises | Cleaning new tube wells; about 30% efficient |

**Priming** is filling the pump and suction pipe with water before starting. A centrifugal pump cannot throw out air, as air is too light. A **foot valve** at the bottom keeps the pipe full.

| Trouble | Look for |
|---|---|
| **No water** | Not primed, air leak in suction pipe, bad foot valve |
| **Little water** | Low speed, blocked strainer, worn impeller, water level too low |
| **Uses too much power** | Speed too high, bent shaft, tight packing |
| **Noise** | Suction lift too high (**cavitation**), broken bearing |

- The packing gland should **drip** 15 to 30 drops a minute. Fully dry packing burns.

### Power of a pump

$$\text{Water hp} = \frac{Q \times H}{75} \qquad \text{Brake hp} = \frac{\text{Water hp}}{\text{pump efficiency}}$$

Q is in L/s. H is **total head** in m: suction + delivery + friction.

**Worked example (pump power):** 15 L/s is lifted 20 m. Pump efficiency is 60% and motor efficiency 85%.

- Water hp is 15 × 20 / 75 = **4**. Brake hp is 4 / 0.6 = **6.7**.
- Electricity is 6.7 × 0.746 / 0.85 = 5.9 kW. In 8 hours it is about **47 units**.

<<DRIP>>

| Pump law | Changes with speed N as | At half speed |
|---|---|---|
| **Flow** | N | 1/2 |
| **Head** | N² | 1/4 |
| **Power** | N³ | **1/8** |

- *Pressurised irrigation* needs this pressure too: about 10 to 15 m of head for drip and 20 to 40 m for sprinkler.

<<SPRINKLER>>

"""

ONE_IRR = r"""
### One-liners: irrigation engineering

- Small flow is measured by the **V-notch**; flow with little loss of head by the **Parshall flume**.
- Centrifugal pump must be **primed**; its practical suction lift is about **6 m**.
- Low head and large flow: **propeller** pump. Cleaning a new tube well: **air-lift** pump.
- One cusec is **28.3 L/s**; one cumec is **1,000 L/s**.
- Flow in a channel: **Manning's** formula. Flow **through soil**: **Darcy's law**, Q = K i A.
- Power of a pump changes with the **cube** of speed.
- Spacing of tile drains: **Hooghoudt's equation**.

"""

BUNDS_PLAIN = fill(BUNDS)
AFO_REPLACE = {
    "U05.T03.S03": fill(WATERSHED, GIS=1) + fill(BUNDS, BENCH=2, TRENCH=3) + PROGRAMMES,
    "U05.T03.S04": EROSION.replace("[[fig]]", "[[fig:1]]") + WIND + USLE + AGRO + BUNDS_PLAIN
        + fill(GULLY, DAMS=3) + ONE_EROSION,
    "U06.T01.S03": SURFACE + LOSSES,
    "U06.T01.S04": HARVEST + ROOF + RUNOFF + POND + AQUIFER + fill(LOCAL, KHADIN=1),
    "U06.T02.S02": DRAIN_WHY + fill(DRAIN_HOW, DRAINS=1) + ONE_DRAIN,
    "U09.T02.S01": EROSION.replace("[[fig]]\n\n", "") + WIND + RUNOFF + USLE + BUNDS_PLAIN + fill(GULLY, DAMS=1)
        + SURVEY + ONE_SWC,
    "U09.T02.S02": MEASURE + fill(PUMPS, DRIP=1, SPRINKLER=2) + AQUIFER + fill(DRAIN_HOW) + ONE_IRR,
}
AFO_APPEND = {}
