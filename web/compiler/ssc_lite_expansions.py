"""
SSC-Pattern Detailed Syllabus Modules — Calibrated to Accessible ICAR Level
(Lower difficulty than SSC CGL Tier-2, zero-base friendly, high-scoring Lucent /
Neetu Singh / S.P. Bakshi / Rakesh Yadav topic completeness):

  P01 General Knowledge (+5 lessons):
    - P01.T01.S05 : Easy Physics (SI Units, Measuring Instruments, Motion, Light & Inventions)
    - P01.T01.S06 : Easy Chemistry & Biology (Periodic Table, Everyday pH, Cells, Hormones & Plants)
    - P01.T02.S03D: World Geography & Solar System Basics (Planets, Atmosphere, World Rivers, Deserts, Straits)
    - P01.T02.S04C: Constitution Quick-Sheet (12 Schedules, Top 25 Articles & Key Amendments)
    - P01.T02.S05C: Computer Basics, First in India, City Nicknames & Census 2011 Highlights

  P02 General English (+2 lessons):
    - P02.T01.S01C: Active–Passive Voice & Direct–Indirect Speech Easy Conversion Tables
    - P02.T02.S05 : Confusable Words (Homonyms), Collective Nouns & Irregular Plurals

  P03 Quantitative Aptitude (+2 lessons):
    - P03.T01.S11 : Easy Word-Problem Models — Ages, Trains, Boats & Streams, Pipes & Cisterns
    - P03.T01.S12 : Simplification, Surds & Indices, Number Series & Beginner Data Interpretation
"""

from typing import Any, Dict, List

