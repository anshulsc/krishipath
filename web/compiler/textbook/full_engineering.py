"""Farm power, machinery, automation, ergonomics and renewable energy written in full:
U09.T00.S01, U09.T01.S01-S03, U09.T02.S05, P04.T03.S01, P04.T03.S02.

Conventions: see full_diseases.py. A line "<<NAME>>" is a figure slot, filled by fill() below.
Sources: IGNOU MAM-066 units 1-4 (farm power, tillage, sowing, spraying, harvest), MAM-067 units 3, 4, 6, 10
(solar, wind, gasification, biogas), ICAR e-Course AENG252 lecture 10 (threshing); facts and tables kept from the
earlier short text (afo_social_engg, afo_more_4) and the older Unit 9 lesson (engine and tractor systems).

From general knowledge, not from a lecture: the "why" sentences, tyre pressures, wheel slip, PTO splines, SAE and
octane/cetane explanations, spray formula with 600, cost shares in the tractor cost example (prices are made up for
the sum), handle size, solar pump example, drone height, slurry nutrient values, H2S removal.
"""
import re

OVERVIEW = r"""
### What agricultural engineering does

A farmer fights three things: heavy work, short time and waste. **Agricultural engineering (कृषि अभियांत्रिकी)** uses machines, structures and energy against all three.

| Branch | Deals with |
|---|---|
| **Farm machinery and power** | Tractors, ploughs, drills, harvesters |
| **Soil and water engineering** | Erosion, irrigation, drainage |
| **Processing and food engineering** | Drying, storage, milling |
| **Farm structures** | Sheds, stores, greenhouses |
| **Renewable energy** | Sun, wind, biogas |

- **ICAR-CIAE** (Central Institute of Agricultural Engineering) is at **Bhopal** (1976).
- Tractors are tested at the **Central Farm Machinery Training and Testing Institute, Budni (Madhya Pradesh)**. Other centres: Hisar, Garladinne, Biswanath Chariali.

### Units to know

| Unit | Equal to |
|---|---|
| **1 metric hp** | **75 kg m/s = 735.5 W** |
| **1 British hp** | 746 W |
| **1 man** | About **0.1 hp** (75 W) |
| **1 pair of bullocks** | About **1 hp** (0.75 kW) |
| **1 ha** | 10,000 m² = 2.47 acres |

### Machines in the order of farm work

| Work | Machine |
|---|---|
| **Primary tillage** | **Mouldboard plough, disc plough**, subsoiler, desi plough |
| **Secondary tillage** | Harrow, cultivator, planker, rotavator |
| **Sowing** | Seed drill, planter, zero-till drill, **Happy Seeder** |
| **Weeding** | Khurpi, wheel hoe, cono weeder, power weeder |
| **Spraying** | Knapsack (10 to 16 L), power sprayer, drone |
| **Harvest** | Sickle, reaper, combine |
| **Threshing** | Power thresher |

### All formulas on one page

$$\text{Field capacity (ha/h)} = \frac{\text{width (m)} \times \text{speed (km/h)}}{10} \times \text{efficiency}$$

$$\text{Draft (kg)} = \text{width (cm)} \times \text{depth (cm)} \times \text{unit draft (kg/cm}^2)$$

$$\text{Drawbar hp} = \frac{\text{draft (kg)} \times \text{speed (m/s)}}{75} \qquad \text{Water hp} = \frac{Q\,\text{(L/s)} \times H\,\text{(m)}}{75}$$

**Worked example (Field capacity):** A 2 m cultivator moves at 5 km/h with 80% efficiency. It covers 2 × 5 / 10 × 0.8 = **0.8 ha/h**.

**Worked example (Water hp):** A pump lifts 15 L/s to 10 m. Water hp is 15 × 10 / 75 = **2**. If the pump is 60% efficient, the engine must give 2 / 0.6 = **3.3 hp**.

| Quick fact | Value |
|---|---|
| Diesel engine compression ratio | **14 to 22 : 1** |
| PTO speed | **540 or 1,000 rpm** |
| Biogas | **50 to 65% methane** |
| Low-cost fixed-dome plant | **Deenbandhu** |
| Centrifugal pump: best suction lift | Up to **6 m** |

### One-liners: engineering

- Depth of ploughing is set with the **three-point hitch**.
- Biogas is mostly **methane**.
- ICAR-CIAE is at **Bhopal**; tractors are tested at **Budni**.
- One metric horsepower is **735.5 W**.
- A two-stroke engine gives power in **every** turn; a four-stroke in **every second** turn.

"""

POWER = r"""
### What farm power is

**Work** is force × distance. **Energy** is the ability to do work. **Power (शक्ति)** is work done **per second**. A man and a tractor can both plough one hectare. The energy is nearly the same, but the tractor does it in 3 hours and the man in many weeks. In farming this **speed is money**, because sowing one week late lowers the yield.

| Source | Power | Good at | Weak at |
|---|---|---|---|
| **Man** | 0.1 hp (75 W) | Fine work: transplanting, picking | Tires; slow |
| **Woman** | 0.08 hp | Same | Same |
| **Pair of bullocks** | About 1 hp (0.75 kW) | Small plots; gives dung; needs no diesel | Must be fed all year; slow |
| **Power tiller** | 8 to 12 hp | Wet rice land, hills | Walking behind it is tiring |
| **Tractor** | 20 to 60 hp and above | Heavy and quick work, transport | Costly; needs big plots |
| **Diesel engine** | 4 to 50 hp | Pump, thresher | Fuel, smoke |
| **Electric motor** | Any size | Pump, mill; **85 to 90%** efficient (three-phase) | Needs a line; cannot move about |

- A bullock pulls about **one-tenth of its body weight** all day. A camel can pull about 18%.
- Bullocks work 6 to 8 hours a day with rest.

**Farm power in India.** It was about **0.3 kW/ha in 1971** and **2.76 kW/ha in 2020-21**. CIAE gives **3.05 kW/ha for 2021-22**. The aim is **4 kW/ha by 2030**. In 1971 most of it came from animals and men. Now most of it comes from **tractors**.

<<SHARE>>

- India is the **largest tractor market** of the world, with over 9 lakh sold a year. The first tractor made in India was the **Eicher (1959-60)**.
- Punjab and Haryana have the most power per hectare; the hills and the North-East have the least.
- **86% of farmers have less than 2 ha**. For them a machine of their own stands idle for most of the year. So **hiring** is better than buying.

"""

