"""Post-harvest technology, farm structures and food process engineering written in full:
P04.T03.S03, U09.T02.S03, U09.T02.S04.

Conventions: see full_diseases.py; "<<NAME>>" is a figure slot (see full_engineering.fill).
Sources: ICAR e-Course AENG252 lectures 10-20 (cleaning, shelling, drying, storage, size reduction, evaporation);
tables of losses, storage temperatures, animal space and rice milling kept from the earlier short text
(afo_social_engg, afo_more_4).

From general knowledge, not from a lecture: the "why" sentences, dal and oil milling, wheat milling yields,
fumigant dose, pre-cooling sum, evaporator sum, greenhouse light and side facts, limits of insects and moulds,
respiration doubling for 10 degrees, pasteurising times.
"""
from full_engineering import fill

LOSS = r"""
### Why so much is lost after harvest

**Post-harvest technology (कटाई-उपरांत तकनीक)** is all that is done to a crop from the field to the plate, so that it does not spoil and sells for more. It adds nothing in the field. But a tonne saved is as good as a tonne grown, and it needs no land, water or fertiliser.

**Harvested produce is still alive.** A grain or a mango goes on breathing. It burns its own sugar and gives out heat, water and CO₂. So it gets lighter, softer and poorer each day. The whole subject is about making it **breathe slowly** and keeping **insects, moulds and bruises** away.

| Produce | Loss (%), NABCONS study 2022 |
|---|---|
| **Cereals** | 3.9 to 5.9 |
| **Pulses** | 5.7 to 6.7 |
| **Oilseeds** | 2.9 to 7.5 |
| **Fruits** | **6.0 to 15.1** (guava the most) |
| **Vegetables** | 4.9 to 11.6 (tomato the most) |
| Milk | 0.9 |

- **Why do fruits lose more than grain?** Grain has 12% water and a hard coat. A tomato has 94% water and a thin skin.
- **ICAR-CIPHET** (Central Institute of Post-Harvest Engineering and Technology) is at **Ludhiana**.

"""

CLEAN = r"""
### Cleaning and grading

Threshed grain has chaff, dust, stones and weed seed in it. Dirt brings moisture and insects, and lowers the price. Machines part it by using **one difference** between good grain and dirt.

| Difference | Machine |
|---|---|
| **Weight in air** | **Winnower**: wind blows chaff away, heavy grain falls straight |
| **Size** | **Sieves** |
| **Size and air together** | **Air-screen cleaner**: the first machine for all seed |
| **Length** | **Indented cylinder**: short broken grain sits in the pits |
| **Weight at the same size** | **Specific gravity separator**: takes out insect-eaten grain |
| **Iron** | **Magnet** |
| **Colour** | **Colour sorter**: camera and air jet |
| **Dust in air** | **Cyclone** |

| Sheller | For |
|---|---|
| **Decorticator** | Groundnut: pods are rubbed against a sieve; a gap too small breaks the kernel |
| **Maize sheller** | Cob; one hp machine shells about 500 kg an hour |
| **Castor sheller** | Castor; a wooden drum, as the seed is soft |

**Grading** puts produce in classes of size and quality. The best lot then gets the best price, and does not pay for the worst. Marks: **AGMARK** for farm goods; **FPO** was for fruit products and is now under **FSSAI**.

"""

