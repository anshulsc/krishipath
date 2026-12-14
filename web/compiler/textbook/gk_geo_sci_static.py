"""
SSC-Level Textbook: Physical, World and Indian Geography, General Science
(Physics, Chemistry, Biology), Indian Art and Culture, Static GK and Computers.

Written in clear, warm, student-friendly English (NCERT + Lucent style) with
Hindi equivalents for key terms, clean comparison tables, everyday examples,
rapid-revision summaries, and practice MCQs.
"""

from typing import Any, Dict, List


GEO_SCI_TOPIC_PLANS: List[Dict[str, Any]] = [
    {
        "id": "P01.TG1",
        "letter": "E",
        "title": "Physical, World and Indian Geography",
        "leaf_order": [
            "P01.G01",
            "P01.G02",
            "P01.G03",
            "P01.G04",
            "P01.G05",
            "P01.G06",
            "P01.T02.S03",
        ],
    },
    {
        "id": "P01.TS1",
        "letter": "F",
        "title": "General Science — Physics, Chemistry and Biology",
        "leaf_order": [
            "P01.S01",
            "P01.S02",
            "P01.S03",
            "P01.S04",
            "P01.T01.S03",
        ],
    },
    {
        "id": "P01.TC1",
        "letter": "I",
        "title": "Indian Art, Culture, Static GK and Computer Basics",
        "leaf_order": [
            "P01.C01",
            "P01.C02",
            "P01.T02.S02",
            "P01.T02.S05",
        ],
    },
]


