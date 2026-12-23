"""More book material for the short lessons of U09 (engineering) and P04 topics 3 to 5.

Each entry goes in before the lesson's one-liners; text after "%%" joins the one-liners.
"""

AFO_MORE = {
("U09.T00.S01",): r"""
### Petrol and diesel engine

| Point | **Petrol (spark ignition)** | **Diesel (compression ignition)** |
|---|---|---|
| Cycle | **Otto** | **Diesel** |
| Fuel goes in through | **Carburettor** and spark plug | **Injector** |
| Taken in on suction stroke | Air and fuel | **Air only** |
| Compression ratio | **5:1 to 8:1** | **14:1 to 22:1** |
| Fires by | Spark | Heat of pressed air (about 500 to 700 °C) |
| Thermal efficiency | 25 to 32% | **32 to 38%** |
| Fuel use (g per bhp-hour) | About 270 | **About 200** |

| Stroke | Power stroke |
|---|---|
| **Four-stroke** | One in **two** turns of the crankshaft (720°) |
| **Two-stroke** | One in **one** turn (360°) |

- Four strokes in order: **suction, compression, power, exhaust**.
- Firing order of a four-cylinder engine: **1-3-4-2** or 1-2-4-3.

### Field formulas

$$\text{Theoretical field capacity (ha/h)} = \frac{W \times S}{10}$$

$$\text{Effective field capacity} = \frac{W \times S}{10} \times \frac{\text{efficiency \%}}{100}$$

$$\text{Drawbar hp} = \frac{\text{pull (kg)} \times \text{speed (m/s)}}{75}$$

W is width in metres and S is speed in km/h.

**Worked example (field capacity):** width 2 m, speed 4 km/h, efficiency 80%. Capacity = 2 × 4 ÷ 10 × 0.80 = **0.64 ha/h**.

### Spray volume

| Kind | Litres per ha |
|---|---|
| **High volume** | **More than 400** |
| **Low volume** | 5 to 400 |
| **Ultra-low volume** | **Below 5** |

| Nozzle | Use |
|---|---|
| **Flat fan** | **Herbicide** |
| **Hollow cone** | **Insecticide, fungicide** |
| **Flood jet** | Herbicide on bare soil |

### Quick table of energy and water

| Item | Value |
|---|---|
| **Biogas** | 55 to 65% methane |
| **KVIC plant** | Floating steel drum |
| **Deenbandhu** | Fixed dome, cheapest |
| **Bernoulli, Venturi** | Flow in pipes |
| **Centrifugal pump** | Best suction lift **up to 6 m** |
| **Water horsepower** | Q (L/s) × H (m) ÷ 75 |
%%
- Diesel engine has a compression ratio of **14 to 22:1**.
- Herbicide is sprayed with a **flat fan** or flood jet nozzle.
- Field capacity = **W × S ÷ 10**.
- A two-stroke engine gives power in **every** turn.
""",

("U09.T01.S02",): r"""
### Ploughs

| Plough | Use |
|---|---|
| **Desi (country)** | Opens a **V-shaped** furrow; does not turn soil |
| **Mouldboard** | **Cuts, lifts, turns** soil; buries weeds and stubble |
| **Disc** | **Hard, dry, stony, sticky** soil |
| **Chisel, subsoiler** | Breaks **hard pan**; 45 to 60 cm or more |
| **Rotavator** | Ploughs and harrows in one pass; run by PTO |
| **Turn-wrest (reversible)** | Hill slopes |

- **Suction** makes a plough go in: **vertical** 3 to 5 mm, **horizontal** about 5 mm.
- **Throat clearance** lets trash pass. **Line of pull** joins the centre of resistance to the hitch.

$$\text{Draft (kg)} = \text{unit draft (kg/cm}^2) \times \text{width} \times \text{depth}$$

**Worked example (draft):** width 30 cm, depth 15 cm, unit draft 0.5 kg/cm². Draft = 30 × 15 × 0.5 = **225 kg**. At 1 m/s, power = 225 ÷ 75 = **3 hp**.

### Seed drill and planter

| Part | Work |
|---|---|
| **Hopper** | Holds seed, fertiliser |
| **Metering** | **Fluted roller** (wheat), cup feed, **inclined plate** (groundnut, maize), **pneumatic** (single seed) |
| **Furrow opener** | **Hoe, shoe, disc, inverted T (zero till)** |
| **Ground wheel** | Turns the metering |
| **Covering** | Chain, press wheel |

- **Drill** drops a **stream** of seed. **Planter** drops **one seed or hill** at a fixed gap.
- **Calibration** sets the seed rate before going to the field.

$$\text{Seed (kg/ha)} = \frac{\text{seed dropped in N turns (kg)} \times 10000}{\pi D N W}$$

D is wheel diameter and W is drill width, both in metres.

### Harvesting and threshing

| Machine | Point |
|---|---|
| **Sickle** | About 100 to 170 man-hours/ha |
| **Reaper** | Cuts and lays; **0.2 to 0.4 ha/h** |
| **Reaper binder** | Cuts and ties |
| **Combine** | **Cuts, threshes, cleans**; about 0.6 to 1.5 ha/h; Super SMS spreads straw |
| **Thresher** | Kinds: **drummy, spike-tooth, raspbar, syndicator** |

| Crop | Cylinder speed (m/s) |
|---|---|
| **Wheat** | 22 to 30 |
| Paddy | 15 to 25 |
| Gram, pea | 8 to 15 |

- Parts of a thresher: **feeding chute, cylinder, concave, blower, sieve**. Too fast a cylinder **breaks grain**; too slow leaves grain in the ear.
- **Dangerous Machines (Regulation) Act, 1983** is for thresher safety.

### Power on farms

| Source | hp |
|---|---|
| **Man** | 0.1 |
| **Woman** | 0.08 |
| **Pair of bullocks** | 1.0 |
| **Power tiller** | 8 to 12 |
| **Tractor** | 20 to 60 or more |

- Farm power in India: about **2.5 to 2.8 kW/ha** (2018 to 2022 figures); the aim is **4 kW/ha by 2030**.
- **Sub-Mission on Agricultural Mechanization (SMAM): 2014-15**, with **custom hiring centres**. Testing centres: **Budni, Hisar, Garladinne, Biswanath Chariali**. **ICAR-CIAE: Bhopal**.

[[fig]]
%%
- Disc angle is **42 to 45°**; tilt angle **15 to 25°**.
- Metering of groundnut and maize: **inclined plate**.
- Combine **cuts, threshes and cleans**.
- Hard pan is broken by a **subsoiler or chisel plough**.
- ICAR-CIAE is at **Bhopal**.
""",

("U09.T01.S03",): r"""
### Conservation tillage

| Kind | Meaning |
|---|---|
| **Zero (no) tillage** | Only a slit is opened for seed |
| **Minimum tillage** | Fewest passes |
| **Strip tillage** | Only the seed row is worked |
| **Mulch (stubble) tillage** | At least **30%** of the soil stays covered |

- **Zero-till wheat** can be sown **10 to 15 days earlier**, saves about ₹2,000 to 3,000/ha of diesel and labour, and has less *Phalaris*.

| Machine | Work |
|---|---|
| **Zero-till drill** | Wheat after rice, inverted-T opener |
| **Happy Seeder** | Sows in standing straw |
| **Super Seeder** | Mixes straw and sows |
| **FIRB planter** | Raised beds; saves 25 to 30% water |
| **Laser leveller** | Even land |
| **Rice transplanter** | 14 to 20 day **mat nursery**; 1 to 2 ha a day |
| **Drum seeder** | Sprouted rice on wet soil |
| **Cotton picker, cane harvester, potato digger** | Harvest |

### SRI (System of Rice Intensification)

| Point | SRI | Usual |
|---|---|---|
| Seedling age | **8 to 14 days** | 21 to 25 days |
| Plants per hill | **1** | 2 to 3 |
| Spacing | **25 × 25 cm** | 20 × 10 or 15 cm |
| Seed | **5 to 8 kg/ha** | 30 to 50 kg/ha |
| Water | Wet and dry in turn | Standing |
| Weeding | **Cono weeder**, 3 to 4 times | By hand |

### Automation

| Step | Example |
|---|---|
| **Sense** | Soil moisture, leaf colour, camera |
| **Think** | Controller, AI |
| **Act** | Valve, pump, spray, robot arm |
| **Check** | Feedback |

| Level | Who controls |
|---|---|
| **Hand tool** | Man gives power and control |
| **Mechanised** | Machine gives power |
| **Automatic** | Machine controls after setting |
| **Robot** | Machine sees, moves and decides |

- **IoT drip**: sensor, SIM and valve water by need. **Auto-steer** tractors follow GPS.
- **Kisan drone** help (SMAM): **50%** up to ₹5 lakh for small, SC, ST, women and north-east farmers; 40% up to ₹4 lakh for others. Rule book: **Drone Rules, 2021**.

[[fig]]
%%
- SRI uses **8 to 14 day** seedlings, **one** per hill at **25 × 25 cm**.
- Mulch tillage keeps at least **30%** cover.
- Mat nursery is for the **rice transplanter**.
- Opener of a zero-till drill: **inverted T**.
""",

("U09.T02.S01",): r"""
### Kinds of soil erosion by water

| Kind | Sign |
|---|---|
| **Splash** | Raindrop throws soil up to 60 cm high |
| **Sheet** | Thin, even layer goes; hard to see; most harmful |
| **Rill** | Small channels; gone after ploughing |
| **Gully** | Deep cuts; not removed by ploughing |
| **Ravine** | Net of deep gullies; **Chambal, Yamuna** |
| **Stream bank, landslide** | River side, hills |

| Gully class | Depth (m) |
|---|---|
| **G1 small** | Up to **3** |
| **G2 medium** | 3 to 9 |
| **G3, G4 deep** | More than 9 |

### Run-off

$$Q_p = \frac{C\,I\,A}{360}$$

**Worked example (peak flow):** C = 0.25, I = 80 mm/h, A = 40 ha. Q = 0.25 × 80 × 40 ÷ 360 = **2.22 m³/s**.

- **Time of concentration** is the time water takes to come from the farthest point to the outlet. **Kirpich's formula** gives it.

$$S = \frac{25400}{CN} - 254 \qquad Q = \frac{(P - 0.2S)^2}{P + 0.8S}$$

This is the **SCS curve number** method for run-off **depth**. CN is up to 100.

**Worked example (curve number):** CN 80, rain 100 mm. S = 317.5 − 254 = 63.5 mm. Q = (100 − 12.7)² ÷ (100 + 50.8) = 7,621 ÷ 150.8 = **50.5 mm**.

### Which structure where

| Problem | Structure |
|---|---|
| Gentle slope, low rain | **Contour bund** |
| Gentle slope, high rain | **Graded bund** and waterway |
| Hill slope 16 to 33% | **Bench terrace** |
| Small gully | **Temporary check dams**: brushwood, loose rock, **gabion** |
| Big gully | **Permanent: drop spillway (up to 3 m fall), chute (3 to 6 m), drop inlet** |
| Stream | **Nala bund, percolation tank** |
| Hill foot | **Diversion drain** |

- Distance between check dams = height of dam ÷ (slope of bed − slope wanted).
- **Factor of safety** for a check dam covers **overturning, sliding and scour**. Key it 30 to 60 cm into the bank.
- **Grassed waterway** has a **parabolic** shape; safe speed is **1.5 to 1.8 m/s** with good grass.
- **Vetiver (khus)** is the best grass for live barriers.

[[fig]]

### Surveying

| Tool | Use |
|---|---|
| **Chain: Gunter's (66 ft, 100 links)**, engineer's (100 ft), metric (20, 30 m) | Length |
| **Cross staff** | Right angles |
| **Prismatic compass** | Bearing |
| **Dumpy level** | Height difference |
| **Plane table** | Map made in the field |
| **Theodolite, total station** | Angles, all in one |

- **Contour** joins points of equal height. **Close lines show a steep slope**; wide lines show flat land. **Contour lines never cross**, except at an overhanging cliff.

### Wind erosion

| Movement | Size (mm) | Share |
|---|---|---|
| **Saltation** (jumping) | 0.05 or 0.1 to 0.5 | **50 to 75%** |
| **Suspension** | Below 0.1 | 3 to 40% |
| **Surface creep** | 0.5 to 1.0 or more | 5 to 25% |

- Cure: **shelterbelt, strip crop, stubble mulch, sand dune planting**.
%%
- Chambal is known for **ravines**.
- Run-off **depth** by the **curve number** method; **peak** by the rational formula.
- Best shape for a grassed waterway: **parabolic**.
- Largest part of wind erosion is **saltation**.
- Close contour lines show a **steep** slope.
""",

("U09.T02.S03",): r"""
### Planning a farmstead

- Choose **high, well-drained land**, near the road, water and power, and downwind of the home for animals.
- Long side of a cattle shed runs **east to west** in hot plains, so less sun comes in. In cold areas it may run north to south.

### Space for animals (BIS)

| Animal | Covered (m²) | Open (m²) | Manger (cm) |
|---|---|---|---|
| **Cow** | **3.5** | **7.0** | 60 to 75 |
| **Buffalo** | 4.0 | 8.0 | 60 to 75 |
| **Bull** | 12.0 | 120.0 | 60 to 75 |
| **Young calf** | 1.0 | 2.0 | 40 to 50 |

| System | Point |
|---|---|
| **Loose housing** | Cheap; cows walk free; best for hot, dry India |
| **Conventional (stanchion)** | Cows tied; **tail to tail** (easy to clean and milk) or **head to head** (easy to feed) |

| Bird | Floor space |
|---|---|
| **Layer, deep litter** | 0.18 to 0.23 m² (2 to 2.5 sq ft) |
| **Layer, cage** | 0.045 to 0.055 m² |
| **Broiler** | 0.09 m² (1 sq ft) |

### Stacks, bins and wall pressure

- **Safe moisture:** cereals **12%**, pulses 9 to 10%, oilseeds **7 to 8%**.
- Leave **60 to 75 cm** between stack and wall, and 1.5 m below the roof.
- Volume per quintal: loose straw **3.0 m³**, baled straw 0.7 m³, grain about 0.13 m³.

**Worked example (godown):** one tonne of bagged wheat takes about 1.3 m³. A stack of 6 × 9 × 4.5 m = 243 m³ holds about **187 t**.

$$\text{Janssen: } P_v = \frac{wR}{\mu K}\left(1 - e^{-\mu K h/R}\right)$$

- In a **deep** bin the floor pressure stops rising with depth, as walls carry part of the load. **Rankine's formula** is for **shallow** bins.

### Greenhouse

| Kind | Shape or cover |
|---|---|
| **Naturally ventilated** | Side and roof vents; cheapest |
| **Fan and pad** | Cools 5 to 10 °C below outside |
| **Shapes** | **Quonset, gable, saw-tooth, ridge-and-furrow** |
| **Cover** | UV-stable polythene, **200 micron (800 gauge)**, lasts 3 to 4 years |

[[fig]]
%%
- Cow: **3.5 m²** covered and **7 m²** open; buffalo **4 and 8 m²**.
- Tail-to-tail housing makes **milking and cleaning** easy.
- Pusa bin has **polythene** between two mud-brick walls.
- Janssen's formula is for **deep** bins; Rankine's for shallow ones.
""",

("U09.T02.S04",): r"""
**Unit operation** means one basic step that is the same in many food plants: cleaning, grinding, drying, heating, mixing, packing.

### Size reduction

| Machine | Force | Food |
|---|---|---|
| **Hammer mill** | **Impact** | Feed, spices |
| **Burr (plate) mill, chakki** | **Shear** | Atta |
| **Roller mill** | **Compression, shear** | Maida, suji |
| **Ball mill** | Impact, rubbing | Fine powder |

- **Fineness modulus** tells how coarse a flour is; the higher it is, the coarser the flour.

### Drying

$$\text{Wet basis (\%)} = \frac{W_w}{W_w + W_d} \times 100 \qquad \text{Dry basis (\%)} = \frac{W_w}{W_d} \times 100$$

**Worked example (drying):** 1,000 kg paddy at 20% moisture is dried to 14%. Dry matter = 800 kg. New weight = 800 ÷ 0.86 = **930 kg**. Water removed = **70 kg**.

| Dryer | Use |
|---|---|
| **Sun** | Cheap; dust, rain |
| **Tray, cabinet** | Fruits, vegetables |
| **LSU (Louisiana State University)** | **Paddy**; continuous |
| **Drum** | Flakes, baby food |
| **Spray** | **Milk powder**, coffee |
| **Fluidised bed** | Peas, grain |
| **Freeze (lyophilisation)** | Best quality; costly |

- Drying air for seed should stay below **43 °C**; for milling grain below about 60 °C.

### Milling of rice

| Step | Machine | Result |
|---|---|---|
| **Cleaning** | Sieve, aspirator | |
| **Dehusking** | **Rubber-roll sheller** | **Brown rice** 78 to 80% |
| **Whitening** | Cone or friction polisher | **Rice 66 to 70%**, bran 7 to 8% |
| **Grading** | Trieur | Head rice, brokens |

- **Parboiling** (soak, steam, dry) gives less breakage and more **thiamine**; it moves B vitamins into the grain. Hot soaking at **70 °C for 3 hours** is the **CFTRI** method.

### Heat and new methods

| Method | Point |
|---|---|
| **Plate heat exchanger** | Milk pasteurising |
| **Retort** | Canning |
| **Extrusion** | Puffed snacks, pasta, soya chunks |
| **Microwave, ohmic** | Heat made inside the food |
| **High pressure (300 to 600 MPa)** | Kills germs without heat |
| **Pulsed electric field, cold plasma, UV** | No heat |

- **Paneer:** heat milk to **85 to 90 °C**, add 1 to 2% citric acid at about **70 to 75 °C**, press, chill in water at 4 to 5 °C.

[[fig]]
%%
- Fine grinding follows **Rittinger's** law; coarse grinding **Kick's** law.
- Dryer for paddy: **LSU**.
- Milk powder is made by **spray** drying.
- Parboiled rice has more **thiamine (B₁)**.
- Hammer mill works by **impact**.
""",

("U09.T02.S05",): r"""
### Kinds of energy

| Kind | Examples |
|---|---|
| **Renewable** | Sun, wind, water, biomass, tides, earth heat |
| **Non-renewable** | Coal, oil, gas, uranium |
| **Direct farm energy** | Labour, bullock, diesel, power |
| **Indirect farm energy** | Seed, fertiliser, pesticide, machines |

### Solar

- Solar constant is about **1,361 W/m²**. **Pyranometer** measures total radiation and **pyrheliometer** measures direct beam.

[[fig]]

### Wind

$$P = \tfrac{1}{2}\rho A V^3$$

- Power rises with the **cube** of speed: **twice the speed gives eight times the power**.
- Highest share that can be taken is **59.3% (Betz limit)**.
- Cut-in speed is about 3 m/s. **Tamil Nadu and Gujarat** lead.

[[fig]]

### Biogas

| Step | Microbes |
|---|---|
| **Hydrolysis** | Break big molecules |
| **Acid forming** | Acetic acid, H₂ |
| **Methane forming** | *Methanobacterium*, *Methanosarcina* |

| Point | **KVIC (floating drum)** | **Janata, Deenbandhu (fixed dome)** |
|---|---|---|
| By | **J. J. Patel (1951)**, KVIC 1961 | Gobar Gas station, 1978; **AFPRO, 1984** |
| Gas pressure | **Even** | Changes |
| Cost | High; drum rusts | **Low** |
| Life | Drum about 10 years | 20 years or more |

- **1 m³ of biogas** equals about **0.6 L kerosene**, 0.43 kg LPG or 3.5 kg wood.

**Worked example (biogas):** a family of 5 needs 5 × 0.24 = 1.2 m³ a day. Dung = 1.2 ÷ 0.04 = **30 kg**, from about **3 cattle**.

### Biomass and liquid fuel

- Gasifiers: **updraft, downdraft (least tar), crossdraft**.

| Fuel | From |
|---|---|
| **First generation ethanol** | Cane, maize |
| **Second generation** | **Straw, bagasse**; Panipat plant (2022) |
| **Third generation** | **Algae** |
| **Biodiesel** | **Jatropha, karanj, used oil**, by **transesterification** with methanol; glycerol is left |

- **National Policy on Biofuels: 2018** (changed 2022). **Global Biofuels Alliance: 9 September 2023, New Delhi.**

[[fig]]

### Schemes

- At 31 December 2025, PM-KUSUM had more than **9.75 lakh** stand-alone solar pumps.
%%
- Wind power depends on the **cube** of wind speed; Betz limit is **59.3%**.
- Best C:N ratio for biogas: **25 to 30:1**.
- Gas made with **little air** is producer gas.
- Biodiesel is made by **transesterification**.
- International Solar Alliance is at **Gurugram**.
""",

("P04.T03.S02",): r"""
### Kinds of ergonomics

| Kind | Looks at |
|---|---|
| **Physical** | Posture, force, repeat work |
| **Cognitive** | Attention, reading of dials |
| **Organisational** | Work hours, teams |

### Figures to know

| Item | Value |
|---|---|
| Heart rate limit for 8 hours | **About 110 beats a minute** |
| Best load for a woman to carry | **Up to 15 to 20 kg** (about 40% of body weight at most) |
| Load for a man | Up to 40 to 50 kg |
| Best height for hand work | **5 to 10 cm below the elbow** |
| Good heat | 20 to 25 °C |
| Vibration limit | 2.5 m/s² for 8 hours |

- **Percentile:** design **doors and space for the 95th percentile** (big people) and **reach for the 5th percentile** (small people).

$$\text{Rest (minutes)} = T \times \frac{E - S}{E - 1.5}$$

This is **Murrell's formula**: E is energy used, S is the limit (about 4 to 5 kcal/min), 1.5 is energy at rest.

### Hard work of farm women

| Work | Trouble |
|---|---|
| **Transplanting rice** | Bending for hours, wet feet |
| **Weeding** | Squatting; knee and back pain |
| **Carrying dung, water, fodder** | Neck, spine |
| **Threshing by beating** | Shoulder pain, dust |
| **Milking** | Finger pain; use **full-hand** milking |

### What a good tool does

| Tool | Gain |
|---|---|
| **Four-row paddy drum seeder** | Many times faster than transplanting |
| **Twin wheel hoe** | About 3 times faster; standing posture |
| **Improved serrated sickle** | About 15 to 20% less effort |
| **Maize sheller** | No cut fingers; 2 to 3 times faster |
| **Head load manager** | Load shifts to shoulders |
| **Coconut climber, fruit plucker** | Safe harvest |

- Steps to make a tool: **watch the work, measure the body, make a model, test with women, correct, train**.
- About **63 to 80%** of working rural women are in farming. **Female share of farm holdings** is about 14%.
- **Mahila Kisan Sashaktikaran Pariyojana (2011)**; at least **30%** of many scheme funds go to women. SMAM gives **50%** help on tools to women.
%%
- Reach is designed for the **5th percentile**; space for the **95th**.
- Rest pause formula: **Murrell**.
- Working height is a little **below the elbow**.
- Safe heart rate for a full day is near **110 beats a minute**.
""",

("P04.T03.S03",): r"""
### Losses after harvest (NABCONS study, 2022)

| Produce | Loss (%) |
|---|---|
| **Cereals** | 3.9 to 5.9 |
| **Pulses** | 5.7 to 6.7 |
| **Oilseeds** | 2.9 to 7.5 |
| **Fruits** | **6.0 to 15.1** (guava the most) |
| **Vegetables** | 4.9 to 11.6 (tomato the most) |
| Milk | 0.9 |

### Signs of ripeness

| Sign | Crop |
|---|---|
| **TSS (Brix), TSS : acid ratio** | Grapes (18 to 22), citrus (12:1 or 14:1) |
| **Specific gravity (1.01 to 1.02)** | Mango |
| **Tapka** (one or two ripe fruits fall) | Mango |
| **Starch-iodine test, firmness** | Apple, pear |
| **Angles become round** | Banana |
| **Slip stage** | Muskmelon |
| **Dull sound, dry tendril** | Watermelon |
| **Neck fall (50 to 70%)** | Onion |

### Storage of fruits and vegetables

| Crop | Temperature (°C) | RH (%) | Life |
|---|---|---|---|
| **Apple** | −1 to 2 | 90 to 95 | 4 to 8 months |
| **Grape** | 0 to −1 | 90 to 95 | 2 months |
| **Banana (green)** | **13 to 14** | 90 | 3 weeks |
| **Mango** | **12 to 13** | 85 to 90 | 3 to 4 weeks |
| **Potato (table)** | 10 to 12 with CIPC | 90 to 95 | 5 to 6 months |
| **Onion** | 0 to 2, or 25 to 30 | **65 to 70** | 4 to 6 months |
| **Tomato (ripe)** | 7 to 10 | 90 | 1 week |

- **Chilling injury** hits tropical fruits: banana turns **grey-brown below 13 °C**.

### Ripening

| Item | Detail |
|---|---|
| **Ripening gas** | **Ethylene, up to 100 ppm** (allowed); **calcium carbide is banned** (gives acetylene, arsenic) |
| **To slow it** | KMnO₄, **1-MCP**, low O₂, high CO₂, cold |
| **Edible wax** | Citrus, apple |

| Climacteric (ripen after picking) | Non-climacteric |
|---|---|
| **Mango, banana, papaya, apple, guava, tomato, sapota** | **Citrus, grape, litchi, pineapple, strawberry, pomegranate** |

[[fig]]

### Food-saving methods

| Method | Principle |
|---|---|
| **Drying** | Less water |
| **Canning (Appert, 1810)** | Heat and seal |
| **Freezing (−18 °C)** | Water locked |
| **Sugar (65 to 68%), salt (15%)** | Osmosis |
| **Vinegar, KMS, benzoate** | Acid, chemical |
| **Irradiation** | **Cobalt-60**; stops sprouting of onion and potato; logo **Radura** |

- **Zero-energy cool chamber (IARI)**: double brick wall with wet sand; 10 to 15 °C cooler; 90% humidity.
- **Cold chain:** pack house → reefer van → cold store → shop. India has about **395 lakh tonnes** of cold storage, most of it for **potato**.
- **PM Kisan SAMPADA Yojana (2017)** and **PMFME (2020)** support food units.

[[fig]]
%%
- Ripening with **calcium carbide** is banned; **ethylene gas** up to 100 ppm is allowed.
- Banana should not be kept below **13 °C**.
- Fruit with the highest post-harvest loss: **guava**.
- Sprouting of onion is stopped by **gamma rays (cobalt-60)**.
- Onion store needs a dry air of **65 to 70%** humidity.
""",

("P04.T03.S04",): r"""
### Older and newer media

| Medium | Fact |
|---|---|
| **Farm radio** | Rural programmes since **1935–36**; **Radio Rural Forum: Pune, 1956**; Farm and Home units 1966 |
| **Television** | **Krishi Darshan: 26 January 1967**, 80 villages near Delhi |
| **SITE** | **1975-76**, satellite TV to **2,400 villages** in six states |
| **Community radio** | First at Anna University, 2004 |
| **Kisan Call Centre** | **21 January 2004**; 22 languages; 17 centres |
| **Village knowledge centre** | MSSRF, Puducherry, 1998 |
| **Common Service Centre** | 2006 |
| **Digital Green** | Farmer-made videos |

### Services by type

| Need | Service |
|---|---|
| **Weather** | **Meghdoot, Mausam, Damini** (lightning) apps |
| **Price** | AGMARKNET, e-NAM |
| **Pest** | **NPSS (National Pest Surveillance System, 2024)**, Plantix |
| **Soil** | Soil Health Card portal |
| **Seed** | **SATHI** portal |
| **Insurance** | PMFBY app, YES-TECH, WINDS |
| **Machines** | FARMS app |
| **Land** | **Bhulekh, SVAMITVA** (drone maps of village homes) |
| **Advice** | **Kisan Sarathi**, mKisan SMS |
| **Studies** | **AgriDIKSHA, e-Krishi Shiksha, Krishikosh, CeRA (J-Gate)** |

### Digital Agriculture Mission (2 September 2024, ₹2,817 crore)

| Part | Work |
|---|---|
| **AgriStack** | **Farmer ID**, village maps, **crop sown registry** |
| **Krishi Decision Support System** | Weather, soil, satellite data in one place |
| **Soil profile maps** | 1:10,000 scale for 142 million ha |
| **Digital Crop Survey** | Phone survey of each plot |

### Words

| Word | Meaning |
|---|---|
| **e-Extension, cyber extension** | Teaching through the net |
| **Artificial intelligence** | Machine learns and decides |
| **Decision support system** | Gives options, for example **DSSAT** crop model |
| **Remote sensing** | Study without touching |
| **Bandwidth** | Speed of data |
| **Digital divide** | Gap between those with and without access |

- Good message chain: **checked fact → own language → right medium → understood → action → feedback**.
- Weak points: small screens, no power, low reading skill, fake news, data safety (**DPDP Act, 2023**).
%%
- Krishi Darshan began on **26 January 1967**.
- SITE reached **2,400** villages in **1975-76**.
- Radio Rural Forum began at **Pune, 1956**.
- Digital Agriculture Mission: **2 September 2024**.
- Lightning warning app: **Damini**.
""",

("P04.T04.S01",): r"""
### Structure of ICAR

| Fact | Detail |
|---|---|
| Set up | **16 July 1929**, as Imperial Council of Agricultural Research |
| Advised by | **Royal Commission on Agriculture (1926–28)**, Lord Linlithgow |
| Law | Society under the Act of **1860** |
| Under | **DARE** (1973), Ministry of Agriculture |
| Head office | **Krishi Bhavan, New Delhi** |
| Institutes | About **113**, with four deemed universities |
| Farm universities | About **63 state**, 3 central farm universities, 4 deemed |

| Central agricultural university | Place |
|---|---|
| **CAU** | **Imphal** (1993) |
| **Dr Rajendra Prasad CAU** | **Pusa, Bihar** (2016) |
| **Rani Lakshmi Bai CAU** | **Jhansi** (2014) |

### Kinds of ICAR body

| Kind | Work |
|---|---|
| **Institute** | One subject or crop |
| **National Research Centre** | Deep work on one crop or animal |
| **Bureau** | **Gene resources and soil**: NBPGR, NBAGR (Karnal), NBFGR (Lucknow), NBAIM (Mau), NBAIR (Bengaluru), NBSS&LUP (Nagpur) |
| **Directorate** | Crop programmes |
| **AICRP** | All India work in many places; **first: maize, 1957** |

### Land-grant idea

| Point | Detail |
|---|---|
| USA | **Morrill Act, 1862**; Hatch Act 1887 (stations); **Smith-Lever Act, 1914** (extension) |
| India | **Teaching, research, extension** in one university |
| First | **Pantnagar (UP Agricultural University), 17 November 1960** |
| Next | Odisha, Punjab (Ludhiana), Rajasthan in 1962 |

### NAARM

- **Hyderabad, 1 September 1976**. Trains new scientists in the **FOCARS** course and leaders in management. It also runs an agri-business diploma and the start-up centre **a-IDEA**.

### More dates

| Year | Event |
|---|---|
| **1905** | Imperial institute at **Pusa, Bihar**, with money from **Henry Phipps** |
| **1936** | Moved to **New Delhi** after the earthquake of **1934** |
| **1958** | IARI becomes a deemed university |
| **1966** | ICAR made new; **B. P. Pal** the first Director-General |
| **1975** | Agricultural Research Service |

- First Indian Vice-President of ICAR: **Sir T. Vijayaraghavacharya**. **M. S. Swaminathan** was Director-General **1972–79**.
- Awards: **Rafi Ahmed Kidwai**, Jawaharlal Nehru (thesis), Lal Bahadur Shastri (young scientist), **Norman Borlaug**, Jagjivan Ram (farmer).
%%
- First AICRP: **maize, 1957**.
- First Director-General of ICAR: **B. P. Pal**.
- Pusa institute began with the gift of **Henry Phipps**.
- Farm university idea comes from the **land-grant** colleges of the USA.
- Central Agricultural Universities: **Imphal, Pusa, Jhansi**.
""",

("P04.T04.S02",): r"""
**Indigenous technical knowledge (ITK, देशज ज्ञान)** is knowledge that people of a place have built from their own trial and seeing, and passed on **by word and work**.

### Practices by subject

| Subject | Practice | Why it works |
|---|---|---|
| **Soil** | Tank silt on fields; sheep penning | Adds clay and nutrients |
| **Soil test** | Taste, smell, colour, earthworms | Shows salt and life |
| **Seed** | Salt-water float for paddy | Light seed floats |
| **Seed store** | Mix with **neem, ash, red soil** | Insects dry up |
| **Pest** | **Smoke**, light traps, yellow plates | Attract or drive |
| **Rat** | Bamboo traps, owl perches | |
| **Weather** | Ants, clouds, wind, flowering of *Cassia fistula* (rain in about 45 days) | Signs of season |
| **Cattle** | Turmeric for wounds; **ajwain, hing** for bloat | Kills germs, frees gas |
| **Fish** | *Diospyros* and *Barringtonia* to catch fish | Stun fish |
| **Water** | Johad, eri, ahar-pyne, zabo | Store rain |
| **Milk** | Neem twig; earthen pots | Keeps cool |

### Old farm books

- These were put into English by the **Asian Agri-History Foundation (Y. L. Nene)**.

### Saving and testing ITK

1. Ask the people and write it down **with their name and consent**.
2. Find why it works.
3. Test with farmers beside the usual practice.
4. Mix it with science or improve it.
5. Share it and **share the gain**.

- ICAR's **Mission Mode Project on ITK (NATP, 2000)** collected more than **4,000** practices.

| Case | Result |
|---|---|
| **Turmeric (USA patent, 1995)** | **Cancelled in 1997**; CSIR fought |
| **Neem (W. R. Grace, Europe)** | Cancelled in **2000**, final in 2005 |
| **Basmati (RiceTec, 1997)** | Main claims cut |
| **Jeevani, Kani tribe** | First **benefit-sharing** in India (*Trichopus zeylanicus*) |
%%
- Turmeric patent was cancelled in **1997**.
- Kunapajala is described in **Vrikshayurveda** of **Surapala**.
- Benefit sharing with the **Kani** tribe is for the drug **Jeevani**.
- Farm superintendent in the Arthashastra: **Sitadhyaksha**.
""",

("P04.T04.S04",): r"""
**Human resource development (मानव संसाधन विकास)** means building the **knowledge, skill and will** of people so that they and the institute both grow. **Leonard Nadler (1969)** first used the term; **T. V. Rao and Udai Pareek** built it in India.

### Parts of HRD

| Part | Work |
|---|---|
| **Manpower planning** | How many, with what skill |
| **Recruitment** | NET, ARS, CAT exams |
| **Training** | New, refresher, abroad |
| **Performance appraisal** | Yearly report; **SPARROW** online |
| **Promotion** | Career Advancement Scheme |
| **Rewards** | Awards, incentives |

### Education ladder

| Level | Points |
|---|---|
| **UG** | 4 years; **CUET (ICAR)** seats; RAWE and Agro-Industrial attachment |
| **PG** | **ICAR AIEEA (PG)** |
| **PhD** | **AICE-JRF/SRF** |
| **Teaching** | **NET** |
| **Scientist** | **ARS** (three stages: prelims, mains, interview) |
| **National Professor, Emeritus Scientist** | Senior experts |

- India needs more farm graduates; **ICAR's review (NAHEP, NAARM)** studies the gap.

### Functions of management

| By | List |
|---|---|
| **Henri Fayol** | Planning, organising, commanding, co-ordinating, controlling |
| **Gulick** | **POSDCORB** |

| Idea | By |
|---|---|
| **Management by objectives** | **Peter Drucker (1954)** |
| **Hawthorne studies, human relations** | **Elton Mayo (1924–32)** |
| **Bureaucracy** | **Max Weber** |
| **Theory Z** | William Ouchi |
| **Managerial grid** | Blake and Mouton |
| **ERG** | Alderfer |
| **Need for achievement, affiliation, power** | **McClelland** |
| **Situational leadership** | Hersey and Blanchard |

### Maslow's five needs, low to high

**Body → safety → love and belonging → esteem → self-actualisation.**

| Herzberg | Factors |
|---|---|
| **Hygiene** (lack makes people unhappy) | Pay, rules, boss, work place |
| **Motivators** (make people work) | Achievement, praise, the work itself, growth |

| McGregor | View of the worker |
|---|---|
| **Theory X** | Lazy, needs orders |
| **Theory Y** | Likes work, takes duty |

### Helping scientists grow

- **Priority setting, monitoring and evaluation (PME) cells**; **RFD** and work plans; study leave; national and international fellowships (**Netaji Subhas ICAR fellowship**).
- Problems: vacant posts, few women, old laboratories, weak link with industry, skill gap in AI and genomics.
%%
- Management by objectives: **Peter Drucker**.
- Hawthorne studies: **Elton Mayo**.
- Pay is a **hygiene** factor in Herzberg's theory.
- Top need in Maslow's list: **self-actualisation**.
- Theory X says workers are **lazy**.
""",

("P04.T04.S06",): r"""
### How the policy came

| Year | Policy or committee |
|---|---|
| **1948-49** | **Radhakrishnan** (university) |
| **1952-53** | **Mudaliar** (secondary) |
| **1964–66** | **Kothari Commission** |
| **1968** | First National Policy on Education |
| **1986, changed 1992** | Second Policy; **10+2+3** |
| **2016; 2017–19** | T. S. R. Subramanian; **K. Kasturirangan** |
| **29 July 2020** | **NEP 2020** |

### School plan 5+3+3+4

- Mother tongue or home language as the medium **till at least Class 5**.
- School GER **100% by 2030**. Public spending aim: **6% of GDP**.

### College plan

| Leave after | Award |
|---|---|
| **1 year** | **Certificate** |
| **2 years** | **Diploma** |
| **3 years** | **Degree** |
| **4 years** | **Degree with research (Honours)** |

| New body or tool | Work |
|---|---|
| **HECI** | One regulator, except law and medicine; parts **NHERC, NAC, HEGC, GEC** |
| **Academic Bank of Credits** | Stores credits |
| **National Research Foundation (ANRF, 2023)** | Funds research |
| **NTA** | Common entrance test |
| **PARAKH** | School assessment |
| **NETF** | Technology forum |
| **MERU** | Top multidisciplinary universities |

- M.Phil. is stopped. College affiliation is to end in about **15 years**.

### NEP and agricultural education

| Point | Change |
|---|---|
| **Share** | Farm universities are about **9%** of all universities, but have **less than 1%** of students |
| **Aim** | More seats, better graduates, link with local farming |
| **Farm universities** | To become multidisciplinary |
| **Exit options** | Certificate and diploma for farm courses |
| **Sixth Deans' Committee (2024-25 session)** | New courses with skill modules, natural farming, AI, drones |
| **School** | Vocational farm courses from Class 6; 10 bagless days |
%%
- NEP 2020 was approved on **29 July 2020**.
- Its drafting committee was led by **K. Kasturirangan**.
- School plan: **5+3+3+4**.
- Farm universities have less than **1%** of college students.
- Two years of college give a **diploma**.
""",

("P04.T05.S04",): r"""

### National Biodiversity Authority

- **Foreigners and NRIs** need NBA approval **before** taking material. Indian firms inform the **state board**.
- NBA consent is also needed for a **patent** on Indian biological material.
- **Section 37: Biodiversity Heritage Sites.** First: **Nallur tamarind grove, Karnataka (2007)**.
- **Nagoya Protocol (2010, in force 2014)** is on access and benefit-sharing. **Cartagena Protocol (2000)** is on **living modified organisms**.

### PPV&FR Act

| Fact | Value |
|---|---|
| Test | **DUS + novelty** |
| **Trees and vines** | **18 years** |
| **Other crops** | **15 years** |
| **Extant varieties** | 15 years from notification |
| **Novelty** | Not sold for more than **1 year** in India; 4 years abroad (6 for trees and vines) |

| Right | Who |
|---|---|
| **Breeder's** | Make, sell, export the variety |
| **Researcher's** | Use it to breed new ones |
| **Farmer's (Section 39)** | **Save, use, sow, exchange, share, sell** produce, but **not branded seed** |

- Rewards: **Plant Genome Saviour Community Award (₹10 lakh)** and farmer awards from the **National Gene Fund**.
- Farmers pay **no fee** for registration.

### Plant quarantine

| Document | Meaning |
|---|---|
| **Import permit** | Got before import |
| **Phytosanitary certificate** | Given by the exporting country: free of pests |
| **Pest risk analysis** | Study before allowing a new plant |

- World rule: **IPPC (1951; FAO, Rome)** and the **WTO SPS Agreement (1995)**. Standards are **ISPM**; **ISPM 15** is on **wood packing**.
- ICAR-**NBPGR** does quarantine for research material. **Domestic quarantine** in India is for fluted scale, San Jose scale, potato wart, cyst nematode, bunchy top, apple scab and codling moth.
%%
- People's Biodiversity Register is written by the **BMC**.
- Protection: **18 years** for trees and vines, **15 years** for other crops.
- First Biodiversity Heritage Site: **Nallur**, Karnataka.
- LMOs are covered by the **Cartagena Protocol**.
- Farmers may **not** sell protected seed under its **brand** name.
""",

("P04.T05.S05",): r"""
### CGIAR in short

| Fact | Detail |
|---|---|
| Set up | **19 May 1971**, World Bank, FAO, UNDP; Ford and Rockefeller Foundations |
| Centres now | **15**, working as **One CGIAR** |
| System office | **Montpellier, France** |
| Oldest | **IRRI, 1960** |

### What they gave India

| Centre | Gift |
|---|---|
| **IRRI** | IR 8, IR 36, IR 64, **Sub1**; **South Asia Regional Centre, Varanasi (2018)** |
| **CIMMYT** | Dwarf wheat; **Borlaug Institute for South Asia (BISA, 2011)**: Ludhiana, Jabalpur, Pusa |
| **ICRISAT** | ICTP 8203 (iron bajra), **first arhar hybrid ICPH 8**, wilt-resistant gram |
| **ICARDA** | Lentil, faba bean; station at Amlaha, MP |
| **IFPRI** | Hunger studies |

- Not in CGIAR: **AVRDC, the World Vegetable Center (Taiwan)**; **ICGEB** (Trieste, New Delhi); **CABI** (UK); **ISTA**.
- **HarvestPlus** (IFPRI and CIAT) leads **biofortification**; **Howarth Bouis** won the World Food Prize **2016** for it.
- **Svalbard Global Seed Vault**: Norway, **26 February 2008**.
%%
- Headquarters of CGIAR's system office: **Montpellier**.
- ICRISAT was set up in **1972** at **Patancheru**.
- ICARDA moved from **Aleppo to Beirut**.
- Potato centre: **CIP, Lima**.
- World Vegetable Center is in **Taiwan** and is not a CGIAR centre.
""",
}