DRY = r"""
### Drying: the most important step

Wet grain breathes fast, gets hot and grows mould. So the first job is to bring the water down.

| Produce | Safe moisture (%) |
|---|---|
| **Wheat, rice and other cereals** | **12** (up to 14 for a few months) |
| **Pulses** | 9 to 10 |
| **Oilseeds** | **7 to 8**, as oil turns rancid |

**Two ways to state moisture**

$$\text{Wet basis (\%)} = \frac{W_w}{W_w + W_d} \times 100 \qquad \text{Dry basis (\%)} = \frac{W_w}{W_d} \times 100$$

$W_w$ is weight of water and $W_d$ is weight of dry matter. Traders use **wet** basis. Scientists use **dry** basis, because dry matter does **not change** during drying.

$$M_d = \frac{M_w}{100 - M_w} \times 100$$

**Worked example (moisture):** Grain at 20% wet basis has 20 / 80 × 100 = **25%** dry basis.

**Worked example (water removed):** 1,000 kg paddy at 20% is dried to 14%.

- Dry matter is 800 kg and does not change.
- New weight is 800 / 0.86 = **930 kg**. Water removed is **70 kg**, not 60.

### How drying works

Grain and air both push water vapour. If the grain's push is stronger, water goes out. If the air is wetter, grain **takes in** water. When both are equal, nothing moves. This level is the **equilibrium moisture content (EMC)**.

- So paddy cannot be dried on a rainy day, however long it lies there.
- Warm air dries better because it can **hold more water**.
- EMC models: **Henderson**, BET, GAB.

| Period | What happens |
|---|---|
| **Constant rate** | The surface is wet, like a wet cloth. Water leaves at a steady rate. Very short in grain |
| **Critical moisture** | The point where the steady rate ends |
| **Falling rate** | Water must crawl from inside to the surface. **Most grain dries here** |

**Why not dry fast with very hot air?** The outside shrinks while the inside is still wet, and the grain **cracks**. Later it breaks in the mill. So paddy is dried in steps with **rest (tempering)** between, when inside water comes out to the surface.

| Use of grain | Highest air temperature (°C) |
|---|---|
| **Seed** | **43**, or the germ dies |
| **Food grain, raw paddy** | About 60 |
| **Parboiled paddy** | Up to 85 |

| Dryer | How | Use |
|---|---|---|
| **Sun** | Spread on a floor | Free, but dust, birds, rain |
| **Tray, cabinet** | Warm air over trays | Fruits, vegetables |
| **LSU** (Louisiana State University) | Grain falls round **inverted-V** air channels; good mixing | **Paddy**; 2 to 12 t |
| **Fluidised bed** | Air lifts and shakes the grain | Peas, grain |
| **Rotary** | Turning drum | Large lots |
| **Drum** | Paste dries on a hot roller | Flakes, baby food |
| **Spray** | Fine mist falls in hot air | **Milk powder**, coffee |
| **Freeze (lyophilisation)** | Frozen; ice goes off as vapour in vacuum | Best quality; costly |

"""

STORE = r"""
### How stored grain spoils

| Enemy | It needs | How to stop it |
|---|---|---|
| **Moulds** | Air wetter than 70%; grain above 14% | Dry the grain |
| **Insects** | 25 to 35 °C, more than about 9% moisture, air | Cool below 15 °C, dry, or **shut off air** |
| **Rats** | An open way in | Metal cones, closed doors, smooth walls |
| **Water** | A wet floor or leaking roof | Damp-proof floor, wooden crates |

**Moisture migration.** On a cold night the grain near the wall cools. Warm air rises from the middle, meets cold grain at the top and leaves water there. So the **top layer rots** though all the grain was dry. The cure is **aeration**: a fan pushes slow cool air through the heap.

| Point | Bag storage | Bulk storage (loose) |
|---|---|---|
| Cost to build | **Low** | High |
| Cost to run | High: labour, bags | **Low** |
| Handling | Slow; much spills | **Fast, by machine** |
| Rats and insects | More loss | Less |
| Different lots | Easy to keep apart | Hard |

### Grain stores

| Store | Capacity | Point |
|---|---|---|
| **Bukhari** | 3.5 to 18 t | Round; mud and bamboo; stands on legs |
| **Kothar** | 9 to 35 t | Wooden box on pillars |
| **Morai** | 3.5 to 18 t | Straw rope; shape of an **upside-down cone** |
| **Metal bin** | 0.1 to 10 t | Rat-proof |
| **Pusa bin (IARI)** | 1 to 3 t | Mud bricks with **700 gauge polythene** between two walls |
| **Hapur tekka** | 2 to 10 t | Metal base, bamboo or cloth wall |
| **CAP (cover and plinth)** | About **150 t** a stack | Bags on a raised floor under polythene; **for short time** |
| **Godown** | 2,000 to 10,000 t | Bags on wooden crates (**dunnage**) |
| **Silo** | 500 to 12,500 t each | Loose grain; needs little land |
| **Hermetic bag, cocoon** | 50 kg to 300 t | Grain and insects use up the oxygen, and **insects die without poison** |

**A good godown**

- The floor is in layers: rammed gravel, brick ballast, lean concrete, **bitumen**, then hard concrete. Bitumen stops water from below.
- Walls are 37.5 to 45 cm thick and about 5.5 m high. Doors and vents have wire net.
- Leave **60 to 75 cm** between stack and wall, so that a person can walk round and see.
- Before filling: sweep, spray the walls, and burn or bury old dirt. Never put new grain on old.
- **Fumigation:** if insects are found, the stack is covered with a gas-proof sheet and **aluminium phosphide** is used (about three 3 g tablets a tonne, 7 days). Its gas, **phosphine**, kills people too. So only trained workers do it, and never in a house.
- **First in, first out:** the oldest stack is sold first.

"""