GEO_SCI_LEAVES: Dict[str, Dict[str, Any]] = {
    # =========================================================================
    # P01.G01 — UNIVERSE, SOLAR SYSTEM, EARTH'S MOTIONS, LAT/LON & INTERIOR
    # =========================================================================
    "P01.G01": {
        "id": "P01.G01",
        "title": "Universe, Solar System, Earth's Motions, Latitudes, Longitudes and Earth's Interior",
        "hindi": "ब्रह्मांड, सौरमंडल, पृथ्वी की गतियाँ, अक्षांश, देशांतर एवं पृथ्वी की आंतरिक संरचना",
        "visual": False,
        "searchTerms": [
            "universe big bang solar system planets milky way",
            "rotation revolution solstice equinox eclipse tides",
            "latitude longitude prime meridian IST 82.5 five states international date line",
            "earth interior crust mantle core sial sima nife moho gutenberg discontinuity",
            "ब्रह्मांड सौरमंडल अक्षांश देशांतर पृथ्वी की आंतरिक संरचना",
        ],
        "markdown": r"""
To understand Geography well, it helps to zoom out first and see where our planet sits in space, how it moves, how we measure locations and time across its surface, and what lies hidden deep beneath our feet. Every concept in this chapter builds directly on simple everyday observations—from sunrise and seasons to why your watch shows a different time in Delhi than in London.

### 1. The Universe, Galaxies and Stars (ब्रह्मांड, आकाशगंगाएँ एवं तारे)

Everything that exists—space, time, matter, energy, billions of galaxies, and all planets—forms the **Universe (ब्रह्मांड)**. The study of the universe is called **Cosmology (ब्रह्मांड विज्ञान)**.

- **Big Bang Theory (महाविस्फोट सिद्धांत):** Proposed by Belgian astronomer **Georges Lemaître** (and supported by Edwin Hubble's observation that galaxies are moving away from each other), this is the most widely accepted explanation of the origin of the universe. About **13.8 billion years ago**, all matter and energy were packed into a tiny, infinitely dense point that expanded rapidly and is still expanding today.
- **Galaxies (आकाशगंगाएँ):** A galaxy is a giant collection of billions of stars, dust, and gas held together by gravity. Our Solar System belongs to the **Milky Way Galaxy (मंदाकिनी / आकाशगंगा)**, which is a **spiral galaxy**. The nearest large spiral galaxy to the Milky Way is **Andromeda (एंड्रोमेडा)**.
- **Stars (तारे):** Unlike planets, stars shine by their own light. Deep inside a star, extreme heat and pressure fuse **hydrogen nuclei into helium** through **nuclear fusion (नाभिकीय संलयन)**, releasing enormous light and heat.
  - The **Sun** is the nearest star to Earth.
  - After the Sun, the nearest star to Earth is **Proxima Centauri** (about $4.24$ light years away).
  - The brightest star visible in the night sky is **Sirius** (also called the *Dog Star*).
  - **Pole Star (ध्रुव तारा / Polaris):** Appears almost fixed directly above the North Pole, helping travellers find true North in the Northern Hemisphere.
- **Units of Astronomical Distance:** Because space distances are huge, kilometres are too small to be convenient:
  - **Astronomical Unit (AU):** Average distance between the Earth and the Sun ($\approx 150\text{ million km}$).
  - **Light Year (प्रकाश वर्ष):** Distance travelled by light in one year ($\approx 9.46 \times 10^{12}\text{ km}$). *Remember: a light year measures **distance**, not time!*
  - **Parsec:** Largest common astronomical distance unit ($1\text{ parsec} \approx 3.26\text{ light years}$).

### 2. The Solar System (सौरमंडल)

Our Solar System consists of the **Sun**, **8 planets**, their natural satellites (moons), dwarf planets, asteroids, comets, and meteoroids. The Sun holds over **99.8% of the total mass** of the Solar System, and its gravity keeps everything in orbit.

- **Structure of the Sun:** Its glowing visible surface is the **Photosphere (प्रकाशमंडल)** (about $5{,}500^\circ\text{C}$), surrounded by the **Chromosphere** and the outermost faint halo called the **Corona (किरीट)**, which becomes clearly visible during a total solar eclipse. Darker, slightly cooler patches on the photosphere are called **Sunspots**. Sunlight takes approximately **8 minutes and 20 seconds** to reach Earth.

#### The Eight Planets: Inner vs Outer Planets

The four planets closest to the Sun (**Mercury, Venus, Earth, Mars**) are called **Inner or Terrestrial Planets (आंतरिक/पार्थिव ग्रह)**—they are small, dense, and made mostly of rock and metal. Beyond the Asteroid Belt lie the four **Outer or Jovian Planets (बाह्य ग्रह)** (**Jupiter, Saturn, Uranus, Neptune**)—they are huge, have ring systems, many moons, and are composed mainly of gases (hydrogen and helium) or icy compounds.

| Planet (Hindi) | Order from Sun | Notable Facts to Remember |
|---|---|---|
| **Mercury (बुध)** | 1st | **Smallest planet**; closest to the Sun; fastest revolution (**88 Earth days**); virtually no atmosphere so extreme temperature swings; **0 moons**. |
| **Venus (शुक्र)** | 2nd | **Hottest planet** (thick $\text{CO}_2$ atmosphere traps heat via runaway greenhouse effect); **brightest planet** (*Morning Star / Evening Star*); *"Earth's Twin"* (similar size); rotates **East to West (clockwise)**; **0 moons**. |
| **Earth (पृथ्वी)** | 3rd | Called the **Blue Planet** (~71% surface covered by water); densest planet in the Solar System ($5.51\text{ g/cm}^3$); **1 moon** (Moon light takes ~1.3 seconds to reach Earth). |
| **Mars (मंगल)** | 4th | Called the **Red Planet** (iron oxide rust on its soil); home to **Olympus Mons** (largest known volcano in the Solar System); **2 small moons**: **Phobos** and **Deimos**. |
| **Jupiter (बृहस्पति)** | 5th | **Largest planet**; fastest rotation (~9.9 hours); famous for its **Great Red Spot** (giant storm); **Ganymede** is the largest moon in the entire Solar System. |
| **Saturn (शनि)** | 6th | Famous for its bright, icy **ring system**; **least dense planet** ($0.69\text{ g/cm}^3$ — lighter than water, so it would float in a giant ocean!); largest moon **Titan** has a thick atmosphere. |
| **Uranus (अरुण)** | 7th | Ice giant appearing pale blue-green due to **methane**; rotates on its side (axial tilt $\approx 98^\circ$) and spins **East to West** like Venus; discovered by **William Herschel** (1781). |
| **Neptune (वरुण)** | 8th | **Farthest planet** from the Sun; longest revolution (~165 Earth years); supersonic methane winds; major moon **Triton**. |

- **Size Order (Largest to Smallest):** Jupiter > Saturn > Uranus > Neptune > Earth > Venus > Mars > Mercury.
- **Dwarf Planets (बौने ग्रह):** In **2006**, the International Astronomical Union (IAU) reclassified **Pluto** as a dwarf planet because it has not cleared smaller objects around its orbit (in the Kuiper Belt). Other dwarf planets include **Ceres** (in the Asteroid Belt) and **Eris**.
- **Asteroids (क्षुद्रग्रह):** Rocky remnants of early Solar System formation found mainly in the **Asteroid Belt** between **Mars and Jupiter**.
- **Comets (धूमकेतु):** "Dirty snowballs" of ice, rock, and dust in elongated orbits. When a comet nears the Sun, solar wind pushes glowing gas and dust outward, so its **tail always points away from the Sun**. **Halley's Comet** returns roughly every **76 years** (last seen in 1986; next expected around 2061).
- **Meteoroids, Meteors and Meteorites:** A small rocky fragment in space is a **meteoroid**; when it enters Earth's atmosphere and burns up as a streak of light ("shooting star"), it is a **meteor (उल्का)**; if a piece survives the burn and hits Earth's ground, it is called a **meteorite (उल्कापिंड)**.

### 3. Motions of the Earth, Seasons, Eclipses and Tides (पृथ्वी की गतियाँ, ऋतुएँ, ग्रहण एवं ज्वार-भाटा)

Earth moves in two main ways at once:

| Feature | Rotation (घूर्णन / दैनिक गति) | Revolution (परिक्रमण / वार्षिक गति) |
|---|---|---|
| **Movement** | Spins on its own axis from **West to East** (anticlockwise viewed from North Pole). | Moves around the Sun in an **elliptical orbit**. |
| **Time Taken** | **23 hours 56 minutes 4 seconds** (sidereal day); **24 hours** (solar day). | **365 days, 5 hours, 48 minutes, 46 seconds** ($\approx 365\frac{1}{4}$ days). Extra $\frac{1}{4}$ day adds up to **1 Leap Day (29 February)** every 4 years. |
| **Main Effects** | Causes **day and night**, apparent sunrise in the east, bulging at the Equator, and deflection of winds/currents (**Coriolis Force**). | Together with Earth's **$23.5^\circ$ axial tilt** ($66.5^\circ$ to orbital plane), causes **change of seasons** and varying lengths of day and night. |

- **Perihelion and Aphelion:** Because Earth's orbit is elliptical, Earth is **closest to the Sun** on **3 January** (**Perihelion / उपसौर**, ~147 million km) and **farthest from the Sun** on **4 July** (**Aphelion / अपसौर**, ~152 million km). Notice that distance from the Sun does *not* cause seasons—Earth's axial tilt does!
- **Solstices and Equinoxes (अयनांत एवं विषुव):**
  - **Summer Solstice (21 June):** Sun shines vertically overhead on the **Tropic of Cancer ($23.5^\circ\text{N}$)**. Longest day and shortest night in the Northern Hemisphere (including India); winter in the Southern Hemisphere.
  - **Winter Solstice (22 December):** Sun shines vertically overhead on the **Tropic of Capricorn ($23.5^\circ\text{S}$)**. Shortest day in the Northern Hemisphere; summer in Australia and the Southern Hemisphere.
  - **Vernal / Spring Equinox (21 March)** and **Autumnal Equinox (23 September):** Sun shines vertically over the **Equator ($0^\circ$)**. Every place on Earth experiences roughly **12 hours of day and 12 hours of night**.
- **Eclipses (ग्रहण):**
  - **Solar Eclipse (सूर्य ग्रहण):** Occurs on a **New Moon day (अमावस्या)** when the **Moon comes directly between the Sun and Earth**, blocking sunlight (`Sun – Moon – Earth`).
  - **Lunar Eclipse (चंद्र ग्रहण):** Occurs on a **Full Moon night (पूर्णिमा)** when the **Earth comes directly between the Sun and Moon**, casting Earth's shadow on the Moon (`Sun – Earth – Moon`).
- **Tides (ज्वार-भाटा):** The regular twice-daily rise and fall of sea water caused mainly by the **gravitational pull of the Moon** (and to a smaller extent the Sun) combined with centrifugal force.
  - **Spring Tides (वृहद ज्वार):** Extra-high tides occurring on **New Moon and Full Moon** days when the Sun, Moon, and Earth lie in one straight line (*Syzygy*).
  - **Neap Tides (लघु ज्वार):** Smaller-than-average tides occurring during the **first and third quarter moons**, when the Sun and Moon pull at **right angles ($90^\circ$)** to each other.

### 4. Latitudes, Longitudes, IST and International Date Line (अक्षांश एवं देशांतर)

To pinpoint any city or ship on a spherical Earth, geographers draw an imaginary grid of horizontal and vertical lines.

- **Latitudes / Parallels (अक्षांश):** Imaginary horizontal circles running East–West parallel to the Equator ($0^\circ$). They measure angular distance North or South of the Equator (up to $90^\circ\text{N}$ and $90^\circ\text{S}$).
  - The distance between any two consecutive degrees of latitude is nearly constant: **$1^\circ \approx 111\text{ km}$**.
  - **Five Major Parallels:** Equator ($0^\circ$, the longest parallel — a Great Circle), **Tropic of Cancer ($23.5^\circ\text{N}$)**, **Tropic of Capricorn ($23.5^\circ\text{S}$)**, **Arctic Circle ($66.5^\circ\text{N}$)**, and **Antarctic Circle ($66.5^\circ\text{S}$)**.
  - **Three Heat Zones:** **Torrid / Tropical Zone** (between $23.5^\circ\text{N}$ and $23.5^\circ\text{S}$ — receives direct overhead sun, hottest); **Temperate Zones** (between $23.5^\circ$ and $66.5^\circ$ in both hemispheres — moderate climate); **Frigid Zones** (between $66.5^\circ$ and $90^\circ$ poles — very cold).
- **Longitudes / Meridians (देशांतर):** Imaginary semicircles running North–South from the North Pole to the South Pole. Unlike latitudes, all meridians are **equal in length**, widest apart at the Equator ($\approx 111.3\text{ km}$ per degree) and meeting together at the poles.
  - **Prime Meridian ($0^\circ$):** Passes through the Royal Observatory at **Greenwich (London)** and defines **Greenwich Mean Time (GMT / UTC)**.
  - **Longitude and Time Calculation:** Earth rotates $360^\circ$ in $24\text{ hours}$, which means **$15^\circ = 1\text{ hour}$** and **$1^\circ = 4\text{ minutes}$**. Easy rule: **EGA – WLS** (*East Gain Add, West Lose Subtract*). Going east of Greenwich puts your local time ahead; going west puts it behind.
- **Indian Standard Time (IST — भारतीय मानक समय):** India adopts the **$82.5^\circ\text{E}$ ($82^\circ 30'\text{E}$)** meridian, which passes near **Mirzapur / Naini (Prayagraj, Uttar Pradesh)**. Because $82.5 \times 4\text{ minutes} = 330\text{ minutes}$, **IST is 5 hours and 30 minutes ahead of GMT (UTC+5:30)**.
  - **Five Indian States crossed by the $82.5^\circ\text{E}$ IST meridian (North to South):** **Uttar Pradesh, Madhya Pradesh, Chhattisgarh, Odisha, and Andhra Pradesh**.
- **International Date Line (अंतर्राष्ट्रीय तिथि रेखा):** Roughly follows the **$180^\circ$ longitude** through the Pacific Ocean, zig-zagging around island nations (such as Kiribati, Fiji, and Samoa) so no single country is split into two calendar dates. Crossing it from **West to East** (Asia toward America) makes you **gain/repeat a calendar day**; crossing from **East to West** (America toward Asia) makes you **lose/skip a day**.

### 5. Interior of the Earth (पृथ्वी की आंतरिक संरचना)

Since even the deepest human borehole (Kola Superdeep Borehole in Russia) reaches only about $12\text{ km}$ into Earth's $6{,}371\text{ km}$ radius, scientists study Earth's interior mainly using **earthquake (seismic) waves**, volcanic lava, and gravity measurements. Earth is divided into three concentric layers:

| Layer | Depth & Share | Composition & Key Features |
|---|---|---|
| **1. Crust (भू-पर्पटी)** | Outermost thin shell ($5\text{–}35\text{ km}$ thick; $<1\%$ of Earth's volume). | **Continental Crust** is thicker, lighter, granitic, rich in **SiAl** (Silica + Aluminium). **Oceanic Crust** is thinner, denser, basaltic, rich in **SiMa** (Silica + Magnesium). Most abundant element in the crust is **Oxygen (~46.6%)**, followed by **Silicon (~27.7%)** and **Aluminium (~8.1%)**. |
| **2. Mantle (मैंटल)** | Extends from crust base down to **$2{,}900\text{ km}$** (**~84% of Earth's volume**). | Rich in iron and magnesium silicate rocks. The upper mantle contains the semi-molten **Asthenosphere (दुर्बलतामंडल)**, which acts as the main source of magma and allows tectonic plates above it to move. *(Crust + rigid topmost mantle = **Lithosphere**).* |
| **3. Core (क्रोड)** | From $2{,}900\text{ km}$ to centre at **$6{,}371\text{ km}$** (~15% of volume, ~32% of mass). | Made mainly of heavy metals **NiFe** (**Nickel + Iron**). The **Outer Core is liquid** (creating Earth's protective magnetic field), while the **Inner Core is solid** despite extreme temperatures ($\sim 5{,}500^\circ\text{C}$) because of crushing pressure. |

#### Seismic Discontinuities (भूकंपीय असंबद्धताएँ)
Whenever earthquake waves cross a boundary between layers of different density, their speed changes abruptly. These five boundaries are asked frequently in SSC exams:

1. **Conrad Discontinuity:** Between Upper Crust (SiAl) and Lower Crust (SiMa).
2. **Mohorovičić (Moho) Discontinuity:** Between **Crust and Mantle** *(most frequently asked!)*.
3. **Repetti Discontinuity:** Between Upper Mantle and Lower Mantle.
4. **Gutenberg Discontinuity:** Between **Mantle and Outer Core**.
5. **Lehmann Discontinuity:** Between **Outer Core and Inner Core**.

### Common Mistakes to Avoid
- **Hottest Planet:** Mercury is closest to the Sun, yet **Venus** is hotter because of its dense carbon dioxide atmosphere.
- **Most Abundant Element:** In Earth's **crust**, **Oxygen** is #1 (Aluminium is the #1 *metal*); in the **whole Earth** (including the iron core), **Iron** is #1.
- **IST Meridian vs Tropic of Cancer:** IST ($82.5^\circ\text{E}$) passes through **5 states** (UP, MP, Chhattisgarh, Odisha, AP), whereas the Tropic of Cancer ($23.5^\circ\text{N}$) passes through **8 states**. Do not mix the two lists!
""",
    },

    # =========================================================================
    # P01.G02 — ROCKS, VOLCANOES, EARTHQUAKES, ATMOSPHERE, WINDS & CURRENTS
    # =========================================================================
    "P01.G02": {
        "id": "P01.G02",
        "title": "Rocks, Volcanoes, Earthquakes, Atmosphere, Winds and Ocean Currents",
        "hindi": "चट्टानें, ज्वालामुखी, भूकंप, वायुमंडल, पवनें एवं महासागरीय धाराएँ",
        "visual": False,
        "searchTerms": [
            "igneous sedimentary metamorphic rocks rock cycle granite basalt marble",
            "plate tectonics earthquakes focus epicentre P S L waves richter mercalli",
            "active dormant extinct volcanoes barren island ring of fire",
            "atmosphere layers troposphere stratosphere ozone mesosphere thermosphere exosphere",
            "planetary winds trade westerlies local winds loo chinook foehn mistral cyclones",
            "warm cold ocean currents gulf stream kuroshio labrador humboldt",
            "चट्टानें ज्वालामुखी भूकंप वायुमंडल पवनें महासागरीय धाराएँ",
        ],
        "markdown": r"""
Earth is never completely still. Deep underground, molten rock cools into solid stone, shifting plates shake continents, and volcanoes reshape islands. Above the surface, a thin blanket of air creates winds, rain, and cyclones, while huge rivers of warm and cold water circulate across the oceans. Understanding how these forces work together makes physical geography clear and logical.

### 1. Rocks and the Rock Cycle (चट्टानें एवं शैल चक्र)

Any natural solid mass of mineral matter that forms part of Earth's crust is called a **rock (चट्टान)**. The scientific study of rocks is **Petrology**. Based on how they are formed, rocks belong to three major families:

| Rock Type | How It Forms | Key Properties | Classic Examples |
|---|---|---|---|
| **1. Igneous Rocks (आग्नेय चट्टानें)** | Cooling and solidification of molten **magma** (inside Earth → *Intrusive/Plutonic*, large crystals) or **lava** (on surface → *Extrusive/Volcanic*, fine-grained). | Called **Primary Rocks** (first to form); hard, crystalline, **no layers, no fossils**. | **Intrusive:** Granite, Gabbro, Pegmatite. **Extrusive:** **Basalt** (forms India's Deccan Plateau!), Obsidian, Pumice. |
| **2. Sedimentary Rocks (अवसादी चट्टानें)** | Weathering breaks old rocks into fragments (*sediments*), carried by rivers/wind and deposited in **layers** that get compressed and cemented (*lithification*). | Layered/stratified; **contain fossils** and almost all **coal, petroleum, and natural gas**; cover ~75% of Earth's land surface. | Sandstone, **Limestone**, Shale, Conglomerate, Gypsum, Rock Salt, **Coal**. |
| **3. Metamorphic Rocks (रूपांतरित / कायांतरित चट्टानें)** | Existing igneous or sedimentary rocks undergo **extreme heat and pressure** deep underground without melting completely, recrystallising into tougher new rocks. | Very dense, compact, often banded; no intact fossils. | Limestone → **Marble**; Sandstone → **Quartzite**; Shale → **Slate**; Granite → **Gneiss**; Coal → **Graphite / Diamond**; Basalt → **Schist**. |

- **The Rock Cycle:** Rocks continually transform over millions of years—igneous rocks weather into sedimentary rocks; heat and pressure turn both into metamorphic rocks; and if pushed deep enough to melt again into magma, the cycle restarts.

### 2. Plate Tectonics and Earthquakes (प्लेट विवर्तनिकी एवं भूकंप)

Earth's rigid outer shell (**Lithosphere**) is broken into **7 major tectonic plates** (Pacific, Eurasian, Indo-Australian, African, North American, South American, Antarctic) and several minor plates that float slowly over the semi-molten Asthenosphere (a few centimetres per year). Most earthquakes and volcanoes occur along **plate boundaries**:
- **Convergent Boundary:** Plates collide; fold mountains (like the **Himalayas**, where the Indian Plate pushes into the Eurasian Plate) and deep ocean trenches form.
- **Divergent Boundary:** Plates move apart; magma rises to form mid-ocean ridges (such as the **Mid-Atlantic Ridge**).
- **Transform Boundary:** Plates slide sideways past one another (such as the **San Andreas Fault** in California), triggering severe earthquakes.

#### Understanding Earthquakes (भूकंप)
An **earthquake** is the sudden shaking of Earth's surface caused by rapid release of pent-up strain energy along faults.
- **Focus / Hypocentre (अधिकेंद्र का उद्गम / भूकंप मूल):** The exact point *inside* the Earth where the rock ruptures and seismic energy originates.
- **Epicentre (अधिकेंद्र):** The point on Earth's *surface* directly vertically above the focus; it usually experiences the first and strongest shock.
- **Three Types of Seismic Waves (भूकंपीय तरंगें):**
  1. **P-Waves (Primary Waves):** **Fastest** waves, arrive first; **longitudinal** (push-pull, like sound waves); can travel through **solids, liquids, and gases**.
  2. **S-Waves (Secondary Waves):** Arrive second; **transverse** (up-down shake); can travel **ONLY through solids**! Because S-waves disappear when hitting Earth's outer core, scientists proved that the **outer core is liquid**.
  3. **L-Waves (Love / Surface Waves):** Travel along Earth's outer surface; **slowest**, yet cause the **maximum destruction** to buildings and bridges.
- **Measuring Earthquakes:**
  - **Seismograph (सीस्मोग्राफ):** The instrument that detects and records seismic waves.
  - **Richter Scale:** Measures **magnitude** (total energy released) on a logarithmic scale—each whole number increase means **10 times greater wave amplitude** and roughly **31.6 times more energy** released! (Modern seismologists also use the *Moment Magnitude Scale*.)
  - **Mercalli Scale:** Measures **intensity** (visible damage felt by people and structures) using Roman numerals **I to XII**.
- **Tsunami (सुनामी):** Japanese for *"harbour wave"*—huge ocean waves triggered mostly by sudden vertical displacement of the seabed during an **undersea earthquake** (like the 2004 Indian Ocean tsunami).

### 3. Volcanoes (ज्वालामुखी)

A **volcano** is an opening or vent in Earth's crust through which molten rock, volcanic ash, and gases (mainly water vapour, $\text{CO}_2$, and $\text{SO}_2$) escape. Molten rock underground is called **Magma**; once it reaches the surface, it is called **Lava**. A funnel-shaped depression at the summit is a **Crater**; an enormous collapsed basin after a massive eruption is a **Caldera** (often holding a crater lake).

- **Active Volcanoes (सक्रिय):** Erupt frequently or have erupted in recent history. Examples: **Mount Etna** & **Mount Stromboli** (*"Lighthouse of the Mediterranean"*) in Italy; **Kilauea** & **Mauna Loa** (Hawaii); **Mount Cotopaxi** (Ecuador); **Barren Island** (Andaman Sea — **India's ONLY active volcano**!).
- **Dormant Volcanoes (प्रसुप्त):** Quiet for a long time, yet still capable of erupting. Examples: **Mount Vesuvius** (Italy — buried Pompeii in 79 CE), **Mount Fuji** (Japan), **Narcondam Island** (Andaman Sea, India).
- **Extinct Volcanoes (मृत / शांत):** Cut off from magma supply and unlikely to erupt again. Examples: **Mount Kilimanjaro** (Tanzania), **Mount Kenya**, **Mount Popa** (Myanmar).
- **Pacific Ring of Fire:** A horseshoe-shaped belt encircling the Pacific Ocean that accounts for roughly **75% of the world's active volcanoes** and **~90% of earthquakes**.

### 4. Structure and Composition of the Atmosphere (वायुमंडल की संरचना)

Earth's atmosphere is a protective blanket of gases held by gravity. Dry air near sea level consists mainly of:
- **Nitrogen ($\text{N}_2$):** **78.08%** (dilutes oxygen, essential for plant proteins via nitrogen fixation).
- **Oxygen ($\text{O}_2$):** **20.95%** (essential for respiration and combustion).
- **Argon ($\text{Ar}$):** **0.93%** (most abundant inert gas in air).
- **Carbon Dioxide ($\text{CO}_2$):** **~0.04%** (vital for photosynthesis and Earth's natural **greenhouse effect**; excess drives global warming).
- Plus variable **water vapour** (0–4%, drives weather) and fine **dust particles** (help water droplets condense into clouds).

#### Five Layers of the Atmosphere (Bottom to Top)

| Layer (Hindi) | Approx. Altitude | Temperature Trend | Key Characteristics & Exam Points |
|---|---|---|---|
| **1. Troposphere (क्षोभमंडल)** | $0\text{–}8\text{ km}$ (poles) to $18\text{ km}$ (Equator) | **Decreases** with height (**Normal Lapse Rate**: $6.5^\circ\text{C}$ per $1\text{ km}$). | Densest layer (~75% of atmospheric mass); **ALL weather phenomena** (clouds, rain, storms, fog) happen here. Top boundary: *Tropopause*. |
| **2. Stratosphere (समतापमंडल)** | Up to **50 km** | **Increases** with height (ozone absorbs UV energy). | Almost free of clouds and turbulence → **ideal for flying commercial jet aircraft**. Contains the **Ozone Layer ($\text{O}_3$, ~20–35 km)** that shields life from harmful UV radiation *(measured in **Dobson Units**)*. |
| **3. Mesosphere (मध्यमंडल)** | $50\text{–}80\text{ km}$ | **Decreases** sharply (down to $-90^\circ\text{C}$). | **Coldest layer** of the atmosphere; most **meteors burn up** here due to friction. |
| **4. Thermosphere (तापमंडल)** | $80\text{–}400\text{ km}$ | **Increases** rapidly with height. | Contains the electrically charged **Ionosphere (आयनमंडल)** which **reflects radio waves** back to Earth, enabling long-distance radio communication; site of glowing **Auroras** (*Aurora Borealis* in north, *Aurora Australis* in south); International Space Station orbits here. |
| **5. Exosphere (बहिर्मंडल)** | Above $400\text{ km}$ | Extremely thin gases (hydrogen, helium). | Outermost layer gradually merging into outer space; artificial satellites orbit here. |

### 5. Atmospheric Pressure, Winds and Cyclones (वायुदाब, पवनें एवं चक्रवात)

Wind is simply air moving horizontally from **High Pressure (HP) to Low Pressure (LP)** to balance unequal heating on Earth. Because Earth rotates, **Coriolis Force** (stated in **Ferrel's Law**) deflects moving winds to the **right in the Northern Hemisphere** and to the **left in the Southern Hemisphere** (and is zero at the Equator).

- **Major Pressure Belts:**
  1. **Equatorial Low-Pressure Belt ($5^\circ\text{N–}5^\circ\text{S}$):** Intense heating makes warm air rise → calm zone called the **Doldrums** (also the *Inter-Tropical Convergence Zone, ITCZ*).
  2. **Subtropical High-Pressure Belts ($\sim 30^\circ\text{N \& S}$):** Sinking air creates dry calm zones called **Horse Latitudes** (home to most hot deserts like Sahara and Thar!).
  3. **Subpolar Low-Pressure Belts ($\sim 60^\circ\text{N \& S}$)** and **Polar High-Pressure Belts ($90^\circ\text{N \& S}$)**.
- **Planetary (Permanent) Winds:** Blow throughout the year in fixed directions:
  - **Trade Winds (व्यापारिक पवनें):** Blow from Subtropical High ($30^\circ$) toward Equatorial Low ($0^\circ$) — Northeast in NH, Southeast in SH.
  - **Westerlies (पछुआ पवनें):** Blow from Subtropical High ($30^\circ$) toward Subpolar Low ($60^\circ$). Over the open Southern Ocean, they blow fiercely and are nicknamed the **Roaring Forties ($40^\circ\text{S}$), Furious Fifties ($50^\circ\text{S}$), and Shrieking Sixties ($60^\circ\text{S}$)**.
  - **Polar Easterlies:** Cold winds blowing from Polar Highs toward Subpolar Lows.
- **Periodic Winds:** Change direction seasonally or daily — **Monsoons** (seasonal reversal), **Sea Breeze** (daytime: cool sea → warm land) vs **Land Breeze** (night: cool land → warm sea).
- **Important Local Winds of the World:**

| Local Wind | Nature | Region & Special Feature |
|---|---|---|
| **Loo (लू)** | Hot & Dry | Northern Indian plains & Pakistan during May–June summer afternoons. |
| **Chinook** | Warm & Dry | Eastern slopes of Rocky Mountains (USA/Canada); nicknamed **"Snow Eater"** as it melts winter snow quickly. |
| **Foehn (फ़ॉन)** | Warm & Dry | Northern slopes of the **Alps** (Switzerland/Europe); helps ripen grapes. |
| **Sirocco** | Hot & Dusty | Blows north from the Sahara across the Mediterranean to Italy (sometimes causes "blood rain"). |
| **Harmattan** | Warm & Dry | Blows from Sahara to humid West African coast (Guinea); called the **"Doctor Wind"** because it relieves oppressive humidity. |
| **Mistral** | Cold & Dry | Blows southward down the Rhone Valley in **France** toward the Mediterranean. |
| **Bora** | Cold & Dry | Blows along the Adriatic coast (Italy/Croatia). |
| **Blizzard** | Freezing & Snowy | Intense icy windstorms across North America, Siberia, and Antarctica. |

- **Cyclones vs Anticyclones:**
  - **Cyclone (चक्रवात):** A violent storm system with a **Low-Pressure centre** where winds spiral inward and upward — **anticlockwise in the Northern Hemisphere** and **clockwise in the Southern Hemisphere**. Tropical cyclones form over warm ocean water ($>27^\circ\text{C}$) and have different regional names: **Cyclones** (Indian Ocean), **Hurricanes** (Atlantic & NE Pacific), **Typhoons** (NW Pacific / China Sea), and **Willy-Willy** (Australia).
  - **Anticyclone:** A **High-Pressure centre** with sinking air and outward winds (**clockwise in NH**, anticlockwise in SH), bringing **calm, clear, dry weather**.

### 6. Ocean Currents (महासागरीय धाराएँ)

Ocean currents are massive, continuous streams of seawater driven by planetary winds, Earth's rotation, temperature, and salinity differences.
- **Warm Currents** generally originate near the **Equator** and flow toward the **poles**, warming coastal climates and bringing rainfall.
- **Cold Currents** generally originate near the **poles** (or cold upwelling zones) and flow toward the **Equator**, cooling coasts and suppressing rainfall—which is why major coastal deserts sit beside cold currents!

| Ocean | Major Warm Currents | Major Cold Currents |
|---|---|---|
| **Atlantic Ocean** | **Gulf Stream** (warms Western Europe via **North Atlantic Drift**, keeping European ports ice-free!), Brazil Current, Equatorial Currents. | **Labrador Current**, **Canary Current** (near Sahara), **Benguela Current** (creates Namib Desert), Falkland Current. |
| **Pacific Ocean** | **Kuroshio (Japan) Current**, East Australian Current, North Equatorial Current. | **Oyashio (Kurile) Current**, **California Current**, **Humboldt / Peru Current** (creates Atacama Desert!). |
| **Indian Ocean** | **Agulhas Current**, Mozambique Current, Monsoon Drift (reverses direction with seasons!). | **West Australian Current** (dries Western Australia). |

### Key Points to Remember
- Where a **warm current meets a cold current**, dense fog forms and nutrient-rich waters support huge plankton blooms—creating the **world's richest fishing grounds**, such as the **Grand Banks off Newfoundland** (Gulf Stream + Labrador) and the **seas around Japan** (Kuroshio + Oyashio).
- **Common Mistake to Avoid:** Do not confuse **Richter Scale** (magnitude / energy released) with **Mercalli Scale** (observed intensity / structural damage), or think cyclones spin clockwise in India—India is in the Northern Hemisphere, so cyclones here spin **anticlockwise**!
""",
    },

    # =========================================================================
    # P01.G03 — WORLD GEOGRAPHY: CONTINENTS, OCEANS, RIVERS, MOUNTAINS, STRAITS
    # =========================================================================
    "P01.G03": {
        "id": "P01.G03",
        "title": "World Geography — Continents, Oceans, Rivers, Mountains, Deserts, Grasslands and Straits",
        "hindi": "विश्व भूगोल — महाद्वीप, महासागर, नदियाँ, पर्वत, मरुस्थल, घास के मैदान एवं जलडमरूमध्य",
        "visual": False,
        "searchTerms": [
            "seven continents highest peaks five oceans mariana trench",
            "major world rivers nile amazon yangtze danube rhine congo limpopo",
            "world mountain ranges andes rockies alps himalayas urals atlas",
            "world deserts sahara gobi atacama kalahari thar",
            "world grasslands prairies pampas steppes savanna veld downs llanos",
            "suez canal panama canal strait of gibraltar malacca hormuz bering palk",
            "विश्व भूगोल महाद्वीप महासागर नदियाँ मरुस्थल घास के मैदान जलडमरूमध्य",
        ],
        "markdown": r"""
World Geography questions in competitive exams test your mental map of Earth's continents, oceans, great rivers, mountain chains, deserts, grasslands, and crucial shipping chokepoints. Rather than memorizing isolated names, visualize where each feature sits on the globe and why it matters.

### 1. The Seven Continents of the World (विश्व के सात महाद्वीप)

About **29%** of Earth's surface is land, grouped into seven continents. Listed strictly in **decreasing order of land area**:

| Rank | Continent | Highest Peak (Height) | Key Geographical Highlights |
|---|---|---|---|
| **1** | **Asia (एशिया)** | **Mount Everest** ($8{,}848.86\text{ m}$, Nepal–Tibet) | Largest continent (~30% of Earth's land) and most populous (~60% of humanity); home to the highest plateau (**Tibetan Plateau — "Roof of the World"**) and lowest land point (**Dead Sea**). |
| **2** | **Africa (अफ्रीका)** | **Mount Kilimanjaro** ($5{,}895\text{ m}$, Tanzania) | **Only continent crossed by ALL FOUR major reference lines**: Equator, Tropic of Cancer, Tropic of Capricorn, and Prime Meridian! Home to the **Sahara** desert, **Nile** river, and Great Rift Valley. |
| **3** | **North America** | **Denali / Mt. McKinley** ($6{,}190\text{ m}$, Alaska, USA) | Home to the **Great Lakes** (largest freshwater lake group), Rocky Mountains, and Mississippi–Missouri river system; linked to South America by the Isthmus of Panama. |
| **4** | **South America** | **Mount Aconcagua** ($6{,}961\text{ m}$, Argentina) | Contains the **Andes** (world's longest continental mountain range), the **Amazon** rainforest and river, and the driest non-polar desert (**Atacama**). |
| **5** | **Antarctica** | **Vinson Massif** ($4{,}892\text{ m}$) | Called the **"White Continent"** or **"Continent dedicated to Science"**; ~98% covered by ice sheet; no permanent residents. India's research stations: **Dakshin Gangotri** (first, decommissioned), **Maitri**, and **Bharati** (active). |
| **6** | **Europe** | **Mount Elbrus** ($5{,}642\text{ m}$, Caucasus, Russia) | Separated from Asia by the **Ural Mountains**, Ural River, Caspian Sea, and Caucasus Mountains; deeply indented coastline with many natural harbours; **no deserts**. |
| **7** | **Australia (Oceania)** | **Mount Kosciuszko** ($2{,}228\text{ m}$, mainland) / *Puncak Jaya* ($4{,}884\text{ m}$, Oceania) | **Smallest continent** and an "Island Continent"; famous for the **Great Barrier Reef** (world's largest coral reef system off NE Queensland) and vast interior deserts (*Outback*). |

- **Largest Countries by Area:** 1. Russia, 2. Canada, 3. China, 4. USA, 5. Brazil, 6. Australia, **7. India**.

### 2. The Five Oceans and Deepest Trenches (पाँच महासागर एवं प्रमुख गर्त)

Roughly **71%** of Earth is covered by interconnected ocean waters (97% of all water on Earth is salty ocean water; average ocean salinity is **35 parts per thousand — 35‰**). Listed from largest to smallest:

1. **Pacific Ocean (प्रशांत महासागर):** Largest (~one-third of Earth's surface) and deepest ocean; roughly triangular/circular; encircled by the volcanic Ring of Fire. Deepest point on Earth: **Challenger Deep in the Mariana Trench** ($\approx 10{,}984\text{ m}$ deep, near Guam).
2. **Atlantic Ocean (अटलांटिक महासागर):** Second largest; **S-shaped**; **busiest commercial shipping ocean** connecting Europe and the Americas; split along its centre by the underwater **Mid-Atlantic Ridge**. Deepest point: **Puerto Rico Trench**. Contains the unique **Sargasso Sea** (a sea with no land boundaries, defined by surrounding currents).
3. **Indian Ocean (हिंद महासागर):** Third largest; **only ocean named after a country**; roughly M-shaped/triangular, bounded on the north by Asia. Deepest point: **Sunda / Java Trench**.
4. **Southern (Antarctic) Ocean:** Surrounds Antarctica south of $60^\circ\text{S}$ latitude; driven by the cold Antarctic Circumpolar Current.
5. **Arctic Ocean:** **Smallest and shallowest** ocean, surrounding the North Pole; largely ice-covered in winter; linked to the Pacific through the **Bering Strait**.

### 3. Major Rivers of the World (विश्व की प्रमुख नदियाँ)

| River | Continent / Region | Flows Into | Essential Exam Facts |
|---|---|---|---|
| **Nile (नील)** | Africa (Egypt, Sudan, Uganda, etc.) | Mediterranean Sea | **Longest river in the world** (~6,650 km); formed by **White Nile** (from Lake Victoria) + **Blue Nile** (from Lake Tana, Ethiopia) meeting at Khartoum; **Aswan High Dam**; *"Gift of the Nile"* = Egypt. |
| **Amazon (अमेज़न)** | South America (Peru, Brazil) | Atlantic Ocean | **Largest river by water volume/discharge** and largest drainage basin; flows through the world's largest tropical rainforest. |
| **Yangtze (यांग्त्ज़ी)** | Asia (China) | East China Sea | **Longest river in Asia** (~6,300 km); site of the **Three Gorges Dam** (world's largest hydroelectric power station). |
| **Mississippi–Missouri** | North America (USA) | Gulf of Mexico | Longest river system in North America; forms a famous **bird-foot delta**. |
| **Danube (डेन्यूब)** | Europe | Black Sea | Flows through **10 countries** (more countries than any other river in the world!) and 4 capitals (Vienna, Bratislava, Budapest, Belgrade). |
| **Rhine (राइन)** | Europe (Switzerland → Netherlands) | North Sea | **Busiest inland waterway in Europe**; flows through a rift valley past Germany's Ruhr industrial heartland to Rotterdam port. |
| **Mekong (मेकांग)** | Southeast Asia | South China Sea | Lifeblood of Cambodia, Laos, Thailand, Vietnam, and Myanmar (originates in Tibetan Plateau). |
| **Volga (वोल्गा)** | Europe (Russia) | Caspian Sea | **Longest river in Europe** (~3,530 km); drains into an inland sea rather than an ocean. |
| **Congo / Zaire** | Central Africa | Atlantic Ocean | **Only major river to cross the Equator TWICE**; deepest river in the world. |
| **Limpopo** | Southern Africa | Indian Ocean | **Crosses the Tropic of Capricorn TWICE** *(compare with India's Mahi River crossing Tropic of Cancer twice!)*. |
| **Murray–Darling** | Australia | Southern Ocean | Longest river system of Australia. |

### 4. Major Mountain Ranges of the World (विश्व की प्रमुख पर्वत श्रेणियाँ)

Most great mountain chains are **Young Fold Mountains** (tall, jagged peaks formed by colliding tectonic plates, like the Himalayas, Andes, Rockies, and Alps), whereas ancient ranges worn down over hundreds of millions of years are **Old Fold / Residual Mountains** (like the Urals, Appalachians, and India's Aravallis).

- **Andes (South America):** **Longest continental mountain chain** (~7,000 km) along western South America; Mount Aconcagua.
- **Rockies (North America):** Major young fold range running from Canada through the western USA.
- **Himalayas (Asia):** **Highest mountain range** on Earth; Mount Everest.
- **Alps (Europe):** Young fold range stretching across France, Switzerland, Italy, and Austria; highest peak **Mont Blanc**.
- **Ural Mountains (Russia):** Old fold range forming the traditional boundary between **Europe and Asia**.
- **Atlas Mountains (NW Africa):** Young fold mountains across Morocco, Algeria, and Tunisia.
- **Drakensberg (South Africa):** Major escarpment range of southern Africa.
- **Appalachian Mountains (Eastern USA/Canada)** & **Great Dividing Range (Eastern Australia):** Classic old mountain ranges.

### 5. Major Deserts of the World (विश्व के प्रमुख मरुस्थल)

A desert is defined by **very low rainfall** (typically $<25\text{ cm}$ per year), *not* necessarily high heat—that is why both polar regions and high rain-shadow basins can be deserts!

- **Polar Deserts:** **Antarctica** (overall largest desert on Earth) and **Arctic** are freezing cold deserts.
- **Sahara (North Africa):** **Largest hot desert in the world** (~9.2 million sq km across 11 countries).
- **Arabian Desert (West Asia):** Vast sandy desert across Saudi Arabia and neighbouring Gulf states (*Rub' al Khali* — Empty Quarter).
- **Gobi Desert (Mongolia & Northern China):** Famous **cold rain-shadow desert** sitting north of the Himalayas and Tibetan Plateau.
- **Atacama Desert (Northern Chile, South America):** **Driest non-polar desert on Earth** (rain shadow of the Andes + cold Humboldt Current).
- **Kalahari Desert (Botswana, Namibia, South Africa):** Semi-arid sandy basin; traditional home of the San (Bushmen).
- **Great Victoria & Great Sandy Deserts (Australia):** Cover vast stretches of central and western Australia.
- **Patagonian Desert (Argentina):** Cold rain-shadow desert east of the southern Andes.
- **Thar Desert (India & Pakistan):** Called the Great Indian Desert; the **most densely populated desert** in the world.

### 6. World Grasslands — Tropical vs Temperate (विश्व के प्रमुख घास के मैदान)

Grasslands grow where rainfall is enough for rich grasses but too modest for dense forests. SSC exams love matching each regional grassland name with its continent/country:

| Climate Type | Grassland Name | Region / Country | Key Feature |
|---|---|---|---|
| **Tropical** *(Warm, tall grasses, scattered trees)* | **Savanna (सवाना)** | East & Central Africa | Classic wildlife habitat (*Big Game Country*). |
| **Tropical** | **Llanos (लानोस)** | Venezuela & Colombia | Orinoco River basin. |
| **Tropical** | **Campos (कम्पोस)** | Brazil | Tropical plateau grasslands. |
| **Temperate** *(Mild/cool, nutritious short grasses, ideal for wheat & cattle)* | **Prairies (प्रेयरी)** | USA & Canada (North America) | Nicknamed **"Granary of the World"** (massive wheat & corn belt). |
| **Temperate** | **Pampas (पम्पास)** | Argentina & Uruguay | Famous for wheat farming and beef cattle (*alfalfa* grass). |
| **Temperate** | **Steppes (स्टेपीज़)** | Russia, Ukraine & Central Asia | Stretches across Eurasia; rich black *Chernozem* soil. |
| **Temperate** | **Veld (वेल्ड)** | South Africa | High plateau grasslands; sheep rearing & maize. |
| **Temperate** | **Downs (डाउन्स)** | Australia (Murray–Darling basin) | Famous for Merino sheep & wheat. |
| **Temperate** | **Canterbury** | New Zealand | Temperate dairy & sheep farming plains. |
| **Temperate** | **Pustaz (पुस्ताज़)** | Hungary (Central Europe) | Fertile Danube plain grassland. |

### 7. Famous Lakes, Waterfalls, Canals and Straits (झीलें, जलप्रपात, नहरें एवं जलडमरूमध्य)

- **Notable World Lakes:**
  - **Caspian Sea** (between Europe & Asia): **Largest lake in the world** (saline inland sea).
  - **Lake Superior** (USA–Canada): **Largest freshwater lake by surface area**.
  - **Lake Baikal** (Siberia, Russia): **Deepest lake in the world** ($1{,}642\text{ m}$) and largest freshwater lake by *volume*.
  - **Lake Victoria** (Kenya, Tanzania, Uganda): Largest lake in Africa; Equator passes through it.
  - **Lake Titicaca** (Peru–Bolivia, Andes): **Highest commercially navigable lake** in the world.
  - **Dead Sea** (Israel–Jordan): Lowest land elevation (~430 m below sea level) and so salty (~34% salinity) that swimmers float effortlessly.
- **Famous Waterfalls:** **Angel Falls** (Venezuela, $979\text{ m}$ — **highest uninterrupted waterfall** in the world); **Victoria Falls** (Zambezi River, Zambia–Zimbabwe); **Niagara Falls** (between Lakes Erie and Ontario, USA–Canada).
- **Strategic Man-Made Canals:**
  - **Suez Canal (Egypt, opened 1869):** Connects the **Mediterranean Sea and Red Sea**, cutting the Europe–India sea voyage by roughly $7{,}000\text{ km}$ (no need to sail around Africa's Cape of Good Hope!).
  - **Panama Canal (Panama, opened 1914):** Connects the **Atlantic Ocean and Pacific Ocean** across Central America using a lock system.
  - **Kiel Canal (Germany):** Connects the **North Sea and Baltic Sea**.
- **Crucial Straits (जलडमरूमध्य — narrow natural waterways linking two seas):**

| Strait | Connects These Water Bodies | Separates These Landmasses |
|---|---|---|
| **Strait of Gibraltar** | Atlantic Ocean ↔ Mediterranean Sea | Europe (Spain) & Africa (Morocco) — *"Key to the Mediterranean"*. |
| **Strait of Malacca** | Andaman Sea (Indian Ocean) ↔ South China Sea | Malay Peninsula (Malaysia) & Sumatra (Indonesia) — busiest Asian trade chokepoint. |
| **Strait of Hormuz** | Persian Gulf ↔ Gulf of Oman | Iran & Oman/UAE — vital global crude oil route. |
| **Bab-el-Mandeb** | Red Sea ↔ Gulf of Aden | Yemen (Asia) & Djibouti/Eritrea (Africa). |
| **Bering Strait** | Arctic Ocean ↔ Pacific Ocean (Bering Sea) | Russia (Asia) & Alaska (North America); **International Date Line** runs through it. |
| **Palk Strait** | Bay of Bengal ↔ Palk Bay / Gulf of Mannar | **India (Tamil Nadu) & Sri Lanka**. |
| **Strait of Dover** | English Channel ↔ North Sea | United Kingdom & France. |
| **Bosporus Strait** | Black Sea ↔ Sea of Marmara | European Turkey & Asian Turkey (Istanbul). |
| **Sunda Strait** | Indian Ocean ↔ Java Sea | Sumatra & Java (Indonesia). |

### Common Mistakes to Avoid
- **Longest vs Largest River:** The **Nile** is the *longest* river, whereas the **Amazon** is the *largest* (carrying far more water).
- **Largest Freshwater Lake:** **Lake Superior** is largest by *surface area*, while **Lake Baikal** is *deepest* and holds the largest *volume* of fresh water.
- **Congo vs Limpopo vs Mahi:** Congo crosses the **Equator** twice; Limpopo crosses the **Tropic of Capricorn** twice; India's Mahi River crosses the **Tropic of Cancer** twice!
""",
    },

    # =========================================================================
    # P01.G04 — PHYSICAL GEOGRAPHY OF INDIA
    # =========================================================================
    "P01.G04": {
        "id": "P01.G04",
        "title": "Physical Geography of India — Borders, States, Himalayas, Plains, Plateaus, Coasts and Islands",
        "hindi": "भारत का भौतिक भूगोल — सीमाएँ, राज्य, हिमालय, उत्तरी मैदान, प्रायद्वीपीय पठार, तट एवं द्वीपसमूह",
        "visual": False,
        "searchTerms": [
            "India physical geography tropic of cancer 8 states land borders coastline",
            "Radcliffe McMahon Durand line Himalayas Himadri Himachal Shiwaliks passes",
            "Northern plains bhabar terai bhangar khadar Peninsular plateau Deccan Western Eastern Ghats",
            "Andaman Nicobar Sri Vijaya Puram Lakshadweep 8 9 10 degree channels",
            "28 states 8 union territories India capitals seven sisters",
            "भारत का भौतिक भूगोल हिमालय दर्रे प्रायद्वीपीय पठार राज्य और केंद्रशासित प्रदेश",
        ],
        "markdown": r"""
India is often called a **subcontinent (उपमहाद्वीप)** because within a single nation you find almost every major landform on Earth—snow-capped young mountains, fertile river plains, an ancient volcanic plateau, a sandy desert, long tropical coastlines, and coral and volcanic islands. Mastering India's physical map is one of the smartest investments for any SSC exam.

### 1. Location, Extent, Borders and Coastline (स्थिति, विस्तार एवं सीमाएँ)

- **Hemisphere & Coordinates:** India lies wholly in the **Northern and Eastern Hemispheres**. Its mainland stretches from **$8^\circ 4'\text{N}$ to $37^\circ 6'\text{N}$** latitude and **$68^\circ 7'\text{E}$ to $97^\circ 25'\text{E}$** longitude.
- **Extreme Points of India:**
  - **Northernmost:** Indira Col (Siachen, Ladakh).
  - **Southernmost (Mainland):** Cape Comorin / **Kanyakumari** (Tamil Nadu).
  - **Southernmost (Indian Union):** **Indira Point** ($6^\circ 45'\text{N}$, Great Nicobar Island — submerged partly in the 2004 tsunami).
  - **Westernmost:** Guhar Moti (Kutch, Gujarat) | **Easternmost:** Kibithu (Arunachal Pradesh).
- **Size & Dimensions:** Total area = **$3.287\text{ million sq km}$** (**7th largest country** in the world, 2.4% of global land). North–South length = **$3{,}214\text{ km}$**; East–West width = **$2{,}933\text{ km}$**. Because of the nearly $30^\circ$ longitudinal span, sunrise in Arunachal Pradesh occurs roughly **2 hours earlier** than in Gujarat, yet the whole nation follows one time zone (**IST, $82.5^\circ\text{E}$**).
- **Tropic of Cancer ($23.5^\circ\text{N}$):** Divides India almost into two equal halves, passing through **8 Indian states** (West to East): **Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura, and Mizoram**. *(Easy memory aid: **G**ujarat, **R**ajasthan, **M**P, **C**hhattisgarh, **J**harkhand, **W**est Bengal, **T**ripura, **M**izoram — "Garam Chai, Jalebi With Tea/Milk".)*

#### India's 7 Land Neighbours (Total Land Frontier: 15,106.7 km)
Remember the descending length order with the classic Hindi mnemonic **"बचपन एमबीए" (Ba–Ch–Pa–N M–B–A)**:

| Rank | Neighbouring Country | Border Length | Key Boundary Line & Bordering Indian States / UTs |
|---|---|---|---|
| **1** | **Bangladesh (ब)** | **4,096.7 km** *(Longest!)* | **Radcliffe Line** (1947); borders WB, Assam, Meghalaya, Tripura (surrounded on 3 sides!), Mizoram. |
| **2** | **China (च)** | **3,488 km** | **McMahon Line** (1914, Arunachal sector) & **LAC**; borders Ladakh, HP, Uttarakhand, Sikkim, Arunachal Pradesh. |
| **3** | **Pakistan (प)** | **3,323 km** | **Radcliffe Line** & **LoC**; borders Gujarat, Rajasthan, Punjab, J&K, Ladakh. |
| **4** | **Nepal (न)** | **1,751 km** | Open border; Uttarakhand, UP, Bihar, West Bengal, Sikkim. |
| **5** | **Myanmar (M)** | **1,643 km** | Arunachal Pradesh, Nagaland, Manipur, Mizoram. |
| **6** | **Bhutan (B)** | **699 km** | Sikkim, West Bengal, Assam, Arunachal Pradesh. |
| **7** | **Afghanistan (A)** | **106 km** *(Shortest!)* | **Durand Line** (1893); touches **Ladakh** (Wakhan Corridor in PoK). |

- **Maritime Neighbours:** **Sri Lanka** (separated by **Palk Strait** and **Gulf of Mannar**) and **Maldives** (south of Lakshadweep across the **$8^\circ$ Channel**).
- **Coastline (तटरेखा):** Total coastline including islands = **$7{,}516.6\text{ km}$** (mainland ~$6{,}100\text{ km}$). **9 Coastal States:** **Gujarat** (**longest coastline** among states), Maharashtra, **Goa** (**shortest coastline**), Karnataka, Kerala, Tamil Nadu, **Andhra Pradesh** (2nd longest), Odisha, and West Bengal — plus 4 coastal UTs (Andaman & Nicobar has the longest coastline overall if UTs are counted!).

### 2. The Himalayas and Major Mountain Passes (हिमालय एवं प्रमुख दर्रे)

Formed by the collision of the northward-moving Indian Plate with the Eurasian Plate, the **Himalayas** are **young fold mountains** stretching ~2,400 km from Jammu & Kashmir/Ladakh to Arunachal Pradesh.

- **Trans-Himalayas (North of Great Himalayas):** **Karakoram Range** (home to **K2 / Godwin-Austen**, $8{,}611\text{ m}$ — highest peak in Indian territory [in PoK] and 2nd highest in the world, plus **Siachen Glacier**), **Ladakh Range**, and **Zaskar Range**.
- **Three Parallel Himalayan Ranges (North to South):**
  1. **Greater Himalayas / Himadri (वृहद हिमालय):** Innermost, loftiest continuous range (average $6{,}000\text{ m}$), permanently snowbound with granite core. Major peaks: **Mount Everest** ($8{,}848.86\text{ m}$, Nepal — *Sagarmatha*), **Kanchenjunga** ($8{,}586\text{ m}$, Sikkim — **highest peak in India outside PoK**), Nanga Parbat, **Nanda Devi** ($7{,}816\text{ m}$, Uttarakhand), Kamet, Namcha Barwa.
  2. **Lesser / Middle Himalayas / Himachal (मध्य हिमालय):** Average height $3{,}700\text{–}4{,}500\text{ m}$. Important ranges: **Pir Panjal** (longest), **Dhauladhar**, and **Mahabharat**. Famous valleys (**Kashmir, Kangra, Kullu**) and hill stations (**Shimla, Mussoorie, Nainital, Darjeeling**).
  3. **Outer Himalayas / Shiwaliks (शिवालिक):** Southernmost and youngest foothills ($900\text{–}1{,}100\text{ m}$) made of unconsolidated river gravel. Flat longitudinal valleys between Himachal and Shiwaliks are called **Duns (दून)** in the west (*Dehradun, Kotli Dun, Patli Dun*) and **Duars** in the east.
- **Regional Divisions (West to East by Rivers):** Punjab/Kashmir Himalayas (Indus–Sutlej), Kumaon Himalayas (Sutlej–Kali), Nepal Himalayas (Kali–Teesta), Assam Himalayas (Teesta–Dihang).
- **Purvanchal Hills (Northeast):** Beyond the Dihang gorge, the Himalayas bend south forming **Patkai Bum, Naga Hills, Manipur Hills, and Mizo (Lushai) Hills**. *(Note: **Garo, Khasi, and Jaintia Hills** of Meghalaya are geologically an eastern extension of the **Peninsular Plateau**, NOT the Himalayas!)*

#### Important Mountain Passes of India (भारत के प्रमुख दर्रे)

| Pass Name | State / UT | Connects / Significance |
|---|---|---|
| **Karakoram & Khardung La** | Ladakh | High passes in Karakoram / Ladakh ranges (Leh–Nubra/Siachen route). |
| **Zoji La** | Ladakh / J&K | Connects **Srinagar to Kargil & Leh**. |
| **Banihal Pass** | Jammu & Kashmir | Pir Panjal range; houses the **Jawahar Tunnel** connecting Jammu to Srinagar. |
| **Rohtang Pass & Baralacha La** | Himachal Pradesh | Rohtang links Kullu to Lahaul–Spiti (**Atal Tunnel** bypasses it); Baralacha La links Manali to Leh. |
| **Shipki La** | Himachal Pradesh | **Sutlej River** enters India from Tibet through this pass. |
| **Lipulekh, Mana & Niti** | Uttarakhand | Traditional trade & Kailash–Mansarovar routes to Tibet. |
| **Nathu La & Jelep La** | Sikkim | Historic Silk Route passes linking Sikkim with Tibet (Chumbi Valley). |
| **Bomdi La & Diphu** | Arunachal Pradesh | Bomdi La connects Tawang; Diphu lies near the India–China–Myanmar tri-junction. |
| **Thal Ghat & Bhor Ghat** | Maharashtra (Western Ghats) | Thal Ghat connects **Mumbai–Nashik**; Bhor Ghat connects **Mumbai–Pune**. |
| **Pal Ghat (Palakkad Gap)** | Kerala–Tamil Nadu | Major break in the Western Ghats linking Kochi to Coimbatore. |

### 3. The Northern Plains, Peninsular Plateau, Coasts and Islands

- **The Great Northern Plains (उत्तरी भारत का मैदान):** Formed by rich alluvial silt deposited by the **Indus, Ganga, and Brahmaputra** rivers. Moving south from the Shiwalik foothills toward the riverbeds, you cross **four distinct relief belts**:
  1. **Bhabar (भाबर):** Narrow $8\text{–}16\text{ km}$ porous belt of pebbles/boulders along Shiwalik foothills where hill streams **disappear underground**.
  2. **Terai (तराई):** Damp, marshy belt south of Bhabar where hidden streams **re-emerge**, supporting thick forests and sugarcane/rice (e.g., Dudhwa National Park).
  3. **Bhangar (बांगर):** Elevated terrace of **older alluvium** containing calcareous nodules called **Kankar**; less prone to flooding.
  4. **Khadar (खादर):** Low-lying floodplains of **newer, fine alluvium** renewed by river floods every year—the **most fertile** farmland in India!
- **The Peninsular Plateau (प्रायद्वीपीय पठार):** India's **oldest, largest, and most stable landmass**, originally part of ancient **Gondwanaland**. Divided by the Narmada River into:
  - **Central Highlands:** **Malwa Plateau**, Bundelkhand, Baghelkhand, and the **Chota Nagpur Plateau** (Jharkhand — richest mineral belt of India, drained by Damodar).
  - **Deccan Plateau:** Triangular plateau south of the Satpuras; its northwestern portion (*Deccan Traps*) is made of dark volcanic **basalt lava** that weathered into cotton-rich Black Soil.
  - **Major Peninsular Hills:** **Aravalli Range** (Gujarat to Delhi — **oldest fold mountains in India**; highest peak **Guru Shikhar**, $1{,}722\text{ m}$ at Mount Abu); **Vindhya** and **Satpura** ranges (block mountains flanking the Narmada rift valley; highest peak of Satpura is **Dhupgarh**, $1{,}350\text{ m}$ at Pachmarhi); **Western Ghats / Sahyadri** (continuous steep wall, UNESCO biodiversity hotspot, highest peak **Anamudi**, $2{,}695\text{ m}$ in Kerala — highest peak of South India; **Nilgiri Hills** where Western and Eastern Ghats meet, highest peak **Doda Betta**, $2{,}637\text{ m}$); **Eastern Ghats** (discontinuous hills cut by Mahanadi, Godavari, Krishna, Kaveri; highest peak **Jindhagada / Arma Konda** in Andhra Pradesh, famous peak **Mahendragiri** in Odisha).
- **Coastal Plains & Thar Desert:**
  - **Western Coastal Plain:** Narrow strip (*Konkan* in Maharashtra/Goa, *Kanara* in Karnataka, *Malabar* in Kerala); swift rivers form **estuaries** (no deltas) and Kerala's famous coastal lagoons/backwaters (**Kayals**, e.g., Vembanad).
  - **Eastern Coastal Plain:** Much wider (*Northern Circars* in Odisha/AP, *Coromandel Coast* in Tamil Nadu); gentle slope forms vast fertile **deltas**.
  - **Thar Desert (Marusthali):** Lies west of the Aravallis in Rajasthan; sandy dunes (*Barchans*), $<15\text{ cm}$ annual rainfall, nourished today by the **Indira Gandhi Canal** (from Harike Barrage on Sutlej–Beas).
- **The Two Island Groups (द्वीपसमूह):**
  - **Andaman & Nicobar Islands (Bay of Bengal):** ~572 islands (submerged peaks of Arakan Yoma extension); capital renamed from Port Blair to **Sri Vijaya Puram** (**September 2024**); highest peak **Saddle Peak** (North Andaman); home to India's only active volcano (**Barren Island**) and **Indira Point**. The **$10^\circ$ Channel** separates Andaman from Nicobar, and **Duncan Passage** separates South Andaman from Little Andaman.
  - **Lakshadweep Islands (Arabian Sea):** Smallest UT of India ($32\text{ sq km}$); 36 **coral islands (atolls)**; capital **Kavaratti**. The **$9^\circ$ Channel** separates **Minicoy** from the rest of Lakshadweep, and the **$8^\circ$ Channel** separates **Minicoy from Maldives**.

### 4. Complete Reference: India's 28 States and 8 Union Territories

India currently has **28 States** and **8 Union Territories** (after J&K was reorganized into J&K and Ladakh in Oct 2019, and Dadra & Nagar Haveli was merged with Daman & Diu in Jan 2020).

| Region | States (Capital) — Key Political & Geographical Facts |
|---|---|
| **North (4)** | **Himachal Pradesh** (Shimla / Dharamshala winter), **Punjab** (Chandigarh), **Haryana** (Chandigarh), **Uttarakhand** (Dehradun / Gairsain summer). |
| **Central & Hindi Heartland (5)** | **Uttar Pradesh** (Lucknow — most populous state; shares borders with 8 states + 1 UT Delhi, highest in India!), **Madhya Pradesh** (Bhopal — "Heart of India", largest forest area), **Chhattisgarh** (Raipur), **Bihar** (Patna), **Jharkhand** (Ranchi). |
| **West (4)** | **Rajasthan** (Jaipur — **largest state by area**), **Gujarat** (Gandhinagar — longest state coastline), **Maharashtra** (Mumbai), **Goa** (Panaji — **smallest state by area**). |
| **East (2)** | **West Bengal** (Kolkata), **Odisha** (Bhubaneswar). |
| **South (5)** | **Andhra Pradesh** (Amaravati), **Telangana** (Hyderabad — youngest state, formed 2 June 2014), **Karnataka** (Bengaluru), **Tamil Nadu** (Chennai), **Kerala** (Thiruvananthapuram). |
| **Northeast (8)** | **Seven Sisters:** **Assam** (Dispur), **Arunachal Pradesh** (Itanagar), **Manipur** (Imphal), **Meghalaya** (Shillong), **Mizoram** (Aizawl), **Nagaland** (Kohima), **Tripura** (Agartala) + **"Brother" State:** **Sikkim** (Gangtok — least populous state, India's 1st fully organic state; NOT counted among the Seven Sisters!). |
| **8 Union Territories** | **1. Delhi** (New Delhi — NCT with Assembly), **2. Jammu & Kashmir** (Srinagar/Jammu — Assembly), **3. Puducherry** (Puducherry — Assembly; 4 enclaves across TN, AP & Kerala), **4. Ladakh** (Leh — largest UT by area), **5. Andaman & Nicobar Islands** (**Sri Vijaya Puram** — renamed Sept 2024), **6. Chandigarh** (Chandigarh), **7. Dadra & Nagar Haveli and Daman & Diu** (Daman), **8. Lakshadweep** (Kavaratti — smallest UT). |

### Common Mistakes to Avoid
- **8°, 9°, 10° Channels:** Remember **8 = M–M** (Maldives–Minicoy), **9 = M–L** (Minicoy–Lakshadweep), **10 = A–N** (Andaman–Nicobar).
- **Highest Peak in India:** If an option includes **K2 (Godwin-Austen)**, it is India's highest peak overall (located in PoK); if the question specifies *uncontested / currently administered India*, the answer is **Kanchenjunga** (Sikkim).
""",
    },

    # =========================================================================
    # P01.G05 — DRAINAGE SYSTEM OF INDIA: RIVERS, DAMS, LAKES & WATERFALLS
    # =========================================================================
    "P01.G05": {
        "id": "P01.G05",
        "title": "Drainage System of India — Rivers, Dams, Multipurpose Projects, Lakes and Waterfalls",
        "hindi": "भारत का अपवाह तंत्र — नदियाँ, प्रमुख बाँध, बहुउद्देशीय परियोजनाएँ, झीलें एवं जलप्रपात",
        "visual": False,
        "searchTerms": [
            "Indus river system Indus Waters Treaty 1960 Jhelum Chenab Ravi Beas Sutlej",
            "Ganga river system Bhagirathi Alaknanda Devprayag Yamuna Kosi Son",
            "Brahmaputra Tsangpo Dihang Jamuna Majuli",
            "Peninsular rivers Godavari Krishna Kaveri Mahanadi Narmada Tapi Mahi Luni",
            "major dams India Tehri Bhakra Hirakud Sardar Sarovar Nagarjuna Sagar Idukki",
            "lakes of India Wular Chilika Loktak Sambhar Lonar Vembanad waterfalls Kunchikal Jog",
            "भारत की नदियाँ गंगा ब्रह्मपुत्र गोदावरी नर्मदा बाँध झीलें जलप्रपात",
        ],
        "markdown": r"""
Rivers are the lifelines of India's farms, cities, and power stations. Roughly **77%** of India's drainage flows eastward into the **Bay of Bengal**, while the remaining **23%** flows westward into the **Arabian Sea** (separated by the Delhi Ridge–Aravallis–Vindhyas–Satpuras–Western Ghats water divide). Understanding how Himalayan rivers differ from Peninsular rivers makes memorizing every tributary, dam, lake, and waterfall straightforward.

### 1. Himalayan vs Peninsular Rivers (हिमालयी बनाम प्रायद्वीपीय नदियाँ)

| Feature | Himalayan Rivers (Indus, Ganga, Brahmaputra) | Peninsular Rivers (Godavari, Krishna, Narmada, etc.) |
|---|---|---|
| **Nature of Flow** | **Perennial (सदानीरा)** — fed by both monsoon rain and melting glaciers all year. | **Seasonal (मौसमी)** — mainly rain-fed (Kaveri is an exception, getting both SW & NE monsoon rain). |
| **Age & Course** | Young, long courses cutting deep **V-shaped valleys/gorges**, forming wide meanders and huge deltas. | Much older, shorter courses flowing in broad, shallow mature valleys with fixed channels. |
| **Origin** | Snow-clad Himalayan and Tibetan glaciers. | Western Ghats, Vindhya–Satpura ranges, and Central Highlands. |

### 2. The Three Great Himalayan River Systems

#### A. Indus River System (सिंधु नदी तंत्र)
- **Indus ($2{,}880\text{ km}$ total; ~$1{,}114\text{ km}$ in India):** Originates near **Bokhar Chu glacier** close to **Lake Mansarovar** in Tibet (called *Singi Khamban* — Lion's Mouth). Flows northwest through **Ladakh** (between Ladakh and Zaskar ranges), enters Pakistan near Nanga Parbat, and empties into the **Arabian Sea** near Karachi.
- **Five Famous Punjab Tributaries (*Panjnad*, North to South):**
  1. **Jhelum (झेलम):** Rises from **Verinag** spring (Kashmir); flows through Srinagar and **Wular Lake**; forms part of the India–Pakistan border.
  2. **Chenab (चिनाब):** **Largest tributary** of the Indus; formed by **Chandra and Bhaga** streams meeting in Himachal Pradesh (hence also called *Chandrabhaga*).
  3. **Ravi (रावी):** Rises near **Rohtang Pass** (Kullu Hills, HP); flows through Chamba valley past Lahore.
  4. **Beas (ब्यास):** Rises at **Beas Kund** near Rohtang Pass; **ONLY one of the five rivers that flows ENTIRELY within India**, joining the Sutlej at **Harike** (Punjab).
  5. **Sutlej (सतलुज):** Rises from **Rakas Tal** near Mansarovar (Tibet); enters India through **Shipki La** pass; feeds the **Bhakra-Nangal Dam** and Indira Gandhi Canal.
- **Indus Waters Treaty (1960):** Signed in Karachi between PM **Jawaharlal Nehru** and President **Ayub Khan**, brokered by the **World Bank**. It allocated unrestricted use of the **3 Eastern Rivers (Ravi, Beas, Sutlej)** to **India** and the **3 Western Rivers (Indus, Jhelum, Chenab)** mainly to **Pakistan** (allowing India limited non-consumptive run-of-the-river hydroelectric use).

#### B. Ganga River System (गंगा नदी तंत्र)
India's national river and largest river basin (**$2{,}525\text{ km}$** long). The river takes the name **Ganga** only at **Devprayag** (Uttarakhand), where two headstreams join:
- **Bhagirathi** (from **Gangotri Glacier / Gaumukh**) + **Alaknanda** (from **Satopanth Glacier**, near Badrinath) meet at **Devprayag**!
- *Quick recall — Panch Prayag (five sacred confluences along Alaknanda):* **Vishnuprayag** (+ Dhauliganga), **Nandaprayag** (+ Nandakini), **Karnaprayag** (+ Pindar), **Rudraprayag** (+ Mandakini), and **Devprayag** (+ Bhagirathi).
- Enters the plains at **Haridwar**; flows across Uttarakhand, UP, Bihar, Jharkhand, and West Bengal. At **Farakka** (West Bengal), it bifurcates: one distributary (**Bhagirathi–Hooghly**) flows south past Kolkata, while the main stream enters Bangladesh as the **Padma**, joins the **Jamuna** (Brahmaputra) and **Meghna**, and builds the **Sundarbans Delta** (the **world's largest delta**).
- **Left-Bank Tributaries (from Himalayas, West to East):** **Ramganga, Gomti** (Lucknow sits on its bank), **Ghaghara** (largest by water volume), **Gandak, Kosi** (notorious for shifting course and floods — called the **"Sorrow of Bihar"**), and **Mahananda** (easternmost).
- **Right-Bank Tributaries:**
  - **Yamuna:** **Longest tributary of the Ganga** ($1{,}376\text{ km}$); rises from **Yamunotri Glacier** (Bandarpunch); flows past Delhi and Agra to join Ganga at **Triveni Sangam (Prayagraj)**. Yamuna's own southern tributaries are **Chambal** (famous for ravines/badlands), **Sindh, Betwa, and Ken**.
  - **Son (सोन):** Rises from **Amarkantak Plateau** (MP) and joins Ganga near Patna. *(**Damodar**, once called "Sorrow of Bengal", joins the Hooghly!)*

#### C. Brahmaputra River System (ब्रह्मपुत्र नदी तंत्र)
Originates from the **Chemayungdung Glacier** near Mansarovar in Tibet ($2{,}900\text{ km}$ total). Watch how its name changes along its journey:
1. **Tsangpo** (*"The Purifier"*) in **Tibet** (flows east parallel to Himalayas).
2. Makes a dramatic hairpin U-turn around **Namcha Barwa** peak to enter **Arunachal Pradesh** as **Siang / Dihang**.
3. Joined by **Dibang** and **Lohit** near Sadiya to enter **Assam** as the mighty **Brahmaputra**—here it forms **Majuli**, the **world's largest river island**!
4. Enters **Bangladesh** near Dhubri and is joined by the **Teesta** (from Sikkim), becoming the **Jamuna**.
- **Major Tributaries:** Subansiri, Kameng, Manas, Sankosh, Teesta (right bank); Dibang, Lohit, Dhansiri, Kopili (left bank).

### 3. Peninsular Rivers — East-Flowing vs West-Flowing

#### A. Major East-Flowing Rivers (Drain into Bay of Bengal — Form Deltas)
- **Mahanadi ($851\text{ km}$):** Rises near **Sihawa** (Chhattisgarh), flows across Odisha; site of **Hirakud Dam**.
- **Godavari ($1{,}465\text{ km}$):** Rises at **Trimbakeshwar** (Nashik, Maharashtra); **longest river of Peninsular India**, nicknamed **Dakshin Ganga** (*Ganga of the South*) and **Vridha Ganga** (*Old Ganga*). Key tributaries: **Pranhita (Penganga + Wardha + Wainganga), Indravati, Manjra, Sabari**.
- **Krishna ($1{,}400\text{ km}$):** Rises near **Mahabaleshwar** (Maharashtra); second longest Peninsular river. Key tributaries: **Tungabhadra** (largest), **Bhima, Koyna, Musi** (Hyderabad sits on Musi!).
- **Kaveri ($800\text{ km}$):** Rises at **Talakaveri (Brahmagiri Hills, Kodagu, Karnataka)**; flows through Karnataka and Tamil Nadu (**"Ganga of the South"** culturally); receives summer rain in upper catchment and winter NE monsoon rain in lower catchment, staying **nearly perennial**. Tributaries: Kabini, Bhavani, Amaravati, Hemavati.
- **Other East-Flowing Rivers:** **Subarnarekha** (Jharkhand/Odisha), **Brahmani**, **Vaigai** (Madurai, Tamil Nadu), **Pennar**.

#### B. Major West-Flowing Rivers (Drain into Arabian Sea — Form Estuaries)
- **Narmada ($1{,}312\text{ km}$):** Rises from **Amarkantak Plateau** (MP); **longest west-flowing river of India**; flows westward through a **structural rift valley** between the **Vindhyas (north)** and **Satpuras (south)**; forms **Dhuandhar Falls** (Jabalpur marble rocks) and empties into the **Gulf of Khambhat** near Bharuch.
- **Tapi / Tapti ($724\text{ km}$):** Rises at **Multai** (Betul, MP); flows parallel to Narmada south of the Satpuras into the Gulf of Khambhat past **Surat**; called *"Twin / Handmaid of Narmada"*.
- **Mahi:** Rises in Vindhyas (MP), flows through Rajasthan and Gujarat — **ONLY river in India that crosses the Tropic of Cancer TWICE**!
- **Sabarmati:** Rises in Aravallis (Udaipur), flows past **Ahmedabad** and **Gandhinagar** into Gulf of Khambhat.
- **Luni:** Originates near Pushkar (Rajasthan); largest river of the Thar Desert; an **ephemeral inland drainage river** that disappears into the marshy **Rann of Kutch** without reaching the open sea.
- **Short Swift Coastal Rivers:** **Periyar** (longest river of Kerala), **Bharathapuzha** (Kerala), **Mandovi & Zuari** (Goa), **Sharavathi** (Karnataka — Jog Falls).

### 4. Eighteen Major Dams and Multipurpose Projects of India (प्रमुख बाँध)

Prime Minister Jawaharlal Nehru famously called multipurpose dams the **"Temples of Modern India"**. Memorize these 18 frequently tested dam–river–state pairs:

| # | Dam / Project | River | State(s) | Special Exam Fact |
|---|---|---|---|---|
| 1 | **Tehri Dam** | **Bhagirathi** | Uttarakhand | **Tallest dam in India** ($260.5\text{ m}$), rock-and-earth fill. |
| 2 | **Bhakra-Nangal Dam** | **Sutlej** | HP / Punjab | **Highest straight gravity dam** ($226\text{ m}$); reservoir is **Govind Sagar**. |
| 3 | **Hirakud Dam** | **Mahanadi** | Odisha | **Longest earthen dam in India/world** (~25.8 km with dykes). |
| 4 | **Sardar Sarovar Dam** | **Narmada** | Gujarat | Lifeline of Gujarat/MP/Mah/Raj; near Statue of Unity. |
| 5 | **Indira Sagar Dam** | **Narmada** | Madhya Pradesh | Holds **largest reservoir capacity** in India. |
| 6 | **Nagarjuna Sagar Dam** | **Krishna** | Telangana / AP | One of the world's largest masonry dams. |
| 7 | **Srisailam Dam** | **Krishna** | Andhra Pradesh / Telangana | Major hydroelectric project in Nallamala hills. |
| 8 | **Mettur Dam** | **Kaveri** | Tamil Nadu | Reservoir is **Stanley Reservoir**. |
| 9 | **Krishnarajasagar (KRS)** | **Kaveri** | Karnataka | Designed by Sir **M. Visvesvaraya**; Brindavan Gardens. |
| 10 | **Tungabhadra Dam** | **Tungabhadra** | Karnataka | Joint project of Karnataka and Andhra Pradesh. |
| 11 | **Koyna Dam** | **Koyna** | Maharashtra | Largest hydroelectric project of Maharashtra. |
| 12 | **Idukki Dam** | **Periyar** | Kerala | Famous **double-curvature parabolic arch dam**. |
| 13 | **Mullaperiyar Dam** | **Periyar** | Kerala (operated by TN) | Historic masonry gravity dam (1895). |
| 14 | **Ukai Dam** | **Tapi** | Gujarat | Second largest reservoir in Gujarat (*Vallabh Sagar*). |
| 15 | **Rana Pratap Sagar / Gandhi Sagar** | **Chambal** | Rajasthan / MP | Part of the Chambal Valley Project. |
| 16 | **Salal, Baglihar & Dulhasti** | **Chenab** | Jammu & Kashmir | Major run-of-the-river hydroelectric projects. |
| 17 | **Rihand Dam** | **Rihand** (Son trib.) | Uttar Pradesh | Reservoir **Govind Ballabh Pant Sagar** (India's largest artificial lake by volume). |
| 18 | **Damodar Valley (Maithon / Panchet)** | **Damodar / Barakar** | Jharkhand / WB | **India's FIRST multipurpose river valley project** (1948, modelled on USA's TVA). |

### 5. Important Lakes and Waterfalls of India (भारत की प्रमुख झीलें एवं जलप्रपात)

#### Major Lakes by Type
- **Freshwater Lakes (मीठे पानी की झीलें):**
  - **Wular Lake (J&K):** **Largest freshwater lake in India** (tectonic origin, fed by Jhelum).
  - **Dal Lake (Srinagar, J&K):** *"Jewel in the Crown of Kashmir"*, famous for houseboats (*Shikaras*).
  - **Loktak Lake (Manipur):** Largest freshwater lake in Northeast India; famous for floating vegetation islands called **Phumdis** and the world's **only floating National Park — Keibul Lamjao** (home to the endangered **Sangai** brow-antlered deer!).
  - **Kolleru Lake (Andhra Pradesh):** Large freshwater wetland between the Godavari and Krishna deltas.
  - **Nainital, Bhimtal & Roopkund** (Uttarakhand); **Bhojtal** (Bhopal, MP).
- **Brackish Water Lagoons (लैगून / खारे पानी की तटीय झीलें):**
  - **Chilika Lake (Odisha):** **Largest brackish water lagoon in India** (and Asia); India's **first Ramsar wetland** (1981); famous for Irrawaddy dolphins.
  - **Pulicat Lake (Andhra Pradesh–Tamil Nadu border):** Second largest brackish lagoon; **Sriharikota** island (ISRO's rocket launch centre) separates it from the Bay of Bengal!
  - **Vembanad Lake (Kerala):** **Longest lake in India** (~96.5 km); venue of the famous Nehru Trophy Snake Boat Race (*Vallam Kali*).
- **Inland Saline Lakes:** **Sambhar Lake (Rajasthan)** — **largest inland saltwater lake in India** (major source of salt); **Pangong Tso (Ladakh)** — famous high-altitude brackish lake extending into Tibet.
- **Meteorite / Crater Lake:** **Lonar Lake (Buldhana, Maharashtra)** — formed by a hyper-velocity **meteorite impact** on Deccan basalt rock!

#### Major Waterfalls of India

| Waterfall | River | State | Exam Highlight |
|---|---|---|---|
| **Kunchikal Falls** | **Varahi** | Karnataka | **Highest tiered waterfall in India** ($455\text{ m}$). |
| **Nohkalikai Falls** | Rain-fed (Cherrapunji) | Meghalaya | **Tallest direct plunge waterfall in India** ($340\text{ m}$). |
| **Jog / Gersoppa / Mahatma Gandhi Falls** | **Sharavathi** | Karnataka | Famous 4-stream waterfall (*Raja, Rani, Roarer, Rocket*). |
| **Dudhsagar Falls** | **Mandovi** | Goa | Four-tiered *"Sea of Milk"* waterfall on Goa–Karnataka border. |
| **Shivasamudram Falls** | **Kaveri** | Karnataka | Site of one of **Asia's earliest hydroelectric power stations (1902)**. |
| **Dhuandhar Falls** | **Narmada** | Madhya Pradesh | Marble Rocks gorge at Bhedaghat near Jabalpur. |
| **Chitrakote Falls** | **Indravati** | Chhattisgarh | Horseshoe-shaped; nicknamed **"Niagara of India"**. |
| **Hundru Falls** | **Subarnarekha** | Jharkhand | Near Ranchi on the Chota Nagpur Plateau. |
| **Athirappilly Falls** | **Chalakudy** | Kerala | Largest waterfall of Kerala. |

### Common Mistakes to Avoid
- **Estuary vs Delta:** West-flowing Narmada and Tapi flow swiftly over hard rocky rift beds and form **estuaries**—NEVER deltas!
- **Tallest vs Longest Dam:** **Tehri** (Bhagirathi) is the *tallest* dam; **Bhakra** (Sutlej) is the *highest gravity* dam; **Hirakud** (Mahanadi) is the *longest* dam.
- **Dakshin Ganga:** Geographically, **Godavari** is called *Dakshin Ganga / Vridha Ganga* (by size and age), though culturally **Kaveri** is also called *Ganga of the South*. Watch how the question is worded!
""",
    },

    # =========================================================================
    # P01.G06 — INDIAN CLIMATE, MONSOON, SOILS, FORESTS, PARKS, MINERALS & AGRI
    # =========================================================================
    "P01.G06": {
        "id": "P01.G06",
        "title": "Indian Climate, Monsoon, Soils, Forests, National Parks, Minerals and Agriculture Geography",
        "hindi": "भारत की जलवायु, मानसून, मृदा, वनस्पति, राष्ट्रीय उद्यान, खनिज एवं कृषि भूगोल",
        "visual": False,
        "searchTerms": [
            "Indian monsoon mechanism southwest northeast retreating western disturbances El Nino La Nina",
            "mango showers kalbaisakhi loo Mawsynram",
            "ICAR 8 soils alluvial black regur red laterite saline",
            "forests India evergreen deciduous mangroves Sundarbans",
            "national parks tiger reserves biosphere reserves India Corbett Kaziranga Gir Nilgiri",
            "minerals India coal iron bauxite mica petroleum Digboi",
            "Kharif Rabi Zaid crops irrigation tubewells canals India",
            "भारत की जलवायु मानसून मिट्टियाँ वन राष्ट्रीय उद्यान खनिज और कृषि",
        ],
        "markdown": r"""
Why does Mawsynram in Meghalaya receive over 11,000 mm of rain every year while Jaisalmer in Rajasthan barely sees 150 mm? Why does Gujarat grow cotton so effortlessly while Assam dominates tea? Everything in Indian economic and environmental geography flows logically from **Climate, Soils, and Natural Resources**.

### 1. Indian Climate and the Monsoon Mechanism (भारतीय जलवायु एवं मानसून)

India has a **Tropical Monsoon Climate (उष्णकटिबंधीय मानसूनी जलवायु)**. The word *Monsoon* comes from the Arabic word ***Mausim***, meaning **seasonal reversal of wind direction**. Two huge geographical anchors shape India's climate: the **Himalayas** in the north (acting as a wall that blocks icy Central Asian winds and traps moisture-laden monsoon clouds inside India) and the warm **Indian Ocean** in the south.

#### How the Southwest Monsoon (June–September) Works
1. **Differential Heating & ITCZ Shift:** In May–June, the northern Indian plains and the **Tibetan Plateau** heat up intensely, creating a strong **Low-Pressure trough** and pulling the **Inter-Tropical Convergence Zone (ITCZ)** north over the Ganga plain.
2. **Moisture Rush:** High-pressure Southeast Trade Winds over the southern Indian Ocean rush north across the Equator. Thanks to the **Coriolis Force**, they turn right to become the **Southwest Monsoon**, bursting dramatically on the **Kerala coast around 1 June**.
3. **Two Branches of the Southwest Monsoon:**
   - **Arabian Sea Branch:** Strikes the steep **Western Ghats**, dumping torrential rain on the windward coastal side (Mumbai, Konkan, Malabar) while leaving the leeward interior Deccan (Pune, Vidarbha) a dry **rain-shadow zone**. Further north, it blows **parallel to the Aravalli Hills** without obstruction—which is why Western Rajasthan remains a desert!
   - **Bay of Bengal Branch:** Sweeps north into the funnel-shaped Garo–Khasi–Jaintia Hills of Meghalaya, giving **Mawsynram** (and nearby **Cherrapunji**) the **highest average annual rainfall in the world**. Deflected by the Himalayas, it marches westward up the Ganga valley, gradually losing moisture from Kolkata → Patna → Prayagraj → Delhi.
- **Retreating / Northeast Monsoon (October–December):** As land cools in autumn, winds reverse direction and blow from land toward sea. Dry over most of India, they pick up moisture while crossing the Bay of Bengal and bring **winter rainfall to Tamil Nadu and the Coromandel Coast** (Chennai gets most of its rain in Oct–Dec!).
- **Western Disturbances (पश्चिमी विक्षोभ):** Shallow extra-tropical cyclones originating over the **Mediterranean Sea** and carried eastward by the **Subtropical Westerly Jet Stream** in winter (Dec–Feb). They bring snow to the Himalayas and light winter showers to Punjab, Haryana, Delhi, and UP—which are **highly beneficial for Rabi wheat crops**!
- **El Niño vs La Niña:**
  - **El Niño:** Unusual **warming** of eastern Pacific surface waters off Peru → shifts atmospheric circulation and generally **weakens the Indian monsoon** (causing drought risk).
  - **La Niña:** Unusual **cooling** of eastern Pacific waters → generally **strengthens the Indian monsoon** (above-normal rainfall).
- **Important Local Pre-Monsoon Showers (March–May):**
  - **Loo (लू):** Scorching, dry hot winds across Northern Plains.
  - **Nor'westers / Kalbaisakhi (कालबैसाखी):** Violent evening thunderstorms in **West Bengal** and **Assam** (called ***Bardoli Chheerha*** in Assam) — very helpful for tea, jute, and early rice.
  - **Mango Showers (आम्र वर्षा):** Pre-monsoon rains in **Kerala and coastal Karnataka** that help ripen mangoes early.
  - **Blossom Showers (फूलों की बौछार):** April showers in **Kerala and Karnataka** that trigger **coffee flowers** to bloom.

### 2. Eight Major Soil Groups of India (ICAR Classification — भारत की प्रमुख मिट्टियाँ)

The Indian Council of Agricultural Research (ICAR) divides Indian soils into **8 major groups**:

| Soil Type | Share & Main Regions | Composition & Key Features | Ideal Crops |
|---|---|---|---|
| **1. Alluvial Soil (जलोढ़ मृदा)** | **Largest (~40%)**; Northern Plains & Eastern Deltas | Deposited by rivers (**Khadar** = new fertile, **Bhangar** = old). Rich in **Potash**, deficient in **Nitrogen & Phosphorus**. | Wheat, Rice, Sugarcane, Pulses, Oilseeds. |
| **2. Black / Regur Soil (काली / रेगुर मृदा)** | ~15%; Deccan Plateau (Maharashtra, Gujarat, MP) | Weathered from volcanic **basalt lava**; deep clay that holds moisture well; cracks in summer (**"self-ploughing" soil**). Rich in lime, iron, magnesium. | **Cotton** (hence *"Black Cotton Soil"*), Soybean, Citrus, Sugarcane. |
| **3. Red & Yellow Soil (लाल एवं पीली मृदा)** | ~18%; Tamil Nadu, Karnataka, Odisha, Chhattisgarh, Jharkhand | Red colour from **iron oxide** in crystalline metamorphic rocks; turns **yellow when hydrated**. | Millets, Groundnut, Tobacco, Pulses. |
| **4. Laterite Soil (लैटेराइट मृदा)** | ~3.7%; Western Ghats, Kerala, Meghalaya, Odisha hills | Formed by intense **leaching** under heavy rain & high heat (silica washes away, leaving iron/aluminium oxides); hardens like **brick** when dry. | **Cashew nut**, Tea, Coffee, Rubber, Tapioca. |
| **5. Arid / Desert Soil** | W. Rajasthan, N. Gujarat | Sandy, porous, high salt content, low humus; turns productive under canal irrigation. | Bajra, Jowar, Guar, Mustard. |
| **6. Saline & Alkaline Soil** | *Usara / Reh / Kallar* in dry/over-irrigated UP, Punjab, Gujarat | High sodium/magnesium salts make it infertile; reclaimed by adding **Gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$)**! | Salt-tolerant rice, Barley (after reclamation). |
| **7. Peaty & Marshy Soil** | Kerala (*Kari*), Sundarbans, coastal Odisha | Heavy rainfall + waterlogging → very rich in dark **organic matter (humus)**; acidic. | Paddy (Rice), Jute. |
| **8. Forest & Mountain Soil** | Himalayan slopes & Western Ghats peaks | Acidic with low humus in snow zones; fertile in valleys. | Apples, Saffron, Tea, Spices, Temperate fruits. |

### 3. Five Natural Vegetation (Forest) Types of India

1. **Tropical Evergreen Forests (उष्णकटिबंधीय सदाबहार वन):** Areas with **$>200\text{ cm}$ rainfall** (Western Ghats, Northeast India, Andaman & Nicobar). Trees stay green year-round with tall dense canopies: **Rosewood, Mahogany, Ebony, Rubber, Cinchona**.
2. **Tropical Deciduous / Monsoon Forests (पर्णपाती वन):** **Most widespread forest type in India** ($70\text{–}200\text{ cm}$ rain). Trees shed leaves in dry summer to conserve water. *Moist Deciduous:* **Teak (सागौन), Sal, Sandalwood, Shisham, Bamboo**. *Dry Deciduous:* **Tendu, Palas, Khair, Amaltas**.
3. **Tropical Thorn Forests:** $<70\text{ cm}$ rain (Rajasthan, dry Deccan); deep roots & spiny leaves to cut water loss — **Acacia (Babool), Khejri, Cactus, Date Palm**.
4. **Montane (Mountain) Forests:** Change with altitude in the Himalayas — Wet Temperate (**Oak, Chestnut**) → Coniferous (**Pine/Chir, Deodar, Spruce, Silver Fir**) → **Alpine Grasslands** (*Bugyals* in Uttarakhand, *Margs* in Kashmir) → Tundra mosses/lichens.
5. **Littoral and Swamp (Mangrove) Forests (मैंग्रोव वन):** Grow in salty tidal river deltas (**Sundarbans** in WB — named after ***Sundari*** trees, **Bhitarkanika** in Odisha, **Pichavaram** in TN, Gujarat coast). Have specialized aerial breathing roots called **Pneumatophores** and act as a coastal shield against cyclones and tsunamis.

### 4. Protected Areas — Top 25 National Parks, Tiger Reserves & Biosphere Reserves

India's wildlife network includes over 106 National Parks, 50+ Tiger Reserves (under **Project Tiger, launched 1973**; **Project Elephant, launched 1992**), and **18 Biosphere Reserves** (of which **12** are in UNESCO's Man and Biosphere [MAB] Network — **Nilgiri Biosphere Reserve** [TN–Kerala–Karnataka, 1986] was **India's first Biosphere Reserve**!).

| State / UT | Top National Parks & Tiger Reserves | Famous Iconic Wildlife / Key Fact |
|---|---|---|
| **Uttarakhand** | **1. Jim Corbett NP**, **2. Valley of Flowers NP**, **3. Nanda Devi NP** | Corbett (**1936**, originally Hailey NP) is **India's FIRST National Park** & launch site of Project Tiger! |
| **Assam** | **4. Kaziranga NP**, **5. Manas NP** | Kaziranga = **Great Indian One-Horned Rhinoceros** (UNESCO); Manas = Pygmy Hog & Golden Langur. |
| **Gujarat** | **6. Gir Forest NP** | **Only natural wild home of the Asiatic Lion** in the world! |
| **West Bengal** | **7. Sundarbans NP** | **Royal Bengal Tiger** in world's largest mangrove forest (UNESCO). |
| **Manipur** | **8. Keibul Lamjao NP** | World's **ONLY floating National Park** (Loktak Lake); **Sangai** (dancing deer). |
| **Ladakh & J&K** | **9. Hemis NP** (Ladakh), **10. Dachigam NP** (J&K) | Hemis = **Largest NP in India** (Snow Leopard); Dachigam = **Kashmir Stag (Hangul)**. |
| **Andaman & Nicobar** | **11. South Button Island NP** | **Smallest National Park in India** ($0.03\text{ sq km}$). |
| **Madhya Pradesh** | **12. Kanha NP**, **13. Bandhavgarh NP**, **14. Pench NP**, **15. Kuno NP** | MP is called **"Tiger State of India"**; **Kuno NP** hosts **Project Cheetah** (reintroduction from Namibia/South Africa, 2022–23). |
| **Rajasthan** | **16. Ranthambore NP**, **17. Keoladeo Ghana NP** (Bharatpur) | Ranthambore = Bengal Tiger; Keoladeo = famous migratory bird sanctuary (UNESCO). |
| **Himachal Pradesh** | **18. Great Himalayan NP** | UNESCO Natural site; Western Tragopan & Snow Leopard. |
| **Kerala** | **19. Periyar NP**, **20. Silent Valley NP** | Periyar = Elephants & Tigers; Silent Valley = Lion-tailed Macaque in untouched rainforest. |
| **Karnataka** | **21. Bandipur NP**, **22. Nagarhole NP** | Core of the **Nilgiri Biosphere Reserve** (tigers & elephants). |
| **Tamil Nadu** | **23. Mudumalai NP** (also **Gulf of Mannar** Marine NP) | Tigers, elephants; Gulf of Mannar is famous for **Dugong (Sea Cow)**. |
| **Odisha** | **24. Simlipal NP**, **25. Bhitarkanika NP** | Simlipal = Melanistic (black) tigers; Bhitarkanika = Saltwater Crocodiles & nearby Gahirmatha **Olive Ridley Turtles**. *(Also note **Tadoba-Andhari** in Maharashtra & **Dudhwa** in UP!)* |

### 5. Major Mineral Belts and Leading Producers of India (प्रमुख खनिज)

India's richest mineral heartland is the **Chota Nagpur Plateau** (Jharkhand, Odisha, Chhattisgarh, West Bengal).
- **Coal (कोयला):** ~98% comes from **Gondwana coalfields** — **Jharia & Bokaro** (Jharkhand), **Raniganj** (West Bengal — oldest coalfield in India), **Korba** (Chhattisgarh), **Talcher** (Odisha), **Singrauli** (MP/UP), **Singareni** (Telangana). **Lignite** (brown coal) is mined at **Neyveli** (Tamil Nadu).
- **Iron Ore (लौह अयस्क):** High-grade **Haematite & Magnetite** in **Mayurbhanj & Keonjhar** (Odisha — top producer!), **Singhbhum / Noamundi** (Jharkhand), **Bailadila & Dalli-Rajhara** (Chhattisgarh), **Kudremukh & Bellary** (Karnataka).
- **Bauxite (Ore of Aluminium):** **Odisha** (Kalahandi, Koraput, Panchpatmali) is by far India's #1 producer!
- **Mica (अभ्रक):** Insulator used in electronics — **Andhra Pradesh** (Nellore) & **Koderma** (Jharkhand — *"Mica Capital"*).
- **Copper (ताँबा):** **Khetri** mines (Rajasthan — ancient Harappan source!), **Malanjkhand** (Madhya Pradesh — largest reserves), **Ghatsila** (Jharkhand).
- **Gold, Diamond & Nuclear Minerals:** Gold — **Hutti & Kolar** (Karnataka); Diamond — **Panna** (Madhya Pradesh); **Uranium** — **Jaduguda** (Jharkhand, oldest mine) & **Tummalapalle** (Andhra Pradesh); **Thorium** — **Monazite sands** of **Kerala** coasts!
- **Petroleum & Natural Gas:** **Digboi** (Assam — **Asia's oldest oil refinery, 1901**), Naharkatiya (Assam), **Mumbai High** (India's largest offshore oilfield in Arabian Sea), **Ankleshwar** (Gujarat), **Barmer** (Rajasthan), and **Krishna–Godavari (KG) Basin** (offshore gas).

### 6. Agriculture Seasons, Top Crop States and Irrigation Geography

Agriculture employs nearly half of India's workforce and follows **three distinct cropping seasons**:

| Season | Sowing → Harvest | Weather Needs | Major Crops |
|---|---|---|---|
| **Kharif (खरीफ)** | **June–July → Sept–Oct** | Warm & wet (Southwest Monsoon crops). | **Rice (Paddy), Maize, Cotton, Jute, Groundnut, Soybean, Bajra, Jowar, Tur (Arhar)**. |
| **Rabi (रबी)** | **Oct–Nov → March–April** | Cool winter growth, warm dry harvest (helped by Western Disturbances). | **Wheat, Barley, Gram (Chana), Mustard, Peas, Linseed**. |
| **Zaid (जायद)** | **March → June** | Short hot summer window between Rabi and Kharif. | **Watermelon, Muskmelon, Cucumber, Bitter Gourd, Summer Fodder**. |

- **Leading Crop–State Associations to Remember:** **Wheat & Sugarcane** → Uttar Pradesh; **Rice & Jute** → West Bengal (Telangana/UP also top rice producers); **Cotton & Groundnut** → Gujarat; **Soybean & Pulses** → Madhya Pradesh; **Tea** → Assam (followed by WB/Darjeeling); **Coffee & Ragi** → Karnataka; **Natural Rubber, Black Pepper & Cardamom** → Kerala; **Saffron (*Kesar*)** → Jammu & Kashmir (Pampore *Karewa* soil!).
- **Sources of Irrigation in India:**
  1. **Wells and Tube Wells (~62% — Largest share!):** Dominate the alluvial Northern Plains (UP, Punjab, Haryana, Bihar) where groundwater is abundant.
  2. **Canals (~24%):** Second largest; major in Punjab, Haryana, UP, Rajasthan (Indira Gandhi Canal), and coastal deltas.
  3. **Tanks (~3%):** Concentrated in hard-rock **Peninsular India** (Tamil Nadu, Andhra Pradesh, Karnataka, Telangana) where digging wells is difficult.
  4. **Micro-Irrigation (Drip & Sprinkler):** Saves 40–60% water; promoted under *Pradhan Mantri Krishi Sinchayee Yojana (PMKSY — "Per Drop More Crop")*.

### Common Mistakes to Avoid
- **Winter Rain in India:** Punjab/Haryana/UP get winter rain from **Western Disturbances** (Mediterranean), whereas **Tamil Nadu** gets winter rain from the **Retreating / Northeast Monsoon** (Bay of Bengal).
- **Highest Rainfall Place:** **Mawsynram** (Meghalaya) holds the record for highest average annual rainfall (ahead of neighbouring Cherrapunji).
""",
    },

    # =========================================================================
    # P01.S01 — COMPLETE GENERAL PHYSICS
    # =========================================================================
    "P01.S01": {
        "id": "P01.S01",
        "title": "Complete General Physics — Units, Instruments, Mechanics, Heat, Sound, Light, Electricity and Nuclear Physics",
        "hindi": "संपूर्ण सामान्य भौतिकी — मात्रक, यंत्र, यांत्रिकी, ऊष्मा, ध्वनि, प्रकाश, विद्युत एवं नाभिकीय भौतिकी",
        "visual": False,
        "searchTerms": [
            "SI units derived units 22 measuring instruments physics",
            "Newton laws of motion friction work energy power gravitation escape velocity",
            "Archimedes Pascal Bernoulli surface tension capillarity",
            "heat conduction convection radiation anomalous expansion water latent heat",
            "sound waves echo Doppler SONAR ultrasonic",
            "reflection refraction TIR optical fibre mirrors lenses myopia hypermetropia rainbow",
            "Ohm law series parallel fuse AC DC dynamo transformer",
            "nuclear fission fusion X-rays isotopes CV Raman Indian physicists",
            "सामान्य भौतिकी मात्रक यंत्र न्यूटन के नियम प्रकाश ध्वनि विद्युत नाभिकीय ऊर्जा",
        ],
        "markdown": r"""
General Physics in SSC exams focuses less on heavy numerical calculations and much more on **everyday scientific principles**: why a rocket launches, why a spoon looks bent in water, which lens fixes short-sightedness, or why a fuse wire must melt easily. When you understand the simple logic behind each law, you can solve both direct and application-based questions effortlessly.

### 1. Units and 22 Essential Measuring Instruments (मात्रक एवं मापक यंत्र)

The International System of Units (**SI**) rests on **7 Base Quantities**: Length (**metre, m**), Mass (**kilogram, kg**), Time (**second, s**), Electric Current (**ampere, A**), Thermodynamic Temperature (**kelvin, K**), Luminous Intensity (**candela, cd**), and Amount of Substance (**mole, mol**).

- **Frequently Asked Derived & Practical Units:** Force — **Newton (N)**; Work / Energy / Heat — **Joule (J)** (*calorie* for food heat: $1\text{ cal} = 4.186\text{ J}$); Power — **Watt (W)** ($1\text{ Horsepower} = 746\text{ W}$); Pressure — **Pascal (Pa)** or **Bar**; Frequency — **Hertz (Hz)**; Electric Charge — **Coulomb (C)**; Potential Difference — **Volt (V)**; Resistance — **Ohm ($\Omega$)**; Lens Power — **Dioptre (D)**; Sound Loudness — **Decibel (dB)**; Magnetic Flux — **Weber (Wb)**; Radioactivity — **Becquerel (Bq)**; Ozone Thickness — **Dobson Unit (DU)**.

#### 22 Measuring Instruments to Know

| # | Instrument | What It Measures | # | Instrument | What It Measures |
|---|---|---|---|---|---|
| 1 | **Ammeter** | Electric current (connected in **series**) | 12 | **Fathometer** | Depth of the ocean (using sound waves) |
| 2 | **Voltmeter** | Potential difference (connected in **parallel**) | 13 | **Pyrometer** | Very high temperatures (furnaces, Sun) |
| 3 | **Galvanometer** | Presence & direction of tiny electric currents | 14 | **Calorimeter** | Quantity of heat absorbed/released |
| 4 | **Barometer** | Atmospheric pressure (sudden drop = storm!) | 15 | **Odometer** | Distance travelled by a vehicle |
| 5 | **Altimeter** | Altitude / height of an aircraft | 16 | **Speedometer** | Instantaneous speed of a vehicle |
| 6 | **Anemometer** | Speed / velocity of wind | 17 | **Tachometer** | Rotational speed (RPM) of shafts/engines |
| 7 | **Hygrometer** | Relative humidity (moisture) in air | 18 | **Manometer** | Pressure of gases in a closed container |
| 8 | **Hydrometer** | Specific gravity / relative density of liquids | 19 | **Stethoscope** | Heartbeat & lung sounds (acoustic reflection) |
| 9 | **Lactometer** | Purity / density of milk | 20 | **ECG (Electrocardiograph)** | Electrical activity of the human heart |
| 10 | **Sphygmomanometer** | Human blood pressure | 21 | **Audiometer** | Intensity of sound / hearing ability |
| 11 | **Seismograph** | Earthquake seismic waves | 22 | **Crescograph** | Growth in plants (invented by **J.C. Bose**!) |

### 2. Mechanics, Gravitation and Properties of Matter (यांत्रिकी एवं गुरुत्वाकर्षण)

- **Scalar vs Vector Quantities:** **Scalars (अदिश)** have *only magnitude* (mass, distance, speed, time, work, energy, power, temperature, density). **Vectors (सदिश)** have *both magnitude and direction* (displacement, velocity, acceleration, force, momentum, weight, impulse).
- **Newton's Three Laws of Motion:**
  1. **First Law (Law of Inertia — जड़त्व का नियम):** An object stays at rest or moves in a straight line at constant speed unless an external force acts on it. *Examples:* Passengers lean forward when a bus brakes suddenly; shaking a mango tree drops ripe mangoes; beating a carpet shakes dust loose.
  2. **Second Law ($F = ma$):** Force equals the rate of change of momentum ($p = mv$). *Examples:* A fielder pulls his hands backward while catching a fast cricket ball to increase stopping time and reduce impact force; seat belts and airbags protect passengers the same way.
  3. **Third Law (Action–Reaction):** Every action has an equal and opposite reaction acting on two different bodies. *Examples:* Rocket propulsion, recoil of a gun when fired, swimming forward by pushing water back, walking on the ground.
- **Friction (घर्षण):** Opposes relative motion between surfaces: **Static Friction > Sliding Friction > Rolling Friction**. That is why heavy luggage has wheels and machines use **ball bearings** and lubricants to convert sliding into rolling friction.
- **Work, Energy and Power:** Work $W = F \cdot s \cos\theta$ (if a coolie walks horizontally carrying luggage on his head, $\theta = 90^\circ$, so physics says work done against gravity is **zero**!). **Kinetic Energy** $= \frac{1}{2}mv^2$; **Potential Energy** $= mgh$. By the **Law of Conservation of Energy**, energy can never be created or destroyed—only transformed (e.g., microphone: sound → electrical; solar cell: light → electrical).
- **Gravitation & Satellites:** Acceleration due to gravity on Earth is $g \approx 9.8\text{ m/s}^2$. Because Earth bulges at the Equator, **$g$ is maximum at the Poles, minimum at the Equator, and zero at the centre of Earth**. **Mass** stays constant everywhere, while **Weight ($W = mg$)** changes—on the Moon ($g_{\text{moon}} = \frac{1}{6}g_{\text{earth}}$), a $60\text{ kg}$ person has mass $60\text{ kg}$ but weighs only one-sixth as much!
  - **Escape Velocity (पलायन वेग):** Minimum speed needed to break free from Earth's gravity permanently $\approx \mathbf{11.2\text{ km/s}}$ (on Moon $\approx 2.38\text{ km/s}$, too low to hold an atmosphere!).
  - **Geostationary Satellite:** Orbits West to East above the Equator at **~36,000 km** height with a **24-hour** time period, appearing fixed over one spot (used for TV & communication).
- **Fluid Mechanics & Everyday Matter Principles:**
  - **Archimedes' Principle:** A submerged body experiences an upward buoyant force equal to the weight of fluid it displaces—explains why massive steel ships float (hollow shape displaces huge water volume) and how submarines and lactometers work.
  - **Pascal's Law:** Pressure applied to a confined liquid spreads equally in all directions—principle of **hydraulic brakes, hydraulic lifts, and hydraulic press**.
  - **Bernoulli's Principle:** Where fluid speed rises, pressure drops—explains aerodynamic **lift on aeroplane wings**, roofs blowing off in storms, and the swing of a spinning cricket ball.
  - **Surface Tension (पृष्ठ तनाव):** Liquid surface acts like a stretched elastic film trying to minimize area—explains **spherical raindrops**, insects walking on water, and why **hot soup tastes better** (heating lowers surface tension so it spreads across the tongue) and **soap/detergent cleans clothes** (lowers water's surface tension).
  - **Capillarity (केशिकत्व):** Rise or fall of liquid inside narrow tubes—explains oil climbing a lantern wick, ink soaking into blotting paper, and water moving through soil pores and plant tissues.

### 3. Heat and Thermodynamics (ऊष्मा एवं ऊष्मागतिकी)

- **Temperature Scales:** $\dfrac{C}{5} = \dfrac{F - 32}{9}$ and $K = C + 273.15$.
  - **$-40^\circ\text{C} = -40^\circ\text{F}$** (the exact point where Celsius and Fahrenheit coincide!).
  - Normal human body temperature = **$37^\circ\text{C} = 98.6^\circ\text{F} = 310\text{ K}$**.
  - **Absolute Zero** = $0\text{ K} = -273.15^\circ\text{C}$ (lowest theoretically possible temperature).
- **Three Modes of Heat Transfer:**
  1. **Conduction (चालन):** Particle-to-particle transfer in **solids** (metal spoon heating up in hot tea).
  2. **Convection (संवहन):** Actual movement of warm fluid upward and cool fluid downward in **liquids and gases** (boiling water, sea breeze, room heaters).
  3. **Radiation (विकिरण):** Transfer via electromagnetic waves requiring **NO medium** (Sun's heat reaching Earth through vacuum; thermos flasks have silvered vacuum walls to block all three!).
- **Anomalous Expansion of Water:** Unlike most liquids, water contracts when heated from $0^\circ\text{C}$ to **$4^\circ\text{C}$** and reaches **maximum density (minimum volume) at $4^\circ\text{C}$**. Therefore, **ice is less dense than water and floats**, insulating lakes from the top so fish survive winter underneath!
- **Latent Heat (गुप्त ऊष्मा) & Evaporation:** Heat absorbed or released during a *change of state* without changing temperature. **Steam at $100^\circ\text{C}$ causes far worse burns than boiling water at $100^\circ\text{C}$** because steam carries extra *latent heat of vaporization*. **Evaporation causes cooling**—that is why water stays cool in porous earthen pots (*matka*), sweating cools our skin, and desert coolers work best on hot dry days.

### 4. Sound Waves (ध्वनि तरंगें)

Sound is a **mechanical longitudinal wave** produced by vibrating objects—it **requires a medium** and **CANNOT travel through vacuum** (astronauts on the Moon cannot hear each other without radio!).
- **Speed of Sound:** Fastest in **Solids** (steel $\approx 5{,}960\text{ m/s}$) > **Liquids** (water $\approx 1{,}500\text{ m/s}$) > **Gases** (air $\approx 343\text{ m/s}$ at $20^\circ\text{C}$). Speed increases with temperature and humidity, and is **independent of air pressure** at constant temperature.
- **Frequency Ranges:**
  - **Infrasonic ($<20\text{ Hz}$):** Earthquakes, whales, elephants.
  - **Audible Range ($20\text{ Hz to }20{,}000\text{ Hz}$):** Human hearing range.
  - **Ultrasonic ($>20{,}000\text{ Hz}$):** Used by **bats and dolphins** for echolocation, in medical **ultrasound scans**, cleaning delicate parts, and **SONAR** (*Sound Navigation and Ranging*) to measure sea depth and locate submarines.
- **Echo (प्रतिध्वनि):** Clear repetition of sound by reflection; requires a minimum distance of **~17.2 metres** from the reflecting wall (since human ear persists sound for $0.1\text{ s}$).
- **Sound Characteristics:** **Pitch** depends on **frequency** (shrill voice = higher frequency); **Loudness** depends on **amplitude** (measured in decibels); **Quality / Timbre** distinguishes a guitar from a flute playing the same note.
- **Doppler Effect:** Apparent shift in pitch when a sound source moves relative to the listener—an approaching ambulance siren sounds sharper (higher pitch) and drops lower as it races away.

### 5. Light and Optics (प्रकाश एवं प्रकाशिकी)

Light is an **electromagnetic transverse wave** that travels through vacuum at **$3 \times 10^8\text{ m/s}$** (fastest speed in nature!).
- **Reflection (परावर्तन):** Angle of incidence = Angle of reflection. A plane mirror forms a virtual, erect, laterally inverted image of the same size at the same distance; to see your full height, a mirror needs to be at least **half your height**.
- **Refraction (अपवर्तन):** Bending of light when entering a medium of different optical density—causes a **pencil in water to look bent**, a pond to appear **shallower than real**, **twinkling of stars** (atmospheric refraction), and **advanced sunrise / delayed sunset** (by ~2 minutes each).
- **Total Internal Reflection (पूर्ण आंतरिक परावर्तन — TIR):** Happens when light moves from a **denser to rarer medium** at an angle greater than the critical angle. Classic examples: **Mirage in deserts**, **sparkling brilliance of diamonds**, and **Optical Fibres** (carrying high-speed internet and medical endoscopy signals!).
- **Uses of Mirrors and Lenses:**

| Optical Device | Image Nature & Common Uses |
|---|---|
| **Concave Mirror (अवतल दर्पण)** | Converging; enlarges nearby objects → **Shaving/make-up mirrors, dentist mirrors, car headlights, torches, solar furnaces**. |
| **Convex Mirror (उत्तल दर्पण)** | Always forms **virtual, erect, diminished** image with wide field of view → **Vehicle rear-view / side mirrors**, shop security mirrors. |
| **Convex Lens (उत्तल लेंस)** | Converging lens → **Magnifying glass, camera, microscope, human eye lens**, corrects **Hypermetropia**. |
| **Concave Lens (अवतल लेंस)** | Diverging lens → Door peepholes, corrects **Myopia**. |

- **Human Eye Defects (दृष्टि दोष):**
  - **Myopia (Near-sightedness / निकट दृष्टि दोष):** Near objects clear, distant objects blurred (image forms *before* retina) → corrected by **Concave Lens**.
  - **Hypermetropia (Far-sightedness / दूर दृष्टि दोष):** Distant objects clear, near reading blurred (image forms *behind* retina) → corrected by **Convex Lens**.
  - **Presbyopia (जरा दृष्टि दोष):** Age-related loss of lens flexibility → corrected by **Bifocal Lens**.
  - **Astigmatism (अबिंदुकता):** Irregular cornea curvature → corrected by **Cylindrical Lens**.
  - **Cataract (मोतियाबिंद):** Eye lens becomes milky/cloudy in old age → cured by lens replacement surgery. *(Least distance of distinct vision for a healthy eye = **25 cm**.)*
- **Dispersion & Scattering:** Passing white light through a prism splits it into **VIBGYOR** (Red has **longest wavelength** and bends least; Violet has **shortest wavelength** and bends most). A **Rainbow** forms opposite the Sun by **refraction + dispersion + internal reflection** inside raindrops. **Rayleigh Scattering** scatters short blue wavelengths most strongly—explaining why the **sky looks blue** (black to astronauts in space where there is no air!) and why **sunrise, sunset, and danger signals appear red** (red travels farthest with least scattering).

### 6. Electricity, Magnetism and Nuclear Physics (विद्युत, चुंबकत्व एवं नाभिकीय भौतिकी)

- **Ohm's Law:** $V = IR$ (at constant temperature). Resistance $R = \rho \dfrac{L}{A}$ increases with wire length and decreases with thickness.
- **Series vs Parallel:** In **series**, $R_{\text{total}} = R_1 + R_2$ (one bulb fusing breaks the whole chain). **Domestic household wiring is ALWAYS in Parallel** ($\frac{1}{R_{\text{total}}} = \frac{1}{R_1} + \frac{1}{R_2}$) so every appliance receives full **$220\text{ V}$** and switches independently.
- **Domestic Safety & Heating:**
  - **Electric Fuse:** Thin wire of **Tin–Lead alloy** with **high resistance and LOW melting point**, connected in **series** on the live wire to melt and cut off current during short-circuit/overload.
  - **Heating Elements** (iron, geyser, toaster): **Nichrome** wire (high resistance, high melting point, does not oxidize easily). **Incandescent Bulb Filament:** **Tungsten** (highest melting point $\sim 3{,}422^\circ\text{C}$, filled with inert **Argon/Nitrogen** gas).
  - **Electricity Bill Unit:** $1\text{ Unit} = 1\text{ kWh} = 3.6 \times 10^6\text{ Joules}$.
- **Magnetism & Electrical Machines:**
  - **Electromagnet:** Soft iron core inside a current-carrying coil (temporary magnet; steel is used for permanent magnets).
  - **Indian Domestic Power:** Alternating Current (**AC**) at **$220\text{ V}$ and $50\text{ Hz}$**.
  - **Dynamo / Generator:** Converts **Mechanical → Electrical energy** (based on **Michael Faraday's** electromagnetic induction).
  - **Electric Motor:** Converts **Electrical → Mechanical energy**.
  - **Transformer:** Steps **AC voltage** up or down (works **ONLY on AC, NEVER on DC!**).
  - **Rectifier:** Converts **AC → DC** (inside mobile chargers) | **Inverter:** Converts **DC → AC** (home backup power).
- **Nuclear Physics, Radioactivity & Great Physicists:**
  - **Radioactivity** (discovered by **Henri Becquerel**; **Marie & Pierre Curie** discovered Polonium & Radium): emits **Alpha** (positive, lowest penetration), **Beta** (negative), and **Gamma** rays (uncharged electromagnetic waves, highest penetration).
  - **Nuclear Fission (नाभिकीय विखंडन):** A heavy nucleus (like **Uranium-235** or **Plutonium-239**) splits into lighter nuclei when hit by slow neutrons—powers **nuclear reactors** (using **Heavy Water $\text{D}_2\text{O}$** or **Graphite** as *moderator* to slow neutrons, and **Cadmium/Boron rods** as *control rods* to absorb excess neutrons) and the **Atom Bomb**.
  - **Nuclear Fusion (नाभिकीय संलयन):** Light hydrogen nuclei fuse into helium at extreme temperatures—the **energy source of the Sun and stars**, and the **Hydrogen Bomb** (far more energetic than fission!).
  - **Useful Radioisotopes & X-Rays:** **X-rays** discovered by **Wilhelm Röntgen** (1895); **Carbon-14** determines age of fossils; **Cobalt-60** treats cancer; **Iodine-131** treats thyroid disorders; **Uranium-238** dates rocks and Earth's age.
  - **Pioneering Indian Physicists:** **Sir C.V. Raman** (Raman Effect — scattering of light, 1930 Nobel Prize; **28 Feb = National Science Day**), **Satyendra Nath Bose** (*Bosons* / Bose–Einstein Statistics), **Dr. Homi J. Bhabha** (Father of India's Nuclear Programme), **Dr. Vikram Sarabhai** (Father of India's Space Programme), **Subrahmanyan Chandrasekhar** (Chandrasekhar Limit for white dwarfs, 1983 Nobel), **Sir J.C. Bose** (wireless radio waves & Crescograph), and **Meghnad Saha** (Saha Ionization Equation).

### Common Mistakes to Avoid
- **Mass vs Weight:** Taking an object to the Moon reduces its **weight** to $\frac{1}{6}$, NOT its mass!
- **Transformer & DC:** A transformer relies on changing magnetic flux, so it works **only with AC**—never with a DC battery.
""",
    },

    # =========================================================================
    # P01.S02 — COMPLETE GENERAL CHEMISTRY
    # =========================================================================
    "P01.S02": {
        "id": "P01.S02",
        "title": "Complete General Chemistry — Matter, Atoms, Periodic Table, Acids-Bases, Metals, Non-Metals and Everyday Chemistry",
        "hindi": "संपूर्ण सामान्य रसायन विज्ञान — पदार्थ, परमाणु, आवर्त सारणी, अम्ल-क्षार, धातु-अधातु एवं दैनिक रसायन",
        "visual": False,
        "searchTerms": [
            "states of matter physical chemical change separation sublimation chromatography",
            "atomic structure electron proton neutron isotopes isobars",
            "modern periodic table alkali metals halogens noble gases",
            "acids bases salts pH scale indicators litmus phenolphthalein",
            "reactivity series 12 metal ores alloys brass bronze solder amalgam galvanization",
            "carbon allotropes diamond graphite fullerene LPG CNG biogas coal",
            "baking soda washing soda bleaching powder plaster of paris dry ice laughing gas",
            "सामान्य रसायन पदार्थ परमाणु आवर्त सारणी अम्ल क्षार धातु अयस्क मिश्रधातु दैनिक रसायन",
        ],
        "markdown": r"""
Chemistry is happening all around you—when milk turns into curd, when iron rusts in the monsoon, when baking soda makes cake fluffy, or when you light an LPG kitchen stove. SSC Chemistry questions focus directly on atomic basics, periodic groups, acids and bases, important ores and alloys, carbon fuels, and common household chemicals.

### 1. Matter, Changes and Separation Methods (पदार्थ एवं पृथक्करण विधियाँ)

- **Five States of Matter:**
  1. **Solid:** Fixed shape & volume, tightly packed particles.
  2. **Liquid:** Fixed volume, takes container's shape.
  3. **Gas:** Neither fixed shape nor volume, highly compressible.
  4. **Plasma (4th State):** Super-heated ionized gas found in the **Sun, stars, lightning, and neon signs**.
  5. **Bose–Einstein Condensate — BEC (5th State):** Ultra-cold gas cooled near Absolute Zero ($0\text{ K}$), predicted by **S.N. Bose & Albert Einstein**.
- **Physical vs Chemical Change:**
  - **Physical Change:** No new substance forms; usually reversible (*melting ice, dissolving sugar, cutting wood, glowing electric bulb*).
  - **Chemical Change:** New substance with new properties forms; usually irreversible (*rusting of iron, burning paper, curdling of milk, ripening of fruit, digestion of food*). *(Burning a candle involves BOTH: melting wax is physical, burning wax vapour is chemical!)*
- **Mixtures & Separation Methods:**
  - **Homogeneous Mixture (Solution):** Uniform composition throughout (salt water, air, alloys like brass). **Heterogeneous:** Non-uniform (sand in water; **Colloids** like milk, blood, and fog scatter light — **Tyndall Effect**!).
  - **Sublimation (ऊर्ध्वपातन):** Solid converts directly to gas without melting—separates **camphor, naphthalene, iodine, ammonium chloride, and dry ice** from salt/sand.
  - **Fractional Distillation:** Separates miscible liquids with close boiling points—used to refine **crude petroleum** (petrol, diesel, kerosene, LPG) and separate liquid air gases.
  - **Chromatography:** Separates coloured pigments/dyes from ink or plant leaves.
  - **Centrifugation:** Rapid spinning separates dense/light particles—**churning butter/cream from milk** and diagnostic blood/urine lab tests.

### 2. Atomic Structure and Chemical Bonding (परमाणु संरचना)

John Dalton proposed the first modern atomic theory (1808). Later experiments revealed that an atom has a tiny dense central **Nucleus** (discovered by **Ernest Rutherford's** gold-foil experiment) surrounded by shells (K, L, M, N) of electrons (**Niels Bohr's** model):

| Subatomic Particle | Charge | Location | Discoverer |
|---|---|---|---|
| **Electron ($e^-$)** | Negative ($-1$) | Revolving in shells around nucleus | **J.J. Thomson** (1897) |
| **Proton ($p^+$)** | Positive ($+1$) | Inside the Nucleus | **E. Goldstein** (anode rays) / **Rutherford** (named) |
| **Neutron ($n^0$)** | Neutral ($0$) | Inside the Nucleus | **James Chadwick** (1932) |

- **Atomic Number ($Z$):** Number of **protons** (defines the element's identity!).
- **Mass Number ($A$):** Total **Protons + Neutrons** ($A = Z + N$).
- **Key Atomic Variants:**
  - **Isotopes (समस्थानिक):** **Same atomic number ($Z$), different mass number ($A$)** (different neutrons). Examples: Hydrogen's 3 isotopes — **Protium ($^1_1\text{H}$), Deuterium ($^2_1\text{H}$ — makes Heavy Water $\text{D}_2\text{O}$), and Tritium ($^3_1\text{H}$ — radioactive)**; Carbon-12 and Carbon-14.
  - **Isobars (समभारिक):** **Same mass number ($A$), different atomic number ($Z$)** (e.g., Argon-40 and Calcium-40).
  - **Isotones:** Different elements with the **same number of neutrons**.
- **Chemical Bonds:** **Ionic Bond** transfers electrons between a metal and non-metal (e.g., $\text{NaCl}$); **Covalent Bond** shares electrons between non-metals (e.g., $\text{H}_2\text{O}, \text{CH}_4, \text{O}_2$).

### 3. The Modern Periodic Table (आधुनिक आवर्त सारणी)

Dmitri Mendeleev built the first influential Periodic Table based on **atomic mass**. In **1913**, **Henry Moseley** created the **Modern Periodic Table** arranged by **increasing Atomic Number ($Z$)**, containing **18 vertical Groups** and **7 horizontal Periods** (118 known elements).
- **Group 1 — Alkali Metals** (Li, Na, K, Rb, Cs): Soft, shiny, extremely reactive (react violently with water → **Sodium and Potassium are stored under kerosene oil**!).
- **Group 2 — Alkaline Earth Metals** (Be, Mg, Ca, Sr, Ba): Reactive metals forming basic oxides.
- **Groups 3–12 — Transition Metals** (Fe, Cu, Zn, Ag, Au, Hg): Hard metals, colourful compounds, good catalysts.
- **Group 17 — Halogens** (*"Salt-formers"* — F, Cl, Br, I, At): Most reactive non-metals; **Fluorine** is the most electronegative element; **Chlorine** disinfects drinking water; **Bromine** is liquid; **Iodine** prevents goitre.
- **Group 18 — Noble / Inert Gases** (He, Ne, Ar, Kr, Xe, Rn): Completely filled outer shells, virtually unreactive. **Helium** fills weather balloons & scuba tanks (light, non-flammable); **Neon** glows orange-red in signage; **Argon** fills electric bulbs; **Radon** is radioactive and heaviest.

### 4. Acids, Bases, Salts, Indicators and the pH Scale (अम्ल, क्षार एवं लवण)

- **Acids (अम्ल):** Sour taste, release $\text{H}^+$ ions in water, turn **blue litmus red**.
  - *Mineral Acids:* Hydrochloric ($\text{HCl}$ — in human stomach), Sulphuric ($\text{H}_2\text{SO}_4$ — **"King of Chemicals"**, used in car batteries!), Nitric ($\text{HNO}_3$).
  - *Natural Organic Acids (SSC Favourite!):* **Citric Acid** (lemon/orange), **Acetic Acid** (vinegar), **Tartaric Acid** (tamarind/grapes), **Lactic Acid** (sour milk/curd & tired muscles), **Oxalic Acid** (tomato/spinach — removes rust stains!), **Formic / Methanoic Acid** (ant sting & nettle leaves), **Malic Acid** (apple), **Carbonic Acid** (soda water).
- **Bases / Alkalis (क्षार):** Bitter taste, soapy feel, release $\text{OH}^-$ ions in water, turn **red litmus blue**. (*Water-soluble bases are called Alkalis.*) Examples: Sodium Hydroxide ($\text{NaOH}$), Calcium Hydroxide ($\text{Ca(OH)}_2$), **Milk of Magnesia ($\text{Mg(OH)}_2$)** used as an **antacid** to neutralize stomach acidity!
- **Neutralization Reaction:** $\text{Acid} + \text{Base} \longrightarrow \text{Salt} + \text{Water}$ (e.g., $\text{HCl} + \text{NaOH} \to \text{NaCl} + \text{H}_2\text{O}$).
- **Acid–Base Indicators:** **Litmus** (natural purple dye extracted from **Lichens**); **Phenolphthalein** (colourless in acid, **pink in base**); **Methyl Orange** (red in acid, yellow in base); **Turmeric** (yellow in acid, **reddish-brown in base/soap**).
- **The pH Scale (0 to 14 — S.P.L. Sørenson):** Measures hydrogen ion concentration: **$\text{pH} < 7$ = Acidic**, **$\text{pH} = 7$ = Neutral** (pure distilled water), **$\text{pH} > 7$ = Basic/Alkaline**.
  - *Everyday pH Values:* Stomach HCl (~1.5–2.0), Lemon juice (~2.2), Vinegar (~3.0), **Acid Rain ($<5.6$ — caused by $\text{SO}_2$ & $\text{NO}_2$)**, Tooth decay starts below **5.5**, Milk (~6.5), Pure Water (**7.0**), **Human Blood (7.35–7.45 — slightly alkaline!)**, Baking Soda (~8.3), Milk of Magnesia (~10.5).

### 5. Metals, Non-Metals, Reactivity Series, Ores, Alloys & Corrosion

- **Important Exceptions to General Properties:**
  - **Only liquid metal at room temperature:** **Mercury (Hg)** (*Gallium & Cesium melt in your palm!*).
  - **Only liquid non-metal at room temperature:** **Bromine (Br)**.
  - **Lightest metal:** **Lithium (Li)** | **Densest element:** **Osmium (Os)** | **Highest melting point metal:** **Tungsten (W)**.
  - **Best conductor of heat & electricity:** **Silver (Ag)** (followed by Copper).
  - **Most malleable & ductile metal:** **Gold (Au)** (24-carat gold is pure; 22-carat jewellery has copper/silver mixed for strength).
  - **Non-metal that conducts electricity:** **Graphite** (carbon allotrope). **Lustrous non-metal:** **Iodine**.
- **Reactivity Series (Most to Least Reactive):**
  $$\text{K} > \text{Na} > \text{Ca} > \text{Mg} > \text{Al} > \text{Zn} > \text{Fe} > \text{Pb} > [\text{H}] > \text{Cu} > \text{Hg} > \text{Ag} > \text{Au}$$
  A higher metal displaces a lower metal from its salt solution (e.g., iron nail turns blue $\text{CuSO}_4$ solution green). Gold and Platinum sit at the bottom, so they occur free in nature and never tarnish.

#### 12 Important Metal Ores (धातु एवं उनके प्रमुख अयस्क)

| Metal | Main Ore(s) | Metal | Main Ore(s) |
|---|---|---|---|
| **1. Aluminium (Al)** | **Bauxite** ($\text{Al}_2\text{O}_3\cdot 2\text{H}_2\text{O}$), Cryolite | **7. Uranium (U)** | **Pitchblende** (Uraninite) |
| **2. Iron (Fe)** | **Haematite** ($\text{Fe}_2\text{O}_3$), Magnetite ($\text{Fe}_3\text{O}_4$) | **8. Thorium (Th)** | **Monazite** (Kerala beach sand) |
| **3. Mercury (Hg)** | **Cinnabar** ($\text{HgS}$) | **9. Magnesium (Mg)** | **Dolomite**, Magnesite, Carnallite |
| **4. Lead (Pb)** | **Galena** ($\text{PbS}$) | **10. Sodium (Na)** | **Rock Salt** ($\text{NaCl}$), Chile Saltpetre |
| **5. Zinc (Zn)** | **Calamine** ($\text{ZnCO}_3$), **Zinc Blende** ($\text{ZnS}$) | **11. Manganese (Mn)** | **Pyrolusite** ($\text{MnO}_2$) |
| **6. Copper (Cu)** | **Copper Pyrites** ($\text{CuFeS}_2$), Malachite | **12. Silver (Ag)** | **Argentite** ($\text{Ag}_2\text{S}$), Horn Silver |

#### Key Alloys & Corrosion Protection
- **Brass (पीतल):** Copper + **Zinc** (Cu + Zn — remember *"Pital = Ta–Za"*: Tamba + Zasta!).
- **Bronze (काँसा):** Copper + **Tin** (Cu + Sn — idols, medals, ancient Indus statues!).
- **Solder (टाँका):** **Lead + Tin** (Pb + Sn — low melting point for joining electrical wires).
- **Stainless Steel:** Iron + **Chromium** (prevents rust) + **Nickel** + Carbon.
- **German Silver:** Copper + Zinc + Nickel (**contains ZERO silver!**).
- **Nichrome:** Nickel + Chromium + Iron (electric heater coils) | **Duralumin:** Al + Cu + Mg + Mn (lightweight aircraft bodies) | **Gun Metal:** Cu + Sn + Zn.
- **Amalgam:** Any alloy containing **Mercury (Hg)** (note: **Iron does NOT form an amalgam**, so mercury can safely be stored in iron flasks!).
- **Rusting & Galvanization:** Iron rusts only when exposed to **BOTH oxygen and moisture**, forming flaky reddish-brown hydrated ferric oxide ($\text{Fe}_2\text{O}_3\cdot x\text{H}_2\text{O}$)—and **rusting INCREASES the weight of iron**! **Galvanization (यशदलेपन)** protects iron pipes and sheets by coating them with a thin layer of **Zinc**.

### 6. Carbon Allotropes, Fuels and Everyday Chemistry

- **Allotropes of Carbon:**
  - **Diamond:** Each carbon bonded to 4 others in a rigid 3D tetrahedral network → **hardest natural substance**, brilliant sparkle, electrical insulator.
  - **Graphite:** Flat hexagonal layers with free delocalized electrons → soft, slippery dry lubricant, **conducts electricity**, used in pencil leads (*pencil lead has NO lead!*).
  - **Buckminsterfullerene ($\text{C}_{60}$):** Soccer-ball-shaped molecule of 60 carbon atoms.
- **Fuels & Gases:**
  - **LPG (Liquefied Petroleum Gas):** Mainly **Butane & Propane**; odourless naturally, so smelly **Ethyl Mercaptan** is added to detect gas leaks!
  - **CNG & Biogas (Gobar Gas):** Chiefly **Methane ($\text{CH}_4$)** (also known as *Marsh Gas* and *Firedamp* in coal mines).
  - **Water Gas:** $\text{CO} + \text{H}_2$ | **Producer Gas:** $\text{CO} + \text{N}_2$.
  - **Coal Grades (increasing carbon & heating value):** Peat (<50%) → Lignite (brown coal) → Bituminous (most common) → **Anthracite** (highest quality, >85–90% carbon!).

#### Everyday Chemical Compounds Reference Table

| Common Name | Chemical Name & Formula | Everyday Use / Key Fact |
|---|---|---|
| **Baking Soda** | Sodium Bicarbonate ($\text{NaHCO}_3$) | Fluffy cakes, antacid, soda-acid fire extinguishers. |
| **Washing Soda** | Sodium Carbonate decahydrate ($\text{Na}_2\text{CO}_3\cdot 10\text{H}_2\text{O}$) | Glass/soap making, removes **permanent hardness** of water. |
| **Bleaching Powder** | Calcium Oxychloride ($\text{CaOCl}_2$) | Disinfecting drinking water, bleaching cotton/paper. |
| **Plaster of Paris (POP)** | Calcium Sulphate Hemihydrate ($\text{CaSO}_4\cdot \frac{1}{2}\text{H}_2\text{O}$) | Setting fractured bones, statues; made by heating **Gypsum** ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) at $373\text{ K}$. |
| **Quicklime / Slaked Lime** | $\text{CaO}$ / $\text{Ca(OH)}_2$ | Cement & whitewashing walls (turns shiny $\text{CaCO}_3$ in air). |
| **Caustic Soda** | Sodium Hydroxide ($\text{NaOH}$) | Soap, paper, and textile manufacturing. |
| **Vinegar (सिरका)** | 5–8% **Acetic Acid** ($\text{CH}_3\text{COOH}$) | Pickles & food preservative. |
| **Dry Ice** | Solid Carbon Dioxide ($\text{CO}_2$) | Sublimates directly to gas; stage fog & cold shipping. |
| **Laughing Gas** | Nitrous Oxide ($\text{N}_2\text{O}$) | Mild dental anaesthetic. |
| **Blue Vitriol / Epsom Salt** | $\text{CuSO}_4\cdot 5\text{H}_2\text{O}$ / $\text{MgSO}_4\cdot 7\text{H}_2\text{O}$ | Fungicide (Bordeaux mixture) / laxative & bath salts. |
| **Aqua Regia** | **3 parts $\text{HCl}$ + 1 part $\text{HNO}_3$** | *"Royal Water"* — dissolves noble metals **Gold and Platinum**! |
| **Heavy Water** | Deuterium Oxide ($\text{D}_2\text{O}$) | Moderator in nuclear reactors. |

- **Soaps, Detergents, Polymers & Fertilizers:** **Soaps** (sodium/potassium salts of fatty acids) fail to lather in **hard water** (which contains dissolved **$\text{Ca}^{2+}$ and $\text{Mg}^{2+}$** salts) and form white scum; synthetic **Detergents** work smoothly in hard water too. Important polymers: **Teflon (PTFE)** for non-stick cookware, **Bakelite** (thermosetting plastic for electrical switches/pan handles), **PVC** (pipes), **Nylon** (first fully synthetic fibre), and **Vulcanized Rubber** (natural rubber heated with **Sulphur** for strength and elasticity). Key chemical fertilizers supply **N–P–K** (Nitrogen, Phosphorus, Potassium)—**Urea** ($\text{NH}_2\text{CONH}_2$, ~46% Nitrogen) is India's most widely used nitrogenous fertilizer.
""",
    },

    # =========================================================================
    # P01.S03 — GENERAL BIOLOGY PART 1: CELL, CLASSIFICATION, PLANTS & GENETICS
    # =========================================================================
    "P01.S03": {
        "id": "P01.S03",
        "title": "Complete General Biology Part 1 — Cell Biology, Classification, Plant Kingdom and Genetics",
        "hindi": "संपूर्ण सामान्य जीव विज्ञान (भाग 1) — कोशिका विज्ञान, वर्गीकरण, पादप जगत एवं आनुवंशिकी",
        "visual": False,
        "searchTerms": [
            "cell theory Robert Hooke Leeuwenhoek prokaryotic eukaryotic plant animal cell",
            "cell organelles mitochondria ribosomes lysosomes golgi plastids chlorophyll magnesium",
            "mitosis meiosis cell division",
            "Whittaker five kingdom classification Monera Protista Fungi viruses",
            "plant kingdom algae bryophytes pteridophytes gymnosperms angiosperms monocot dicot",
            "plant tissues xylem phloem meristem photosynthesis stomata transpiration",
            "five plant hormones auxin gibberellin cytokinin abscisic acid ethylene",
            "DNA RNA chromosomes Mendel laws genetics blood group inheritance",
            "कोशिका विज्ञान पादप जगत प्रकाश संश्लेषण पादप हार्मोन आनुवंशिकी मेंडल",
        ],
        "markdown": r"""
Biology begins with a remarkable truth: whether you look at a towering banyan tree, a microscopic bacterium, or a human being, every living organism is built from tiny units called **cells (कोशिकाएँ)**. This first part of General Biology covers cell structure, how scientists classify living things, how plants feed and grow, and how traits pass from parents to children.

### 1. Cell Biology — The Basic Unit of Life (कोशिका विज्ञान)

- **Key Milestones:**
  - **Robert Hooke (1665):** First saw honeycomb-like dead cork cells under a primitive microscope and coined the term **"Cell"**.
  - **Anton van Leeuwenhoek (1674):** First observed **living cells** (bacteria and pond protozoa).
  - **Robert Brown (1831):** Discovered the **Nucleus**.
  - **Cell Theory:** Formulated by **Matthias Schleiden** (plants) and **Theodor Schwann** (animals) in 1838–39, stating all living things are made of cells. **Rudolf Virchow (1855)** added the famous rule ***Omnis cellula-e-cellula*** (all new cells arise only from pre-existing cells).
- **Notable Cell Sizes:** Smallest living cell — ***Mycoplasma* (PPLO)**; Largest single cell — **Ostrich Egg**; Longest cell in the human body — **Nerve Cell (Neuron)**.

#### Prokaryotic vs Eukaryotic & Plant vs Animal Cells

| Feature | Prokaryotic Cell (e.g., Bacteria) | Eukaryotic Cell (Plants, Animals, Fungi) |
|---|---|---|
| **Nucleus** | **No nuclear membrane**; naked circular DNA region (*Nucleoid*). | Well-defined **true nucleus** enclosed in a nuclear membrane. |
| **Organelles** | Lacks membrane-bound organelles (only 70S ribosomes). | Has membrane-bound organelles (mitochondria, ER, Golgi, 80S ribosomes). |

- **Plant Cell vs Animal Cell:** Plant cells have a rigid outer **Cell Wall made of Cellulose**, green **Chloroplasts** (for photosynthesis), and a **large central Vacuole** (pushing the nucleus to the side). Animal cells lack cell walls and plastids, have small/absent vacuoles, and possess **Centrioles (Centrosome)** and prominent **Lysosomes**.

#### Every Major Cell Organelle and Its Function

| Organelle | Structure / Special Feature | Primary Function & Exam Nickname |
|---|---|---|
| **Plasma Membrane** | Thin, flexible lipid–protein bilayer. | **Selectively permeable** — controls what enters and leaves the cell. |
| **Cell Wall** | Rigid outer coat (**Cellulose** in plants; **Chitin** in fungi; **Peptidoglycan** in bacteria). | Gives fixed shape, strength, and prevents bursting. |
| **Nucleus (केंद्रक)** | Double membrane, contains chromatin / **DNA** & nucleolus. | **Control Centre / Brain of the cell**; regulates growth and heredity. |
| **Mitochondria (माइटोकॉन्ड्रिया)** | Double-membraned, inner folds (*cristae*); has its **own DNA & ribosomes**. | Site of **aerobic cellular respiration**; produces **ATP** (energy currency) — the **energy centre of the cell**. |
| **Ribosomes** | Tiny RNA–protein granules (**NO membrane**!). | **Protein Factory** of the cell (protein synthesis). |
| **Endoplasmic Reticulum (ER)** | Network of tubes: **Rough ER** (studded with ribosomes) & **Smooth ER**. | Rough ER makes **proteins**; Smooth ER makes **lipids/fats** and detoxifies drugs in liver cells. |
| **Golgi Apparatus** | Stacked flattened sacs (discovered by **Camillo Golgi**). | **Packaging, modification & dispatch centre**; forms lysosomes. |
| **Lysosomes (लाइसोसोम)** | Single-membrane sacs filled with strong digestive enzymes. | Breaks down waste/worn-out organelles; called **"Suicidal Bags of the Cell"** because if ruptured, they digest their own cell! |
| **Plastids (लवक — Plants only)** | **Chloroplasts** (green, own DNA), **Chromoplasts** (flower/fruit colours), **Leucoplasts** (colourless storage). | Chloroplasts are the **"Kitchen of the Cell"** (photosynthesis); **Chlorophyll** has a central **Magnesium (Mg)** atom! |
| **Vacuoles (रिक्तिका)** | Fluid-filled sac surrounded by **Tonoplast** membrane. | Stores water, sap, and waste; keeps plant cells firm (*turgid*). |

- **Cell Division (कोशिका विभाजन):**
  - **Mitosis (समसूत्री विभाजन):** Occurs in **body (somatic) cells**; produces **2 genetically identical diploid ($2n$) daughter cells**; responsible for **growth and tissue repair**.
  - **Meiosis (अर्धसूत्री विभाजन):** Occurs in **reproductive organs** to form gametes (sperm/egg); produces **4 haploid ($n$) cells** (half the chromosomes); involves **crossing over**, creating genetic variation!

### 2. Biological Classification — Five Kingdoms and Viruses (जीवों का वर्गीकरण)

**Carolus Linnaeus** (*Father of Taxonomy*) introduced **Binomial Nomenclature**—giving every organism a two-word Latin scientific name (*Genus species*, e.g., Humans = *Homo sapiens*, Mango = *Mangifera indica*, Tiger = *Panthera tigris*, Pea = *Pisum sativum*).

In **1969**, **R.H. Whittaker** proposed the widely accepted **Five Kingdom Classification**:
1. **Monera:** **Prokaryotic, unicellular** organisms — **Bacteria** (e.g., *Lactobacillus* turns milk to curd; *Rhizobium* fixes atmospheric nitrogen in legume root nodules!) and **Cyanobacteria** (Blue-Green Algae).
2. **Protista:** **Eukaryotic, unicellular** organisms — *Amoeba* (moves by *pseudopodia*), *Paramecium* (cilia), *Euglena* (link between plants & animals — photosynthesizes in light!), *Plasmodium* (causes malaria).
3. **Fungi (कवक):** Eukaryotic, **heterotrophic (saprophytic)**, cell wall made of **Chitin**, no chlorophyll. Examples: **Yeast** (unicellular — bread baking & alcohol fermentation), **Mushroom** (edible fungus), ***Penicillium notatum*** (source of the world's first antibiotic **Penicillin**, discovered by **Alexander Fleming** in 1928!). Study of fungi = **Mycology**.
4. **Plantae (पादप):** Multicellular, eukaryotic, cellulose cell wall, autotrophic (photosynthesis).
5. **Animalia (जंतु):** Multicellular, eukaryotic, no cell wall, heterotrophic.

- **What about Viruses (विषाणु)?** Viruses sit on the **borderline between living and non-living** and are NOT placed in Whittaker's 5 kingdoms. Discovered by **Dmitri Ivanovsky** (1892, Tobacco Mosaic Virus), a virus is non-cellular—just **DNA or RNA** inside a protein coat (*capsid*). Outside a host cell it behaves like a lifeless crystal, but inside a living cell it hijacks machinery to multiply rapidly. *(**Bacteriophages** are viruses that infect bacteria!)*
- **Lichens (लाइकेन):** A famous **symbiotic partnership** between an **Alga** (makes food) and a **Fungus** (provides shelter/minerals). Lichens are extremely sensitive to **Sulphur Dioxide ($\text{SO}_2$)** and serve as natural **air pollution indicators** (they disappear in polluted cities!).

### 3. The Plant Kingdom, Tissues, Physiology and Plant Hormones

#### Five Divisions of the Plant Kingdom
1. **Thallophyta / Algae (शैवाल):** Simplest aquatic plants with undifferentiated body (*thallus*), no roots/stems/leaves. Examples: *Spirogyra*, *Chlorella* (protein-rich space food), *Gelidium* (gives **Agar-agar**). Study of algae = **Phycology**.
2. **Bryophytes (ब्रायोफाइटा):** Called **"Amphibians of the Plant Kingdom"** because they grow on damp land yet **need water for fertilization**; lack true vascular tissues (xylem/phloem). Examples: **Mosses (*Funaria*)**, *Marchantia*, *Sphagnum* (peat moss).
3. **Pteridophytes (टेरिडोफाइटा):** **First terrestrial plants with true vascular tissues** (xylem & phloem) and true roots/stems/leaves; reproduce by **spores** (no flowers or seeds). Examples: **Ferns**, *Marsilea*, *Equisetum*.
4. **Gymnosperms (अनावृतबीजी):** Produce **naked seeds** inside cones (not enclosed in fruits); mostly evergreen woody trees. Examples: **Pine (*Pinus*)**, **Cycas**, **Deodar**, **Sequoia** (giant redwood — tallest tree on Earth!).
5. **Angiosperms (आवृतबीजी):** **Flowering plants** whose seeds are enclosed inside **fruits**—largest and most evolved plant group! Divided into:
   - **Monocots (एकबीजपत्री):** **1 cotyledon**, parallel leaf veins, fibrous roots (*Wheat, Rice, Maize, Sugarcane, Onion, Banana, Grasses*).
   - **Dicots (द्विबीजपत्री):** **2 cotyledons**, net-like (reticulate) leaf veins, taproot system (*Pea, Gram, Mango, Mustard, Neem, Rose*).

#### Plant Tissues (पादप ऊतक)
- **Meristematic Tissue (विभज्योतक):** Actively dividing cells causing growth — **Apical** (root/shoot tips — length), **Intercalary** (nodes — grass regrowth), **Lateral / Cambium** (increases stem girth/thickness; creates **annual growth rings** used to find a tree's age!).
- **Permanent Tissue:** *Simple:* **Parenchyma** (living storage/photosynthesis), **Collenchyma** (living flexible support in leaf stalks), **Sclerenchyma** (dead, thick **lignin** walls — hardness of coconut husk & walnut shell!). *Complex Vascular Tissues:*
  - **Xylem (ज़ाइलम):** Conducts **Water & Minerals** strictly **upward** from roots to leaves *(Memory trick: **Xylem = Jal / Water**)*.
  - **Phloem (फ्लोएम):** Transports **Food (Sucrose)** **bidirectionally** from leaves to roots, fruits, and growing buds *(Memory trick: **Phloem = Food**)*.

#### Photosynthesis, Transpiration and All 5 Plant Hormones
- **Photosynthesis (प्रकाश संश्लेषण):** Green plants convert sunlight into chemical glucose inside chloroplasts:
  $$6\text{CO}_2 + 6\text{H}_2\text{O} \xrightarrow{\text{Sunlight, Chlorophyll}} \text{C}_6\text{H}_{12}\text{O}_6 + 6\text{O}_2$$
  The **oxygen released comes from splitting water ($\text{H}_2\text{O}$)**, NOT from $\text{CO}_2$! Light-dependent reactions happen in **Grana** (thylakoids), and the dark reaction (*Calvin Cycle*) happens in the **Stroma**. Rate is highest in **Red and Blue light** and lowest in **Green light** (which leaves reflect!).
- **Stomata & Transpiration:** Tiny pores on leaf undersides flanked by kidney-shaped **Guard Cells** allow $\text{CO}_2/\text{O}_2$ exchange and water vapour loss (**Transpiration**), which cools the plant and generates the upward *transpiration pull*. *(Plants respire—taking in $\text{O}_2$ and releasing $\text{CO}_2$—24 hours a day, though photosynthesis outweighs it during daylight!)*
- **The 5 Plant Hormones (Phytohormones — पादप हार्मोन):**

| Plant Hormone | Main Functions & Exam Clue |
|---|---|
| **1. Auxins (ऑक्सिन)** | Cell elongation, **Phototropism** (bending toward sunlight), apical dominance, root formation in cuttings; synthetic *2,4-D* used as a weedkiller. |
| **2. Gibberellins (जिबरेलिन)** | **Stem elongation** (bolting), breaks seed dormancy, promotes **seed germination** and seedless fruits. |
| **3. Cytokinins (साइटोकाइनिन)** | Promotes rapid **cell division**, delays leaf ageing/yellowing. |
| **4. Abscisic Acid (ABA)** | **Growth inhibitor / "Stress Hormone"** — closes stomata during drought, triggers leaf fall and seed dormancy. |
| **5. Ethylene (एथिलीन)** | **ONLY gaseous plant hormone** — triggers natural **fruit ripening**! *(Artificial ripening in markets often uses calcium carbide releasing acetylene gas.)* |

### 4. Genetics, DNA, Chromosomes and Mendel's Laws (आनुवंशिकी)

- **DNA vs RNA:**
  - **DNA (Deoxyribonucleic Acid):** Hereditary blueprint located in chromosomes; **double-helix** structure discovered by **James Watson & Francis Crick (1953)** (building on Rosalind Franklin's X-ray work). Its 4 nitrogen bases pair specifically: **Adenine–Thymine ($A=T$)** and **Guanine–Cytosine ($G\equiv C$)**.
  - **RNA (Ribonucleic Acid):** Usually **single-stranded**, has ribose sugar, and replaces Thymine with **Uracil ($U$)**; comes in mRNA, tRNA, and rRNA to build proteins.
- **Human Chromosomes & Sex Determination:** Every human body cell has **46 chromosomes (23 pairs)** — **22 pairs of Autosomes** + **1 pair of Sex Chromosomes**: **XX in Females** and **XY in Males**. Because an egg always carries **X**, while a sperm carries either **X or Y**, **the father's sperm determines the biological sex of the baby** (XX = girl, XY = boy)!
- **Gregor Johann Mendel (*Father of Genetics*):** Experimented on **Garden Pea (*Pisum sativum*)** using 7 contrasting traits and established three classic principles:
  1. **Law of Dominance:** In a hybrid ($Tt$), the dominant allele ($T$, tall) masks the recessive allele ($t$, dwarf).
  2. **Law of Segregation:** Allele pairs separate cleanly during gamete formation. **Monohybrid cross ($F_2$)** yields **Phenotypic ratio $3:1$** and **Genotypic ratio $1:2:1$**.
  3. **Law of Independent Assortment:** Traits on different chromosomes inherit independently. **Dihybrid cross ($F_2$)** yields **Phenotypic ratio $9:3:3:1$**.
- **ABO Blood Group Inheritance:** Controlled by a single gene with three alleles ($I^A, I^B, i$), where **$I^A$ and $I^B$ are co-dominant** and both dominate recessive **$i$** (O group = $ii$; AB group = $I^A I^B$). Thus, two O-group parents ($ii \times ii$) can *only* have an O-group child, while an A ($I^A i$) and B ($I^B i$) couple can potentially have children of **any blood group (A, B, AB, or O)**!

### Common Mistakes to Avoid
- **Oxygen in Photosynthesis:** Comes from **water ($\text{H}_2\text{O}$)**, NOT from carbon dioxide!
- **Organelles with Own DNA:** Besides the Nucleus, ONLY **Mitochondria** and **Chloroplasts (Plastids)** contain their own DNA.
""",
    },


    # =========================================================================
    # P01.S04 — COMPLETE GENERAL BIOLOGY PART 2
    # =========================================================================
    "P01.S04": {
        "id": "P01.S04",
        "title": "Complete General Biology Part 2 — Human Body Systems, Nutrition, Vitamins and Diseases",
        "hindi": "संपूर्ण सामान्य जीव विज्ञान (भाग 2) — मानव शरीर, पोषण, विटामिन एवं रोग",
        "visual": False,
        "searchTerms": [
            "digestive system enzymes respiratory alveoli heart blood circulation kidney nephron",
            "nervous system brain reflex arc bones joints endocrine glands hormones",
            "carbohydrates proteins fats vitamins A B C D E K minerals deficiency",
            "bacterial viral protozoan fungal genetic diseases vectors vaccines",
            "मानव शरीर पाचन श्वसन रक्त परिसंचरण पोषण विटामिन रोग",
        ],
        "markdown": r"""
The human body works like a well-coordinated community: one system digests food, another supplies oxygen, and blood carries both to every cell. This lesson connects those systems with nutrition and disease, so that facts become easy to reason out rather than isolated lines to memorise.

### 1. Digestive and Respiratory Systems (पाचन एवं श्वसन तंत्र)

Food travels through the **mouth → food pipe (oesophagus) → stomach → small intestine → large intestine → rectum**. Teeth break it mechanically, while enzymes split large molecules into absorbable ones. **Salivary amylase (ptyalin)** begins starch digestion in the mouth. The stomach's hydrochloric acid kills many germs and activates **pepsin**, which digests proteins. The **liver produces bile**, stored in the gall bladder; bile contains no digestive enzyme but **emulsifies fats** into tiny droplets. Pancreatic juice supplies amylase, lipase and protein-digesting enzymes. Final digestion and most nutrient absorption occur in the **small intestine**, whose finger-like **villi** greatly increase surface area. The large intestine mainly absorbs water and salts.

In breathing, air passes through the nose, pharynx, larynx, trachea and bronchi into the lungs. The trachea's C-shaped cartilage rings keep it open. Gas exchange occurs in millions of thin-walled, moist **alveoli**, closely wrapped by capillaries. Oxygen diffuses into blood and carbon dioxide moves out. The dome-shaped **diaphragm** flattens during inhalation, increasing chest volume and drawing air in. Most oxygen is carried by **haemoglobin** in red blood cells; cellular respiration then uses it to release energy from glucose.

### 2. Circulatory and Excretory Systems (रक्त परिसंचरण एवं उत्सर्जन तंत्र)

The human heart has **four chambers**: right atrium, right ventricle, left atrium and left ventricle. The right side receives oxygen-poor blood and pumps it to the lungs; the left side receives oxygen-rich blood and pumps it to the body. Valves prevent backward flow. **Arteries carry blood away from the heart** and generally have thick elastic walls; **veins carry blood towards it** and have valves. Pulmonary vessels are the important exceptions: the pulmonary artery carries deoxygenated blood and pulmonary veins carry oxygenated blood. Capillaries are single-cell-thick exchange vessels.

| Blood component | Main function and identifying feature |
|---|---|
| **Red blood cells (RBCs)** | Carry oxygen through haemoglobin; mature human RBCs lack a nucleus and have a biconcave shape. |
| **White blood cells (WBCs)** | Defend the body against infection; several types engulf germs or make antibodies. |
| **Platelets** | Cell fragments that help blood clot and seal injured vessels. |
| **Plasma** | Pale yellow fluid transporting nutrients, hormones, proteins and wastes. |

In the **ABO system**, A, B, AB and O describe antigens on RBCs. The **Rh factor** adds positive or negative. For red-cell transfusion, **O− is commonly called the universal donor and AB+ the universal recipient**, although real transfusion always requires cross-matching. Normal adult resting blood pressure is conventionally stated as **120/80 mmHg**: systolic pressure during ventricular contraction over diastolic pressure during relaxation.

Each kidney contains about a million filtering units called **nephrons**. The glomerulus filters blood; tubules then reabsorb useful water, glucose and salts while wastes remain. Urine flows through **ureters** to the urinary bladder and leaves through the urethra. The liver converts toxic ammonia into less toxic **urea**. Kidneys also regulate water, salts and blood pressure; sweat glands and lungs remove some additional wastes.

### 3. Nervous, Skeletal and Endocrine Systems

The nervous system includes the brain, spinal cord and nerves. The **cerebrum** controls thought, memory, sensation and voluntary actions; the **cerebellum** maintains balance and coordinates movement; the **medulla oblongata** regulates involuntary actions such as heartbeat and breathing. A nerve impulse travels along neurons, with transmission across a synapse. A **reflex arc** gives a rapid protective response: receptor → sensory neuron → spinal cord relay → motor neuron → effector muscle. Touching a hot object triggers withdrawal before conscious processing is complete.

An adult normally has **206 bones**. The **femur** (thigh bone) is the longest and strongest; the **stapes** in the middle ear is the smallest. The skull protects the brain, the rib cage protects the heart and lungs, and the vertebral column encloses the spinal cord. Joints permit different movement: the **hinge joint** of the knee and elbow moves mainly in one plane, the **ball-and-socket joint** of the shoulder and hip allows wide rotation, and the **pivot joint** between neck vertebrae helps turn the head. Ligaments connect bone to bone; tendons connect muscle to bone.

Endocrine glands release **hormones directly into blood**. The pituitary is often called the master gland because its hormones regulate several other glands; it also releases growth hormone. The thyroid uses iodine to regulate metabolism. Pancreatic islets release **insulin**, which lowers blood glucose, and **glucagon**, which raises it. Adrenal glands produce adrenaline for the emergency “fight or flight” response. Ovaries produce oestrogen and progesterone; testes produce testosterone. The pineal gland's melatonin helps regulate sleep. Diabetes mellitus commonly results from insufficient insulin action, while goitre can result from iodine deficiency.

### 4. Nutrients, Vitamins and Minerals (पोषक तत्व)

**Carbohydrates** provide quick energy; rice, wheat and potatoes are rich sources. **Proteins** build and repair tissues and form enzymes and antibodies; pulses, eggs, fish, milk and soybeans supply them. **Fats** provide concentrated energy, insulation and absorption of fat-soluble vitamins; oils, ghee, nuts and seeds are sources. Roughage aids bowel movement, and water is essential for transport and temperature control. Kwashiorkor is associated mainly with protein deficiency, while marasmus results from severe overall energy deficiency.

| Vitamin | Useful sources | Main deficiency clue |
|---|---|---|
| **A (retinol)** | Carrots, green leaves, milk, liver | Night blindness and dry eyes |
| **B1 (thiamine)** | Whole grains, pulses | Beriberi |
| **B2 (riboflavin)** | Milk, eggs, green vegetables | Cracked lips, skin and eye problems |
| **B3 (niacin)** | Groundnuts, cereals, meat | Pellagra |
| **B5 (pantothenic acid)** | Widely distributed in foods | Rare weakness and burning sensations |
| **B6 (pyridoxine)** | Cereals, pulses, bananas | Anaemia and nerve symptoms |
| **B7 (biotin)** | Egg yolk, nuts | Rare skin and hair problems |
| **B9 (folic acid)** | Green leafy vegetables | Megaloblastic anaemia; vital in pregnancy |
| **B12 (cobalamin)** | Animal foods, fortified foods | Pernicious anaemia and nerve damage |
| **C (ascorbic acid)** | Amla, citrus fruits, guava | Scurvy and poor wound healing |
| **D (calciferol)** | Sunlight, fish, fortified milk | Rickets in children; osteomalacia in adults |
| **E (tocopherol)** | Vegetable oils, nuts | Rare nerve and muscle problems |
| **K (phylloquinone)** | Green vegetables, gut bacteria | Poor blood clotting and bleeding |

Vitamins **A, D, E and K are fat-soluble**; B-complex and C are water-soluble. Important minerals include **calcium and phosphorus** for bones, **iron** for haemoglobin, **iodine** for thyroid hormone, **sodium and potassium** for fluid and nerve balance, **zinc** for immunity and growth, and **magnesium** for enzyme activity. Iron deficiency causes anaemia; excess or deficiency of any nutrient can be harmful.

### 5. Diseases, Vectors and Vaccines (रोग, रोगवाहक एवं टीके)

- **Bacterial diseases:** Tuberculosis, cholera, typhoid, pneumonia and plague. Some bacterial infections respond to antibiotics; antibiotics do not cure viral colds or influenza.
- **Viral diseases:** Influenza, measles, mumps, poliomyelitis, rabies, dengue, chikungunya, AIDS and COVID-19. Prevention may include vaccination, safe water, mosquito control and hygiene.
- **Protozoan diseases:** Malaria (*Plasmodium*) and amoebic dysentery (*Entamoeba histolytica*). Malaria is transmitted by the **female Anopheles mosquito**.
- **Fungal diseases:** Ringworm and athlete's foot; these affect skin, nails or other tissues and need antifungal treatment.
- **Genetic or inherited disorders:** Haemophilia impairs clotting, sickle-cell anaemia alters RBC shape, and thalassaemia affects haemoglobin production. Colour blindness is often X-linked; Down syndrome results from an extra chromosome 21.

Vectors transmit pathogens without necessarily suffering the disease: **Aedes aegypti** spreads dengue, chikungunya and Zika; houseflies mechanically carry many intestinal pathogens. Vaccines train the immune system to recognise a pathogen. **BCG** protects against severe tuberculosis, **DPT** against diphtheria, pertussis and tetanus, **OPV** against polio, and **MMR** against measles, mumps and rubella. Vaccination creates immune memory; it is different from an antibiotic, which directly targets bacteria.

### Common Mistakes to Avoid

Bile is made by the **liver**, not the gall bladder, and it is not an enzyme. All arteries do not carry oxygenated blood. Vitamins supply no meaningful calories; they regulate body processes. Finally, malaria is protozoan and dengue is viral—the mosquito being the vector does not determine the pathogen's group.
""",
    },

    # =========================================================================
    # P01.C01 — INDIAN ART, CULTURE AND HERITAGE
    # =========================================================================
    "P01.C01": {
        "id": "P01.C01",
        "title": "Indian Art, Culture, Architecture, Festivals, Dances, Languages and UNESCO Heritage",
        "hindi": "भारतीय कला, संस्कृति, स्थापत्य, उत्सव, नृत्य, भाषाएँ एवं यूनेस्को धरोहर",
        "visual": False,
        "searchTerms": [
            "eight classical dances exponents folk dances states classical music instruments maestros",
            "Madhubani Warli Pattachitra Kalamkari Tanjore Ajanta Ellora paintings",
            "Nagara Dravida Vesara temple architecture monuments harvest festivals",
            "22 scheduled languages 11 classical languages October 2024",
            "45 UNESCO world heritage sites Moidams Maratha Military Landscapes Sarnath",
            "भारतीय शास्त्रीय नृत्य संगीत चित्रकला मंदिर उत्सव भाषाएँ विश्व धरोहर",
        ],
        "markdown": r"""
India's cultural traditions vary beautifully by region, yet music, dance, painting, worship and festivals often travel and influence one another. Learn each form with its state, visual clue and one famous name; those three links answer most examination questions.

### 1. Classical and Folk Dances (शास्त्रीय एवं लोक नृत्य)

The Sangeet Natak Akademi recognises **eight classical dance forms**:

| Dance | State or region | Famous exponents |
|---|---|---|
| **Bharatanatyam** | Tamil Nadu | Rukmini Devi Arundale, Yamini Krishnamurthy |
| **Kathak** | Uttar Pradesh and North India | Birju Maharaj, Sitara Devi |
| **Kathakali** | Kerala | Kalamandalam Ramankutty Nair, Kalamandalam Gopi |
| **Mohiniyattam** | Kerala | Kalamandalam Kalyanikutty Amma, Sunanda Nair |
| **Kuchipudi** | Andhra Pradesh | Vempati Chinna Satyam, Yamini Krishnamurthy |
| **Odissi** | Odisha | Kelucharan Mohapatra, Sanjukta Panigrahi |
| **Manipuri** | Manipur | Guru Bipin Singh, Jhaveri Sisters |
| **Sattriya** | Assam | Indira P.P. Bora, Jatin Goswami |

Bharatanatyam is known for clear geometry and expressive abhinaya; Kathak for spins and footwork; Kathakali for elaborate make-up and costume; and Sattriya grew in Assam's monastic **sattras**, associated with Srimanta Sankardeva.

Major folk traditions include **Bhangra and Giddha** (Punjab), **Bihu** (Assam), **Garba and Dandiya Raas** (Gujarat), **Ghoomar and Kalbelia** (Rajasthan), **Lavani** (Maharashtra), **Rouf** (Jammu and Kashmir), **Nati** (Himachal Pradesh), **Jhumar** (Haryana), **Fugdi** (Goa), **Kummi and Kolattam** (Tamil Nadu), **Jhumur** (eastern India), and **Chhau**, with masked traditions in Purulia, Mayurbhanj styles in Odisha and Seraikella styles in Jharkhand. **Yakshagana** is Karnataka's dance-theatre form. These are living community celebrations, not merely stage performances.

### 2. Classical Music, Instruments and Maestros (शास्त्रीय संगीत)

**Hindustani music** developed mainly in North India and uses forms such as khayal, dhrupad and thumri; **Carnatic music** developed mainly in South India and centres on composed kritis, varnams and improvisations within raga and tala. Both are raga-based, but their repertoire, concert structure and historical influences differ.

| Instrument or voice | Maestros to remember |
|---|---|
| Sitar | Ravi Shankar, Vilayat Khan |
| Sarod | Amjad Ali Khan, Ali Akbar Khan |
| Tabla | Alla Rakha, Zakir Hussain |
| Flute | Hariprasad Chaurasia |
| Santoor | Shivkumar Sharma |
| Shehnai | Bismillah Khan |
| Sarangi | Ram Narayan |
| Veena | Emani Sankara Sastry, Chitti Babu |
| Mridangam | Palghat Mani Iyer |
| Hindustani vocal | Bhimsen Joshi, Kishori Amonkar |
| Carnatic vocal | M.S. Subbulakshmi, Semmangudi Srinivasa Iyer |
| Carnatic violin | L. Subramaniam |

The sitar and sarod are plucked strings, the shehnai and flute are wind instruments, and the tabla and mridangam are percussion. The tambura supplies the continuous drone.

### 3. Painting and Temple Architecture (चित्रकला एवं मंदिर स्थापत्य)

- **Madhubani (Mithila), Bihar:** Bright natural colours, geometric borders and depictions of deities, nature and social life, traditionally painted on walls.
- **Warli, Maharashtra:** White rice-paste figures on an earthy background; circles, triangles and hunting or farming scenes express community life.
- **Pattachitra, Odisha and Bengal:** Detailed cloth or dried-palm-leaf painting, especially associated with Jagannath and bold outlines.
- **Kalamkari, Andhra Pradesh and Telangana:** Hand-painted or block-printed cotton using natural dyes and a *kalam* pen.
- **Tanjore, Tamil Nadu:** Rich colours, gold foil, glass beads and raised religious icons on wooden boards.
- **Ajanta and Ellora, Maharashtra:** Ajanta is famous for Buddhist murals painted in rock-cut caves; Ellora contains Buddhist, Hindu and Jain monuments, including the monolithic Kailasha temple.

The **Nagara** style of North India generally has a curvilinear **shikhara** above the sanctum and usually no monumental entrance tower. Examples include Kandariya Mahadeva at Khajuraho, Lingaraja at Bhubaneswar and Konark Sun Temple. The **Dravida** style of South India has a stepped pyramidal **vimana**, large **gopurams**, pillared halls and temple tanks; Brihadisvara at Thanjavur, Shore Temple at Mahabalipuram and Meenakshi at Madurai are examples. **Vesara** combines Nagara and Dravida features in the Deccan, seen at Pattadakal and in elaborately carved Hoysala temples such as Belur and Halebidu.

### 4. Festivals and Languages (उत्सव एवं भाषाएँ)

Harvest and cultural festivals map closely to states: **Pongal** (Tamil Nadu), **Onam** (Kerala), **Bihu** (Assam), **Baisakhi** (Punjab), **Makar Sankranti/Uttarayan** (several states, especially Gujarat's kite celebration), **Nuakhai** (Odisha), **Poush Sankranti** (Bengal), **Losar** (Ladakh and Himalayan Buddhist communities), and **Hornbill Festival** (Nagaland). **Durga Puja** is central to Bengal, **Ganesh Chaturthi** to Maharashtra, **Navaratri** to Gujarat, and **Rath Yatra** to Puri in Odisha.

The **Eighth Schedule lists 22 languages**: Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santhali, Sindhi, Tamil, Telugu and Urdu. English is not in this list.

India has **11 Classical Languages**. Tamil received recognition in 2004, Sanskrit in 2005, Kannada and Telugu in 2008, Malayalam in 2013 and Odia in 2014. In **October 2024**, the Union Cabinet added **Marathi, Pali, Prakrit, Assamese and Bengali**, bringing the total to eleven.

### 5. All 45 UNESCO World Heritage Sites of India

India has **45 sites: 37 cultural, 7 natural and 1 mixed**. The cultural sites are **Agra Fort; Ajanta Caves; Ellora Caves; Taj Mahal; Group of Monuments at Mahabalipuram; Sun Temple, Konark; Churches and Convents of Goa; Fatehpur Sikri; Group of Monuments at Hampi; Khajuraho Group of Monuments; Elephanta Caves; Great Living Chola Temples; Group of Monuments at Pattadakal; Buddhist Monuments at Sanchi; Humayun's Tomb; Qutb Minar and its Monuments; Mountain Railways of India; Mahabodhi Temple Complex at Bodh Gaya; Rock Shelters of Bhimbetka; Champaner-Pavagadh Archaeological Park; Chhatrapati Shivaji Terminus; Red Fort Complex; Jantar Mantar, Jaipur; Hill Forts of Rajasthan; Rani-ki-Vav at Patan; Archaeological Site of Nalanda Mahavihara; Chandigarh Capitol Complex within Le Corbusier's transnational architectural listing; Historic City of Ahmadabad; Victorian Gothic and Art Deco Ensembles of Mumbai; Jaipur City; Kakatiya Rudreshwara (Ramappa) Temple; Dholavira; Santiniketan; Sacred Ensembles of the Hoysalas; Moidams—the Mound-Burial System of the Ahom Dynasty; Maratha Military Landscapes of India; and the Ancient Buddhist Site of Sarnath**.

The seven natural sites are **Kaziranga, Manas, Keoladeo National Park, Sundarbans, Nanda Devi and Valley of Flowers National Parks, Western Ghats, and Great Himalayan National Park**. **Khangchendzonga National Park** is India's only mixed cultural-and-natural site.

The recent sequence is especially important: **Moidams in Assam became the 43rd site in 2024**, **Maratha Military Landscapes became the 44th in 2025**, and the **Ancient Buddhist Site of Sarnath became the 45th in 2026**. Moidams are royal burial mounds of the Ahoms; the Maratha listing recognises a network of twelve forts; Sarnath is where the Buddha delivered his first sermon.

Several inscriptions are **serial sites**, meaning one listing contains related locations. The Mountain Railways combine the Darjeeling Himalayan, Nilgiri Mountain and Kalka–Shimla railways. The Great Living Chola Temples are Brihadisvara at Thanjavur, Gangaikondacholisvara at Gangaikonda Cholapuram and Airavatesvara at Darasuram. The six Hill Forts of Rajasthan are Chittorgarh, Kumbhalgarh, Ranthambore, Gagron, Amber and Jaisalmer. The Sacred Ensembles of the Hoysalas comprise Belur, Halebidu and Somanathapura.

Buddhist heritage appears in several different forms: **Bodh Gaya** marks enlightenment, **Sarnath** the first sermon, **Sanchi** preserves stupas and carved gateways, **Ajanta** preserves mural painting, and **Nalanda** preserves the remains of a great residential university. Learning the historical association along with the site prevents similar-looking choices from becoming confusing.

### Common Mistakes to Avoid

Kerala has two classical dances, Kathakali and Mohiniyattam. A temple's tower above the sanctum is generally called **shikhara** in Nagara and **vimana** in Dravida. Classical-language status is distinct from inclusion in the Eighth Schedule, and India's constitutional framework does not declare one national language.
""",
    },

    # =========================================================================
    # P01.C02 — STATIC GK, AWARDS, SPORTS, ORGANISATIONS AND COMPUTERS
    # =========================================================================
    "P01.C02": {
        "id": "P01.C02",
        "title": "Static General Knowledge, Awards, Sports, Books, World Organizations, Defence, Space and Computer Basics",
        "hindi": "स्थिर सामान्य ज्ञान, पुरस्कार, खेल, पुस्तकें, विश्व संगठन, रक्षा, अंतरिक्ष एवं कंप्यूटर",
        "visual": False,
        "searchTerms": [
            "national symbols Bharat Ratna Padma gallantry Jnanpith Khel Ratna Nobel laureates",
            "sports cups trophies team players books authors national international days",
            "UN UNESCO WHO IMF World Bank headquarters ISRO Chandrayaan Gaganyaan DRDO missiles",
            "first in India city nicknames Sri Vijaya Puram Census 2011",
            "computer generations CPU RAM ROM networking protocols cyber security MS Office shortcuts",
            "राष्ट्रीय प्रतीक पुरस्कार खेल पुस्तकें संगठन इसरो कंप्यूटर",
        ],
        "markdown": r"""
Static general knowledge becomes manageable when related facts are learned together: an award with its field, an organisation with its headquarters, or a mission with its purpose. This chapter gathers those links and finishes with computer concepts used in both examinations and everyday work.

### 1. National Symbols and Major Awards (राष्ट्रीय प्रतीक एवं पुरस्कार)

The national flag is the **Tiranga**, with saffron, white and green bands and a 24-spoke navy-blue **Ashoka Chakra**. **Jana Gana Mana**, written by Rabindranath Tagore, is the national anthem; **Vande Mataram**, written by Bankim Chandra Chattopadhyay, is the national song. The national emblem is adapted from the **Lion Capital of Ashoka at Sarnath**, and *Satyameva Jayate* comes from the **Mundaka Upanishad**. Other symbols include the tiger (animal), Indian peacock (bird), lotus (flower), mango (fruit), Ganga (river), Indian banyan (tree), and the **Saka calendar** as the national calendar.

**Bharat Ratna** is India's highest civilian award. The Padma awards follow as **Padma Vibhushan, Padma Bhushan and Padma Shri**, recognising distinguished service in many fields. Wartime gallantry awards are **Param Vir Chakra, Maha Vir Chakra and Vir Chakra**; peacetime equivalents are **Ashok Chakra, Kirti Chakra and Shaurya Chakra**. The **Jnanpith Award** recognises outstanding Indian literary contribution, while the **Sahitya Akademi Award** honours books in recognised Indian languages. In sport, the **Major Dhyan Chand Khel Ratna** is the highest sporting honour; **Arjuna Awards** recognise performance, **Dronacharya Awards** honour coaches, and the **Dhyan Chand Award** recognises lifetime contribution.

Indian Nobel laureates include **Rabindranath Tagore** (Literature, 1913), **C.V. Raman** (Physics, 1930), **Mother Teresa** (Peace, 1979), **Amartya Sen** (Economic Sciences, 1998) and **Kailash Satyarthi** (Peace, 2014). India-born or Indian-origin recipients often asked separately include **Hargobind Khorana** (Medicine, 1968), **Subrahmanyan Chandrasekhar** (Physics, 1983), **V.S. Naipaul** (Literature, 2001), **Venkatraman Ramakrishnan** (Chemistry, 2009) and **Abhijit Banerjee** (Economic Sciences, 2019).

### 2. Sports, Books and Important Days (खेल, पुस्तकें एवं दिवस)

Cricket trophies include **Ranji Trophy, Duleep Trophy, Irani Trophy and Deodhar Trophy**. Indian football remembers the **Durand Cup and Santosh Trophy**. International team trophies include cricket's **ICC World Cup**, men's tennis **Davis Cup**, women's tennis **Billie Jean King Cup**, men's badminton **Thomas Cup**, women's badminton **Uber Cup**, mixed badminton **Sudirman Cup**, and hockey's **Sultan Azlan Shah Cup**.

Team sizes on the field are cricket **11**, association football **11**, field hockey **11**, kabaddi **7**, kho-kho **9**, volleyball **6**, basketball **5**, baseball **9**, rugby union **15** and polo **4**. Useful terms include *LBW, duck and hat-trick* in cricket; *offside* in football; *penalty corner* in hockey; *deuce and ace* in tennis; *smash* in badminton; *checkmate, stalemate and gambit* in chess; and *birdie, eagle and albatross* in golf.

Classical works include **Valmiki's Ramayana**, **Vyasa's Mahabharata**, **Kalidasa's Abhijnanashakuntalam and Meghaduta**, **Kautilya's Arthashastra**, **Banabhatta's Harshacharita**, and **Vishnu Sharma's Panchatantra**. Freedom-era books include Gandhi's **Hind Swaraj** and **The Story of My Experiments with Truth**, Nehru's **The Discovery of India**, Tagore's **Gitanjali**, Bankim's **Anand Math**, Maulana Abul Kalam Azad's **India Wins Freedom**, B.R. Ambedkar's **Pakistan or the Partition of India**, and Bhagat Singh's **Why I Am an Atheist**. Modern favourites include A.P.J. Abdul Kalam's **Wings of Fire**, Arundhati Roy's **The God of Small Things**, Salman Rushdie's **Midnight's Children**, Vikram Seth's **A Suitable Boy**, Aravind Adiga's **The White Tiger**, and Jhumpa Lahiri's **Interpreter of Maladies**.

Remember national dates—**26 January Republic Day, 15 August Independence Day, 2 October Gandhi Jayanti, 14 November Children's Day, 5 September Teachers' Day, 28 February National Science Day, 15 January Army Day, 8 October Air Force Day and 4 December Navy Day**. International dates include **8 March Women's Day, 7 April World Health Day, 22 March World Water Day, 5 June Environment Day, 21 June Yoga Day, 24 October United Nations Day and 10 December Human Rights Day**.

### 3. World Organisations, Space and Defence

| Organisation | Headquarters | Core role |
|---|---|---|
| **United Nations (UN), 1945** | New York | Peace, security and international cooperation |
| **UNESCO** | Paris | Education, science and culture |
| **UNICEF** | New York | Children and mothers |
| **WHO** | Geneva | International public health |
| **ILO** | Geneva | Labour standards |
| **FAO** | Rome | Food and agriculture |
| **IMF and World Bank** | Washington, D.C. | Monetary stability; development finance |
| **WTO, 1995** | Geneva | Rules of international trade |
| **IAEA** | Vienna | Peaceful nuclear cooperation and safeguards |
| **OPEC** | Vienna | Coordination among major oil exporters |
| **NATO** | Brussels | Collective defence alliance |
| **ASEAN Secretariat** | Jakarta | Southeast Asian cooperation |
| **SAARC Secretariat** | Kathmandu | South Asian cooperation |
| **International Court of Justice** | The Hague | Principal UN judicial organ |
| **UNEP** | Nairobi | Environmental coordination |

**ISRO** was founded in 1969 and is chaired from its Bengaluru headquarters. **Aryabhata (1975)** was India's first satellite. **Chandrayaan-1 (2008)** made the landmark discovery of widespread lunar water signatures through its instruments and carried the Moon Impact Probe. **Chandrayaan-2 (2019)** left a working lunar orbiter, though its lander did not achieve a soft landing. **Chandrayaan-3 (2023)** successfully landed **Vikram** with **Pragyan rover** near the lunar south polar region. **Mangalyaan**, launched in 2013, entered Mars orbit in 2014 on India's first attempt. **Aditya-L1**, launched in 2023, studies the Sun from a halo orbit near the Sun–Earth L1 point. **Gaganyaan** is India's human spaceflight programme. **PSLV** is a reliable satellite launcher, while **LVM3** is the heavier lift vehicle used for major missions.

DRDO systems include **Agni** ballistic missiles, **Prithvi** short-range ballistic missiles, **Akash** surface-to-air missiles, **Nag** anti-tank guided missiles, **Astra** air-to-air missiles and **BrahMos**, a supersonic cruise missile developed jointly with Russia. **Pinaka** is a guided rocket artillery system.

### 4. Firsts, Places and Census 2011

Important pairs are **Jawaharlal Nehru / Indira Gandhi** (first male/female Prime Minister), **Dr Rajendra Prasad / Pratibha Patil** (President), **G.V. Mavalankar / Meira Kumar** (Lok Sabha Speaker), **C. Rajagopalachari** (first Indian Governor-General), **Sarojini Naidu** (first woman state governor), **Fathima Beevi** (first woman Supreme Court judge), **Kiran Bedi** (first woman IPS officer), **Rakesh Sharma** (first Indian in space) and **Bachendri Pal** (first Indian woman on Everest). **K.D. Jadhav** won independent India's first individual Olympic medal; **Karnam Malleswari** was the first Indian woman Olympic medallist.

City clues include **Jaipur—Pink City, Jodhpur—Blue City, Jaisalmer—Golden City, Udaipur—City of Lakes, Mumbai—Financial Capital, Bengaluru—Silicon Valley of India, Hyderabad—City of Pearls, and Kochi—Queen of the Arabian Sea**. The Andaman and Nicobar capital was renamed **Sri Vijaya Puram** in 2024.

The **2011 Census**, India's 15th overall and seventh after Independence, recorded about **1.21 billion people**, density **382 persons/km²**, sex ratio **943 females per 1,000 males**, and literacy **74.04%** (male 82.14%, female 65.46%). Uttar Pradesh was the most populous state and Sikkim the least; Kerala had the highest literacy and Bihar the lowest. Among states, Bihar had the highest density and Arunachal Pradesh the lowest; Kerala had the highest sex ratio and Haryana the lowest.

### 5. Computer Awareness (कंप्यूटर सामान्य ज्ञान)

The **five generations** are: first—**vacuum tubes** and machine language (ENIAC, UNIVAC); second—**transistors** and assembly language; third—**integrated circuits**, operating systems and wider high-level languages; fourth—**microprocessors/VLSI** and personal computers; fifth—**artificial intelligence, parallel processing and ULSI-based systems**.

The **CPU** contains the **Arithmetic Logic Unit**, **Control Unit** and registers. Cache is a small, fast memory close to the processor. **RAM is volatile working memory**; **ROM is non-volatile** and retains start-up instructions. PROM is programmable once, EPROM is erasable with ultraviolet light, and EEPROM is electrically erasable. Secondary storage includes HDD, SSD, optical discs and flash drives. In exam notation, 1 byte = 8 bits and 1 KB = 1,024 bytes, followed by MB, GB and TB.

Keyboard, mouse, scanner, microphone and webcam are **input devices**; monitor, printer, speakers and plotter are **output devices**. A touchscreen does both. **OMR** reads marked bubbles, **OCR** recognises printed characters, and **MICR** reads magnetic-ink characters on cheques.

**System software** includes operating systems such as Windows, Linux, macOS and Android, plus drivers and utilities. **Application software** includes word processors, spreadsheets and browsers. A **compiler** translates a whole high-level program before execution; an **interpreter** translates and executes statements sequentially; an **assembler** translates assembly language.

Networks are **PAN, LAN, MAN and WAN** in increasing geographic scale. A modem converts signals, a router forwards packets between networks, and a switch connects devices within a LAN. **IP** addresses devices, **DNS** translates names to addresses, **TCP** ensures reliable delivery, **HTTP/HTTPS** serve web pages, **FTP** transfers files, and **SMTP** sends mail; POP3 and IMAP retrieve it.

Malware includes viruses, worms, trojans, ransomware and spyware. **Phishing** tricks users into revealing credentials. Use updates, reputable security tools, firewall protection, encryption, unique passwords, multi-factor authentication and backups.

Common shortcuts are **Ctrl+C copy, Ctrl+X cut, Ctrl+V paste, Ctrl+Z undo, Ctrl+Y redo, Ctrl+S save, Ctrl+P print, Ctrl+B bold, Ctrl+I italic, Ctrl+U underline, Ctrl+N new and Ctrl+O open**. Word uses **.docx**, Excel **.xlsx** and PowerPoint **.pptx**. In Excel, a workbook contains worksheets, formulas begin with **=**, and **SUM** and **AVERAGE** perform their named calculations.

### Common Mistakes to Avoid

The national anthem and national song are different compositions. RAM loses its contents when power goes off; ROM and SSDs do not. Chandrayaan-3 was a landing mission, Mangalyaan an orbiter, and Aditya-L1 a solar observatory. The **International Court of Justice sits in The Hague**, not at UN headquarters in New York.
""",
    },
}