SSC_P01_LEAVES: Dict[str, Dict[str, Any]] = {
    "P01.T01.S05": {
        "id": "P01.T01.S05",
        "title": "Easy Physics — SI Units, Measuring Instruments, Laws of Motion, Light & Famous Inventions",
        "hindi": "सरल भौतिक विज्ञान — SI मात्रक, मापक यंत्र, गति के नियम एवं प्रमुख आविष्कार",
        "visual": False,
        "searchTerms": [
            "SI units physics SSC GK",
            "measuring instruments barometer hygrometer lactometer seismograph anemometer",
            "Newton laws of motion Archimedes Pascal Ohm",
            "famous scientists inventions discoveries",
            "भौतिक विज्ञान SI मात्रक मापक यंत्र आविष्कार",
        ],
        "markdown": r"""
In SSC-style General Awareness exams, **SI Units**, **Measuring Instruments**, and **Famous Inventions** are the quickest, most direct marks in Physics—requiring zero tough math!

#### 1. Master SI Units Table (Standard International Units)

| Physical Quantity | SI Unit | Symbol | Easy Memory Link |
|---|---|---|---|
| **Length / Distance** | Metre | m | Astronomical distance: **Light Year** (distance light travels in 1 year — *NOT a unit of time!*); **Parsec** (largest!) |
| **Mass** | Kilogram | kg | Weight is a **force** (measured in Newtons, changes on Moon = 1/6th of Earth!), while **Mass stays constant** everywhere! |
| **Force / Weight** | **Newton** | N | $F = m \times a$ |
| **Work / Energy / Heat** | **Joule** | J | Commercial electrical energy = **kWh** ($1\text{ kWh} = 3.6\times 10^6\text{ J}$); Food energy = **Calorie** |
| **Power** | **Watt** | W | $1\text{ Horsepower (HP)} = \mathbf{746\text{ W}}$ (classic exam number!) |
| **Pressure** | **Pascal** | Pa | Atmospheric pressure also measured in **Bar** / **mm of Hg** |
| **Frequency** | **Hertz** | Hz | Audible sound = **20 Hz – 20,000 Hz**; Loudness = **Decibel (dB)** |
| **Electric Current** | **Ampere** | A | Measured by **Ammeter** (connected in **series**) |
| **Voltage / Potential Diff.** | **Volt** | V | Measured by **Voltmeter** (connected in **parallel**) |
| **Electrical Resistance** | **Ohm** | $\Omega$ | $V = IR$ (Ohm's Law) |
| **Electric Charge** | **Coulomb** | C | $Q = I \times t$ |
| **Power of a Lens** | **Dioptre** | D | $P = 1/f(\text{m})$; Convex lens = **+D**, Concave lens = **−D** |
| **Temperature** | **Kelvin** | K | $0\ ^\circ\text{C} = 273.15\text{ K}$; **−40°** is identical in Celsius & Fahrenheit! |

#### 2. 20 Must-Know Measuring Instruments (SSC All-Time Favorites)

| Instrument | What It Measures | Instrument | What It Measures |
|---|---|---|---|
| **Barometer** | Atmospheric pressure (sudden drop = storm!) | **Hygrometer** | Relative **humidity** of air |
| **Hydrometer** | Specific gravity / density of liquids | **Lactometer** | Purity / density of **milk** |
| **Anemometer** | **Wind speed** | **Wind Vane** | Wind direction |
| **Rain Gauge** | Rainfall depth (mm) | **Thermometer** | Temperature (clinical mercury / digital) |
| **Seismograph** | **Earthquake** vibrations (scale: **Richter**) | **Fathometer** | Depth of ocean (using SONAR) |
| **Altimeter** | Altitude / height (aircraft) | **Odometer / Speedometer** | Distance travelled / Instant speed |
| **Sphygmomanometer** | **Blood pressure** (120/80 mmHg) | **Stethoscope** | Heart & lung sounds |
| **Galvanometer** | Detects tiny electric current | **Ammeter / Voltmeter** | Electric current / Voltage |
| **Pyrometer** | Very high temperatures (furnaces/Sun) | **Calorimeter** | Heat quantity exchanged |
| **Luxmeter** | Light intensity / illuminance | **pH Meter** | Acidity or alkalinity (0–14) |

#### 3. Everyday Laws & Famous Discoveries (Direct One-Liners)
- **Newton's 3 Laws:** 1st = **Inertia** (seatbelt); 2nd = **$F=ma$** (catching a cricket ball by pulling hands back reduces impact force); 3rd = **Action–Reaction** (rocket launch, recoil of gun, swimming).
- **Archimedes' Principle:** Upward buoyant force equals the weight of fluid displaced (explains why iron ships float and how lactometers/hydrometers work).
- **Pascal's Law:** Pressure applied to an enclosed fluid transmits equally in all directions (powers **hydraulic brakes & tractor hydraulic lifts**!).
- **Famous Scientists & Milestones:** **Isaac Newton** (Gravity & Laws of Motion), **Michael Faraday** (Electromagnetic induction / Dynamo), **Thomas Edison** (Electric bulb), **Alexander Graham Bell** (Telephone), **Guglielmo Marconi** (Radio), **Wright Brothers** (Aeroplane), **Wilhelm Roentgen** (X-rays), **Marie Curie** (Radium & Polonium — 2 Nobels!), **Albert Einstein** ($E=mc^2$ & Photoelectric Effect), **Sir C.V. Raman** (Raman Effect — 1930 Nobel Prize in Physics, celebrated as **National Science Day on 28 Feb**!), **Jagadish Chandra Bose** (Crescograph — plant growth & radio waves).

#### 4. Light, Mirrors, Lenses & Human Eye Defects (Super-Popular SSC Easy Questions!)

| Mirror / Lens | Everyday Exam Uses | Image Property |
|---|---|---|
| **Concave Mirror** *(converging)* | **Shaving / makeup mirrors**, **dentist mirrors**, **car headlights & torches**, solar cookers | Magnified erect image up close; focused parallel beam from focus. |
| **Convex Mirror** *(diverging)* | **Vehicle rear-view / side mirrors**, street-lamp reflectors | Always forms an **erect, diminished** image with a **wide field of view**! |
| **Convex Lens** *(+D power)* | **Magnifying glass**, camera, corrects **Hypermetropia (Long-sightedness)** | Converges rays onto retina. |
| **Concave Lens** *(−D power)* | Peepholes, corrects **Myopia (Short-sightedness)** | Diverges rays back onto retina. |

- **Color & Scattering One-Liners:** Sky looks **blue** and sunrise/sunset looks **red** due to **Rayleigh Scattering** (red has the **longest wavelength**, scatters least → used in danger/traffic signals!). **Primary colors of light:** **Red, Green, Blue (RGB)**. **Electricity safety:** Fuse wire is connected in **series** on the live wire (alloy of **Lead + Tin** — **high resistance, low melting point**!); household appliances are wired in **parallel** ($220\text{ V}, 50\text{ Hz}$ AC in India).

**Exam trap:** **Hygrometer** measures air **humidity**, whereas **Hydrometer** measures liquid **density**! And **Light Year** is a unit of **DISTANCE**, never time! Also **Myopia (near-sighted)** uses a **Concave lens**, while **Hypermetropia (far-sighted)** uses a **Convex lens**!
""",
    },

    "P01.T01.S06": {
        "id": "P01.T01.S06",
        "title": "Easy Chemistry & Biology — Metals, Everyday pH, Cell Organelles, Human Hormones & Plant Basics",
        "hindi": "सरल रसायन एवं जीव विज्ञान — धातुएँ, दैनिक pH, कोशिकांग, हार्मोन एवं पादप आधार",
        "visual": False,
        "searchTerms": [
            "easy chemistry SSC metals non metals periodic table pH values",
            "cell organelles mitochondria ribosome lysosome chloroplast",
            "human endocrine hormones insulin adrenaline thyroxine",
            "galvanization zinc liquid metal mercury bromine diamond graphite",
            "रसायन जीव विज्ञान कोशिका हार्मोन pH",
        ],
        "markdown": r"""
Clear, direct Chemistry and Biology basics modeled on the SSC syllabus—focused purely on **everyday facts and clean distinctions**, with zero complex equations.

#### 1. Chemistry Superlatives: Metals, Non-Metals & Everyday pH
- **Periodic Table Basics:** **Hydrogen (H)** is the lightest element (#1); **Helium (He)** is a non-flammable noble gas used in weather balloons; **Nitrogen ($\text{N}_2$ ~78%)** and **Oxygen ($\text{O}_2$ ~21%)** make up 99% of dry air (Argon ~0.93%, $\text{CO}_2$ ~0.04%).
- **Top Metal & Non-Metal Superlatives:**
  - **Only liquid metal at room temperature:** **Mercury (Hg)** (used in thermometers).
  - **Only liquid non-metal at room temperature:** **Bromine (Br)**.
  - **Best conductor of electricity:** **Silver (Ag)**, followed by **Copper (Cu)** and **Aluminium (Al)**.
  - **Soft metals cut with a knife & stored under kerosene:** **Sodium (Na)** & **Potassium (K)** (react violently with water/air!).
  - **Hardest natural substance:** **Diamond** (allotrope of Carbon); **Good non-metal conductor of electricity:** **Graphite** (pencil lead — also Carbon!).
  - **Most malleable & ductile metal:** **Gold (Au)**; **Highest melting point metal (bulb filament):** **Tungsten (W)**.
  - **Galvanization (यशदलेपन):** Coating iron with a thin layer of **Zinc (Zn)** to prevent rusting!
  - **Pencil lead contains:** **Graphite** (0% actual lead!). **Matchstick tip:** **Red phosphorus** / potassium chlorate. **Laughing gas:** **Nitrous oxide ($\text{N}_2\text{O}$)**. **Tear gas:** Chloropicrin / CS gas.

| Everyday Substance | Approximate pH | Nature |
|---|---|---|
| **Stomach Acid ($\text{HCl}$)** / **Lemon Juice** | ~1.5–2.2 | Strongly Acidic |
| **Vinegar** / **Tomato** | ~2.8 / ~4.2 | Acidic |
| **Fresh Milk** | ~6.5 | Slightly Acidic (turns more acidic when curd forms!) |
| **Pure Distilled Water** | **7.0** | **Neutral** |
| **Human Blood** / **Tears** | **7.35–7.45** | Slightly Alkaline (Basic) |
| **Baking Soda Solution** / **Milk of Magnesia** | ~8.3 / ~10.5 | Basic (Antacid!) |

#### 2. Cell Biology Made Simple (Famous Cell Nicknames!)
Every living organism is built of cells (**Robert Hooke**, 1665 discovered cells; **Robert Brown** discovered the nucleus):

| Cell Organelle | Famous Exam Nickname | Plain-English Function |
|---|---|---|
| **Nucleus (केंद्रक)** | **Brain / Control Centre** | Holds DNA/chromosomes; directs all cell activities. |
| **Mitochondria** | **Powerhouse of the Cell** | Produces energy currency **ATP** via aerobic respiration (has its own DNA!). |
| **Ribosome** | **Protein Factory** | Synthesizes all cellular proteins (no surrounding membrane). |
| **Lysosome** | **Suicidal Bag (आत्महत्या की थैली)** | Contains digestive enzymes that recycle worn-out parts & destroy pathogens. |
| **Chloroplast** *(Plants only)* | **Kitchen of the Cell** | Contains **Chlorophyll** (central metal atom: **Magnesium — Mg**!) for photosynthesis. |
| **Cell Wall** *(Plants only)* | Rigid Outer Armour | Made of **Cellulose** in plants (**Chitin** in fungi, **Peptidoglycan** in bacteria!). |

#### 3. Human Body Systems & Key Endocrine Hormones (हार्मोन)
- **Digestive Quick Flow:** Mouth (*Salivary amylase* → starch) → Stomach (**HCl** kills germs + *Pepsin* digests protein) → **Liver** produces **Bile** (stored in Gall Bladder — emulsifies fats; contains NO enzymes!) → Small Intestine (main site of complete digestion & **villi** absorption) → Large Intestine (water absorption).
- **Key Hormones & Glands:**

| Gland | Hormone | Easy Function & Disorder |
|---|---|---|
| **Pituitary** *(Master Gland, brain)* | Growth Hormone (GH) | Controls growth (excess = Gigantism; deficiency = Dwarfism) & regulates other glands. |
| **Thyroid** *(Neck)* | **Thyroxine** (needs **Iodine!**) | Regulates metabolism; Iodine deficiency causes **Goitre (घेंघा)**. |
| **Pancreas** *(Mixed gland)* | **Insulin** & Glucagon | **Insulin lowers blood sugar**; lack/resistance causes **Diabetes mellitus**. |
| **Adrenal** *(Above kidneys)* | **Adrenaline** ("Emergency / Fight-or-Flight Hormone") | Raises heart rate, blood pressure & alertness during stress/fear. |
| **Testes / Ovaries** | **Testosterone** / **Oestrogen & Progesterone** | Male and female secondary sexual characteristics & reproduction. |

- **Plant Quick Facts:** **Xylem** transports **Water** (upwards); **Phloem** transports **Food** (both ways). **Photosynthesis** absorbs $\text{CO}_2$ + Water in sunlight to release **$\text{O}_2$** and Glucose. **Stomata** (guarded by guard cells) handle gas exchange and **transpiration**.

#### 4. Important Metal Ores & 5 Plant Hormones (Classic SSC + ICAR Bridge!)
- **Top 8 Metal Ores:** **Aluminium** → **Bauxite** · **Iron** → **Haematite & Magnetite** · **Mercury** → **Cinnabar** · **Lead** → **Galena** · **Zinc** → **Calamine / Zinc Blende** · **Copper** → **Cuprite / Copper Pyrites** · **Uranium** → **Pitchblende** · **Thorium** (abundant in Kerala beach sands!) → **Monazite**.
- **5 Plant Growth Hormones:** **Auxin** (cell elongation & rooting), **Gibberellin** (stem elongation & breaking seed dormancy), **Cytokinin** (cell division & delays leaf ageing), **Abscisic Acid — ABA** ("Stress Hormone" — closes stomata in drought & induces dormancy), **Ethylene** (**ONLY gaseous plant hormone** — **ripens fruits**!).
""",
    },

    "P01.T02.S03D": {
        "id": "P01.T02.S03D",
        "title": "World Geography & Solar System Basics — Planets, Atmosphere, Continents, World Rivers & Deserts",
        "hindi": "विश्व भूगोल एवं सौरमंडल — ग्रह, वायुमंडल की परतें, महाद्वीप, विश्व की नदियाँ एवं मरुस्थल",
        "visual": False,
        "searchTerms": [
            "solar system planets order hottest largest red planet",
            "layers of atmosphere troposphere stratosphere ozone",
            "world geography continents Nile Amazon Sahara Everest Andes",
            "important straits Gibraltar Malacca Hormuz Bering grasslands Prairies Pampas",
            "सौरमंडल ग्रह वायुमंडल विश्व भूगोल",
        ],
        "markdown": r"""
SSC-pattern General Knowledge regularly includes **2–3 very straightforward questions** on the **Solar System, Earth's Atmosphere, and World Geography superlatives**. Keep these crisp tables handy!

#### 1. The Solar System (सौरमंडल — 8 Planets in Order)
**Memory aid:** **"My Very Educated Mother Just Served Us Noodles"** → **M**ercury · **V**enus · **E**arth · **M**ars *(Inner Rocky Planets)* | *Asteroid Belt* | **J**upiter · **S**aturn · **U**ranus · **N**eptune *(Outer Gas/Ice Giants)*. *(Pluto was reclassified as a **Dwarf Planet** in 2006!)*

| Planet | Top Exam Superlatives |
|---|---|
| **Mercury (बुध)** | Closest to Sun, **smallest planet**, shortest year (88 days), **zero moons**. |
| **Venus (शुक्र)** | **Hottest planet** (thick $\text{CO}_2$ greenhouse!), **Brightest** ("Morning & Evening Star"), **Earth's Twin**, rotates **East to West (clockwise)**, zero moons. |
| **Earth (पृथ्वी)** | **"Blue Planet"**, densest planet, 1 natural satellite (**Moon**), tilted at **$23.5^\circ$** (causes **seasons**!). |
| **Mars (मंगल)** | **"Red Planet"** (iron oxide dust), 2 moons (*Phobos & Deimos*), home to tallest volcano *Olympus Mons*. |
| **Jupiter (बृहस्पति)** | **Largest planet**, fastest rotation (~10 hrs), Great Red Spot, largest moon **Ganymede**. |
| **Saturn (शनि)** | Iconic bright ice rings, lowest density (less than water!), largest moon **Titan**. |
| **Uranus (अरुण)** | Rotates on its side & **East to West** (like Venus!). |
| **Neptune (वरुण)** | Farthest, coldest windy blue ice giant, longest year (~165 Earth years). |

- **Earth's Motions:** **Rotation** (24 hrs on axis) causes **Day & Night**; **Revolution** (365¼ days around Sun + $23.5^\circ$ tilt) causes **Seasons**.
- **Key Solar Dates (Northern Hemisphere):** **21 June** = Summer Solstice (**longest day** — Sun directly over Tropic of Cancer); **22 December** = Winter Solstice (shortest day — Sun over Tropic of Capricorn); **21 March & 23 September** = **Equinoxes** (equal day & night worldwide!).
- **Eclipses:** **Solar Eclipse** = Moon comes between Sun & Earth (New Moon); **Lunar Eclipse** = Earth comes between Sun & Moon (Full Moon).

#### 2. Five Layers of Earth's Atmosphere (Bottom to Top)
**Memory aid:** **"Trust Me In The Exam"** (bottom-up: **T**roposphere → **S**tratosphere → **M**esosphere → **T**hermosphere → **E**xosphere — *"The Smart Mouse Takes Eggs"*):

| Layer | Height | Signature Exam Fact |
|---|---|---|
| **1. Troposphere (क्षोभमंडल)** | 0–12 km | **ALL weather phenomena** (clouds, rain, storms, monsoon) happen here; temperature drops with height ($6.5\ ^\circ\text{C/km}$). |
| **2. Stratosphere (समतापमंडल)** | 12–50 km | Contains the **Ozone Layer ($\text{O}_3$)** absorbing harmful UV rays; **ideal for jet aircraft** (calm, cloud-free!). |
| **3. Mesosphere (मध्यमंडल)** | 50–80 km | **Coldest layer**; **meteors burn up** here ("shooting stars"). |
| **4. Thermosphere / Ionosphere** | 80–400 km | Reflects **radio waves** back to Earth; **Auroras** occur here. |
| **5. Exosphere (बहिर्मंडल)** | $>400\text{ km}$ | Outermost thin layer merging into outer space (satellites orbit here). |

#### 3. World Geography Superlatives (Direct SSC One-Liners)
- **7 Continents (Largest → Smallest):** **Asia → Africa → North America → South America → Antarctica → Europe → Australia**.
- **5 Oceans (Largest → Smallest):** **Pacific** (largest & deepest — **Mariana Trench**) → **Atlantic** (S-shaped, busiest trade) → **Indian** → **Southern** → **Arctic** (smallest).
- **World Rivers:** **Nile** (Africa — longest river); **Amazon** (South America — largest by water volume); **Yangtze** (longest in Asia, China).
- **World Mountains:** **Andes** (South America — longest mountain range); **Himalayas** (Asia — highest: Mt. Everest 8,848.86 m); **Alps** (Europe); **Rockies** (North America); **Atlas** (Africa).
- **World Deserts:** **Sahara** (Africa — largest hot desert); **Gobi** (cold desert, Mongolia/China); **Atacama** (Chile — driest desert on Earth); **Kalahari** (Southern Africa); **Thar** (India–Pakistan).
- **Famous Grasslands (Very Popular SSC Match-the-Following!):** **Prairies** (North America), **Pampas** (Argentina/South America), **Steppes** (Eurasia), **Savanna** (Tropical Africa), **Veld** (South Africa), **Downs** (Australia), **Canterbury** (New Zealand).
- **Key World Straits & Canals:** **Suez Canal** (connects Mediterranean Sea ↔ Red Sea, cuts India–Europe voyage!); **Panama Canal** (Atlantic ↔ Pacific); **Strait of Malacca** (Indian Ocean ↔ South China Sea); **Strait of Gibraltar** (Europe/Spain ↔ Africa/Morocco); **Strait of Hormuz** (Persian Gulf oil route); **Bering Strait** (Asia/Russia ↔ North America/Alaska — International Date Line $180^\circ$ passes through it!).

#### 4. Earth's Latitudes, Indian Standard Time (IST), Rock Types & World Water Superlatives
- **Key Latitudes:** **Equator ($0^\circ$)**, **Tropic of Cancer ($23.5^\circ\text{ N}$)** (passes through **8 Indian states**: *Gujarat, Rajasthan, MP, Chhattisgarh, Jharkhand, West Bengal, Tripura, Mizoram*), **Tropic of Capricorn ($23.5^\circ\text{ S}$)**.
- **Indian Standard Time (IST):** Based on **$82.5^\circ\text{ E}$ longitude** passing through **Mirzapur (near Prayagraj, UP)** — **UTC $+ 5\text{ hours } 30\text{ minutes}$** (passes through 5 states: *UP, MP, Chhattisgarh, Odisha, Andhra Pradesh*).
- **3 Rock Types:** **Igneous** (cooled magma — *Granite, Basalt*; "primary rocks", no fossils), **Sedimentary** (layered deposits — *Sandstone, Limestone, Coal*; **contain fossils!**), **Metamorphic** (transformed by heat & pressure — *Marble from Limestone, Slate from Shale, Diamond from Coal*).
- **World Lakes & Waterfalls:** Largest lake (saltwater) = **Caspian Sea**; Largest freshwater lake by area = **Lake Superior** (USA–Canada); Deepest lake = **Lake Baikal** (Russia); Highest waterfall = **Angel Falls** (Venezuela).
""",
    },

    "P01.T02.S04C": {
        "id": "P01.T02.S04C",
        "title": "Indian Constitution Quick-Sheet — All 12 Schedules, Top 25 Articles & Landmark Amendments",
        "hindi": "भारतीय संविधान त्वरित सारणी — सभी 12 अनुसूचियाँ, प्रमुख 25 अनुच्छेद एवं संशोधन",
        "visual": False,
        "searchTerms": [
            "12 schedules Indian constitution TEARS OF OLD PM",
            "important articles Indian constitution SSC",
            "constitutional amendments 42nd 44th 52nd 61st 73rd 74th 86th 101st 106th",
            "संविधान की 12 अनुसूचियाँ महत्वपूर्ण अनुच्छेद संशोधन",
        ],
        "markdown": r"""
This one-page SSC Polity cheat-sheet puts **all 12 Schedules**, the **25 most frequently tested Articles**, and the **10 landmark Amendments** in one effortless memory grid.

#### 1. All 12 Schedules of the Indian Constitution (`TEARS OF OLD PM`)
**Memory aid:** Read the first letters of **"T-E-A-R-S  O-F  O-L-D  P-M"**!

| # | Letter | Schedule Subject |
|---|---|---|
| **1** | **T** | **T**erritories — Names of the 28 States & 8 Union Territories |
| **2** | **E** | **E**moluments — Salaries & allowances of President, Governors, Judges, Speakers |
| **3** | **A** | **A**ffirmations & Oaths of office |
| **4** | **R** | **R**ajya Sabha seat allocation among States & UTs |
| **5** | **S** | **S**cheduled Areas & Scheduled Tribes administration (general) |
| **6** | **O** | **O**ther Tribal Areas — **4 NE States: Assam, Meghalaya, Tripura, Mizoram (*AMTM*)** |
| **7** | **F** | **F**ederal Lists — **Union List** (Defence, Railways), **State List** (**Agriculture**, Police), **Concurrent List** (Education, Forests) |
| **8** | **O** | **O**fficial / Scheduled Languages (**22 languages**) |
| **9** | **L** | **L**and Reforms & Zamindari abolition laws (added by 1st Amendment, 1951) |
| **10** | **D** | **D**efection — **Anti-Defection Law** (52nd Amendment, 1985) |
| **11** | **P** | **P**anchayats — 29 rural subjects (73rd Amendment, 1992) |
| **12** | **M** | **M**unicipalities — 18 urban subjects (74th Amendment, 1992) |

#### 2. Top 20 High-Probability Articles & 10 Landmark Amendments

| Amendment / Year | Landmark Change (Easy One-Liner) |
|---|---|
| **1st (1951)** | Added **9th Schedule** (land reforms & zamindari abolition). |
| **42nd (1976)** | **"Mini-Constitution"**: added *Socialist, Secular, Integrity* to Preamble + **Fundamental Duties (Art. 51A)**. |
| **44th (1978)** | Moved **Right to Property** to **Art. 300A** (legal right); protected Art. 20 & 21 during Emergency. |
| **52nd (1985)** | Added **10th Schedule** (Anti-Defection Law). |
| **61st (1989)** | Lowered **voting age from 21 to 18 years**! |
| **73rd & 74th (1992)** | Constitutional status to **Panchayati Raj (11th Sch.)** & **Municipalities (12th Sch.)**. |
| **86th (2002)** | Made **Free & Compulsory Education (6–14 yrs)** a Fundamental Right (**Art. 21A**). |
| **101st (2016/17)** | Introduced **GST (Goods & Services Tax)** & GST Council (**Art. 279A**). |
| **103rd (2019)** | **10% EWS (Economically Weaker Sections)** reservation. |
| **106th (2023)** | **Nari Shakti Vandan Adhiniyam** — **33% Women's Reservation** in Lok Sabha & State Assemblies. |

**Key Articles to Recognize Instantly:** **Art. 14** (Equality), **Art. 17** (Untouchability abolished), **Art. 19** (6 Freedoms), **Art. 21** (Life & Liberty), **Art. 21A** (Education), **Art. 32** (SC Writs), **Art. 40** (Panchayats), **Art. 44** (UCC), **Art. 48** (Agriculture & Animal Husbandry), **Art. 51A** (Fundamental Duties), **Art. 76** (Attorney General), **Art. 110** (Money Bill), **Art. 112** (Union Budget), **Art. 123** (President's Ordinance), **Art. 148** (CAG), **Art. 280** (Finance Commission), **Art. 324** (Election Commission), **Art. 352 / 356 / 360** (Emergencies), **Art. 368** (Constitutional Amendment Power).

#### 3. Borrowed Features of the Indian Constitution (Top SSC Match Table!)

| Source Country | Signature Borrowed Features |
|---|---|
| **United Kingdom (UK)** | **Parliamentary System**, Rule of Law, **Single Citizenship**, Cabinet System, Bicameralism, Writs. |
| **United States (USA)** | **Fundamental Rights**, Independent Judiciary, **Judicial Review**, Impeachment of President, Preamble idea. |
| **Ireland** | **Directive Principles of State Policy (DPSP)**, President's election method, Rajya Sabha nominations. |
| **Canada** | **Federation with a Strong Centre**, Residuary powers with Centre, Appointment of State Governors. |
| **USSR (Russia)** | **Fundamental Duties (Art. 51A)**, ideals of Social/Economic/Political Justice in Preamble. |
| **Australia** | **Concurrent List**, Joint Sitting of both Houses (Art. 108), Freedom of trade. |
| **Germany (Weimar)** | Suspension of Fundamental Rights during **Emergency**. |
| **South Africa** | **Constitutional Amendment Procedure (Art. 368)** & Election of Rajya Sabha members. |
| **France** | **Republic**, ideals of **Liberty, Equality & Fraternity** in Preamble. |

- **Constitutional vs Non-Constitutional Bodies (1-Second Check):** **Constitutional** (named in an Article): *Election Commission (324), UPSC (315), CAG (148), Finance Commission (280), GST Council (279A), Attorney General (76)*. **Non-Constitutional / Statutory:** *NITI Aayog (executive body, replaced Planning Commission on 1 Jan 2015), NHRC, SEBI, RBI, NABARD, Lokpal*.
""",
    },

    "P01.T02.S05C": {
        "id": "P01.T02.S05C",
        "title": "Computer Basics, 'First in India', City Nicknames & Census 2011 Highlights (SSC Easy-Marks Bank)",
        "hindi": "कंप्यूटर आधारभूत ज्ञान, भारत में प्रथम, शहरों के उपनाम एवं जनगणना 2011",
        "visual": False,
        "searchTerms": [
            "computer basics CPU RAM ROM HTTP URL LAN WAN shortcuts",
            "first in India male female president prime minister astronaut",
            "Indian city nicknames Pink City Silicon Valley Manchester",
            "Census 2011 India literacy sex ratio population density",
            "कंप्यूटर भारत में प्रथम शहरों के उपनाम जनगणना 2011",
        ],
        "markdown": r"""
These four short lists are classic **SSC easy-scoring Static GK** topics—clean facts that take 10 minutes to learn and pay off repeatedly.

#### 1. Computer & Digital Awareness Basics (कंप्यूटर ज्ञान)
- **Father of Computer:** **Charles Babbage**; **Father of Modern Computer Science:** **Alan Turing**; **World's 1st Supercomputer (India's 1st):** India's first indigenous supercomputer was **PARAM 8000** (C-DAC, Pune, 1991, Dr. Vijay Bhatkar).
- **CPU (Central Processing Unit — "Brain of Computer"):** Contains **ALU** (Arithmetic Logic Unit) + **CU** (Control Unit) + Registers.
- **Memory Units:** $1\text{ Byte} = 8\text{ Bits}$ ($4\text{ Bits} = 1\text{ Nibble}$); $1\text{ KB} = 1024\text{ Bytes}$; $\text{KB} \rightarrow \text{MB} \rightarrow \text{GB} \rightarrow \text{TB} \rightarrow \text{PB}$.
- **RAM vs ROM:** **RAM** (Random Access Memory) is **volatile** (erased when power turns off); **ROM** (Read-Only Memory) is **non-volatile** (stores startup BIOS permanently).
- **Input vs Output:** Input = *Keyboard, Mouse, Scanner, Microphone, Barcode/OMR/OCR reader*; Output = *Monitor, Printer, Speaker, Plotter*.
- **Internet & Security Acronyms:** **HTTP / HTTPS** (*HyperText Transfer Protocol Secure*), **URL** (*Uniform Resource Locator*), **HTML** (*HyperText Markup Language*), **LAN / MAN / WAN** (*Local / Metropolitan / Wide Area Network*), **PDF** (*Portable Document Format*), **Wi-Fi** (*Wireless Fidelity*), **Phishing** (fake emails/links stealing passwords), **Firewall** (blocks unauthorized network access).
- **5 Generations of Computers:** **1st** = Vacuum Tubes · **2nd** = Transistors · **3rd** = Integrated Circuits (IC) · **4th** = Microprocessors (VLSI) · **5th** = Artificial Intelligence (ULSI).
- **Essential Keyboard Shortcuts:** `Ctrl+C` (Copy), `Ctrl+V` (Paste), `Ctrl+X` (Cut), `Ctrl+Z` (Undo), `Ctrl+Y` (Redo), `Ctrl+A` (Select All), `Ctrl+F` (Find), `Ctrl+S` (Save), `Ctrl+P` (Print), `Alt+Tab` (Switch Window), `F5` (Refresh / Slide Show).

#### 2. "First in India" High-Frequency Milestones (भारत में प्रथम)

| Milestone | Pioneer | Milestone | Pioneer |
|---|---|---|---|
| **1st President of India** | Dr. Rajendra Prasad | **1st Woman President** | Pratibha Patil *(2nd & 1st Tribal: Droupadi Murmu)* |
| **1st Prime Minister** | Jawaharlal Nehru | **1st Woman Prime Minister** | Indira Gandhi |
| **1st Chief Justice of India** | H.J. Kania | **1st Woman SC Judge** | Justice M. Fathima Beevi |
| **1st Woman Governor (State)** | Sarojini Naidu (UP) | **1st Woman Chief Minister** | Sucheta Kripalani (UP) |
| **1st Woman IPS Officer** | Kiran Bedi | **1st Indian in Space** | Wing Cdr. **Rakesh Sharma** (1984) |
| **1st Indian Woman in Space** | **Kalpana Chawla** | **1st Indian Woman to Climb Everest** | **Bachendri Pal** (1984) |
| **1st Indian Nobel Laureate** | Rabindranath Tagore (1913) | **1st Individual Olympic Gold** | **Abhinav Bindra** (2008) *(1st Athletics: Neeraj Chopra, 2021)* |
| **1st Chief Election Commissioner** | Sukumar Sen | **1st Lok Sabha Speaker** | G.V. Mavalankar |

#### 3. Famous Indian City & State Nicknames (शहरों के उपनाम)
- **Pink City:** Jaipur · **Blue City / Sun City:** Jodhpur · **City of Lakes:** Udaipur (also Bhopal).
- **Silicon Valley / Garden City of India:** Bengaluru · **City of Pearls:** Hyderabad · **Queen of the Arabian Sea:** Kochi.
- **Spice Garden of India:** **Kerala** · **Sugar Bowl of India:** **Uttar Pradesh** · **Granary / Breadbasket of India:** **Punjab**.
- **Manchester of India:** Ahmedabad · **Manchester of South India:** Coimbatore · **Orange City:** Nagpur · **City of Joy:** Kolkata · **Steel City:** Jamshedpur · **Scotland of the East:** Shillong · **Detroit of India:** Chennai.

#### 4. India Census 2011 Snapshot (Official Reference Baseline)
- **Total Population (2011):** **121.08 Crore** (17.5% of world); **Overall Literacy:** **74.04%** (Male 82.14%, Female 65.46%); **Sex Ratio:** **943 females per 1,000 males**; **Population Density:** **382 persons/km²**.
- **Highest vs Lowest States (2011):**
  - **Literacy:** Highest **Kerala** (94.0%) · Lowest **Bihar** (61.8%).
  - **Sex Ratio:** Highest **Kerala** (1,084) · Lowest **Haryana** (879).
  - **Population Density:** Highest **Bihar** (1,106/km²) · Lowest **Arunachal Pradesh** (17/km²).
""",
    },
}