ENGINE = r"""
### Internal combustion engine: the idea

In an **internal combustion (IC) engine (अंतर्दहन इंजन)** fuel burns **inside** a closed cylinder. The hot gas swells and pushes a **piston** down. A **connecting rod** and a **crankshaft** turn this straight push into a round motion, just as a cyclist's leg turns the pedal.

| Word | Meaning |
|---|---|
| **Bore** | Inside width of the cylinder |
| **Stroke** | Distance the piston moves, from **top dead centre (TDC)** to **bottom dead centre (BDC)** |
| **Swept volume** | Space the piston moves through |
| **Clearance volume** | Small space left above the piston at TDC |

$$\text{Compression ratio} = \frac{\text{swept volume} + \text{clearance volume}}{\text{clearance volume}}$$

**Worked example (compression ratio):** Swept volume is 942 cm³ and clearance volume 62.8 cm³. Ratio is (942 + 62.8) / 62.8 = **16 : 1**. So it is a diesel engine.

### The four strokes

| Stroke | Piston | Inlet valve | Exhaust valve | What happens (diesel) |
|---|---|---|---|---|
| **1. Suction** | Down | **Open** | Closed | **Air** comes in |
| **2. Compression** | Up | Closed | Closed | Air is pressed to 1/16 and gets very hot (500 to 700 °C) |
| **3. Power** | Down | Closed | Closed | Diesel is sprayed in and **burns by itself**; piston is pushed |
| **4. Exhaust** | Up | Closed | **Open** | Burnt gas goes out |

- Four strokes need **two turns** of the crankshaft (720°). Only **one** of the four gives power. The heavy **flywheel** stores this push and carries the piston through the other three.
- The **camshaft**, which opens the valves, turns at **half** the crankshaft speed.
- In four cylinders the power strokes come one after the other, every **180°**. The usual firing order is **1-3-4-2** (or 1-2-4-3).

| Point | Four-stroke | Two-stroke |
|---|---|---|
| Power stroke | Once in **two** turns | Once in **every** turn |
| Gas goes in and out by | **Valves** | **Ports** in the wall, opened by the piston |
| Fuel use | Less | More; some fresh fuel is lost |
| Oil | In a sump | Mixed with petrol |
| Use | Tractor, car | Small sprayer, chain saw |

### Diesel and petrol engines

| Point | Petrol (spark ignition) | Diesel (compression ignition) |
|---|---|---|
| **Cycle** | **Otto** (Nikolaus Otto, 1876) | **Diesel** (Rudolf Diesel, 1892) |
| **Taken in on suction** | Air **and** petrol | **Air only** |
| **Fires by** | **Spark plug** | **Heat of pressed air** |
| **Compression ratio** | 5 to 10 : 1 (older books: 5 to 8) | **14 to 22 : 1** |
| **Fuel comes by** | Carburettor (new cars: petrol injection, MPFI) | **Injector** |
| **Thermal efficiency** | 25 to 32% | **32 to 38%** |
| **Fuel per bhp-hour** | About 270 g | **About 200 g** |
| **Weight and noise** | Light, quiet | Heavy, noisy |

**Why do tractors use diesel?** A higher compression ratio takes more work out of each litre. Diesel also gives a strong pull (**torque**) at low speed, and that is what ploughing needs.

- **Octane number** measures petrol: high octane does not **knock**. **Cetane number** measures diesel: high cetane catches fire **quickly**.
- New vehicles follow **Bharat Stage VI** (April 2020): only **10 ppm** sulphur in fuel.

### Systems that keep the engine alive

| System | Why it is needed | Parts |
|---|---|---|
| **Cooling** | Burning gas is above 2,000 °C; metal would melt | Fins and fan (**air**), or **radiator**, water pump, **thermostat** (holds 75 to 85 °C) |
| **Lubrication** | Metal rubs on metal | Sump, oil pump, filter. **SAE number** tells thickness: SAE 40 is thicker than SAE 30 |
| **Air cleaning** | Dust wears the cylinder like sandpaper | **Oil-bath** or dry air cleaner; clean it daily in dusty work |
| **Fuel** | Diesel needs very high pressure | Tank, filters, feed pump, **injection pump**, injector |
| **Governor** | Load changes every moment in the field | Gives more fuel when load rises, so **speed stays even** |

- **Air in the diesel line** stops the engine. The cure is **bleeding**: loosen the screw and pump till no bubbles come.
- **Smoke tells the fault.** **Black**: too much fuel or too little air. **Blue**: engine oil is burning. **White**: water or unburnt diesel.

### Power sums

$$\text{IHP} = \frac{P \times L \times A \times N \times n}{4500} \qquad \text{BHP} = \frac{2\pi N T}{4500}$$

- **IHP** (indicated hp) is made **inside the cylinder**. **BHP** (brake hp) comes out at the **crankshaft**. The difference, **friction hp**, is IHP − BHP. BHP is measured with a **dynamometer**.
- P is mean pressure (kg/cm²), L stroke (m), A piston area (cm²), N power strokes a minute (**rpm ÷ 2** in a four-stroke engine), n number of cylinders and T torque (kg m).

$$\text{Mechanical efficiency} = \frac{BHP}{IHP} \times 100$$

**Worked example (IHP and BHP):** A four-stroke engine has 4 cylinders, bore 10 cm, stroke 12 cm, 2,000 rpm and mean pressure 7 kg/cm².

- Area is 0.785 × 10 × 10 = 78.5 cm². Power strokes are 2,000 / 2 = 1,000 a minute.
- IHP is 7 × 0.12 × 78.5 × 1,000 × 4 / 4,500 = **58.6 hp**.
- With 80% mechanical efficiency, BHP is 58.6 × 0.8 = **46.9 hp**.

"""

TRACTOR = r"""
### The tractor: from engine to soil

A **tractor (ट्रैक्टर)** is built to **pull hard at low speed**. Power goes through these parts in order:

1. **Clutch:** joins and parts the engine from the wheels, so that gears can be changed. A **dual clutch** stops the wheels while the PTO still turns.
2. **Gearbox:** trades speed for pull. Low gear is slow but strong.
3. **Differential:** lets the outer rear wheel turn **faster** than the inner one on a bend.
4. **Final drive:** the last cut in speed, near the wheel.
5. **Rear wheels:** big, so that they grip and do not sink.

**Differential lock.** If one wheel is in mud, the differential sends all the turning to it and the tractor does not move. The lock joins both wheels, so both turn together. **Never use it on a bend.**

| Three ways to take power out | Use |
|---|---|
| **Drawbar** | Pulls a trailer or plough; about **60 to 70%** of engine power reaches here, as wheels slip |
| **PTO (power take-off)** | Turning shaft: rotavator, thresher, sprayer. **540 rpm** (6 splines) or **1,000 rpm** (21 splines) |
| **Hydraulic three-point hitch** | Lifts and holds an implement: two lower links and one top link. Made by **Harry Ferguson** |

| Hydraulic control | Holds steady | Use |
|---|---|---|
| **Draft control** | The **pull** | Ploughing |
| **Position control** | The **height** | Drill, sprayer |

| Kind | Point |
|---|---|
| **Wheel tractor** | Most common |
| **Crawler (track)** | Moves on chains; does not sink; for wet land and bulldozing |
| **Power tiller** | Two wheels; the driver walks behind |

- **Tyre pressure:** front about 1.5 to 2.5 kg/cm²; rear about 0.8 to 1.5 kg/cm². A softer rear tyre has a bigger footprint, so it **grips better and presses the soil less**.
- **Wheel slip** of 10 to 15% is normal. If it is more, add **ballast** (weights, or water in the tyre).
- **Safety:** cover the PTO shaft, wear no loose clothes, and carry nobody on the mudguard. Slow down on slopes, because a tractor **overturns** easily.

| Daily (8 to 10 h) | After longer work |
|---|---|
| Oil level, water level, air cleaner, tyre pressure, loose bolts | Oil and filter at about 250 h; gear oil at about 1,000 h |

### One-liners: farm power

- Four-stroke order: **suction, compression, power, exhaust**.
- Diesel engine has **no spark plug**. It takes in **air only**.
- Even engine speed under changing load: **governor**. Energy store: **flywheel**.
- Different speed of the two rear wheels: **differential**.
- Standard PTO speeds: **540 and 1,000 rpm**.
- Three-point hitch: **Harry Ferguson**.
- Main source of farm power in India now: **tractor**.
- Blue smoke means **engine oil** is burning.

"""