MILL = r"""
### Milling of rice

Paddy is a rice grain in two coats: a hard **husk** (20 to 22%) and a thin brown **bran** (7 to 8%).

| Step | Machine | Result |
|---|---|---|
| **1. Cleaning** | Sieve, aspirator, destoner | Clean paddy |
| **2. Dehusking** | **Rubber-roll sheller**: two rollers of different speed pull the husk off | **Brown rice**, 78 to 80% |
| **3. Whitening** | Cone or friction polisher | **White rice, 66 to 70%** |
| **4. Grading** | Trieur | Head rice and brokens |

| Mill | Rice from paddy (%) |
|---|---|
| **Huller** | 60 to 64; many brokens; bran mixed with husk |
| **Sheller** | 66 to 68 |
| **Modern mill** | **68 to 72** |

**Parboiling (उसना)** is soaking, steaming and drying of paddy **before** milling.

- *Why it helps:* starch melts and seals the cracks, so **less rice breaks**. **Thiamine (B₁)** moves from the bran into the grain, so it is not lost in polishing. Insects attack it less.
- *Bad side:* darker colour, own smell, longer cooking.
- **CFTRI method:** hot soaking at **70 °C for 3 hours**.

### Milling of wheat, pulses and oilseeds

| Crop | Steps | Yield |
|---|---|---|
| **Wheat (roller mill)** | Clean, **condition** to 15 to 16% moisture (bran gets tough, inside gets soft), **break rolls**, sieve, **reduction rolls** | Maida 70 to 74%; the rest suji, bran |
| **Wheat (chakki)** | Stone plates | Atta, nearly the whole grain |
| **Pulses (dal mill)** | Scratch the skin, rub in **oil or water**, dry, then husk and split on emery rollers | Dal 70 to 75% |
| **Oilseed (ghani, expeller)** | Pressing | Cake still has 6 to 8% oil |
| **Oilseed (solvent)** | **Hexane** washes the oil out | Less than 1% oil left; used for soybean, rice bran |

- **Why must rice bran be treated at once?** An enzyme (**lipase**) spoils its oil within hours. Heating, called **stabilising**, stops it.

"""