SSC_P01_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Easy Physics — SI units",
        "leafId": "P01.T01.S05",
        "stem": "A 'Light Year' is an astronomical unit used to measure:",
        "options": [
            {"label": "A", "text": "Time"},
            {"label": "B", "text": "Distance"},
            {"label": "C", "text": "Brightness of stars"},
            {"label": "D", "text": "Speed of light"},
        ],
        "answer": "B",
        "explanation": "A light year is the distance travelled by light in vacuum in one year (~9.46 × 10¹² km), NOT a unit of time.",
    },
    {
        "topic": "Easy Physics — Measuring instruments",
        "leafId": "P01.T01.S05",
        "stem": "Which instrument measures relative humidity of the atmosphere, and which measures the purity/density of milk?",
        "options": [
            {"label": "A", "text": "Barometer; Anemometer"},
            {"label": "B", "text": "Hygrometer; Lactometer"},
            {"label": "C", "text": "Hydrometer; Seismograph"},
            {"label": "D", "text": "Altimeter; Pyrometer"},
        ],
        "answer": "B",
        "explanation": "A hygrometer measures air humidity (do not confuse with hydrometer for liquid density), and a lactometer checks milk density/purity.",
    },
    {
        "topic": "Easy Chemistry — Metals & galvanization",
        "leafId": "P01.T01.S06",
        "stem": "In the process of galvanization, iron sheets are coated with a thin protective layer of which metal to prevent rusting?",
        "options": [
            {"label": "A", "text": "Copper"},
            {"label": "B", "text": "Zinc"},
            {"label": "C", "text": "Tin"},
            {"label": "D", "text": "Mercury"},
        ],
        "answer": "B",
        "explanation": "Galvanization coats iron/steel with Zinc (Zn) to prevent corrosion and rusting.",
    },
    {
        "topic": "Easy Biology — Cell organelles",
        "leafId": "P01.T01.S06",
        "stem": "Which cell organelle is popularly known as the 'Powerhouse of the Cell' because it generates ATP energy?",
        "options": [
            {"label": "A", "text": "Ribosome"},
            {"label": "B", "text": "Lysosome"},
            {"label": "C", "text": "Mitochondria"},
            {"label": "D", "text": "Golgi body"},
        ],
        "answer": "C",
        "explanation": "Mitochondria generate ATP during aerobic respiration. Ribosomes = protein factory; Lysosomes = suicidal bags.",
    },
    {
        "topic": "World Geography — Solar System",
        "leafId": "P01.T02.S03D",
        "stem": "Which is the HOTTEST planet in our Solar System due to its thick carbon-dioxide atmosphere?",
        "options": [
            {"label": "A", "text": "Mercury"},
            {"label": "B", "text": "Venus"},
            {"label": "C", "text": "Mars"},
            {"label": "D", "text": "Jupiter"},
        ],
        "answer": "B",
        "explanation": "Even though Mercury is closest to the Sun, Venus is hotter (~465 °C) because of its dense CO₂ greenhouse atmosphere.",
    },
    {
        "topic": "World Geography — Atmosphere layers",
        "leafId": "P01.T02.S03D",
        "stem": "In which atmospheric layer is the protective Ozone Layer primarily found?",
        "options": [
            {"label": "A", "text": "Troposphere"},
            {"label": "B", "text": "Stratosphere"},
            {"label": "C", "text": "Mesosphere"},
            {"label": "D", "text": "Exosphere"},
        ],
        "answer": "B",
        "explanation": "The Ozone Layer sits in the Stratosphere (12–50 km), while clouds and weather occur below in the Troposphere.",
    },
    {
        "topic": "Polity Quick-Sheet — 12 Schedules",
        "leafId": "P01.T02.S04C",
        "stem": "Under the Seventh Schedule of the Indian Constitution, 'Agriculture' falls primarily under which List?",
        "options": [
            {"label": "A", "text": "Union List"},
            {"label": "B", "text": "State List"},
            {"label": "C", "text": "Concurrent List"},
            {"label": "D", "text": "Residuary List"},
        ],
        "answer": "B",
        "explanation": "Agriculture is a State subject under the State List of the 7th Schedule (while Forests and Education are in the Concurrent List).",
    },
    {
        "topic": "Polity Quick-Sheet — Amendments",
        "leafId": "P01.T02.S04C",
        "stem": "Which Constitutional Amendment lowered India's minimum voting age from 21 years to 18 years?",
        "options": [
            {"label": "A", "text": "42nd Amendment"},
            {"label": "B", "text": "52nd Amendment"},
            {"label": "C", "text": "61st Amendment"},
            {"label": "D", "text": "73rd Amendment"},
        ],
        "answer": "C",
        "explanation": "The 61st Amendment Act (1989) reduced the voting age for Lok Sabha and Assembly elections from 21 to 18.",
    },
    {
        "topic": "Computer Basics",
        "leafId": "P01.T02.S05C",
        "stem": "Which type of computer memory is VOLATILE (loses all stored data as soon as the computer is switched off)?",
        "options": [
            {"label": "A", "text": "ROM"},
            {"label": "B", "text": "RAM"},
            {"label": "C", "text": "Hard Disk / SSD"},
            {"label": "D", "text": "Pen Drive"},
        ],
        "answer": "B",
        "explanation": "RAM (Random Access Memory) is temporary/volatile working memory, whereas ROM and SSD/Hard Disks retain data without power.",
    },
    {
        "topic": "Census 2011 & Static GK",
        "leafId": "P01.T02.S05C",
        "stem": "According to the 2011 Census of India, which state had the HIGHEST literacy rate and highest sex ratio?",
        "options": [
            {"label": "A", "text": "Tamil Nadu"},
            {"label": "B", "text": "Kerala"},
            {"label": "C", "text": "Goa"},
            {"label": "D", "text": "Mizoram"},
        ],
        "answer": "B",
        "explanation": "Kerala recorded India's highest literacy rate (94.0%) and highest sex ratio (1,084 females per 1,000 males) in Census 2011.",
    },
]