TILLAGE = r"""
### Farm machines at a glance

**Farm mechanisation (कृषि यंत्रीकरण)** is the use of machines in place of muscle. It does not by itself make a crop grow more. It helps because work is done **on time**, seed goes to the **right depth**, and less grain is lost.

<<CLASS>>

### Machines for tillage

**Primary tillage** opens hard land to 15 cm or more. **Secondary tillage** is shallow and makes a fine, level seedbed. Tillage takes **20 to 30%** of all the energy of crop growing, so each needless pass is money lost.

**Mouldboard plough (मिट्टी पलटने वाला हल).** It **cuts, lifts, breaks and turns** the soil, and buries weeds and stubble.

| Part | Work |
|---|---|
| **Share** | Cuts the slice from **below** |
| **Mouldboard** | Turns the slice over |
| **Landside** | Slides on the furrow wall and bears side push |
| **Frog** | Holds these three together |
| **Coulter, jointer** | Coulter cuts the soil ahead; jointer buries trash |

| Mouldboard shape | Soil |
|---|---|
| **General purpose** | Most soils |
| **Stubble** | Old cropped land |
| **Sod (breaker)** | Grass land |
| **Slat** | Sticky soil |

**Why does a plough go into the soil by itself?** The share points a little downwards. This is **vertical suction (3 to 5 mm)**. It also points a little to the land side. This is **horizontal suction (about 5 mm)** and keeps the width of cut. A worn share loses suction and will not go in. **Throat clearance**, the gap between share point and beam, lets trash pass. The **line of pull** should join the hitch to the centre of resistance, or the plough runs crooked.

**Disc plough (तवेदार हल).** A big steel disc rolls and scoops the soil. It is for land where a mouldboard fails: **hard, dry, stony, sticky or full of roots**.

| Disc plough | Value |
|---|---|
| **Disc diameter** | 60 to 90 cm |
| **Disc angle** | **42 to 45°** (some books 47°) |
| **Tilt angle** | **15 to 25°** |

- More **disc angle** gives better digging. Less **tilt angle** makes it go in better.

| Other implement | Work |
|---|---|
| **Desi plough (देशी हल)** | Opens a **V-shaped** furrow, 5 to 10 cm; does **not** turn soil |
| **Chisel plough, subsoiler** | Breaks the **hard pan** below without turning; subsoiler goes up to 1 m and needs 60 hp or more |
| **Disc harrow** | Cuts clods and weeds; **single action, tandem, offset** |
| **Spike-tooth, spring-tooth harrow** | Breaks crust; spring tooth is for stony land |
| **Blade harrow (bakhar, बखर)** | Shallow work in black soil |
| **Cultivator** | Stirs soil, kills weeds, also between rows |
| **Rotavator** | Turned by the **PTO**; ploughs and harrows in **one pass**; too much use makes soil dusty |
| **Planker (patela, पाटा)** | Levels, breaks clods, saves moisture |
| **Turn-wrest plough** | Turns soil to one side only; for **hill slopes** |

**Laser land leveller.** A transmitter sends out a flat ring of laser light. A receiver on the bucket reads it, and the hydraulic system lifts or lowers the bucket by itself. The field becomes level within about 2 cm, and water needs fall by about **20 to 25%**.

**Puddling (कीचड़ करना)** is churning of rice soil in standing water. It closes the pores, so less water goes down.

$$\text{Puddling index} = \frac{\text{volume of settled soil}}{\text{total volume of the sample}} \times 100$$

**Worked example (soil turned over):** A field had 800 weeds before ploughing and 50 after. Soil inversion is (800 - 50) / 800 × 100 = **93.75%**.

**Worked example (draft):** A plough cuts 30 cm wide and 15 cm deep. Unit draft is 0.5 kg/cm². Draft is 30 × 15 × 0.5 = **225 kg**. At 1 m/s it needs 225 / 75 = **3 drawbar hp**. If 60% of engine power reaches the drawbar, the engine must give **5 hp**.

"""