FRUIT = r"""
### Fruits and vegetables: when to pick

| Sign of ripeness | Crop |
|---|---|
| **TSS (Brix), TSS : acid ratio** | Grapes (18 to 22), citrus (12 : 1 or 14 : 1) |
| **Specific gravity (1.01 to 1.02)** | Mango |
| **Tapka**: one or two ripe fruits fall | Mango |
| **Starch-iodine test, firmness** | Apple, pear |
| **Angles become round** | Banana |
| **Slip stage**: fruit leaves the stalk easily | Muskmelon |
| **Dull sound, dry tendril** | Watermelon |
| **Neck fall (50 to 70%)** | Onion |

**Why does starch-iodine work?** Iodine turns starch blue. As an apple ripens, starch becomes sugar. So less blue means riper fruit.

Pick in the **cool morning**, do not throw, and keep in shade.

### Two kinds of ripening

Some fruits have a sudden rise in breathing when they ripen, called the **climacteric**. The gas **ethylene** starts it.

| Climacteric: ripen **after** picking | Non-climacteric: ripen **only on the plant** |
|---|---|
| **Mango, banana, papaya, apple, guava, tomato, sapota** | **Citrus, grape, litchi, pineapple, strawberry, pomegranate** |

- So a banana is picked **green** and sent far. A grape must be picked **ripe**; it will never get sweeter.
- **Ripening chamber:** **ethylene up to 100 ppm** is allowed. **Calcium carbide is banned**: it gives acetylene, with traces of **arsenic**.
- *To slow ripening:* cold, low O₂, high CO₂, **KMnO₄** (eats ethylene) and **1-MCP** (blocks it).

### From field to cold store

| Step | What and why |
|---|---|
| **Pre-cooling** | Takes out **field heat** within hours: cold water, forced air, vacuum (leafy crops), ice. Breathing nearly **halves for each 10 °C** less |
| **Curing** | Warm, moist or dry air heals the skin: onion, potato, sweet potato |
| **Washing** | With chlorine, 100 to 150 ppm |
| **Grading, packing** | Corrugated boxes; plastic crates; one layer for soft fruit |
| **Waxing** | Thin cover; less water lost; citrus, apple |
| **Degreening** | Ethylene gives citrus an even colour |
| **Vapour heat treatment** | Kills **fruit fly** in export mango (about 47 to 48 °C, 20 to 30 min) |
| **Irradiation** | 400 Gy for mango to the USA |

**Worked example (pre-cooling load):** 1,000 kg mango must go from 35 to 13 °C in 6 hours. Its specific heat is about 0.9 kcal/kg °C.

- Heat is 1,000 × 0.9 × 22 = 19,800 kcal, or 3,300 kcal an hour.
- One **ton of refrigeration** takes out about 3,024 kcal an hour. So about **1.1 tons** are needed.

| Crop | Temperature (°C) | Humidity (%) | Life |
|---|---|---|---|
| **Apple** | −1 to 2 | 90 to 95 | 4 to 8 months |
| **Grape** | 0 to −1 | 90 to 95 | 2 months |
| **Banana (green)** | **13 to 14** | 90 | 3 weeks |
| **Mango** | **12 to 13** | 85 to 90 | 3 to 4 weeks |
| **Potato (table)** | 10 to 12 with CIPC | 90 to 95 | 5 to 6 months |
| **Onion** | 0 to 2, or 25 to 30 | **65 to 70** | 4 to 6 months |
| **Tomato (ripe)** | 7 to 10 | 90 | 1 week |

**Exam trap:** Colder is not always better. Tropical fruits get **chilling injury**: banana turns **grey-brown below 13 °C**. Potato kept at 2 to 4 °C turns **sweet**, so it is kept so only for seed.

| Storage | How it works |
|---|---|
| **Cold store** | 0 to 13 °C by crop |
| **Controlled atmosphere (CA)** | O₂ kept at 2 to 3%, CO₂ at 1 to 5%: **apple** for 8 to 10 months |
| **Modified atmosphere (MAP)** | A plastic bag in which the fruit itself changes the air |
| **Hypobaric** | Low pressure takes ethylene away |
| **Zero-energy cool chamber (IARI)** | Two brick walls with **wet sand** between. Water dries off and takes heat: **10 to 15 °C cooler**, 90% humidity, no electricity |

- **Cold chain:** pack house, reefer van, cold store, shop. One warm break in the chain undoes the whole work.
- India has about **395 lakh tonnes** of cold storage, most of it for **potato**.

<<FISH>>

"""