# =============================================================================
# SSC-LITE GENERAL ENGLISH ADDITIONS (+2 Lessons, +8 MCQs)
# =============================================================================

SSC_P02_LEAVES: Dict[str, Dict[str, Any]] = {
    "P02.T01.S01C": {
        "id": "P02.T01.S01C",
        "title": "Active–Passive Voice & Direct–Indirect Speech — Zero-Mistake Conversion Tables",
        "hindi": "वाच्य परिवर्तन (Active–Passive) एवं प्रत्यक्ष–अप्रत्यक्ष कथन (Narration) आसान सारणी",
        "visual": False,
        "searchTerms": [
            "active passive voice rules conversion table SSC easy",
            "direct indirect speech narration rules tense change table",
            "imperative passive Let be question passive who by whom",
            "वाच्य परिवर्तन नरेशन नियम",
        ],
        "markdown": r"""
In SSC-pattern papers, **Active–Passive Voice** and **Direct–Indirect Narration** are **100% mechanical free marks**—never change tense in Voice, and always backshift tense in Narration (when the reporting verb is past)!

#### 1. Active → Passive Golden Rule (Tense NEVER Changes!)
**Formula:** `Object → New Subject + [Form of BE matching original tense] + V3 (Past Participle) + by + Original Subject`.

| Tense | Active Verb Clue | Passive Helper + V3 (Spot This Instantly!) |
|---|---|---|
| **Present Simple** | `V1 / V1+s` (*writes*) | **`is / am / are + V3`** (*is written*) |
| **Past Simple** | `V2` (*wrote*) | **`was / were + V3`** (*was written*) |
| **Present Continuous** | `is/am/are + V-ing` | **`is / am / are + BEING + V3`** |
| **Past Continuous** | `was/were + V-ing` | **`was / were + BEING + V3`** |
| **Present Perfect** | `has/have + V3` | **`has / have + BEEN + V3`** |
| **Past Perfect** | `had + V3` | **`had + BEEN + V3`** |
| **Modals / Future** | `will/can/must/should + V1` | **`modal + BE + V3`** (*will be written*) |
| **Imperative (Command)** | *Open the window.* | **`Let + object + be + V3`** (*Let the window be opened.*) |
| **Question with `Who`** | *Who broke the beaker?* | **`By whom + aux + obj + V3?`** (*By whom was the beaker broken?*) |

**3-Second Exam Elimination Trick:** Spot **`-ing`** in Active → the Passive MUST contain **`being`**. Spot **`has/have/had`** → Passive MUST contain **`been`**. Eliminate 2–3 wrong options in two seconds!

#### 2. Direct → Indirect Speech (Narration) Instant Backshift Grid
When the reporting verb is in **Past Tense** (*He said / She asked*):

| Direct Speech | Changes To (Indirect Speech) | Direct Time/Place Word | Changes To |
|---|---|---|---|
| `V1 / do / does` | **`V2 / did`** | `now` / `here` | **`then`** / **`there`** |
| `is / am / are` | **`was / were`** | `this` / `these` | **`that`** / **`those`** |
| `has / have` | **`had`** | `today` | **`that day`** |
| `V2` (Past Simple) | **`had + V3`** (Past Perfect) | `yesterday` | **`the previous day`** |
| `was / were` | **`had been`** | `tomorrow` | **`the next day`** |
| `will / shall / can / may` | **`would / should / could / might`** | `ago` | **`before`** |

- **3 Unbreakable Narration Rules:**
  1. **Universal Truth NEVER changes tense:** *She said, "The Sun rises in the east."* → *She said that the Sun **rises** in the east.*
  2. **Questions lose question-mark inversion:** *He asked, "Where are you going?"* → *He asked where **I was going**.* (NOT *where was I going*!)
  3. **Yes/No questions add `if / whether`** (never `that if`!).
  4. **Exclamations & Wishes:** *Alas!* → *exclaimed with sorrow*; *Hurrah!* → *exclaimed with joy*; *"May you succeed!"* → *prayed/wished that I **might** succeed*.

#### 3. Quick Solved Before → After Practice Bank (Voice & Narration)
- **Passive (Past Simple):** *The farmer harvested wheat.* → *Wheat **was harvested** by the farmer.*
- **Passive (Present Perfect):** *ICAR has released a new pulse variety.* → *A new pulse variety **has been released** by ICAR.*
- **Passive (Modal):** *You must follow the dosage.* → *The dosage **must be followed** by you.*
- **Passive (`Please` Request):** *Please submit the sample.* → ***You are requested to** submit the sample.*
- **Passive (No `by` — Fixed Preposition!):** *I know her* → *She is **known to** me* (NOT *by me*!) · *The jug contains water* → *Water is **contained in** the jug* · *His result surprised me* → *I was **surprised at** his result*.
- **Narration (Past Simple → Past Perfect):** *Riya said, "I finished the test yesterday."* → *Riya said that she **had finished** the test **the previous day**.*
""",
    },

    "P02.T02.S05": {
        "id": "P02.T02.S05",
        "title": "Confusable Words (Homonyms), Collective Nouns & Irregular Plurals (SSC Easy-Score Bank)",
        "hindi": "समान ध्वनि वाले भ्रमित शब्द, समूहवाचक संज्ञाएँ एवं अनियमित बहुवचन",
        "visual": False,
        "searchTerms": [
            "confusable words homonyms paronyms adapt adopt adept desert dessert",
            "collective nouns pride of lions school of fish swarm of bees fleet",
            "irregular plurals criterion criteria phenomenon phenomena datum data bacterium",
            "समूहवाचक संज्ञा अनियमित बहुवचन",
        ],
        "markdown": r"""
#### 1. 25 Easy-to-Confuse Exam Word Pairs (Homonyms / Paronyms)

| Word Pair | Crisp Distinction |
|---|---|
| **Accept / Except** | **Accept** = receive/agree · **Except** = excluding (*Everyone came except Ravi*) |
| **Adapt / Adopt / Adept** | **Adapt** = adjust to environment · **Adopt** = take as one's own · **Adept** = highly skilled! |
| **Allusion / Illusion** | **Allusion** = indirect reference · **Illusion** = false visual perception (mirage) |
| **Altar / Alter** | **Altar** = sacred worship table · **Alter** = change/modify |
| **Ascent / Assent** | **Ascent** = upward climb · **Assent** = official agreement/approval |
| **Bare / Bear** | **Bare** = uncovered · **Bear** = tolerate / carry / animal |
| **Birth / Berth** | **Birth** = being born · **Berth** = sleeping seat in a train/ship |
| **Brake / Break** | **Brake** = stops a vehicle · **Break** = shatter / pause |
| **Cite / Site / Sight** | **Cite** = quote as proof · **Site** = location/place · **Sight** = vision/view |
| **Coarse / Course** | **Coarse** = rough texture · **Course** = path / study syllabus |
| **Desert / Dessert** | **Desert** = sandy dry land (or abandon) · **Dessert** = sweet dish after dinner (**2 s's = Sweet Stuff!**) |
| **Elicit / Illicit** | **Elicit** = draw out a response · **Illicit** = illegal / unlawful |
| **Emigrate / Immigrate** | **E**migrate = **E**xit one's country · **I**mmigrate = move **I**nto a new country |
| **Eminent / Imminent** | **Eminent** = famous/distinguished · **Imminent** = about to happen very soon |
| **Fair / Fare** | **Fair** = just / exhibition · **Fare** = travel ticket price |
| **Historic / Historical** | **Historic** = famously important · **Historical** = related to past history |
| **Ingenious / Ingenuous** | **Ingenious** = clever/inventive · **Ingenuous** = innocent/candid |
| **Moral / Morale** | **Moral** = ethical lesson · **Morale** = team confidence & spirit |
| **Peace / Piece** | **Peace** = calm/no war · **Piece** = a portion/part |
| **Personal / Personnel** | **Personal** = private · **Personnel** = staff/employees of an organization |
| **Prescribe / Proscribe** | **Prescribe** = recommend medicine/rule · **Proscribe** = officially ban/forbid |
| **Raise / Rise** | **Raise** takes an object (*raise your hand*) · **Rise** needs no object (*the Sun rises*) |
| **Weather / Whether** | **Weather** = climate/rain · **Whether** = expressing choice (*if*) |

#### 2. High-Frequency Collective Nouns & Scientific Irregular Plurals
- **Collective Nouns:** A **pride** of lions · A **pack** of wolves/cards · A **herd** of cattle/elephants · A **flock** of birds/sheep · A **school / shoal** of fish · A **swarm** of bees/locusts · A **colony** of ants · A **bouquet** of flowers · A **fleet** of ships · A **constellation** of stars · An **archipelago** of islands · A **jury** of judges · A **choir** of singers · A **troupe** of dancers.
- **Scientific Irregular Plurals (Very Common in Agriculture & Science!):**
  - *Bacterium → **Bacteria*** · *Datum → **Data*** · *Medium → **Media*** · *Stratum → **Strata***
  - *Criterion → **Criteria*** · *Phenomenon → **Phenomena*** · *Fungus → **Fungi*** · *Radius → **Radii*** · *Focus → **Foci***
  - *Analysis → **Analyses*** · *Axis → **Axes*** · *Basis → **Bases*** · *Crisis → **Crises*** · *Hypothesis → **Hypotheses***
  - *Sheep / Deer / Fish / Species / Series* → **Same spelling** in singular & plural!
""",
    },
}