GEO_SCI_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Universe and Solar System",
        "leafId": "P01.G01",
        "stem": "Which is the largest planet in the Solar System?",
        "options": [
            {"label": "A", "text": "Saturn"},
            {"label": "B", "text": "Jupiter"},
            {"label": "C", "text": "Uranus"},
            {"label": "D", "text": "Mars"},
        ],
        "answer": "B",
        "explanation": "Jupiter is the largest planet by both diameter and mass.",
    },
    {
        "topic": "Astronomical distance",
        "leafId": "P01.G01",
        "stem": "A light year is a unit of which physical quantity?",
        "options": [
            {"label": "A", "text": "Time"},
            {"label": "B", "text": "Luminous intensity"},
            {"label": "C", "text": "Distance"},
            {"label": "D", "text": "Speed"},
        ],
        "answer": "C",
        "explanation": "One light year is the distance light travels in one year, about 9.46 trillion kilometres.",
    },
    {
        "topic": "Atmosphere",
        "leafId": "P01.G02",
        "stem": "Most weather phenomena, including clouds and thunderstorms, occur in which atmospheric layer?",
        "options": [
            {"label": "A", "text": "Troposphere"},
            {"label": "B", "text": "Stratosphere"},
            {"label": "C", "text": "Mesosphere"},
            {"label": "D", "text": "Thermosphere"},
        ],
        "answer": "A",
        "explanation": "The troposphere contains most atmospheric water vapour and is the main layer of weather activity.",
    },
    {
        "topic": "Ocean currents",
        "leafId": "P01.G02",
        "stem": "Which of the following is a warm ocean current?",
        "options": [
            {"label": "A", "text": "Labrador Current"},
            {"label": "B", "text": "Gulf Stream"},
            {"label": "C", "text": "Peru Current"},
            {"label": "D", "text": "Oyashio Current"},
        ],
        "answer": "B",
        "explanation": "The Gulf Stream carries warm tropical water across the North Atlantic; the other currents listed are cold.",
    },
    {
        "topic": "World straits",
        "leafId": "P01.G03",
        "stem": "The Palk Strait lies between which two landmasses?",
        "options": [
            {"label": "A", "text": "India and Myanmar"},
            {"label": "B", "text": "Sri Lanka and Maldives"},
            {"label": "C", "text": "Africa and Madagascar"},
            {"label": "D", "text": "India and Sri Lanka"},
        ],
        "answer": "D",
        "explanation": "The Palk Strait separates Tamil Nadu in India from northern Sri Lanka.",
    },
    {
        "topic": "Indian physical geography",
        "leafId": "P01.G04",
        "stem": "The Siachen Glacier is located in which mountain region?",
        "options": [
            {"label": "A", "text": "Western Ghats"},
            {"label": "B", "text": "Aravalli Range"},
            {"label": "C", "text": "Eastern Karakoram in the Himalayas"},
            {"label": "D", "text": "Patkai Hills"},
        ],
        "answer": "C",
        "explanation": "Siachen lies in the eastern Karakoram range of the Himalayas.",
    },
    {
        "topic": "Rivers and dams",
        "leafId": "P01.G05",
        "stem": "The Bhakra Nangal Dam is built across which river?",
        "options": [
            {"label": "A", "text": "Beas"},
            {"label": "B", "text": "Sutlej"},
            {"label": "C", "text": "Ravi"},
            {"label": "D", "text": "Chenab"},
        ],
        "answer": "B",
        "explanation": "Bhakra Nangal is a major multipurpose project on the Sutlej in Himachal Pradesh.",
    },
    {
        "topic": "Soils and agriculture",
        "leafId": "P01.G06",
        "stem": "Which soil forms under heavy rainfall and intense leaching and is commonly associated with tea, coffee and cashew cultivation?",
        "options": [
            {"label": "A", "text": "Black soil"},
            {"label": "B", "text": "Desert soil"},
            {"label": "C", "text": "Alluvial soil"},
            {"label": "D", "text": "Laterite soil"},
        ],
        "answer": "D",
        "explanation": "Laterite soil develops where heavy rain leaches silica and leaves iron and aluminium compounds concentrated.",
    },
    {
        "topic": "SI units",
        "leafId": "P01.S01",
        "stem": "What is the SI unit of luminous intensity?",
        "options": [
            {"label": "A", "text": "Lumen"},
            {"label": "B", "text": "Lux"},
            {"label": "C", "text": "Candela"},
            {"label": "D", "text": "Watt"},
        ],
        "answer": "C",
        "explanation": "Candela is the SI base unit of luminous intensity; lumen measures luminous flux and lux measures illuminance.",
    },
    {
        "topic": "Light and vision",
        "leafId": "P01.S01",
        "stem": "Which lens is used to correct myopia or short-sightedness?",
        "options": [
            {"label": "A", "text": "Convex lens"},
            {"label": "B", "text": "Concave lens"},
            {"label": "C", "text": "Cylindrical lens"},
            {"label": "D", "text": "Plano-convex lens"},
        ],
        "answer": "B",
        "explanation": "A diverging concave lens moves the image back onto the retina in a myopic eye.",
    },
    {
        "topic": "Electricity",
        "leafId": "P01.S01",
        "stem": "One commercial unit of electrical energy, one kilowatt-hour, is equal to how much energy?",
        "options": [
            {"label": "A", "text": "3,600 joules"},
            {"label": "B", "text": "36,000 joules"},
            {"label": "C", "text": "3.6 million watts"},
            {"label": "D", "text": "3.6 million joules"},
        ],
        "answer": "D",
        "explanation": "One kilowatt-hour equals 1,000 watts multiplied by 3,600 seconds, or 3.6 million joules.",
    },
    {
        "topic": "Nuclear physics",
        "leafId": "P01.S01",
        "stem": "Which material is commonly used as a moderator to slow neutrons in a nuclear reactor?",
        "options": [
            {"label": "A", "text": "Heavy water"},
            {"label": "B", "text": "Cadmium"},
            {"label": "C", "text": "Sodium chloride"},
            {"label": "D", "text": "Mercury"},
        ],
        "answer": "A",
        "explanation": "Heavy water and graphite slow neutrons; cadmium control rods absorb neutrons instead.",
    },
    {
        "topic": "Atomic structure",
        "leafId": "P01.S02",
        "stem": "Isotopes of an element have the same number of protons but different numbers of which particle?",
        "options": [
            {"label": "A", "text": "Electrons in a neutral atom"},
            {"label": "B", "text": "Neutrons"},
            {"label": "C", "text": "Positrons"},
            {"label": "D", "text": "Photons"},
        ],
        "answer": "B",
        "explanation": "Different neutron counts give isotopes different mass numbers while their atomic numbers remain equal.",
    },
    {
        "topic": "Acids and bases",
        "leafId": "P01.S02",
        "stem": "At room temperature, which pH value indicates an acidic solution?",
        "options": [
            {"label": "A", "text": "5"},
            {"label": "B", "text": "7"},
            {"label": "C", "text": "9"},
            {"label": "D", "text": "14"},
        ],
        "answer": "A",
        "explanation": "On the usual pH scale, values below 7 are acidic, 7 is neutral, and values above 7 are basic.",
    },
    {
        "topic": "Alloys",
        "leafId": "P01.S02",
        "stem": "Brass is principally an alloy of which two metals?",
        "options": [
            {"label": "A", "text": "Copper and tin"},
            {"label": "B", "text": "Copper and iron"},
            {"label": "C", "text": "Copper and zinc"},
            {"label": "D", "text": "Aluminium and magnesium"},
        ],
        "answer": "C",
        "explanation": "Brass contains copper and zinc, whereas bronze principally contains copper and tin.",
    },
    {
        "topic": "Common chemical compounds",
        "leafId": "P01.S02",
        "stem": "What is the chemical formula of washing soda?",
        "options": [
            {"label": "A", "text": "NaHCO₃"},
            {"label": "B", "text": "CaOCl₂"},
            {"label": "C", "text": "CaSO₄·½H₂O"},
            {"label": "D", "text": "Na₂CO₃·10H₂O"},
        ],
        "answer": "D",
        "explanation": "Washing soda is sodium carbonate decahydrate; sodium hydrogencarbonate is baking soda.",
    },
    {
        "topic": "Cell biology",
        "leafId": "P01.S03",
        "stem": "Which cell organelle is the principal site of aerobic respiration and ATP production?",
        "options": [
            {"label": "A", "text": "Ribosome"},
            {"label": "B", "text": "Mitochondrion"},
            {"label": "C", "text": "Lysosome"},
            {"label": "D", "text": "Golgi apparatus"},
        ],
        "answer": "B",
        "explanation": "Mitochondria release usable energy through aerobic respiration and are often called the cell's power stations.",
    },
    {
        "topic": "Photosynthesis",
        "leafId": "P01.S03",
        "stem": "During photosynthesis, the oxygen released into the air comes from splitting which molecule?",
        "options": [
            {"label": "A", "text": "Glucose"},
            {"label": "B", "text": "Carbon dioxide"},
            {"label": "C", "text": "Water"},
            {"label": "D", "text": "Chlorophyll"},
        ],
        "answer": "C",
        "explanation": "Light-dependent reactions split water, releasing oxygen, protons and electrons.",
    },
    {
        "topic": "Mendelian genetics",
        "leafId": "P01.S03",
        "stem": "What is the typical phenotypic ratio in the F2 generation of a monohybrid cross with complete dominance?",
        "options": [
            {"label": "A", "text": "1:1"},
            {"label": "B", "text": "1:2:1"},
            {"label": "C", "text": "9:3:3:1"},
            {"label": "D", "text": "3:1"},
        ],
        "answer": "D",
        "explanation": "A monohybrid F2 generation has a 3:1 phenotypic ratio and a 1:2:1 genotypic ratio.",
    },
    {
        "topic": "Human digestion",
        "leafId": "P01.S04",
        "stem": "Which salivary enzyme begins the digestion of starch?",
        "options": [
            {"label": "A", "text": "Amylase"},
            {"label": "B", "text": "Pepsin"},
            {"label": "C", "text": "Lipase"},
            {"label": "D", "text": "Trypsin"},
        ],
        "answer": "A",
        "explanation": "Salivary amylase, also called ptyalin, starts breaking starch into simpler carbohydrates.",
    },
    {
        "topic": "Blood groups",
        "leafId": "P01.S04",
        "stem": "In conventional red-cell transfusion terminology, which blood group is called the universal recipient?",
        "options": [
            {"label": "A", "text": "O negative"},
            {"label": "B", "text": "AB positive"},
            {"label": "C", "text": "A positive"},
            {"label": "D", "text": "B negative"},
        ],
        "answer": "B",
        "explanation": "AB positive is conventionally called the universal red-cell recipient; O negative is the universal red-cell donor.",
    },
    {
        "topic": "Vitamins and deficiency",
        "leafId": "P01.S04",
        "stem": "Scurvy results from a deficiency of which vitamin?",
        "options": [
            {"label": "A", "text": "Vitamin A"},
            {"label": "B", "text": "Vitamin B1"},
            {"label": "C", "text": "Vitamin D"},
            {"label": "D", "text": "Vitamin C"},
        ],
        "answer": "D",
        "explanation": "Vitamin C deficiency causes scurvy, characterised by bleeding gums, weakness and poor wound healing.",
    },
    {
        "topic": "Diseases and vectors",
        "leafId": "P01.S04",
        "stem": "Which combination correctly describes malaria?",
        "options": [
            {"label": "A", "text": "Protozoan disease transmitted by female Anopheles mosquitoes"},
            {"label": "B", "text": "Viral disease transmitted by Aedes mosquitoes"},
            {"label": "C", "text": "Bacterial disease transmitted by houseflies"},
            {"label": "D", "text": "Fungal disease transmitted by ticks"},
        ],
        "answer": "A",
        "explanation": "Plasmodium protozoa cause malaria, and female Anopheles mosquitoes transmit the infection.",
    },
    {
        "topic": "Classical dances",
        "leafId": "P01.C01",
        "stem": "The classical dance form Sattriya originated in which state?",
        "options": [
            {"label": "A", "text": "Odisha"},
            {"label": "B", "text": "Assam"},
            {"label": "C", "text": "Manipur"},
            {"label": "D", "text": "Andhra Pradesh"},
        ],
        "answer": "B",
        "explanation": "Sattriya developed in the monasteries of Assam and is associated with Srimanta Sankardeva.",
    },
    {
        "topic": "Classical languages",
        "leafId": "P01.C01",
        "stem": "How many languages have Classical Language status in India after the additions approved in October 2024?",
        "options": [
            {"label": "A", "text": "8"},
            {"label": "B", "text": "10"},
            {"label": "C", "text": "11"},
            {"label": "D", "text": "22"},
        ],
        "answer": "C",
        "explanation": "Adding Marathi, Pali, Prakrit, Assamese and Bengali to the existing six brought the total to eleven.",
    },
    {
        "topic": "UNESCO heritage",
        "leafId": "P01.C01",
        "stem": "Which site became India's 43rd UNESCO World Heritage Site in 2024?",
        "options": [
            {"label": "A", "text": "Santiniketan"},
            {"label": "B", "text": "Sarnath"},
            {"label": "C", "text": "Sacred Ensembles of the Hoysalas"},
            {"label": "D", "text": "Moidams of the Ahom Dynasty"},
        ],
        "answer": "D",
        "explanation": "The Moidams in Assam became India's 43rd World Heritage Site in 2024.",
    },
    {
        "topic": "Temple architecture",
        "leafId": "P01.C01",
        "stem": "A stepped pyramidal vimana and a monumental gopuram are characteristic features of which temple style?",
        "options": [
            {"label": "A", "text": "Dravida"},
            {"label": "B", "text": "Nagara"},
            {"label": "C", "text": "Indo-Islamic"},
            {"label": "D", "text": "Buddhist rock-cut"},
        ],
        "answer": "A",
        "explanation": "Dravida temples commonly feature a pyramidal vimana, large gopurams, pillared halls and tanks.",
    },
    {
        "topic": "Gallantry awards",
        "leafId": "P01.C02",
        "stem": "Which is India's highest peacetime military decoration for valour?",
        "options": [
            {"label": "A", "text": "Param Vir Chakra"},
            {"label": "B", "text": "Ashok Chakra"},
            {"label": "C", "text": "Kirti Chakra"},
            {"label": "D", "text": "Vir Chakra"},
        ],
        "answer": "B",
        "explanation": "Ashok Chakra is the highest peacetime gallantry award; Param Vir Chakra is the highest wartime award.",
    },
    {
        "topic": "World organisations",
        "leafId": "P01.C02",
        "stem": "Where is the headquarters of the World Health Organization located?",
        "options": [
            {"label": "A", "text": "New York"},
            {"label": "B", "text": "Paris"},
            {"label": "C", "text": "Geneva"},
            {"label": "D", "text": "Rome"},
        ],
        "answer": "C",
        "explanation": "The World Health Organization is headquartered in Geneva, Switzerland.",
    },
    {
        "topic": "Indian space missions",
        "leafId": "P01.C02",
        "stem": "What is the principal purpose of the Aditya-L1 mission?",
        "options": [
            {"label": "A", "text": "To study Mars"},
            {"label": "B", "text": "To land on the Moon"},
            {"label": "C", "text": "To carry astronauts"},
            {"label": "D", "text": "To study the Sun"},
        ],
        "answer": "D",
        "explanation": "Aditya-L1 is India's solar observatory positioned in a halo orbit near the Sun–Earth L1 point.",
    },
    {
        "topic": "Computer memory",
        "leafId": "P01.C02",
        "stem": "Which type of memory normally loses its stored contents when the computer's power is switched off?",
        "options": [
            {"label": "A", "text": "RAM"},
            {"label": "B", "text": "ROM"},
            {"label": "C", "text": "SSD"},
            {"label": "D", "text": "Hard disk"},
        ],
        "answer": "A",
        "explanation": "RAM is volatile working memory, while ROM and secondary storage retain data without power.",
    },
    {
        "topic": "Internet protocols",
        "leafId": "P01.C02",
        "stem": "Which protocol is primarily used to send email between mail servers?",
        "options": [
            {"label": "A", "text": "FTP"},
            {"label": "B", "text": "SMTP"},
            {"label": "C", "text": "DHCP"},
            {"label": "D", "text": "SNMP"},
        ],
        "answer": "B",
        "explanation": "SMTP is the Simple Mail Transfer Protocol; POP3 and IMAP are used to retrieve email.",
    },
]