SOWING = r"""
### Machines for sowing

| Method | How | Point |
|---|---|---|
| **Broadcasting (छिटकवाँ)** | Thrown by hand | Fast, but uneven; needs more seed |
| **Dibbling** | One hole, one or two seeds | Saves seed; slow |
| **Drilling** | A **stream** of seed in a line | Wheat, rice |
| **Planting** | **One seed or hill** at a fixed gap | Maize, cotton, groundnut |
| **Transplanting** | Seedlings | Rice |

**Seed drill.** It opens a furrow, drops seed and fertiliser at a fixed depth, and covers them. **Jethro Tull (1701)** made the first one. The fertiliser is put a few centimetres **beside and below** the seed, because salt touching the seed kills it.

<<DRILL>>

| Part | Work |
|---|---|
| **Hopper** | Holds seed and fertiliser |
| **Metering device** | Drops an even amount |
| **Seed tube** | Carries it down |
| **Furrow opener** | **Hoe, shoe, disc**, or **inverted T** (zero till) |
| **Ground wheel** | Turns the metering device, so seed rate does **not change with speed** |
| **Press wheel, chain** | Covers and presses |

| Metering | Fits |
|---|---|
| **Fluted roller** | Wheat, rice, small seeds; rate changes with the length of roller in the seed |
| **Cup feed** | Many sizes |
| **Inclined plate** | Maize, groundnut, cotton: big seed one by one |
| **Pneumatic (air suction)** | Costly small seed, exact single seed |

**Calibration of a drill** is done at home before sowing:

1. Lift the drill so that the wheel can turn freely.
2. Working width is number of openers × row gap. One wheel turn covers $\pi D$ × width.
3. Fill the box, tie a bag to each tube, and turn the wheel **20 times**.
4. Weigh the seed, find the rate, and move the lever till it is right.

$$\text{Seed rate (kg/ha)} = \frac{\text{seed dropped in N turns (kg)} \times 10000}{\pi \times D \times N \times W}$$

**Worked example (drill):** A drill has 9 rows, 20 cm apart, so W is 1.8 m. The wheel is 1.2 m across. In 20 turns it covers 3.14 × 1.2 × 20 × 1.8 = 135.7 m² and drops 1.36 kg. Seed rate is 1.36 × 10,000 / 135.7 = **100 kg/ha**.

| Special machine | Work |
|---|---|
| **Paddy drum seeder** | Drops **sprouted** seed in lines on wet soil; pulled by hand |
| **Rice transplanter** | Plants 14 to 20 day seedlings from a **mat nursery**; 1 to 2 ha a day |
| **Sugarcane planter** | Cuts and plants setts; saves 55 to 65% labour |
| **Potato planter** | Plants tubers on ridges |

### Machines for weeding and spraying

| Tool | Area a day | Point |
|---|---|---|
| **Khurpi** | About 130 m² | Good work, but squatting |
| **Wheel hoe** | About 400 m² | Standing, push and pull |
| **Cono weeder** | | Wet rice; presses weeds into mud |
| **Power weeder** | Much more | Engine |

$$\text{Weeding index (\%)} = \frac{W_1 - W_2}{W_1} \times 100$$

W₁ is weeds before and W₂ is weeds after. A higher index means a better weeder.

A **sprayer (छिड़काव यंत्र)** breaks liquid into small drops and spreads them evenly.

| Sprayer | For |
|---|---|
| **Knapsack** | Carried on the back; 10 to 16 L; lever is pumped all the time; field crops |
| **Compression** | Air is pumped first, then sprayed |
| **Motorised knapsack (mist blower)** | Air blast; about 3 ha a day |
| **Foot, rocker** | High pressure; **trees**, coconut |
| **Tractor boom** | Many nozzles; about 1 ha an hour |
| **Air-blast** | Orchards |
| **Drone (ड्रोन)** | 10 L tank covers about 0.4 ha in 7 to 10 minutes; keeps the worker away from poison |

| Kind | Litres per ha | Drops |
|---|---|---|
| **High volume** | **More than 400** | Big |
| **Low volume** | 5 to 400 | Middle |
| **Ultra-low volume** | **Below 5** | Very small; drift easily |

| Nozzle | Use |
|---|---|
| **Flat fan** | **Herbicide** |
| **Flood jet** | Herbicide on bare soil |
| **Hollow cone** | **Insecticide, fungicide** |

$$\text{Spray (L/ha)} = \frac{600 \times \text{nozzle flow (L/min)}}{\text{speed (km/h)} \times \text{width (m)}}$$

**Worked example (spray volume):** A nozzle gives 0.6 L a minute. The man walks 3 km/h and covers 0.5 m. He uses 600 × 0.6 / (3 × 0.5) = **240 L/ha**.

[[end]]

- **Duster** blows dry powder. It is used where **water is scarce**.
- **Safety:** wear mask and gloves, never blow a blocked nozzle with the mouth, spray **with the wind behind you**, and crush and bury empty tins.

"""

HARVEST = r"""
### Machines for harvest

Grain left too long **shatters**; grain cut too early is wet. So the right harvest time is only a few days, and machines matter most here.

| How a blade cuts | Machine |
|---|---|
| **Slicing and tearing** | Plain sickle |
| **Sawing** | **Serrated sickle**; needs less sharpening |
| **Shear** between two blades, like scissors | Cutter bar of a **reaper or combine** |
| **Impact** at high speed (about 10 m/s) | Lawn mower, forage chopper |

| Machine | Point |
|---|---|
| **Sickle (हँसिया)** | About 80 to 170 man-hours/ha |
| **Reaper** | Cuts and lays the crop in a line; **0.2 to 0.4 ha/h** |
| **Reaper binder** | Cuts and ties bundles |
| **Combine (कंबाइन)** | **Cuts, threshes, separates and cleans** in one run; 0.6 to 1.5 ha/h |
| **Potato digger, groundnut digger** | Lift, shake off soil, lay on top |
| **Cotton stripper / picker** | Stripper takes **all** bolls; picker takes only **open** ones |

**Parts of a combine in order:** reel, cutter bar, conveyor, **cylinder and concave**, straw walker, sieves and blower, grain tank.

| Setting | If wrong |
|---|---|
| **Reel speed** | Too fast: grain shatters. Too slow: crop falls before it is cut |
| **Cutter bar height** | Too high: ears are missed. Too low: too much straw |
| **Cylinder-concave gap** | Too small: broken grain. Too big: grain stays in the ear |
| **Blower** | Too strong: grain blows away |

**Loss test.** Grain lying on the ground **before** the machine comes is counted first. Then losses at the header, cylinder, straw walker and sieve are added. **BIS allows** up to **2.5%** for wheat, paddy and gram, and **4%** for soybean.

**Worked example (combine loss):** Grain in the tank is 3,900 kg/ha. Losses of all parts are 100 kg/ha. Gross yield is 4,000 kg/ha. Loss is 100 / 4,000 × 100 = **2.5%**: just within the limit.

### Threshing machines

**Threshing (मड़ाई)** parts grain from the ear by **hitting, rubbing or stripping**. Grain should have about **15 to 17%** moisture. Wetter grain gets crushed and dry grain cracks.

| Part of a thresher | Work |
|---|---|
| **Feeding chute** | Crop goes in. **Throw-in**: whole plant. **Hold-on**: only the ears, straw stays whole |
| **Cylinder (drum)** | Turns and hits |
| **Concave** | Curved grate below it; grain falls through |
| **Aspirator or blower** | Takes light chaff away |
| **Sieves** | Shake; upper holds straw, lower drops weed seed |
| **Flywheel** | Keeps speed even |

| Cylinder | Crops | Point |
|---|---|---|
| **Spike tooth (peg)** | Wheat, gram, soybean | Makes **bhusa** |
| **Rasp bar** | Most crops; used in combines | Little grain damage |
| **Wire loop** | **Paddy** | Straw stays whole |
| **Hammer mill** | Wheat | Uses most power |
| **Chaff cutter (syndicator)** | Moist crop | High output, as in the **Harambha** thresher |

| Crop | Cylinder speed (m/s) | Concave gap (mm) |
|---|---|---|
| **Wheat** | 22 to 30 | 15 to 25 |
| **Paddy** | 6 to 15 (some books 15 to 25) | 20 to 30 |
| **Gram, pea** | 8 to 15 | Wider |

**Worked example (cylinder speed):** A drum is 0.6 m across and turns 800 times a minute. Tip speed is 3.14 × 0.6 × 800 / 60 = **25 m/s**: right for wheat.

[[end]]

- **Olpad thresher** (from Olpad, Gujarat): notched discs pulled by bullocks over the crop. **Drummy** thresher has **no** cleaning part.
- Many hands are lost in threshers. So the law is the **Dangerous Machines (Regulation) Act, 1983**. The chute should be long (about 90 cm) and covered. Never feed after drinking, or with loose sleeves.

| After the harvest | Work |
|---|---|
| **Chaff cutter** | Cuts fodder small |
| **Baler** | Presses straw in tight bales |
| **Straw reaper (combine)** | Turns stubble to **bhusa**: 1.5 to 2.5 t/ha |
| **Super SMS** | Fixed on a combine; spreads straw evenly |

"""