SSC_P02_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Active–Passive Voice (Continuous)",
        "leafId": "P02.T01.S01C",
        "stem": "Convert into Passive Voice: 'The scientists are testing the new wheat variety.'",
        "options": [
            {"label": "A", "text": "The new wheat variety was tested by the scientists."},
            {"label": "B", "text": "The new wheat variety is being tested by the scientists."},
            {"label": "C", "text": "The new wheat variety has been tested by the scientists."},
            {"label": "D", "text": "The new wheat variety will be tested by the scientists."},
        ],
        "answer": "B",
        "explanation": "Present Continuous ('are testing') keeps Present tense and adds 'being + V3' → 'is being tested'.",
    },
    {
        "topic": "Direct–Indirect Narration (Question)",
        "leafId": "P02.T01.S01C",
        "stem": "Convert into Indirect Speech: He asked me, 'Where do you live?'",
        "options": [
            {"label": "A", "text": "He asked me where did I live."},
            {"label": "B", "text": "He asked me that where I lived."},
            {"label": "C", "text": "He asked me where I lived."},
            {"label": "D", "text": "He asked me where do I live."},
        ],
        "answer": "C",
        "explanation": "Indirect Wh-questions drop 'do/did', never add 'that', backshift tense, and use normal statement order ('where I lived').",
    },
    {
        "topic": "Confusable Words — Adapt / Adopt / Adept",
        "leafId": "P02.T02.S05",
        "stem": "Dryland crops must _____ to low moisture, while farmers should _____ improved drought-tolerant varieties.",
        "options": [
            {"label": "A", "text": "adopt; adapt"},
            {"label": "B", "text": "adapt; adopt"},
            {"label": "C", "text": "adept; adapt"},
            {"label": "D", "text": "adopt; adept"},
        ],
        "answer": "B",
        "explanation": "'Adapt' means adjust to conditions; 'adopt' means take up/accept; 'adept' is an adjective meaning skilled.",
    },
    {
        "topic": "Irregular Scientific Plurals",
        "leafId": "P02.T02.S05",
        "stem": "Which singular → plural pair is CORRECT?",
        "options": [
            {"label": "A", "text": "Criterion → Criterions"},
            {"label": "B", "text": "Phenomenon → Phenomena"},
            {"label": "C", "text": "Bacterium → Bacteriums"},
            {"label": "D", "text": "Sheep → Sheeps"},
        ],
        "answer": "B",
        "explanation": "Phenomenon → Phenomena (and Criterion → Criteria, Bacterium → Bacteria, Sheep → Sheep).",
    },
    {
        "topic": "Active–Passive Voice (Imperative)",
        "leafId": "P02.T01.S01C",
        "stem": "Convert into Passive Voice: 'Open the laboratory door.'",
        "options": [
            {"label": "A", "text": "The laboratory door was opened."},
            {"label": "B", "text": "Let the laboratory door be opened."},
            {"label": "C", "text": "Let the laboratory door is opened."},
            {"label": "D", "text": "You are opening the laboratory door."},
        ],
        "answer": "B",
        "explanation": "Command/imperative sentences form passive voice using 'Let + object + be + V3' → 'Let the laboratory door be opened.'",
    },
    {
        "topic": "Collective Nouns",
        "leafId": "P02.T02.S05",
        "stem": "Choose the correct collective nouns: a _____ of lions, a _____ of bees, and a _____ of ships.",
        "options": [
            {"label": "A", "text": "pack; herd; flock"},
            {"label": "B", "text": "pride; swarm; fleet"},
            {"label": "C", "text": "herd; pride; colony"},
            {"label": "D", "text": "flock; school; pack"},
        ],
        "answer": "B",
        "explanation": "Standard collective nouns: a pride of lions, a swarm of bees (or locusts), and a fleet of ships.",
    },
]