GEO_SCI_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "Universe, Earth Motions and Interior",
        "recall": r"""Big Bang ⇒ universe; Milky Way ⇒ our galaxy; Jupiter ⇒ largest planet; Mercury ⇒ nearest Sun; rotation ⇒ day/night; revolution ⇒ seasons; 1° longitude = 4 minutes; IST = 82°30′E; layers = crust → mantle → core.""",
        "caution": r"""A light year measures distance, not time. Weight changes with gravity, but mass does not; the Prime Meridian is 0° longitude, whereas the Equator is 0° latitude.""",
    },
    {
        "focus": "Rocks, Atmosphere and Oceans",
        "recall": r"""Igneous → sedimentary → metamorphic; basalt is extrusive and granite intrusive; weather in troposphere, ozone in stratosphere; warm Gulf Stream and Kuroshio; cold Labrador, Peru and Oyashio; spring tides occur at new and full Moon.""",
        "caution": r"""Weathering breaks rock in place, while erosion transports material. The Richter magnitude scale measures earthquake energy; a barometer measures pressure, not humidity.""",
    },
    {
        "focus": "World Landforms, Waters and Straits",
        "recall": r"""Africa/Sahara, Asia/Everest, South America/Amazon and Andes, North America/Mississippi, Europe/Volga, Australia/Great Dividing Range; Palk Strait = India–Sri Lanka; Bering = Asia–North America; Gibraltar = Europe–Africa.""",
        "caution": r"""The Amazon carries the greatest water volume, while the Nile is traditionally identified as the longest river. Greenland is the largest island; Australia is a continent.""",
    },
    {
        "focus": "Physical Geography of India",
        "recall": r"""Himalayas in the north, Northern Plains, Peninsular Plateau, Coastal Plains and Islands; K2 is in the Karakoram; Western Ghats = Sahyadri; Andaman = Bay of Bengal; Lakshadweep = Arabian Sea; Tropic of Cancer crosses eight states.""",
        "caution": r"""Kanchenjunga is the highest peak within India's commonly listed state boundaries; K2/Godwin Austin lies in the Karakoram in the Pakistan-administered region claimed by India.""",
    },
    {
        "focus": "Indian Drainage, Dams and Lakes",
        "recall": r"""Indus system = Indus, Jhelum, Chenab, Ravi, Beas, Sutlej; Ganga forms at Devprayag from Alaknanda + Bhagirathi; Bhakra = Sutlej; Hirakud = Mahanadi; Sardar Sarovar = Narmada; Chilika = Odisha; Wular = J&K.""",
        "caution": r"""The Yamuna is the Ganga's longest tributary, while the Ganga enters Bangladesh as the Padma. Chilika is a coastal lagoon, not a freshwater crater lake.""",
    },
    {
        "focus": "Monsoon, Soils, Forests and Resources",
        "recall": r"""SW monsoon = June–September; retreating monsoon brings major rain to Tamil Nadu; black soil = cotton; alluvial = river plains; laterite = heavy leaching; Project Tiger = 1973; Kaziranga = one-horned rhinoceros.""",
        "caution": r"""Mawsynram and Cherrapunji (Sohra) are both in Meghalaya. Black soil is self-mulching and moisture-retentive, not rich in every mineral or humus fraction.""",
    },
    {
        "focus": "General Physics",
        "recall": r"""Force = newton; energy = joule; power = watt; pressure = pascal; Newton's laws govern motion; sound needs a medium; myopia = concave lens; house wiring = parallel; generator = mechanical to electrical; Sun's energy = fusion.""",
        "caution": r"""A transformer works on AC only. One electricity unit = 1 kWh = 3.6 × 10⁶ J; echo needs reflected sound, and total internal reflection needs travel from denser to rarer medium.""",
    },
    {
        "focus": "General Chemistry",
        "recall": r"""Proton positive, neutron neutral, electron negative; isotopes = same protons; pH below 7 = acid; brass = Cu+Zn; bronze = Cu+Sn; baking soda = NaHCO₃; washing soda = Na₂CO₃·10H₂O; bleaching powder = CaOCl₂; LPG mainly propane/butane.""",
        "caution": r"""Isotopes differ in neutrons, isobars in atomic number but share mass number. Rusting needs oxygen and water; galvanising coats iron with zinc.""",
    },
    {
        "focus": "Cells, Plants and Genetics",
        "recall": r"""Mitochondria = ATP; ribosomes = protein synthesis; chloroplast = photosynthesis; xylem = water; phloem = food; ethylene = fruit ripening; DNA bases A–T and G–C; humans = 46 chromosomes; monohybrid F2 phenotype = 3:1.""",
        "caution": r"""Photosynthetic oxygen comes from water. Mendel's monohybrid genotype ratio is 1:2:1, whereas 9:3:3:1 belongs to a dihybrid F2 phenotypic ratio.""",
    },
    {
        "focus": "Human Body, Vitamins and Diseases",
        "recall": r"""Small intestine absorbs most nutrients; alveoli exchange gases; heart has four chambers; nephron filters blood; femur longest and stapes smallest bone; fat-soluble = A, D, E, K; insulin lowers glucose; malaria = Plasmodium/female Anopheles; dengue = virus/Aedes.""",
        "caution": r"""Bile is made by the liver and stored in the gall bladder; it contains no enzyme. Pulmonary arteries carry deoxygenated blood; antibiotics do not treat viral infections.""",
    },
    {
        "focus": "Indian Art, Languages and Heritage",
        "recall": r"""8 classical dances; Hindustani = North and Carnatic = South; Nagara = shikhara, Dravida = vimana/gopuram, Vesara = Deccan blend; 22 Scheduled Languages; 11 Classical Languages after October 2024; UNESCO = 45 sites: Moidams 43rd (2024), Maratha forts 44th (2025), Sarnath 45th (2026).""",
        "caution": r"""Kerala has Kathakali and Mohiniyattam; Sattriya is Assamese. English is absent from the Eighth Schedule; Khangchendzonga is India's only mixed World Heritage Site.""",
    },
    {
        "focus": "Static GK, Space and Computers",
        "recall": r"""Bharat Ratna = highest civilian; Ashok Chakra = peacetime gallantry; WHO = Geneva; UNESCO = Paris; IMF/World Bank = Washington, D.C.; Chandrayaan-3 = lunar landing; Aditya-L1 = Sun; RAM = volatile; CPU = ALU + CU + registers; SMTP sends email.""",
        "caution": r"""The ICJ is in The Hague; OPEC and IAEA are in Vienna. National anthem = Jana Gana Mana, national song = Vande Mataram; Sri Vijaya Puram is the Andaman and Nicobar capital.""",
    },
]