PRESERVE = r"""
### Keeping food for months

Germs need **water, warmth, air** and a food that is **not too sour**. Each method takes one of these away.

| Method | What it takes away |
|---|---|
| **Drying** | Water |
| **Sugar (65 to 68%), salt (15%)** | Water, by **osmosis**: jam, pickle |
| **Freezing (−18 °C)** | Warmth; water is locked as ice |
| **Canning (Nicolas Appert, 1810)** | Germs are killed by heat, and the seal keeps new ones out |
| **Pasteurising** | Kills disease germs only; so milk still needs cold |
| **Vinegar** | Makes it sour |
| **KMS, sodium benzoate** | Chemicals: KMS for **light** juices, benzoate for **coloured** ones, as KMS bleaches |
| **Fermentation** | Good germs make acid or alcohol |
| **Irradiation** | **Cobalt-60**; stops sprouting of onion and potato; logo **Radura** |

<<TRAP>>

| Scheme | Point |
|---|---|
| **PM Kisan SAMPADA Yojana (2017)** | Food parks, cold chain |
| **PMFME (2020)** | Small food units; **One District One Product** |
| **Agriculture Infrastructure Fund (2020)** | Loans for stores and pack houses; 3% less interest |

### One-liners: post-harvest

- Field heat is removed by **pre-cooling**. Onion and potato skins are healed by **curing**.
- Safe moisture for storing wheat: **12%**; for oilseeds **7 to 8%**.
- Most grain dries in the **falling-rate** period.
- Banana and mango are **climacteric**; grape and citrus are not.
- Ripening with **calcium carbide** is banned; **ethylene gas** up to 100 ppm is allowed.
- Banana should not be kept below **13 °C**. Onion store needs dry air of **65 to 70%** humidity.
- Fruit with the highest loss: **guava**; vegetable: **tomato**.
- Parboiled rice has more **thiamine (B₁)**.
- ICAR-CIPHET: **Ludhiana**.

"""

FARMSTEAD = r"""
### Planning a farmstead

A **farmstead (फार्मस्टेड)** is the group of buildings of a farm: house, cattle shed, stores, machine shed. A bad place cannot be corrected later, so choose it with care.

- **High, well-drained land**, near road, water and electricity.
- Near the **middle** of the farm, to save walking.
- Animals **downwind** of the house, so smell and flies go away from it.
- Long side of sheds **east to west** in hot plains. *Why:* the long walls then face north and south, and the hot low sun of morning and evening falls only on the short ends. In cold hills it may run north to south to get more sun.
- Dung pit and biogas plant near the shed but at least **15 m** from the well.

### Houses for cattle

| System | How | Good for |
|---|---|---|
| **Loose housing** | Cows walk free in an open yard with a part under roof | Cheap; healthy; **hot, dry India** |
| **Conventional (stanchion)** | Cows tied in rows | Heavy rain or cold; careful feeding of each cow |

| Two rows of tied cows | Good point |
|---|---|
| **Tail to tail** | **Easy to clean and milk**; cows breathe less of each other's air; most used |
| **Head to head** | **Easy to feed**; one feed passage |

| Animal | Covered (m²) | Open (m²) | Manger (cm) |
|---|---|---|---|
| **Cow** | **3.5** | **7.0** | 60 to 75 |
| **Buffalo** | 4.0 | 8.0 | 60 to 75 |
| **Bull** | 12.0 | 120.0 | 60 to 75 |
| **Young calf** | 1.0 | 2.0 | 40 to 50 |

**Worked example (shed size):** For 20 cows the roof must cover 20 × 3.5 = **70 m²** and the open yard must have 20 × 7 = **140 m²**. Manger length at 70 cm a cow is **14 m**.

[[end]]

- The floor should be hard but **not slippery**, with a slope of about 1 in 40 to the drain.

<<GAUSHALA>>

### Houses for poultry and goats

| Bird | Floor space |
|---|---|
| **Layer, deep litter** | 0.18 to 0.23 m² (2 to 2.5 sq ft) |
| **Layer, cage** | 0.045 to 0.055 m² |
| **Broiler** | 0.09 m² (1 sq ft) |

- A poultry house runs **east-west**, is not wider than about 9 m so that air can pass through, and has wire net on the long sides.
- Goats need a **dry, raised** floor, because wet feet bring foot rot.

### Building material

| Material | Mix or use |
|---|---|
| **Concrete M15** | Cement 1 : sand 2 : stone 4 |
| **M20** | 1 : 1.5 : 3; for roof and beams |
| **Curing** | Kept wet for 7 to 14 days or more, because cement hardens by **joining with water**, not by drying |
| **Steel in concrete (RCC)** | Concrete is strong when pressed; steel is strong when **pulled** |

"""