# =============================================================================
# SSC-LITE QUANTITATIVE APTITUDE ADDITIONS (+2 Lessons, +6 MCQs)
# =============================================================================

SSC_P03_LEAVES: Dict[str, Dict[str, Any]] = {
    "P03.T01.S11": {
        "id": "P03.T01.S11",
        "title": "Easy Step-by-Step Word Problems — Ages, Trains, Boats & Streams, and Pipes & Cisterns",
        "hindi": "आसान शाब्दिक प्रश्न — आयु, रेलगाड़ी, नाव-धारा एवं नल-टंकी",
        "visual": False,
        "searchTerms": [
            "problems on ages shortcut ratio method",
            "pipes and cisterns LCM method leak tank",
            "boats and streams downstream upstream formula",
            "trains crossing pole platform bridge relative speed",
            "आयु रेलगाड़ी नाव धारा नल टंकी",
        ],
        "markdown": r"""
These four chapters are the **easiest guaranteed marks** in SSC-pattern Quant when solved with clean 2-step templates—no heavy equations!

#### 1. Problems on Ages (आयु संबंधी प्रश्न — Ratio Method)
- **Key Truth:** The **age difference** between two people **NEVER changes** over time!
- **Worked Example:** Present ages of A and B are in ratio $3:4$. After 6 years the ratio becomes $4:5$. Find A's present age.
  - Both parts increase equally by $+1$ unit ($3\to 4$ and $4\to 5$) for $+6$ years → **$1\text{ unit} = 6\text{ years}$**!
  - Therefore A's present age $= 3 \times 6 = \mathbf{18\text{ years}}$ (and B $= 24$ years). Check: $(18+6):(24+6) = 24:30 = 4:5$ ✓!

#### 2. Pipes & Cisterns (नल और टंकी — LCM Tank Method)
Treat **filling pipes as positive ($+$)** and **emptying/leak pipes as negative ($-$)**:
- **Worked Example:** Pipe A fills an irrigation tank in 10 hours; Pipe B fills it in 15 hours; Leak C empties it in 30 hours. If all three open together, when will the tank fill?
  1. Take $\text{Tank Capacity} = \text{LCM}(10, 15, 30) = \mathbf{30\text{ litres}}$.
  2. Hourly rates: $A = +3\text{ L/h}$, $B = +2\text{ L/h}$, $C = -1\text{ L/h}$.
  3. Net rate $= 3 + 2 - 1 = \mathbf{+4\text{ L/h}}$ → Time $= \frac{30}{4} = \mathbf{7.5\text{ hours}}$!

#### 3. Boats & Streams (नाव और धारा — 4 Easy Lines)
Let $u = \text{boat speed in still water}$ and $v = \text{stream speed}$:
- **Downstream (with current):** $D = u + v$ · **Upstream (against current):** $U = u - v$
- **Reverse shortcuts:** $u = \frac{D + U}{2}$ and $v = \frac{D - U}{2}$.
- **Worked Example:** A boat goes 24 km downstream in 2 hours ($D = 12\text{ km/h}$) and returns upstream in 3 hours ($U = 8\text{ km/h}$).
  - Boat speed $u = \frac{12+8}{2} = \mathbf{10\text{ km/h}}$; Stream speed $v = \frac{12-8}{2} = \mathbf{2\text{ km/h}}$.

#### 4. Trains (रेलगाड़ी — Remember $\text{km/h} \times \frac{5}{18} = \text{m/s}$)
- **Crossing a pole / standing person:** Distance $= L_{\text{train}}$.
- **Crossing a platform / bridge:** Distance $= L_{\text{train}} + L_{\text{platform}}$.
- **Crossing another train:** Distance $= L_1 + L_2$; Speed $= v_1 + v_2$ (**opposite** directions) or $|v_1 - v_2|$ (**same** direction).
- **Worked Example:** A 150 m train runs at 54 km/h. How long will it take to cross a 210 m platform?
  - Speed $= 54 \times \frac{5}{18} = 15\text{ m/s}$; Total Distance $= 150 + 210 = 360\text{ m}$; Time $= \frac{360}{15} = \mathbf{24\text{ seconds}}$!
""",
    },

    "P03.T01.S12": {
        "id": "P03.T01.S12",
        "title": "HCF & LCM, Simplification, Surds & Indices, Number Series & Beginner Data Interpretation",
        "hindi": "ल.स.–म.स., सरलीकरण, घातांक-करणी, संख्या श्रृंखला एवं आसान आँकड़ा विश्लेषण (DI)",
        "visual": False,
        "searchTerms": [
            "HCF LCM shortcut traffic lights bells product of two numbers",
            "laws of indices exponents surds simplification",
            "number series patterns AP GP squares cubes",
            "beginner data interpretation pie chart 360 degrees 3.6 bar graph",
            "म.स. ल.स. सरलीकरण घातांक करणी संख्या श्रृंखला",
        ],
        "markdown": r"""
#### 1. HCF & LCM Made Simple (Classic SSC Free-Marks Topic!)
- **Golden Identity (for any two numbers $a, b$):** $\mathbf{\text{HCF} \times \text{LCM} = a \times b}$.
- **Fractions Rule:** $\text{HCF of fractions} = \frac{\text{HCF of numerators}}{\text{LCM of denominators}}$; $\text{LCM of fractions} = \frac{\text{LCM of numerators}}{\text{HCF of denominators}}$.
- **Instant Word-Problem Cue:**
  - **"Bells / traffic lights / runners meet together again"** → Always take **LCM**! *(Example: Three field sprinklers cycle every 12, 15, and 20 minutes. They start together at 8:00 AM → $\text{LCM}(12,15,20) = 60\text{ min}$ → next together at **9:00 AM**!)*
  - **"Largest possible equal tile / container size with no remainder"** → Always take **HCF**!

#### 2. Six Golden Laws of Indices (Exponents) & Surds
- $a^m \times a^n = a^{m+n}$ · $\frac{a^m}{a^n} = a^{m-n}$ · $(a^m)^n = a^{mn}$
- $a^0 = 1$ (for $a\neq 0$) · $a^{-n} = \frac{1}{a^n}$ · $\sqrt[n]{a} = a^{1/n}$.
- **Quick Rationalization:** $\frac{1}{\sqrt{5}+\sqrt{4}} = \frac{\sqrt{5}-\sqrt{4}}{5-4} = \sqrt{5}-2$ (multiply top & bottom by the conjugate!).

#### 3. Easy Number Series Patterns (Check in This Exact Order!)
1. **Constant Difference (AP):** $7, 12, 17, 22, \mathbf{27}$ ($+5$ each step).
2. **Growing Difference:** $2, 5, 10, 17, 26, \mathbf{37}$ ($+3, +5, +7, +9, +11$).
3. **Squares / Cubes ± 1:** $0, 3, 8, 15, 24, \mathbf{35}$ ($n^2 - 1$); $2, 9, 28, 65, \mathbf{126}$ ($n^3 + 1$).
4. **Multiplication ± k:** $3, 7, 15, 31, \mathbf{63}$ ($\times 2 + 1$).
5. **Alternating Twin Series:** Odd positions & even positions follow two separate easy rules!

#### 4. Beginner Data Interpretation (Pie Charts, Bar Graphs & Tables)
In easy SSC/ICAR DI questions, **95% of questions ask just four simple things**:
1. **Total / Average:** Sum the bars and divide by count.
2. **Ratio:** Reduce $A:B$ cleanly without calculating big totals when percentages are already given!
3. **Percent More / Less:** $\frac{\text{Difference}}{\text{Reference ("than" value)}}\times 100$.
4. **Pie Chart Degree Conversion (Memorize!):**
   - Full circle $= \mathbf{360^\circ = 100\%} \implies \mathbf{1\% = 3.6^\circ}$ and $\mathbf{10\% = 36^\circ}$ and $\mathbf{25\% = 90^\circ}$!
   - Example: If Rice occupies **$108^\circ$** on a crop pie chart, its percentage share is $\frac{108}{3.6} = \mathbf{30\%}$!
""",
    },
}