COST = r"""
### What a machine really costs

| Fixed cost: paid even when it stands idle | Running cost: only when it works |
|---|---|
| **Depreciation**, interest, shed, insurance, tax | **Fuel**, oil, repair, driver |

$$\text{Depreciation per hour} = \frac{\text{price} - \text{scrap value}}{\text{life (years)} \times \text{hours a year}}$$

**Worked example (tractor cost):** Price is ₹8,00,000, scrap value 10%, life 10 years, use 1,000 hours a year, interest 12%.

- Depreciation is 7,20,000 / 10,000 = ₹72 an hour.
- Interest on the average value of ₹4,40,000 is ₹52,800 a year, or ₹53 an hour. Shed, tax and insurance at 3% is ₹24. So **fixed cost is about ₹149 an hour**.
- Diesel 4 L at ₹90 is ₹360. Oil is ₹72, repair ₹40 and driver ₹75. So **running cost is ₹547 an hour**.
- **Total is about ₹696 an hour.** If it works only 300 hours a year, the fixed part goes above ₹400 an hour. An idle machine is a costly machine.

[[end]]

$$\text{Break-even hours} = \frac{\text{fixed cost a year}}{\text{hire charge} - \text{running cost an hour}}$$

**Worked example (break-even):** Fixed cost is ₹1,49,000 a year and hire charge ₹800 an hour. Break-even is 1,49,000 / (800 - 547) = about **589 hours**. Below this the owner loses money.

[[end]]

- So small farmers use a **custom hiring centre (CHC, कस्टम हायरिंग केंद्र)**. The **Sub-Mission on Agricultural Mechanisation (SMAM, 2014-15)** gives help of 40 to 50% on machines and for such centres.

### How a machine is designed

1. Find the **need** by watching the work.
2. Fix the size from **draft, soil and body size** of the user.
3. Make a drawing, then one **prototype**.
4. Test it in the laboratory and in the field, by codes of **BIS**.
5. Correct, and give it to makers.

$$\text{Factor of safety} = \frac{\text{breaking stress}}{\text{working stress}}$$

- A part that must bear shocks, such as a plough beam, gets a **higher** factor of safety.
- *Metals:* **high-carbon steel** for shares and blades (hard), **mild steel** for frames (easy to weld), **cast iron** for pulleys and flywheels (heavy), **spring steel** for tines.
- A good design is strong, light, cheap, safe, easy to mend in a village, and fit for women.

### One-liners: machinery

- Mouldboard plough **turns** the soil; disc plough suits **hard, dry, stony** land.
- Disc angle **42 to 45°**; tilt angle **15 to 25°**.
- Hard pan is broken by a **subsoiler or chisel plough**.
- Seed drill: **Jethro Tull, 1701**. Metering for wheat: **fluted roller**; for maize and groundnut: **inclined plate**.
- Herbicide is sprayed with a **flat fan** nozzle.
- Combine **cuts, threshes and cleans**. BIS loss limit for wheat: **2.5%**.
- Paddy thresher has a **wire-loop** cylinder.
- Too small a concave gap **breaks grain**.
- Laser levelling saves about **20 to 25%** water.

"""

AUTO = r"""
### Machines for new ways of growing crops

After rice is cut by a combine, about 6 to 8 tonnes of straw stand and lie on each hectare. Wheat must be sown within two to three weeks. So many farmers **burn** the straw. New machines were made for this very problem.

| Machine | How it works | Gain |
|---|---|---|
| **Zero-till drill** | **Inverted-T** opener cuts only a thin slit | Wheat 10 to 15 days earlier; saves diesel; less *Phalaris* |
| **Happy Seeder** | Cuts straw in front, sows in bare soil, lays straw behind as **mulch** | No burning; moisture saved |
| **Super Seeder** | Mixes straw in soil and sows in one pass | No burning; uses more diesel |
| **FIRB planter** | Crop on **raised beds**, water in furrows | Saves **25 to 30%** water |
| **Laser leveller** | Makes an even field | Saves 20 to 25% water |
| **Drum seeder, DSR drill** | Rice **without transplanting** | Saves labour; less methane |
| **Drip with fertigation** | Water and fertiliser go to the root by pipe | Saves both |

| Kind of tillage | Meaning |
|---|---|
| **Zero (no) tillage** | Only a slit is opened |
| **Minimum tillage** | Fewest passes |
| **Strip tillage** | Only the seed row is worked |
| **Mulch tillage** | At least **30%** of the soil stays covered |

### SRI: System of Rice Intensification

**Father Henri de Laulanié** started it in **Madagascar (1983)**. The idea: a young single plant with much room and air at its roots makes many more tillers.

| Point | SRI | Usual |
|---|---|---|
| Seedling age | **8 to 14 days** | 21 to 25 days |
| Plants per hill | **1** | 2 to 3 |
| Spacing | **25 × 25 cm** | 20 × 10 or 15 cm |
| Seed | **5 to 8 kg/ha** | 30 to 50 kg/ha |
| Water | Wet and dry in turn | Standing |
| Weeding | **Cono weeder**, 3 to 4 times | By hand |

- *Limit:* it needs good drainage and skilled labour at the right time.

### From machine to automatic machine

| Level | Power comes from | Control comes from |
|---|---|---|
| **Hand tool** | Man | Man |
| **Mechanised** | **Machine** | Man |
| **Automatic** | Machine | **Machine**, after setting |
| **Robot** | Machine | Machine **sees, decides and moves** |

**Every automatic system has four steps:** **sense** (soil moisture, leaf colour, camera), **think** (controller, AI), **act** (valve, spray, arm) and **check** (feedback).

**Example: automatic drip.** A sensor finds that soil water is below the limit. The controller opens the valve. The sensor then finds the soil wet, and the valve is shut. The farmer gets a message on the phone.

<<ROBOT>>

### Precision tools

A field is not the same everywhere. One corner is rich and one is poor. The old way gives both the same dose. **Precision farming (परिशुद्ध खेती)** gives each spot what **it** needs.

| Tool | Work |
|---|---|
| **GPS / NavIC** | Tells the place; **auto-steer** keeps rows straight without overlap |
| **GIS** | Keeps maps of soil, yield and water in layers |
| **Yield monitor** | On the combine; makes a yield map |
| **Variable-rate machine** | Changes the dose while moving, by map or by sensor |
| **GreenSeeker** | Reads **NDVI** and tells nitrogen need |
| **IoT** | Sensors talk through the internet |
| **Drone** | Survey, spraying, seed and urea spreading |
| **Robot** | Weeding, picking, **milking** |

$$NDVI = \frac{NIR - Red}{NIR + Red}$$

**Why these two colours?** A healthy leaf **eats red** light for food and **throws back near-infrared**. So a healthy crop has a high NDVI (0.6 to 0.9). A sick or thin crop has a low one. Bare soil is near 0.1 to 0.2.

**Worked example (NDVI):** NIR is 50% and red is 10%. NDVI is (50 - 10) / (50 + 10) = **0.67**: a healthy crop.

**Drone in the field.** It flies 1.5 to 3 m above the crop. Its air pushes drops down into the leaves. It uses only about 20 to 25 L of water per hectare. *Limits:* battery lasts 10 to 20 minutes, wind carries the drops, and only chemicals allowed for drones may be used. Rules: **Drone Rules, 2021**; the pilot needs a certificate.

| Scheme | Point |
|---|---|
| **SMAM** (2014-15) | Kisan drone: **50%** up to ₹5 lakh for small, SC, ST, women and north-east farmers; 40% up to ₹4 lakh for others |
| **Namo Drone Didi** (2023-24) | Drones for 15,000 women's groups; 80% help, up to ₹8 lakh |
| **Digital Agriculture Mission** (2024) | **AgriStack** (farmer ID, crop and land records), Krishi Decision Support System |

- **Why is it slow in India?** Small and broken plots, high price, few trained operators, weak repair service and poor network.

### One-liners: automation

- Happy Seeder sows wheat into **standing rice straw**. Opener of a zero-till drill: **inverted T**.
- FIRB means **furrow-irrigated raised bed**.
- SRI: **one** seedling of **8 to 14 days** at **25 × 25 cm**.
- Mulch tillage keeps at least **30%** cover.
- NDVI uses **red and near-infrared** light. India's own satellite navigation: **NavIC**.
- Mat nursery is for the **rice transplanter**.

"""