BINS = r"""
### Pressure of grain on a wall

Grain is neither a liquid nor a solid. In a tall bin it rubs on the wall, and the **wall carries part of its weight**. So pressure on the floor does **not** go on rising with depth. Water would go on rising.

| Bin | Meaning | Formula |
|---|---|---|
| **Shallow** | Grain top is wide; the line of rupture comes out at the **top** | **Rankine** |
| **Deep** | The line of rupture meets the **opposite wall** first | **Janssen** |

$$P_v = \frac{wR}{\mu K}\left(1 - e^{-\mu K h/R}\right)$$

$P_v$ is floor pressure, w grain weight per m³, R area ÷ perimeter, μ wall friction, K the ratio of side to down pressure and h depth.

- **Angle of repose:** the slope at which heaped grain comes to rest; about 25 to 30° for wheat, 35 to 40° for paddy. A hopper floor must be **steeper**, or grain will not flow out.
- **Space for one quintal:** loose straw 3.0 m³, baled straw 0.7 m³, grain about 0.13 m³.

**Worked example (godown):** One tonne of bagged wheat takes about 1.3 m³. A stack of 6 × 9 × 4.5 m is 243 m³ and holds about **187 t**.

| Fodder structure | Point |
|---|---|
| **Pit or trench silo** | Cheap; dig where the water table is low |
| **Tower silo** | Costly; least loss |
| **Hay barn** | Air must pass, or hay heats and burns |

"""

GREENHOUSE = r"""
### Greenhouse

A **greenhouse (हरितगृह)** is a frame with a clear cover, in which crops grow in the weather that we choose. Sunlight passes the cover and warms soil and plants. The heat they give out cannot pass back easily, so the inside stays warm.

- *Use:* vegetables out of season, flowers for export, healthy seedlings. Yield can be several times that of the open field.
- *In hot India the problem is the opposite:* the house gets **too hot**. So vents, shade nets and cooling matter most.

| Kind | Point |
|---|---|
| **Naturally ventilated** | Side and roof vents; warm air leaves at the top; cheapest |
| **Fan and pad** | Air is pulled through a **wet pad**; 5 to 10 °C cooler than outside; costs electricity |
| **Shade net house** | Net cuts 35 to 75% of light |
| **Low tunnel** | Small plastic tunnel over a row; early cucurbits |

- **Shapes:** **Quonset** (half round), **gable**, **saw-tooth** (hot, windless places), **ridge-and-furrow** (many joined).
- **Cover:** UV-stable polythene, **200 micron (800 gauge)**; lasts 3 to 4 years.
- **CO₂** falls in a closed house by day. Raising it to about 1,000 ppm makes C₃ crops grow faster.

"""

ONE_STRUCT = r"""
### One-liners: structures

- CAP means **cover and plinth**. Wooden crates below bags: **dunnage**.
- Pusa bin was made at **IARI**; it has **polythene** between two mud-brick walls.
- Cow: **3.5 m²** covered and **7 m²** open; buffalo **4 and 8 m²**.
- Tail-to-tail housing makes **milking and cleaning** easy.
- In hot plains the **long side** of a shed runs east-west.
- Janssen's formula is for **deep** bins; Rankine's for shallow ones.
- Greenhouse film: **200 micron**, UV-stable.

"""

UNITOPS = r"""
### What food process engineering is

A dal mill, a dairy and a jam factory look different. But each one does the same few basic jobs: clean, grind, heat, dry, mix, pack. Each such step is a **unit operation (इकाई संक्रिया)**. Learn the step once and you can use it in every plant.

| Step | Machine |
|---|---|
| **Lift grain up** | **Bucket elevator** |
| **Move grain flat** | Belt, **screw conveyor** |
| **Move by air** | Pneumatic conveyor |
| **Heat** | Heat exchanger, retort |
| **Take water out** | Dryer, evaporator |

"""