SSC_P03_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Ages — Ratio shortcut",
        "leafId": "P03.T01.S11",
        "stem": "The present ages of Ravi and Aman are in the ratio 4:5. Eight years from now, the ratio will become 5:6. What is Ravi's present age?",
        "options": [
            {"label": "A", "text": "24 years"},
            {"label": "B", "text": "32 years"},
            {"label": "C", "text": "40 years"},
            {"label": "D", "text": "28 years"},
        ],
        "answer": "B",
        "explanation": "Both ratio parts rise by +1 unit for +8 years → 1 unit = 8 years. Ravi = 4 × 8 = 32 years.",
    },
    {
        "topic": "Pipes & Cisterns — LCM method",
        "leafId": "P03.T01.S11",
        "stem": "Pipe A can fill a farm tank in 12 hours while an outlet pipe B empties the full tank in 24 hours. If both are opened together, in how many hours will the tank fill?",
        "options": [
            {"label": "A", "text": "16 hours"},
            {"label": "B", "text": "18 hours"},
            {"label": "C", "text": "24 hours"},
            {"label": "D", "text": "36 hours"},
        ],
        "answer": "C",
        "explanation": "Take tank = LCM(12, 24) = 24 L. A fills +2 L/h, B drains −1 L/h → net +1 L/h → 24 / 1 = 24 hours.",
    },
    {
        "topic": "Trains — Crossing a platform",
        "leafId": "P03.T01.S11",
        "stem": "A 180 m long train running at 72 km/h crosses a 220 m bridge. How many seconds does it take?",
        "options": [
            {"label": "A", "text": "15 seconds"},
            {"label": "B", "text": "18 seconds"},
            {"label": "C", "text": "20 seconds"},
            {"label": "D", "text": "25 seconds"},
        ],
        "answer": "C",
        "explanation": "Speed = 72 × (5/18) = 20 m/s; Total distance = 180 + 220 = 400 m; Time = 400 / 20 = 20 seconds.",
    },
    {
        "topic": "Data Interpretation — Pie chart degree to %",
        "leafId": "P03.T01.S12",
        "stem": "In a pie chart of state crop area, Wheat occupies a central angle of 126°. What percentage of the total area is under Wheat?",
        "options": [
            {"label": "A", "text": "30%"},
            {"label": "B", "text": "35%"},
            {"label": "C", "text": "36%"},
            {"label": "D", "text": "42%"},
        ],
        "answer": "B",
        "explanation": "Since 1% = 3.6°, percentage = 126 / 3.6 = 35%.",
    },
    {
        "topic": "HCF & LCM — Product identity",
        "leafId": "P03.T01.S12",
        "stem": "The HCF and LCM of two numbers are 6 and 72 respectively. If one of the numbers is 18, what is the other number?",
        "options": [
            {"label": "A", "text": "12"},
            {"label": "B", "text": "24"},
            {"label": "C", "text": "36"},
            {"label": "D", "text": "48"},
        ],
        "answer": "B",
        "explanation": "Using HCF × LCM = a × b → 6 × 72 = 18 × b → b = 432 / 18 = 24.",
    },
    {
        "topic": "Easy Number Series",
        "leafId": "P03.T01.S12",
        "stem": "Find the next term in the number series: 3, 7, 15, 31, 63, ?",
        "options": [
            {"label": "A", "text": "95"},
            {"label": "B", "text": "125"},
            {"label": "C", "text": "127"},
            {"label": "D", "text": "129"},
        ],
        "answer": "C",
        "explanation": "Each term follows (×2 + 1): 3×2+1=7, 7×2+1=15, 15×2+1=31, 31×2+1=63, 63×2+1=127.",
    },
]