ERGO = r"""
### What ergonomics is

A sickle with a short handle makes the worker bend all day. In the evening the back hurts, and the farmer says the worker is weak. But the fault is in the **tool**. **Ergonomics (श्रम-दक्षता विज्ञान)** fits the **work to the worker**, not the worker to the work.

The word comes from Greek *ergon* (work) and *nomos* (law). **Wojciech Jastrzębowski** used it in **1857**. In America it is called **human factors engineering**.

| It looks at | Questions |
|---|---|
| **Worker** | How tall, how strong, man or woman? |
| **Machine or tool** | Weight, handle, noise, seat? |
| **Place** | Heat, dust, light? |

| Kind | Looks at |
|---|---|
| **Physical** | Posture, force, repeat work |
| **Cognitive** | Attention, reading of dials |
| **Organisational** | Work hours, teams |

### Measuring the body

**Anthropometry (मानवमिति)** measures body size: height, reach, grip, elbow height. People differ, so a tool is not made for the average person. It is made with **percentiles**.

| Rule | Made for | Why |
|---|---|---|
| **Reach** (a lever, a shelf) | **5th percentile** (small person) | If a small person can reach it, all can |
| **Space** (door, seat width) | **95th percentile** (big person) | If a big person can pass, all can |

- Best height for hand work is **5 to 10 cm below the elbow**. Higher, and the shoulders lift. Lower, and the back bends.
- A handle of about **3 to 4 cm** across gives the best grip.

### Measuring the load of work

A working muscle needs oxygen. The heart must pump faster to bring it. So **heart rate and oxygen use** show how hard the work is.

| Work class | Heart rate (beats/min) | Energy (kJ/min) | Example |
|---|---|---|---|
| **Light** | Up to 90 to 105 | 5 to 7.5 | Sorting, sitting work |
| **Moderately heavy** | 105 to 135 | 7.5 to 12.5 | Weeding, transplanting |
| **Very heavy** | Above 135 | More than 12.5 | Digging, pounding, pedal threshing |

| Other measure | Shows |
|---|---|
| **Borg scale** | How hard the worker **feels** it |
| **OWAS, RULA, REBA** | Bad **posture** |

- For a full day, work should use only **35 to 40%** of the body's highest oxygen use. Heart rate should stay near **110 beats a minute** or less.

**Moving and still work.** When a muscle moves, blood flows through it. When it is held **tight and still**, as in bending over rice, blood is shut out and it soon hurts. So bending **without moving** tires more than walking.

**Rest pause.** **Murrell's formula** tells how much rest is needed.

$$\text{Rest (minutes)} = T \times \frac{E - S}{E - 1.5}$$

T is working time. E is energy used a minute. S is the safe limit (about 4 to 5 kcal/min). At rest the body uses 1.5 kcal/min.

**Worked example (rest):** A worker digs for 60 minutes using 6 kcal/min, and the limit is 4. Rest is 60 × (6 - 4) / (6 - 1.5) = **27 minutes**. Many short rests are better than one long rest.

| Limit | Value |
|---|---|
| **Load to carry: woman** | 15 to 20 kg (at most about 40% of body weight) |
| **Load to carry: man** | 40 to 50 kg |
| **Noise** | **85 to 90 dB(A)** for 8 hours; a tractor without a cabin is near this |
| **Vibration** | 2.5 m/s² for 8 hours |
| **Good heat** | 20 to 25 °C |

### Women in farm work

Women do much of the sowing, weeding, transplanting, harvesting and storing. About **63 to 80%** of working rural women are in farming, but they hold only about **14%** of farm holdings. Most tools are made for men. A woman's grip and push are about **two-thirds** of a man's, and she is shorter. So the same tool is heavier for her.

**Drudgery (नीरस कठोर श्रम)** is work that is tiring, long, repeated and done in a bad posture.

| Work | Trouble | Better tool |
|---|---|---|
| **Transplanting rice** | Bending for hours, wet feet | **Drum seeder**, hand transplanter |
| **Weeding** | Squatting; knee and back pain | **Twin wheel hoe, cono weeder**: standing, 2 to 3 times faster |
| **Harvest** | Plain sickle slips | **Naveen serrated sickle**: 15 to 20% less effort |
| **Shelling maize** | Cut fingers | **Tubular maize sheller** |
| **Shelling groundnut** | Sore fingers | **Decorticator**: 5 to 10 times faster |
| **Cleaning grain** | Dust, raised arms | **Hanging grain cleaner** |
| **Carrying dung, water, fodder** | Neck, spine | **Head-load manager**: weight goes to the shoulders |
| **Fruit picking** | Climbing | **Net harvester** |
| **Milking** | Finger pain, squatting | **Revolving stool; full-hand** milking |

<<CONO>>

### How a tool for women is made

1. **Watch** the work and list where it hurts.
2. **Measure** the body of women of that area.
3. **Make** a model: light, right height, easy grip.
4. **Test** with women: heart rate, posture and their own opinion.
5. **Correct** it, then **train** and give it through women's groups.

**Why do many good tools stay unused?** They cost money, and the woman often does not decide what is bought. Nobody showed her how to use it. Repair is far away. So tool, training and **women's groups** must go together.

| Support | Point |
|---|---|
| **ICAR-CIWA** (Central Institute for Women in Agriculture) | **Bhubaneswar**, 1996 |
| **Mahila Kisan Sashaktikaran Pariyojana** | 2011 |
| **SMAM** | **50%** help on tools to women |
| Many farm schemes | At least **30%** of funds for women |
| **Mahila Kisan Diwas** | **15 October** |
| **International Year of the Woman Farmer** | **2026** |

### One-liners: ergonomics

- Ergonomics fits the **job to the person**. Study of body sizes: **anthropometry**.
- Reach is designed for the **5th percentile**; space for the **95th**.
- Rest pause formula: **Murrell**.
- Safe heart rate for a full day is near **110 beats a minute**.
- Work height is a little **below the elbow**.
- CIWA is at **Bhubaneswar**.
- Noise limit for 8 hours: **85 to 90 dB(A)**.

"""