SIZE = r"""
### Size reduction

Grinding makes **more surface**. So food cooks, dries, dissolves and mixes faster. Spices give more smell, and oil comes out more easily.

| Machine | Force | Food |
|---|---|---|
| **Hammer mill** | **Impact** | Feed, spices |
| **Burr (plate) mill, chakki** | **Shear** | Atta |
| **Roller mill** | **Compression, shear** | Maida, suji, cane juice |
| **Ball mill** | Impact, rubbing | Fine powder |
| **Jaw, gyratory crusher** | Compression | Hard lumps |

- Dry, brittle food breaks by **pressing**. Fibrous food needs **cutting and hitting**.
- Grinding makes **heat**, and spices lose smell. So liquid nitrogen is used: **cryogenic grinding**.

| Law | Energy depends on | Best for |
|---|---|---|
| **Kick** | **Size ratio** (before ÷ after) | **Coarse** crushing |
| **Rittinger** | **New surface** made | **Fine** grinding |
| **Bond** | Between the two; **work index** | Middle |

$$E_{Rittinger} = K\left(\frac{1}{D_{after}} - \frac{1}{D_{before}}\right)$$

**Worked example (fine grinding costs more):** Grain of 10 mm is ground to 2 mm: E is K (0.5 - 0.1) = 0.4 K. Ground to 1 mm: E is K (1 - 0.1) = 0.9 K. Half the size needs **more than twice** the energy.

[[end]]

- **Fineness modulus** tells how coarse a flour is; a higher number is **coarser**.
- **Critical speed** of a ball mill: at this speed the balls stick to the wall and do not fall, so nothing is ground.

"""

HEAT = r"""
### Heating and concentrating

| Milk treatment | Temperature and time |
|---|---|
| **LTLT (batch) pasteurising** | 63 °C for 30 minutes |
| **HTST** | **72 °C for 15 seconds** |
| **UHT** | 135 to 150 °C for 1 to 5 seconds; keeps for months unopened |

- **Plate heat exchanger:** hot and cold liquid run on two sides of thin steel plates. The outgoing hot milk warms the incoming cold milk, so most heat is used **again**.
- **Retort:** big pressure cooker for cans, at about 121 °C.
- **Extruder:** a screw presses and heats dough, then pushes it through a hole. The sudden fall in pressure **puffs** it: snacks, pasta, soya chunks.

**Evaporator** boils off water from juice or milk to make it thick. It works under **vacuum**, so that it boils at 50 to 60 °C and the taste is not lost.

| Type | Point |
|---|---|
| **Falling film** | Thin film runs down; a few seconds; best for **heat-sensitive** food |
| **Rising film** | Steam lifts the film |
| **Forced circulation** | Pump; for thick liquid or one that makes crystals |

- **Multiple effect:** steam from the first pan heats the second. One kg of steam takes out about 1 kg water in one pan and nearly 3 kg in three pans.

**Worked example (juice):** 100 kg juice with 12% solids is made 60% thick. Solids are 12 kg. Product is 12 / 0.6 = **20 kg**. Water removed is **80 kg**.

**Paneer:** heat milk to **85 to 90 °C**, add 1 to 2% citric acid at about **70 to 75 °C**, let it curdle, press, and chill in water at 4 to 5 °C.

<<PANEER>>

### New methods without much heat

Heat kills germs but also taste, colour and vitamins. New methods kill germs and leave the food nearly fresh.

| Method | How it kills |
|---|---|
| **High pressure (300 to 600 MPa)** | Crushes the germ's cell; juice, sea food |
| **Pulsed electric field** | Short high-voltage pulses make holes in the cell |
| **Cold plasma** | Charged gas breaks the germ's surface |
| **UV light** | Harms its DNA; surface and water only |
| **Microwave, ohmic** | Heat is made **inside** the food, so it is quick and even |

<<PLASMA>>

### One-liners: food engineering

- Grain is lifted by a **bucket elevator**.
- Fine grinding follows **Rittinger's** law; coarse grinding **Kick's** law.
- Hammer mill works by **impact**.
- Dryer for paddy: **LSU**. Milk powder: **spray** dryer.
- Level at which grain neither gains nor loses water: **equilibrium moisture content**.
- Rubber-roll sheller gives **fewer broken** grains.
- HTST pasteurising: **72 °C for 15 seconds**.
- Solvent for oil: **hexane**.

"""

AFO_REPLACE = {
    "P04.T03.S03": LOSS + CLEAN + DRY + STORE + MILL + fill(FRUIT, FISH=1) + fill(PRESERVE, TRAP=2),
    "U09.T02.S03": fill(FARMSTEAD, GAUSHALA=1) + STORE + BINS + GREENHOUSE + ONE_STRUCT,
    "U09.T02.S04": UNITOPS + CLEAN + DRY + SIZE + MILL + fill(HEAT, PANEER=1, PLASMA=2),
}
AFO_APPEND = {}