# =============================================================================
# SSC-LITE RAPID REVISION ROWS (NIGHT-BEFORE CARDS + FSRS FLASHCARDS)
# =============================================================================

SSC_P01_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "SI Units & Measuring Instruments",
        "recall": "Force=Newton, Work/Energy=Joule, Power=Watt (1 HP = 746 W), Pressure=Pascal, Lens=Dioptre; Barometer=air pressure, Hygrometer=humidity, Lactometer=milk purity, Anemometer=wind speed, Seismograph=earthquakes.",
        "caution": "Light Year measures DISTANCE (not time!); Hygrometer = humidity vs Hydrometer = liquid density.",
    },
    {
        "focus": "Easy Chemistry, Cell Nicknames & Hormones",
        "recall": "Liquid metal=Mercury (Hg), liquid non-metal=Bromine (Br), Galvanization=Zinc coat; Blood pH=7.35–7.45; Mitochondria=Powerhouse, Ribosome=Protein factory, Lysosome=Suicidal bag, Chloroplast=Kitchen (Mg in chlorophyll); Insulin lowers blood sugar, Thyroxine needs Iodine.",
        "caution": "Sodium & Potassium are stored under kerosene; Pituitary = Master Gland; Adrenaline = Emergency hormone.",
    },
    {
        "focus": "Solar System, Atmosphere & World Geography",
        "recall": "Hottest=Venus (CO₂, East→West rotation), Largest=Jupiter, Red=Mars; Troposphere=weather, Stratosphere=Ozone & jets, Mesosphere=meteors, Ionosphere=radio waves; Longest river=Nile, Largest volume=Amazon, Longest range=Andes, Suez=Med↔Red Sea.",
        "caution": "Venus (not Mercury) is the hottest planet; Equinoxes = 21 March & 23 Sept; Longest day (N) = 21 June.",
    },
    {
        "focus": "12 Schedules & Landmark Amendments",
        "recall": "TEARS OF OLD PM: 7th=Lists (Agriculture in State List!), 8th=22 Languages, 10th=Anti-Defection (52nd), 11th=Panchayats (73rd), 12th=Municipalities (74th); 42nd=Mini-Constitution, 61st=Voting 21→18, 86th=Art. 21A Education, 101st=GST, 106th=33% Women's Reservation.",
        "caution": "6th Schedule tribal areas cover ONLY 4 NE states: Assam, Meghalaya, Tripura, Mizoram (AMTM).",
    },
    {
        "focus": "Computer Basics, First in India & Census 2011",
        "recall": "1 Byte = 8 Bits; RAM=volatile, ROM=non-volatile; India's 1st supercomputer=PARAM 8000; 1st Indian in space=Rakesh Sharma, 1st woman=Kalpana Chawla; Census 2011: Literacy 74.04% (Kerala max 94%, Bihar min 61.8%), Sex ratio 943 (Kerala 1084, Haryana 879).",
        "caution": "Do not swap highest density (Bihar 1,106/km²) with lowest density (Arunachal Pradesh 17/km²).",
    },
]

SSC_P02_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "Active–Passive Voice & Narration Rules",
        "recall": "Voice NEVER changes tense: Continuous → being + V3; Perfect → been + V3; Imperative → Let + obj + be + V3; Who → By whom. Narration backshifts tense when reporting verb is past (today→that day, yesterday→previous day, tomorrow→next day).",
        "caution": "Universal truths never backshift tense; indirect Wh-questions drop do/did and use statement word order.",
    },
    {
        "focus": "Confusable Words, Collective Nouns & Plurals",
        "recall": "Adapt (adjust) / Adopt (accept) / Adept (skilled); Desert (dry) / Dessert (sweet); Emigrate (exit) / Immigrate (enter); Pride of lions, Swarm of bees, Fleet of ships; Criterion→Criteria, Phenomenon→Phenomena, Datum→Data, Bacterium→Bacteria.",
        "caution": "Sheep, Deer, Fish, Species, and Series never take '-s' in plural; never write 'criterias' or 'phenomenas'.",
    },
]

SSC_P03_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "Ages, Pipes, Boats & Trains Templates",
        "recall": "Age difference never changes (ratio shift method); Pipes = LCM tank (inlet +, leak −); Boats: u=(D+U)/2, v=(D−U)/2; Trains: km/h × 5/18 = m/s, platform crossing distance = L_train + L_platform.",
        "caution": "Opposite-direction trains ADD speeds (v₁+v₂); same-direction trains SUBTRACT speeds (|v₁−v₂|).",
    },
    {
        "focus": "HCF–LCM, Indices, Series & Pie-Chart DI",
        "recall": "HCF × LCM = a × b; Bells/lights together = LCM; Largest equal tile/pack = HCF; a^m × a^n = a^(m+n), a^0 = 1; Pie chart: 360° = 100% ⇒ 1% = 3.6° and 10% = 36°.",
        "caution": "Percent more/less ALWAYS divides by the 'than' reference value — never swap numerator and denominator!",
    },
]