ENERGY = r"""
### Energy on the farm

| Kind | Examples |
|---|---|
| **Renewable (नवीकरणीय)** | Sun, wind, water, biomass: they come again |
| **Non-renewable** | Coal, oil, gas, uranium: they finish |
| **Direct farm energy** | Labour, bullock, diesel, electricity |
| **Indirect farm energy** | Seed, **fertiliser**, pesticide, machines. Fertiliser takes the largest share |

### Solar energy

India gets **4 to 7 kWh/m² a day** on about 300 clear days. Outside the air, sunlight carries about **1,361 W/m²**. This is the **solar constant**. On the ground at noon it is about 1,000 W/m², because air, dust and clouds take the rest.

- **Pyranometer** measures total sunlight. **Pyrheliometer** measures only the **direct** beam.

**Two ways to use it:** catch the **heat** (solar thermal), or turn the **light** into electricity (photovoltaic, PV).

**Flat-plate collector.** A black plate under glass takes in sunlight and gets hot. Glass lets light in but does not let the heat go out. This is the **greenhouse effect**. Water in tubes on the plate becomes hot and rises to the tank by itself (**thermosiphon**).

<<COLLECTOR>>

| Device | Heat or use |
|---|---|
| **Flat-plate collector** | Up to about **80 to 100 °C**; hot water |
| **Box cooker** | 100 to 140 °C; cooks in 2 to 3 hours |
| **Dish (parabolic) cooker** | 200 °C or more; can fry |
| **Solar still** | Clean water from salt water |
| **Solar pond** | **Salt water** holds heat at the bottom; Bhuj, Gujarat |

**Solar dryer (सौर शुष्कक).** Food in open sun gets dust, flies and rain, and loses colour. In a dryer, warm air of **40 to 60 °C** passes over it. It dries clean and faster.

| Kind | Air moves by | Use |
|---|---|---|
| **Passive (natural)** | Itself, as warm air rises | Small cabinet: chilli, fruit |
| **Active (forced)** | **Fan**; about 30% less time | Tunnel dryer: grapes, grain, fish |

<<DRYER>>

**Solar cell.** It is made of **silicon**. Light knocks electrons loose, and they flow as **direct current (DC)**. Cells make a **module**, and modules make an **array**. Efficiency is **15 to 23%**. An **inverter** changes DC to AC. A battery is needed only for night use.

**Solar pump (सौर पंप).** It suits farming well, because the crop needs most water when the sun is strongest. It needs no battery: water is stored in a **tank** instead.

**Worked example (solar pump size):** A farm needs 50 m³ a day from 20 m.

- Energy to lift is 50,000 kg × 9.81 × 20 = 9.81 million J = 2.7 kWh.
- If the pump is 40% efficient, it needs 2.7 / 0.4 = 6.8 kWh a day.
- With 5.5 good sun hours, panel power is 6.8 / 5.5 = 1.24 kW. With 20% loss, about **1.5 kW**.

[[end]]

- **Agrivoltaics:** crops below, panels above, on the same land. **Net metering:** extra power goes to the grid and is counted.

### Wind energy

Sun heats land unevenly. Warm air rises and cool air rushes in: this is wind.

$$P = \tfrac{1}{2} \times \rho \times A \times V^3$$

ρ is air density (about 1.2 kg/m³), A is the circle swept by the blades and V is wind speed.

- **Power rises with the cube of speed.** Twice the speed gives **eight** times the power. So the site matters more than the machine, and towers are tall because wind is faster higher up.
- No machine can take more than **59.3%** (**Betz limit**). If it took all, the air would stop and block the wind behind.

**Worked example (wind):** Blades sweep 5 m across, so A is 19.6 m². Wind is 6 m/s. P is 0.5 × 1.2 × 19.6 × 216 = 2,540 W. At 30% efficiency, about **760 W**.

| Speed | Meaning |
|---|---|
| **Cut-in, 3 to 4 m/s** | Begins to give power |
| **Rated, 12 to 15 m/s** | Full power |
| **Cut-out, about 25 m/s** | Stops, for safety |

| Kind | Example | Use |
|---|---|---|
| **Horizontal axis** | 3-blade tower | Electricity; most common |
| Many-blade | Farm windmill | Slow but strong: **water pump** |
| **Vertical axis** | Savonius, Darrieus | Takes wind from any side |

<<WIND>>

- **Gujarat and Tamil Nadu** lead in India.

"""

BIOGAS = r"""
### Biogas

When dung rots **without air**, bacteria give out a gas that burns with a blue flame. This is **biogas (गोबर गैस)**: **methane 50 to 65%**, **CO₂ 30 to 40%** and a little **H₂S**, which smells and eats metal. Dung burnt as cakes gives only smoke and heat. The same dung in a plant gives **gas and manure both**.

**How bacteria make it**

| Step | What happens |
|---|---|
| **1. Hydrolysis** | Big molecules are broken into sugars and fatty acids |
| **2. Acid forming** | Acetic acid, H₂ and CO₂ are made |
| **3. Methane forming** | *Methanobacterium* and *Methanosarcina* make methane; they are **slow and tender** |

**Why does a plant "turn sour"?** If too much dung is put in, the quick acid makers go ahead of the slow methane makers. Acid collects, pH falls and gas stops. The cure is to stop feeding for some days and add a little lime.

| Condition | Best |
|---|---|
| **Dung : water** | **1 : 1** (8 to 10% solids) |
| **Temperature** | **30 to 40 °C** (35 to 38 is ideal). At 15 °C digestion takes nearly a year; at 35 °C about a month |
| **pH** | 6.8 to 7.5 |
| **C : N ratio** | **25 to 30 : 1** (some books 20 to 30) |
| **Air** | None |
| **Retention time** | **40 to 50 days** in most of India; 30 in the hot south, 55 in the hills |
| **Loading** | 1.5 to 2 kg solids per m³ a day |

**Two kinds of plant**

| Point | **Floating drum: KVIC** | **Fixed dome: Janata, Deenbandhu** |
|---|---|---|
| By | **J. J. Patel (1951)**; KVIC 1961 | Gobar Gas station 1978; **AFPRO, 1984** (Deenbandhu) |
| Gas is held in | **Steel drum** that rises and falls | Space under a **brick dome** |
| Pressure | **Steady**: the drum's weight presses the gas | **Changes** with the amount |
| Cost | High; the drum **rusts** | **Low**; no moving part |
| Life | Drum about 10 years | 20 years or more |
| Care | Paint the drum each year | Needs a skilled mason, or gas leaks |

| Fact | Value |
|---|---|
| **Gas from 1 kg fresh cattle dung** | About **0.04 m³** |
| **Need for cooking** | **0.24 m³** a person a day |
| **Heat value** | About 20 MJ/m³ (4,700 kcal) |
| **1 m³ gas equals** | About 0.6 L kerosene, 0.43 kg LPG or 3.5 kg wood |

**Worked example (plant for a family):** A family of 5 needs 5 × 0.24 = **1.2 m³** a day.

- Dung needed is 1.2 / 0.04 = **30 kg**, from about 3 cattle.
- With equal water, slurry is 60 L a day. For 40 days the digester must hold 60 × 40 = 2,400 L = **2.4 m³**.

[[end]]

- **Slurry** that comes out has more nitrogen (about 1.5 to 2%) than dried farmyard manure, no weed seed that can grow, and no smell.
- *Other uses:* light, and a **dual-fuel** diesel engine, where gas can replace up to **80%** of the diesel.
- H₂S is taken out by passing gas over **iron filings**. Without CO₂ and H₂S it is **bio-CNG**.

### Heat from biomass

| Way | Air | Product |
|---|---|---|
| **Combustion** | Plenty | Heat |
| **Gasification** | **Little** | **Producer gas** |
| **Pyrolysis** | **None** | **Charcoal, bio-oil**, gas |
| **Briquetting** | | Loose husk pressed to solid blocks |

**Gasifier (गैसीफायर).** Wood burns with too little air. So carbon becomes **CO**, not CO₂, and CO can burn again later.

| Zone | Temperature (°C) | What happens |
|---|---|---|
| **Drying** | About 100 | Water leaves |
| **Pyrolysis** | 200 to 600 | Tar and vapour leave; char stays |
| **Oxidation** | **1,200 to 1,400** | Part burns and gives heat |
| **Reduction** | 800 to 1,000 | CO₂ and steam meet hot char and become **CO and H₂** |

<<GASIFIER>>

- **Producer gas** has about **20% CO, 15 to 20% H₂**, 1 to 5% CH₄, and much **nitrogen**. So its heat is low: 1,000 to 1,200 kcal/m³. CO is a **poison** without smell.
- Types: **updraft** (simple, much tar), **downdraft** (**least tar**, so good for engines), **crossdraft** (for charcoal).

### Liquid fuels

| Fuel | From | How |
|---|---|---|
| **Bioethanol, first generation** | Cane juice, molasses, maize | Fermented by **yeast** |
| **Bioethanol, second generation** | **Straw, bagasse** (Panipat plant, 2022) | Cellulose is first broken to sugar |
| **Third generation** | **Algae** | |
| **Biodiesel** | **Jatropha, karanj**, used oil | **Transesterification**: oil with methanol gives biodiesel and **glycerol** |

- **Why not burn the oil as it is?** Plant oil is too thick and blocks the injector. Transesterification makes it thin.
- **Ethanol blending of 20%** in petrol was reached in **2025**.

| Scheme | Year | Point |
|---|---|---|
| **PM-KUSUM** | **2019** | **A** solar plants, **B** stand-alone pumps, **C** solarised grid pumps. Over 9.75 lakh stand-alone pumps by 31 December 2025 |
| **National Policy on Biofuels** | 2018 | Changed in 2022 |
| **SATAT** | 2018 | **Compressed biogas** |
| **GOBARdhan** | 2018 | Dung to gas |
| **National Bioenergy Programme** | 2022, for 2021-26 | Biogas, biomass |
| **PM Surya Ghar** | 2024 | Rooftop solar, 300 units free |
| **International Solar Alliance** | 2015 | **Gurugram** |
| **Global Biofuels Alliance** | 9 September 2023 | New Delhi |

### One-liners: renewable energy

- Main gas in biogas: **methane**. Best C : N ratio: **25 to 30 : 1**.
- KVIC plant has a **floating drum**; Janata and Deenbandhu have a **fixed dome**.
- Wind power depends on the **cube** of wind speed. Betz limit: **59.3%**.
- Solar cell is made of **silicon** and gives **direct** current.
- Burning without air is **pyrolysis**; with little air, **gasification**.
- Biodiesel is made by **transesterification**. By-product: **glycerol**.
- PM-KUSUM is for **solar pumps**. International Solar Alliance: **Gurugram**.

"""

fill = lambda t, **k: re.sub(r"<<([A-Z]+)>>\n\n", lambda m: f"[[fig:{k[m[1]]}]]\n\n" if m[1] in k else "", t)

# the drawing of the four strokes (svg_map_u01_u10) goes after "The four strokes" by itself
AFO_REPLACE = {
    "U09.T00.S01": OVERVIEW,
    "U09.T01.S01": fill(POWER, SHARE=1) + ENGINE + TRACTOR,
    "U09.T01.S02": fill(TILLAGE + SOWING, DRILL=1) + HARVEST + COST,
    "U09.T01.S03": fill(AUTO, ROBOT=1),
    "U09.T02.S05": fill(ENERGY + BIOGAS, COLLECTOR=1, WIND=2, GASIFIER=3),
    "P04.T03.S01": fill(POWER) + ENGINE + TRACTOR + fill(TILLAGE + SOWING, CLASS=1) + HARVEST + COST
                   + fill(ENERGY + BIOGAS, DRYER=2),
    "P04.T03.S02": fill(ERGO, CONO=1),
}
AFO_APPEND = {}
