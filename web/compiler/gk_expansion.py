"""
In-depth General Knowledge (P01) Syllabus Expansion Modules
-----------------------------------------------------------
Calibrated specifically for ICAR T-3 / T-4 (Paper-I General Knowledge):
comprehensive, easy-to-scan, bilingual English + Hindi key terms, crisp tables,
exam traps, mnemonics, rapid revision rows, and practice MCQs — structured cleanly
below UPSC/SSC overload while covering every requested topic in depth:

  1. Everyday Observations & Daily-Life Science in Depth (P01.T01.S04)
  2. Ancient India — Main Events & Civilization (P01.T02.S01A)
  3. Medieval India — Sultanate, Vijayanagara, Bhakti/Sufi, Mughals & Marathas (P01.T02.S01B)
  4. Modern India & Freedom Struggle + Neighbouring Milestones (P01.T02.S01C)
  5. Fairs & Festivals of India — Harvest & State-Wise Cultural Map (P01.T02.S02A)
  6. Classical & Folk Dances, Music, Paintings & Architecture (P01.T02.S02B)
  7. UNESCO World Heritage Sites (45), Languages (22 + 11 Classical) & Religions (P01.T02.S02C)
  8. Mountains, Passes, Plateaus, Plains, Deserts, Borders & Islands (P01.T02.S03A)
  9. Rivers, Drainage Systems, Major Dams, Waterfalls & Lakes (P01.T02.S03B)
 10. Climate, Monsoon, Soils, Vegetation, Major Crops & Irrigation Geography (P01.T02.S03C)
"""

from typing import Any, Dict, List

from gk_expansion_extra import (
    EXTRA_GK_LEAVES_PART2,
    EXTRA_GK_MCQS_PART2,
    EXTRA_GK_REVISION_PART2,
)
from ssc_lite_expansions import (
    SSC_P01_LEAVES,
    SSC_P01_MCQS,
    SSC_P01_REVISION_ROWS,
)
from ssc_deep_modules import (
    DEEP_P01_LEAVES,
    DEEP_PAPER1_MCQS,
    DEEP_PAPER1_REVISION_ROWS,
)


GK_TOPIC_PLAN = [
    {
        "id": "P01.T01",
        "letter": "A",
        "title": "Awareness, Current Events & General Science (Physics, Chemistry & Biology)",
        "leaf_order": [
            "P01.T01.S01",
            "P01.T01.S02",
            "P01.T01.S03",
            "P01.T01.S04",
            "P01.T01.S05",
            "P01.T01.S06",
        ],
    },
    {
        "id": "P01.T02",
        "letter": "B",
        "title": "History of India & Neighbouring Countries (Ancient, Medieval, Modern & Battles Vault)",
        "leaf_order": ["P01.T02.S01", "P01.T02.S01A", "P01.T02.S01B", "P01.T02.S01C", "P01.T02.S01D"],
    },
    {
        "id": "P01.T03",
        "letter": "C",
        "title": "Culture & Heritage — Festivals, Dances, UNESCO, Languages & Religions",
        "leaf_order": ["P01.T02.S02", "P01.T02.S02A", "P01.T02.S02B", "P01.T02.S02C"],
    },
    {
        "id": "P01.T04",
        "letter": "D",
        "title": "Geography — India & World (Mountains, Rivers, Climate, Crops & Solar System)",
        "leaf_order": [
            "P01.T02.S03",
            "P01.T02.S03A",
            "P01.T02.S03B",
            "P01.T02.S03C",
            "P01.T02.S03D",
        ],
    },
    {
        "id": "P01.T05",
        "letter": "E",
        "title": "Indian Polity, Economy, Static GK, Computers, States & Research",
        "leaf_order": [
            "P01.T02.S04A",
            "P01.T02.S04C",
            "P01.T02.S04B",
            "P01.T02.S04",
            "P01.T02.S05A",
            "P01.T02.S05B",
            "P01.T02.S05C",
            "P01.T02.S05",
        ],
    },
]


EXTRA_GK_LEAVES: Dict[str, Dict[str, Any]] = {
    # =========================================================================
    # 1. EVERYDAY OBSERVATIONS & DAILY-LIFE SCIENCE IN DEPTH
    # =========================================================================
    "P01.T01.S04": {
        "id": "P01.T01.S04",
        "title": "Everyday Science in Daily Life — Physics, Household Chemistry, Human Body, Vitamins & Diseases",
        "hindi": "दैनिक जीवन का विज्ञान — भौतिकी, घरेलू रसायन, मानव शरीर, विटामिन एवं रोग",
        "visual": False,
        "searchTerms": [
            "everyday science daily life observations",
            "vitamins deficiency diseases",
            "baking soda washing soda plaster of paris",
            "blood groups vaccines alloys pressure cooker",
            "दैनिक जीवन विज्ञान विटामिन रोग",
        ],
        "markdown": r"""
Daily-life science questions in ICAR Paper-I test whether you can explain **ordinary observations**—why a pressure cooker cooks faster, why ice floats, why onions make eyes water, which vitamin prevents night blindness, or which microbe makes curd—without needing specialist physics or medical jargon.

#### Everyday Physics: Heat, Pressure, Sound & Fluid Observations

| Everyday Observation | Scientific Principle (वैज्ञानिक सिद्धांत) | High-Yield Exam Point |
|---|---|---|
| **Pressure cooker cooks faster** | Higher internal pressure raises the **boiling point (क्वथनांक)** of water above 100 °C. | At high altitudes (hills), lower atmospheric pressure lowers boiling point, so open-pan cooking takes longer. |
| **Ice floats on water** | Water has maximum density at **4 °C**; freezing expands its volume (~9%), lowering density. | **Anomalous expansion of water** allows aquatic life to survive under frozen lake surfaces in winter. |
| **Water cools in an earthen pot (मटका)** | **Evaporation (वाष्पीकरण)** through tiny pores absorbs latent heat from the remaining water. | Works best on hot, dry, windy days; less effective in high humidity. |
| **Oil floats on water & raindrops are spherical** | Lower density (oil); **surface tension (पृष्ठ तनाव)** minimizes surface area into a sphere. | Soap reduces surface tension so water wets cloth and lifts grease. |
| **Ink rises in a wick / water rises in soil & plants** | **Capillary action (केशिकात्व)** driven by adhesion and surface tension in narrow tubes. | Ploughing breaks soil capillaries to conserve moisture in dryland farming. |
| **Mirage on hot summer roads** | **Total Internal Reflection (पूर्ण आंतरिक परावर्तन)** as light bends away from hotter, rarer air near the ground. | Same principle powers **optical fibres** and makes diamonds sparkle. |
| **Lightning seen before thunder is heard** | Speed of light ($3\times 10^8\text{ m/s}$) is vastly greater than speed of sound in air (~$343\text{ m/s}$ at 20 °C). | Sound is a mechanical longitudinal wave—it **cannot travel in vacuum** (space). |
| **Echo & Ultrasound (पराश्रव्य ध्वनि)** | Echo requires a reflecting surface at least **17.2 m** away; human hearing range is **20 Hz – 20,000 Hz**. | Frequencies $>20\text{ kHz}$ are ultrasound (used in medical sonography, SONAR, and bats). |
| **Seatbelts & jerking forward when a bus brakes** | **Newton's First Law — Inertia (जड़त्व)** of motion keeps the body moving forward. | Crumple zones and airbags increase collision time, reducing peak impact force (impulse). |
| **White clothes in summer; woollens in winter** | White reflects radiant heat; wool traps **air** (a poor conductor of heat) to prevent body-heat loss. | **Thermos flask** minimizes conduction, convection (vacuum) and radiation (silvered walls). |

#### Everyday Chemistry: Household Compounds, Acids, Alloys & Water

| Common Name | Chemical Name & Formula | Everyday Use / Exam Link |
|---|---|---|
| **Baking soda (बेकिंग सोडा)** | Sodium hydrogencarbonate ($\text{NaHCO}_3$) | Baking cakes (releases $\text{CO}_2$), mild antacid, soda-acid fire extinguisher. |
| **Washing soda (धावन सोडा)** | Sodium carbonate decahydrate ($\text{Na}_2\text{CO}_3\cdot 10\text{H}_2\text{O}$) | Softening **permanent hard water**, glass, soap and paper manufacture. |
| **Bleaching powder (विरंजक चूर्ण)** | Calcium oxychloride ($\text{CaOCl}_2$) | Disinfecting drinking water and bleaching cotton/linen. |
| **Plaster of Paris (POP)** | Calcium sulphate hemihydrate ($\text{CaSO}_4\cdot \tfrac{1}{2}\text{H}_2\text{O}$) | Setting fractured bones, smooth walls and moulds; sets into hard **Gypsum** ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) on adding water. |
| **Vinegar (सिरका)** | 5–8% Acetic acid ($\text{CH}_3\text{COOH}$) | Pickling & food preservation. |
| **Natural food acids** | Citric (lemon/orange), **Lactic (curd)**, Tartaric (tamarind/grapes), **Oxalic (tomato/spinach)**, **Formic/Methanoic (ant/bee sting)** | Ant sting pain is relieved by a mild base like baking soda. |
| **Dry ice (शुष्क बर्फ)** | Solid carbon dioxide ($\text{CO}_2$) | **Sublimates** directly from solid to gas without becoming liquid. |
| **LPG vs CNG vs Biogas** | LPG = **Butane + Propane** (ethyl mercaptan added for smell); CNG & Biogas = mainly **Methane ($\text{CH}_4$)** | Pure LPG is odourless; ethyl mercaptan is added strictly to detect leaks. |

**Common Alloys (मिश्रधातु) worth knowing:** **Brass (पीतल)** = Copper + Zinc; **Bronze (काँसा)** = Copper + Tin; **Solder (टाँका)** = Lead + Tin; **Stainless Steel** = Iron + Chromium + Nickel (+ Carbon); **Amalgam** = any alloy containing **Mercury (Hg)**.

**Hard vs Soft water:** Temporary hardness is caused by dissolved **bicarbonates** of $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ (removed by simple **boiling**); permanent hardness is caused by **chlorides and sulphates** of $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ (removed by washing soda or ion-exchange).

#### Everyday Biology: Human Body, Blood Groups, Vitamins & Common Diseases

- **Human Body Quick Numbers:** Normal body temperature **37 °C (98.6 °F)**; normal resting blood pressure **120/80 mmHg** (measured by **sphygmomanometer**); normal blood pH **7.35–7.45** (slightly alkaline); adult skeleton **206 bones**; largest organ **Skin**; largest internal gland **Liver**; functional unit of kidney **Nephron**; functional unit of nervous system **Neuron**; master endocrine gland **Pituitary**; **Insulin** (pancreas) lowers blood glucose (deficiency causes *Diabetes mellitus*).
- **Blood Groups (Karl Landsteiner):** **O negative** is the **Universal Donor** (lacks A, B and Rh antigens); **AB positive** is the **Universal Recipient** (lacks anti-A, anti-B antibodies). Haemoglobin contains **Iron (Fe)** to carry oxygen; platelets and **Vitamin K** help blood clot.

| Vitamin | Chemical Name | Water / Fat Soluble | Major Deficiency Disease | Everyday Dietary Sources |
|---|---|---|---|---|
| **Vitamin A** | Retinol | Fat-soluble | **Night blindness (रतौंधी)**, Xerophthalmia | Carrot, papaya, mango, spinach, milk, liver |
| **Vitamin B₁** | Thiamine | Water-soluble | **Beriberi (बेरी-बेरी)** | Whole grains, pulses, groundnut (lost in over-polishing rice!) |
| **Vitamin B₃** | Niacin | Water-soluble | **Pellagra** (3 Ds: dermatitis, diarrhoea, dementia) | Groundnuts, cereals, meat, milk |
| **Vitamin B₁₂** | Cyanocobalamin (contains **Cobalt**) | Water-soluble | **Pernicious anaemia** | Milk, curd, eggs, meat, fish |
| **Vitamin C** | Ascorbic acid | Water-soluble | **Scurvy (स्कर्वी)** — bleeding gums | Amla (richest!), citrus fruits, guava, chilli |
| **Vitamin D** | Calciferol | Fat-soluble | **Rickets** (children) / **Osteomalacia** (adults) | Morning sunlight (skin synthesis), fish oil, fortified milk |
| **Vitamin E** | Tocopherol | Fat-soluble | Reduced fertility / membrane fragility | Vegetable oils, wheat germ, nuts, green leaves |
| **Vitamin K** | Phylloquinone | Fat-soluble | **Delayed blood clotting / haemorrhage** | Green leafy vegetables, synthesized by gut bacteria |

**Exam trap:** Only **Vitamins B-complex and C** are **water-soluble** (must be taken daily because excess is excreted in urine); **A, D, E, K** are **fat-soluble** (stored in liver/fat). Also do not confuse **Goitre** (caused by **Iodine** deficiency affecting the thyroid gland) or **Anaemia** (**Iron** deficiency) with vitamin deficiencies.

| Disease Category | High-Frequency Examples | Causal Agent / Vector & Prevention |
|---|---|---|
| **Bacterial** | Tuberculosis (TB), Cholera, Typhoid, Tetanus, Diphtheria, Leprosy | Treated with **antibiotics**; **BCG** vaccine for TB, **DPT** for Diphtheria-Pertussis-Tetanus; ORS for cholera dehydration. |
| **Viral** | Polio, Measles, Rabies, Dengue, Chikungunya, Hepatitis, COVID-19, HIV/AIDS | **Antibiotics do NOT work on viruses!** **Aedes aegypti** mosquito transmits Dengue & Chikungunya (day-biting, clean stagnant water). |
| **Protozoan** | **Malaria** (*Plasmodium*), **Kala-azar** (*Leishmania*), Amoebiasis | Female **Anopheles** mosquito transmits Malaria; **Sandfly** transmits Kala-azar. |
| **Fungal** | Ringworm (*Tinea*), Athlete's foot | Thrives in warm, moist skin folds; treated with antifungals. |

**Beneficial Microbes in Daily Life:** ***Lactobacillus*** converts milk lactose into lactic acid to set **curd (दही)**; **Yeast (*Saccharomyces cerevisiae*)** ferments dough to make bread/idli fluffy (releasing $\text{CO}_2$); **Methanogens** generate **biogas** from cattle dung in anaerobic digesters; **Penicillin** (first antibiotic, discovered by **Alexander Fleming** in 1928) came from the fungus *Penicillium notatum*.
""",
    },

    # =========================================================================
    # 2. ANCIENT INDIA
    # =========================================================================
    "P01.T02.S01A": {
        "id": "P01.T02.S01A",
        "title": "Ancient India — Indus Valley, Vedic Age, Buddhism & Jainism, Mauryas, Guptas & South Indian Kingdoms",
        "hindi": "प्राचीन भारत — सिंधु घाटी, वैदिक काल, बौद्ध-जैन धर्म, मौर्य, गुप्त एवं दक्षिण भारतीय राज्य",
        "visual": False,
        "searchTerms": [
            "ancient India history",
            "Indus Valley Civilization Harappa Mohenjo-daro Lothal Dholavira",
            "Vedic age Rigveda",
            "Buddhism Jainism councils",
            "Mauryan empire Ashoka Gupta golden age Chola",
            "प्राचीन भारत इतिहास हड़प्पा मौर्य गुप्त",
        ],
        "markdown": r"""
Ancient India spans from the planned urban cities of the **Indus Valley (c. 2600 BCE)** to the early medieval regional kingdoms (**c. 750 CE**). For ICAR Paper-I, focus on **major civilizations, founders, capitals, landmark achievements, texts, and chronological order**—never get bogged down in obscure minor successions.

#### 1. Indus Valley / Harappan Civilization (सिंधु घाटी सभ्यता, c. 2600–1900 BCE)
A Bronze-Age urban civilization famous for **grid-pattern town planning, burnt-brick houses, covered drainage, standardized weights (multiples of 16), and undeciphered pictographic script**. Iron was **NOT** known to the Harappans; they traded with Mesopotamia (*Meluhha*) and grew wheat, barley, peas, sesame and **cotton** (among the earliest in the world).

| Major Site | Modern Location & River | Signature Exam Finding |
|---|---|---|
| **Harappa** (1921, Daya Ram Sahni) | Punjab, Pakistan (Ravi) | Six granaries in a row, coffin burials, first excavated site. |
| **Mohenjo-daro** (1922, R.D. Banerji) | Sindh, Pakistan (Indus) | **Great Bath**, Great Granary, Bronze **Dancing Girl**, Steatite **Bearded Priest**, Pashupati seal. |
| **Lothal** | Gujarat (Bhogava) | World's earliest known **tidal dockyard**, rice husks, bead factory. |
| **Dholavira** *(UNESCO 2021)* | Rann of Kutch, Gujarat | Unique **three-tier town plan**, advanced **water-harvesting reservoirs**, giant signboard inscription. |
| **Kalibangan** | Rajasthan (Ghaggar) | **Ploughed agricultural field**, fire altars, black bangles. |
| **Rakhigarhi** | Haryana (Ghaggar–Hakra) | Largest known Harappan site in India. |

#### 2. The Vedic Age (वैदिक काल, c. 1500–600 BCE)
- **Early Vedic / Rigvedic (1500–1000 BCE):** Pastoral economy (cattle = wealth; *Gavishti* = search for cows), settled in *Sapta Sindhu* (Punjab), popular assemblies **Sabha** and **Samiti**, women scholars like Gargi and Maitreyi participated in debates.
- **Later Vedic (1000–600 BCE):** Expansion into the Ganga plains using **iron tools** (*Shyama Ayas*), settled agriculture, hereditary *varna* order, rise of territorial kingdoms.
- **Four Vedas:** **Rigveda** (oldest — 1,028 hymns, includes *Gayatri Mantra* & *Purusha Sukta*), **Samaveda** (chants & roots of Indian music), **Yajurveda** (sacrificial rituals), **Atharvaveda** (everyday charms, healing & medicine). **Upanishads** (Vedanta) teach philosophical inquiry (*Satyameva Jayate* comes from the **Mundaka Upanishad**!).

#### 3. 16 Mahajanapadas, Buddhism & Jainism (6th Century BCE)
Sixteen great kingdoms (*Mahajanapadas*) emerged across North India, with **Magadha** (capitals Rajagriha, later Pataliputra) rising supreme thanks to fertile Ganga soil, iron mines and elephants. **Vajji** (Vaishali) was a famous early republic (*Gana-Sangha*).

| Feature | Buddhism (बौद्ध धर्म) | Jainism (जैन धर्म) |
|---|---|---|
| **Key Figure** | **Gautama Buddha (Siddhartha)** — born **Lumbini** (Nepal), Enlightenment **Bodh Gaya**, 1st Sermon **Sarnath** (*Dharmachakra Pravartana*), *Mahaparinirvana* **Kushinagar**. | **Vardhamana Mahavira** (24th *Tirthankara*; 1st was Rishabhanatha, 23rd Parshvanatha) — born **Kundagrama (Vaishali)**, *Nirvana* **Pavapuri**. |
| **Core Teachings** | **Four Noble Truths** & **Noble Eightfold Path** (*Middle Path* avoiding extremes). | **Five Vows** (*Ahimsa*, *Satya*, *Asteya*, *Aparigraha*, *Brahmacharya*) & **Triratna** (Right Faith, Right Knowledge, Right Conduct); *Anekantavada*. |
| **Texts & Language** | **Tripitaka** (Vinaya, Sutta, Abhidhamma) in **Pali**. | **Agamas** in **Prakrit** (Ardhamagadhi). |
| **Major Sects** | **Hinayana (Theravada)** & **Mahayana** (emerged at 4th Council under Kanishka in Kashmir). | **Digambara** (sky-clad) & **Shvetambara** (white-clad). |

#### 4. Mauryan Empire (मौर्य साम्राज्य, 321–185 BCE)
- **Chandragupta Maurya** (guided by **Chanakya / Kautilya**, author of ***Arthashastra***) unified most of the subcontinent from **Pataliputra**. Greek ambassador **Megasthenes** wrote ***Indica***.
- **Ashoka the Great (268–232 BCE):** After the bloody **Kalinga War (261 BCE)**, embraced Buddhism and propagated ***Dhamma*** (moral conduct, religious tolerance, welfare) via **Rock and Pillar Edicts** written mostly in **Prakrit (Brahmi script)** (deciphered in 1837 by **James Prinsep**). Built the **Sanchi Stupa** and the **Sarnath Lion Capital** (India's National Emblem!).

#### 5. Post-Mauryan, Sangam Age & The Gupta Golden Age
- **Kushanas:** **Kanishka** started the **Saka Era (78 CE — India's official national calendar)**, patronised the 4th Buddhist Council, and fostered **Gandhara** (Greco-Buddhist) and **Mathura** schools of art.
- **Sangam Age (South India):** Three Tamil dynasties — **Cheras**, **Cholas**, and **Pandyas** — celebrated in Tamil Sangam literature (*Tirukkural* by Thiruvalluvar, *Silappadikaram*).
- **Gupta Empire (c. 320–550 CE — "Classical / Golden Age"):** Founded by Sri Gupta; expanded by **Chandragupta I**, **Samudragupta** ("Napoleon of India", Allahabad Pillar inscription by Harisena), and **Chandragupta II (Vikramaditya)** (visited by Chinese pilgrim **Fa-Hien**; court had *Navaratnas* including poet **Kalidasa** — *Abhijnanashakuntalam*, *Meghaduta*). **Kumaragupta I** founded **Nalanda University**.
- **Ancient Indian Science Milestones:** **Aryabhata** (*Aryabhatiya* — place-value zero, Earth's rotation, value of $\pi$), **Varahamihira** (*Brihat Samhita* — astronomy & rainfall forecasting), **Charaka** (*Charaka Samhita* — Ayurveda medicine), **Sushruta** (*Sushruta Samhita* — surgery), **Mehrauli Iron Pillar** (rust-resistant metallurgy in Delhi).

#### 6. Post-Gupta & Early South Indian Kingdoms (600–1200 CE)
- **Harshavardhana (606–647 CE):** Ruled North India from **Kannauj**; Chinese traveller **Hiuen Tsang (Xuanzang)** studied at Nalanda; court poet **Banabhatta** wrote *Harshacharita*.
- **Pallavas (Kanchipuram):** Rock-cut shore temples and *Rathas* at **Mahabalipuram**.
- **Chalukyas (Badami)** & **Rashtrakutas** (built the monolithic rock-cut **Kailasha Temple at Ellora**).
- **Imperial Cholas (Thanjavur):** **Rajaraja Chola I** built the **Brihadisvara Temple**; **Rajendra Chola I** led naval expeditions to Southeast Asia; famed for **bronze Nataraja sculptures** and **village local self-government** (*Uttaramerur inscription*).

**Exam trap:** **Satyameva Jayate** is from the **Mundaka Upanishad** (NOT the Rigveda). **Saka Era** began in **78 CE** under Kanishka (NOT Chandragupta Maurya). And Harappans knew copper, bronze, gold and silver—**NOT iron**.
""",
    },

    # =========================================================================
    # 3. MEDIEVAL INDIA
    # =========================================================================
    "P01.T02.S01B": {
        "id": "P01.T02.S01B",
        "title": "Medieval India — Delhi Sultanate, Vijayanagara, Bhakti & Sufi Movements, Mughals & Marathas",
        "hindi": "मध्यकालीन भारत — दिल्ली सल्तनत, विजयनगर, भक्ति-सूफी आंदोलन, मुगल एवं मराठा",
        "visual": False,
        "searchTerms": [
            "medieval India history",
            "Delhi Sultanate dynasties",
            "Vijayanagara Krishnadevaraya",
            "Bhakti Sufi Kabir Nanak Mirabai",
            "Mughal Empire Akbar Babur Sher Shah Suri",
            "Maratha Shivaji Sikh Gurus",
            "मध्यकालीन भारत दिल्ली सल्तनत मुगल मराठा",
        ],
        "markdown": r"""
Medieval Indian history (c. **1000–1757 CE**) shaped India's administrative vocabulary, revenue measurement, architecture, composite languages (such as Urdu and regional vernaculars), and devotional poetry. Master the **chronology of dynasties, key administrative reforms, monuments, and saints**.

#### 1. The Delhi Sultanate (दिल्ली सल्तनत, 1206–1526 CE)
Following the Second Battle of Tarain (1192, Muhammad Ghori vs Prithviraj Chauhan), five dynasties ruled successively from Delhi:

| Order & Dynasty | Period | Key Rulers & High-Yield Milestones |
|---|---|---|
| **1. Slave / Mamluk** | 1206–1290 | **Qutb-ud-din Aibak** (started Qutb Minar), **Iltutmish** (completed Qutb Minar, *Iqta* land system, silver *Tanka*), **Razia Sultan** (first & only woman Sultan of Delhi), **Balban** (*Blood & Iron* policy). |
| **2. Khilji** | 1290–1320 | **Alauddin Khilji** — strict **market price-control reforms**, *Dagh* (horse branding) & *Chehra* (soldier roll), repelled Mongols, patronised poet **Amir Khusrau** ("Parrot of India", *Tabla/Sitar* lore). |
| **3. Tughlaq** | 1320–1414 | **Muhammad bin Tughlaq** — shifted capital Delhi → Daulatabad, introduced copper token currency, visited by Moroccan traveller **Ibn Battuta**; **Firoz Shah Tughlaq** — built major **irrigation canals** (Yamuna/Sutlej) & new towns. |
| **4. Sayyid** | 1414–1451 | Founded by Khizr Khan after Timur's 1398 invasion. |
| **5. Lodi** | 1451–1526 | First Afghan dynasty; **Sikandar Lodi** founded **Agra (1504)**; **Ibrahim Lodi** was defeated by Babur at the **First Battle of Panipat (1526)**. |

**Memory aid — Delhi Sultanate Sequence:** **"S-K-T-S-L" = *Salma Ki Toyo Se Ladaai*** → **S**lave → **K**hilji → **T**ughlaq → **S**ayyid → **L**odi.

#### 2. Vijayanagara & Bahmani Kingdoms (Deccan & South India)
- **Vijayanagara Empire (1336–1646):** Founded on the **Tungabhadra River** by brothers **Harihara and Bukka** (Sangama dynasty), with its magnificent capital at **Hampi** *(UNESCO)*. Its greatest ruler **Krishnadevaraya** (Tuluva dynasty, 1509–1529) authored the Telugu classic *Amuktamalyada*, patronized the eight Telugu poets (*Ashtadiggajas* including Tenali Rama), and built the Vittala Temple stone chariot. Declined after the **Battle of Talikota (1565)**.
- **Bahmani Sultanate (1347):** Founded by Alauddin Bahman Shah; later split into five Deccan sultanates (Bijapur — **Gol Gumbaz**, Golconda/Hyderabad — **Charminar**, Ahmadnagar, Bidar, Berar).

#### 3. Bhakti & Sufi Movements (भक्ति एवं सूफी आंदोलन)
Both movements emphasized **direct personal devotion to God, love, equality beyond caste/creed, and teaching in local people's languages** instead of rigid ritualism:
- **Early South Indian Bhakti:** **Alvars** (Vishnu devotees) and **Nayanars** (Shiva devotees) in Tamil Nadu; **Shankaracharya** (*Advaita Vedanta*), **Ramanuja** (*Vishishtadvaita*), **Basavanna** (Lingayat/Virashaiva movement in Karnataka).
- **North & West Indian Bhakti:** **Kabir** (formless *Nirguna* God, *Dohas*, rejected both Hindu/Muslim orthodoxy), **Guru Nanak** (founder of Sikhism), **Mirabai** (Krishna devotion in Rajasthan), **Tulsidas** (*Ramcharitmanas* in Awadhi), **Surdas** (*Sursagar* in Braj), **Chaitanya Mahaprabhu** (Bengal *Kirtan*), **Sankardev** (Assam — *Sattriya* dance & *Borgeet*), **Sant Tukaram & Jnaneswar** (Maharashtra *Varkari* tradition).
- **Sufi Orders (*Silsilas*):** **Chishti order** — **Khwaja Moinuddin Chishti** (Ajmer Sharif), **Baba Farid**, **Nizamuddin Auliya** (Delhi) — stressed *langar* (community kitchen), music (*Qawwali*), and service to humanity; **Suhrawardi** and **Naqshbandi** orders.

#### 4. The Mughal Empire (मुगल साम्राज्य, 1526–1707 Peak)

| Ruler | Reign | Landmark Battles, Administration & Architecture |
|---|---|---|
| **Babur** | 1526–1530 | Defeated Ibrahim Lodi (**1st Battle of Panipat, 1526** — introduced gunpowder/artillery), Rana Sanga (Khanwa, 1527); wrote autobiography ***Tuzuk-i-Baburi (Baburnama)*** in Turkish. |
| **Humayun** | 1530–40, 1555–56 | Briefly ousted by **Sher Shah Suri (1540–45)**, who built the **Grand Trunk Road**, introduced the silver ***Rupiya*** (precursor to India's Rupee!) and structured land revenue measurement. |
| **Akbar** | 1556–1605 | Won **2nd Battle of Panipat (1556)**; abolished *Jizya* & pilgrimage tax; built **Fatehpur Sikri** & **Buland Darwaza**; introduced **Mansabdari** (military-civil rank) & **Todar Mal's Zabti / Dahsala** agricultural revenue system (10-year crop average!); promoted *Sulh-i-Kul* (universal peace); **Abul Fazl** wrote *Akbarnama* & *Ain-i-Akbari*. |
| **Jahangir** | 1605–1627 | Golden era of **Mughal miniature painting**; English envoy **Sir Thomas Roe** (1615) visited his court for East India Company trade permission. |
| **Shah Jahan** | 1628–1658 | Peak of **Mughal marble architecture**: **Taj Mahal** (Agra), **Red Fort** & **Jama Masjid** (Delhi), Peacock Throne. |
| **Aurangzeb** | 1658–1707 | Largest territorial extent of Mughal Empire, but continuous Deccan wars & rigid policies weakened central authority after 1707. |

**Memory aid — Great Mughals Sequence:** **"B-H-A-J-S-A"** → **B**abur → **H**umayun → **A**kbar → **J**ahangir → **S**hah Jahan → **A**urangzeb.

#### 5. Maratha Empire & The Ten Sikh Gurus
- **Chhatrapati Shivaji Maharaj (1627–1680):** Crowned at **Raigad Fort (1674)**; pioneered mobile guerrilla warfare (*Ganimi Kava*), naval forts (*Sindhudurg, Vijaydurg* — part of India's 2025 UNESCO Maratha Military Landscapes!), **Ashtapradhan** (8-minister council headed by the *Peshwa*), and revenue shares *Chauth* (1/4th) & *Sardeshmukhi* (1/10th). Under the Peshwas, Marathas expanded pan-India until the **Third Battle of Panipat (1761)** against Ahmad Shah Abdali.
- **Key Sikh Gurus:** **Guru Nanak Dev** (1st — founded Sikhism & *Langar*), **Guru Angad** (2nd — Gurmukhi script), **Guru Ram Das** (4th — founded Amritsar), **Guru Arjan Dev** (5th — compiled *Adi Granth* & built Harmandir Sahib / Golden Temple), **Guru Tegh Bahadur** (9th — martyred for religious freedom), **Guru Gobind Singh** (10th — founded the **Khalsa** in **1699** at Anandpur Sahib and declared **Guru Granth Sahib** the eternal Guru).
""",
    },

    # =========================================================================
    # 4. MODERN INDIA & FREEDOM STRUGGLE
    # =========================================================================
    "P01.T02.S01C": {
        "id": "P01.T02.S01C",
        "title": "Modern India & Freedom Struggle — British Rule, 1857 Revolt, Reformers, Gandhian Era & Neighbours",
        "hindi": "आधुनिक भारत एवं स्वतंत्रता संग्राम — ब्रिटिश शासन, 1857 की क्रांति, समाज सुधारक एवं गांधी युग",
        "visual": False,
        "searchTerms": [
            "modern India freedom struggle",
            "Battle of Plassey Buxar Permanent Settlement Ryotwari Mahalwari",
            "Revolt of 1857 Rani Lakshmibai Mangal Pandey",
            "Brahmo Samaj Arya Samaj Raja Ram Mohan Roy",
            "Gandhi Champaran Dandi March Quit India Subhas Chandra Bose Bhagat Singh",
            "आधुनिक भारत 1857 क्रांति स्वतंत्रता संग्राम",
        ],
        "markdown": r"""
Modern Indian history (1757–1947) is the **highest-yield history zone** in graduate-level competitive exams. Focus on **how British rule transformed India's agrarian economy, the 1857 Revolt, social reformers, and the exact sequence of the National Movement**.

#### 1. Advent of Europeans & British Agrarian Rule
- **Arrival sequence:** **Portuguese** (Vasco da Gama at Calicut, **1498**; Goa capital) → **Dutch** (1602) → **English** (East India Company, **1600**; first factory at Surat) → **French** (1664, Pondicherry).
- **Turning Points:** **Battle of Plassey (1757)** (Robert Clive defeated Nawab Siraj-ud-Daulah of Bengal) gave political foothold; **Battle of Buxar (1764)** secured **Diwani** (revenue collection rights of Bengal, Bihar & Orissa) via the Treaty of Allahabad (1765).

| British Land Revenue System | Introduced By & Year | Region | Core Mechanism (High Agricultural Relevance!) |
|---|---|---|---|
| **Permanent Settlement (Zamindari)** | Lord Cornwallis (**1793**) | Bengal, Bihar, Orissa | Zamindars made hereditary land owners paying a **fixed permanent tax** to the British; peasants became insecure tenants. |
| **Ryotwari System** | Thomas Munro & Alexander Read (**1820**) | Madras & Bombay Presidencies | Revenue collected **directly from individual cultivators (*Ryots*)** with periodic reassessment. |
| **Mahalwari System** | Holt Mackenzie (**1822**) | NW Provinces, Punjab, Central India | Revenue settled collectively with the **village community (*Mahal*)** through the village headman. |

#### 2. Key Governor-Generals & Viceroys at a Glance
- **Warren Hastings:** First Governor-General of Bengal (Regulating Act 1773).
- **Lord William Bentinck:** First Governor-General of India (Charter Act 1833); **abolished Sati (1829)** with Raja Ram Mohan Roy; introduced English education (Macaulay Minute, 1835).
- **Lord Dalhousie:** **Doctrine of Lapse** (annexed Satara, Jhansi, Nagpur); introduced India's **first Railway line (Bombay–Thane, 1853)**, telegraph & modern postal system.
- **Lord Canning:** Last Governor-General & **first Viceroy** (after 1857 Revolt, Government of India Act 1858 transferred power from Company to the British Crown).
- **Lord Ripon:** **"Father of Local Self-Government"** (1882), repealed Vernacular Press Act, first regular synchronous Census (1881).
- **Lord Curzon:** **Partition of Bengal (1905)** — sparked the Swadeshi movement; set up **Imperial Agricultural Research Institute (Pusa, Bihar, 1905 — ancestor of ICAR-IARI!)**.
- **Lord Mountbatten:** Last British Viceroy; **C. Rajagopalachari** was the first and only Indian Governor-General of independent India.

#### 3. The Revolt of 1857 (1857 का विद्रोह)
Triggered by greased Enfield rifle cartridges (**Mangal Pandey** at Barrackpore) and deep agrarian, princely and military grievances; erupted at **Meerut (10 May 1857)**:
- **Delhi:** Bahadur Shah Zafar (symbolic Emperor) & General Bakht Khan.
- **Kanpur:** Nana Saheb & Tantya Tope.
- **Lucknow (Awadh):** Begum Hazrat Mahal.
- **Jhansi / Gwalior:** **Rani Lakshmibai**.
- **Bihar (Arrah):** **Kunwar Singh**.
- **Outcome:** Crown took direct rule (**1858 Act**), Doctrine of Lapse ended, and Indian nationalism gradually reorganized along modern political lines.

#### 4. Socio-Religious Reform Movements (19th Century Renaissance)

| Movement / Organization | Founder & Year | Signature Reform Contribution |
|---|---|---|
| **Brahmo Samaj** | **Raja Ram Mohan Roy** (1828) | Abolition of Sati, monotheism, women's rights & modern education ("Father of Indian Renaissance"). |
| **Widow Remarriage Act (1856)** | **Ishwar Chandra Vidyasagar** | Legalized Hindu widow remarriage and opened girls' schools in Bengal. |
| **Satyashodhak Samaj** | **Jyotirao Phule** (1873, Pune) | Anti-caste equality & pioneering girls' education with **Savitribai Phule**. |
| **Arya Samaj** | **Swami Dayananda Saraswati** (1875) | *"Back to the Vedas"*, opposed idol worship & untouchability, founded DAV schools. |
| **Aligarh Movement** | **Sir Syed Ahmad Khan** (1875) | Founded MAO College (now **Aligarh Muslim University**) for modern scientific education. |
| **Ramakrishna Mission** | **Swami Vivekananda** (1897) | Famous 1893 Chicago World Parliament of Religions speech; service to humanity (*Daridra Narayana*). |

#### 5. Complete Freedom Struggle Timeline (1885–1947)

| Year | Milestone | Core Exam Fact |
|---|---|---|
| **1885** | **Indian National Congress (INC)** founded | Convened in Bombay by A.O. Hume; first President **W.C. Bonnerjee**. |
| **1905** | **Partition of Bengal & Swadeshi** | Led by Lal-Bal-Pal (Lala Lajpat Rai, Bal Gangadhar Tilak, Bipin Chandra Pal); Tilak's slogan: *"Swaraj is my birthright"*. |
| **1906 / 1907** | Muslim League (Dhaka) / Surat Split | INC split into Moderates & Extremists (reunited at **Lucknow Pact, 1916**). |
| **1915** | **Mahatma Gandhi** returns from South Africa | Celebrated today as **Pravasi Bharatiya Divas (9 January)**. |
| **1917–1918** | **Champaran, Ahmedabad, Kheda** | **Champaran (1917, Bihar)** = Gandhi's first Satyagraha in India (against forced **indigo** *tinkathia* farming!); Kheda = peasant tax relief. |
| **1919** | **Rowlatt Act & Jallianwala Bagh (13 April)** | General Dyer fired on peaceful gathering in Amritsar; **Rabindranath Tagore** renounced his Knighthood. |
| **1920–1922** | **Non-Cooperation & Khilafat** | Mass boycott of British courts, schools & foreign cloth; called off after **Chauri Chaura** incident (Feb 1922). |
| **1928–1929** | **Simon Commission & Lahore Session** | *"Simon Go Back"*; **Lahore INC (Dec 1929, Jawaharlal Nehru)** declared ***Purna Swaraj*** (Complete Independence) & celebrated 26 Jan 1930. |
| **1930** | **Dandi March & Civil Disobedience** | Gandhi walked 240 miles from Sabarmati to Dandi (12 Mar – **6 Apr 1930**) to break the **Salt Law**. |
| **1931–1932** | **Bhagat Singh Martyrdom (23 Mar 1931) & Poona Pact (1932)** | Bhagat Singh, Rajguru & Sukhdev (HSRA); **Poona Pact** between Gandhi & **Dr. B.R. Ambedkar** gave reserved seats for Depressed Classes. |
| **1942** | **Quit India Movement (8 August)** | Gandhi's call: ***"Do or Die" (करो या मरो)*** following failure of Cripps Mission. |
| **1943–1945** | **Subhas Chandra Bose & Azad Hind Fauj (INA)** | Reorganized **INA** in Singapore; slogans *"Delhi Chalo"* and *"Give me blood, I will give you freedom"*. |
| **1947** | **Independence (15 August 1947)** | Indian Independence Act; Constitution adopted **26 Nov 1949** & enacted **26 Jan 1950** (Drafting Committee Chair: **Dr. B.R. Ambedkar**). |

**Exam trap:** Gandhi's **first Satyagraha anywhere** was in **South Africa** (1906 — verified 2016 ICAR PYQ!), whereas his **first Satyagraha in India** was **Champaran, Bihar (1917)** for indigo farmers!
""",
    },

    # =========================================================================
    # 5. FAIRS & FESTIVALS OF INDIA
    # =========================================================================
    "P01.T02.S02A": {
        "id": "P01.T02.S02A",
        "title": "Fairs & Festivals of India — Harvest Festivals & State-Wise Cultural Calendar",
        "hindi": "भारत के प्रमुख मेले एवं त्योहार — फसल उत्सव एवं राज्यवार सांस्कृतिक कैलेंडर",
        "visual": False,
        "searchTerms": [
            "fairs and festivals of India",
            "harvest festivals Pongal Onam Bihu Lohri Baisakhi Makar Sankranti",
            "Hornbill Kumbh Mela Pushkar Ambubachi Rath Yatra Losar Hemis",
            "मेले त्योहार पोंगल बिहू ओणम कुंभ मेला",
        ],
        "markdown": r"""
India's festivals reflect its **agricultural seasons (harvest & sowing cycles)**, regional ecosystems, and multi-faith diversity. Because ICAR exams have a strong agriculture lens, **harvest festivals and iconic state-wise fairs** are among the most frequently tested culture questions.

#### 1. Harvest & Agricultural Festivals Across India (फसल उत्सव)

| Festival | Primary State / Region | Season & Agricultural Significance |
|---|---|---|
| **Makar Sankranti / Uttarayan** | Pan-India (Gujarat kite festival, UP/Bihar Khichdi) | Mid-January; Sun enters Capricorn (*Makara*), marks end of winter solstice & winter harvest. |
| **Pongal (पोंगल)** | **Tamil Nadu** | 4-day January harvest festival thanking the Sun (*Surya Pongal*) and cattle (*Mattu Pongal* — Jallikattu). |
| **Lohri (लोहड़ी)** | **Punjab & Haryana** | 13 January bonfire celebrating winter Rabi crop growth & sugarcane harvest. |
| **Baisakhi (बैसाखी)** | **Punjab & North India** | Mid-April **Rabi (wheat) harvest** & founding of the Khalsa (1699). |
| **Bihu (बिहू)** | **Assam** | Three agricultural Bihus: **Bohag / Rongali** (April spring sowing), **Kati / Kongali** (Oct lean period), **Magh / Bhogali** (Jan winter harvest feast). |
| **Onam (ओणम)** | **Kerala** | Aug–Sept rice harvest celebrating King Mahabali; famous for **Vallam Kali (snake-boat race)** & *Pookalam*. |
| **Vishu / Ugadi / Gudi Padwa** | Kerala / AP–Telangana–Karnataka / Maharashtra | Traditional spring **New Year** festivals in March–April. |
| **Nuakhai (नुआखाई)** | **Western Odisha** | Welcomes the **new season's rice** (*Nua* = new, *Khai* = food). |
| **Wangala (100 Drums Festival)** | **Meghalaya (Garo tribe)** | Post-harvest thanksgiving to Sun God *Saljong*. |
| **Hareli / Harela** | Chhattisgarh / Uttarakhand | Monsoon sowing & greenery festival where farmers worship farm tools. |

#### 2. Iconic State-Wise Cultural Festivals & Major Fairs (प्रमुख राज्यवार मेले एवं उत्सव)

| Fair / Festival | State / UT | Key Exam Identity |
|---|---|---|
| **Kumbh Mela** *(UNESCO Intangible)* | UP (**Prayagraj**), Uttarakhand (**Haridwar**), MP (**Ujjain**), Maharashtra (**Nashik**) | World's largest peaceful religious congregation; rotates every 12 years across 4 sacred rivers (Ganga–Yamuna Sangam, Ganga, Shipra, Godavari). |
| **Hornbill Festival** | **Nagaland** (Kisama, Dec 1–10) | Known as the **"Festival of Festivals"** showcasing Naga tribal heritage. |
| **Pushkar Fair** | **Rajasthan** (Ajmer district) | World-famous **camel & livestock fair** held on Kartik Purnima. |
| **Sonepur Mela** | **Bihar** (Ganga–Gandak confluence) | Asia's largest traditional **cattle & livestock fair**. |
| **Ambubachi Mela** | **Assam** (Kamakhya Temple, Guwahati) | Annual monsoon fertility festival ("Mahakumbh of the East"). |
| **Rath Yatra** | **Odisha** (Puri) | Grand chariot procession of Lord Jagannath, Balabhadra and Subhadra. |
| **Durga Puja** *(UNESCO Intangible 2021)* | **West Bengal** (Kolkata) | Autumn celebration of Goddess Durga with monumental artistic *pandals*. |
| **Chhath Puja** | **Bihar, Jharkhand & Eastern UP** | Ancient Vedic solar festival offering *Arghya* to setting and rising Sun. |
| **Losar & Hemis Festival** | **Ladakh, Sikkim & Arunachal Pradesh** | **Losar** = Tibetan/Himalayan New Year; **Hemis** celebrates Guru Padmasambhava with *Cham* mask dances. |
| **Thrissur Pooram** | **Kerala** | Grand temple festival famed for caparisoned elephants and percussion (*Panchavadyam*). |
| **Bathukamma & Bonalu** | **Telangana** | Floral festival (*Bathukamma*) celebrated by women; *Bonalu* honours Goddess Mahakali. |
| **Chapchar Kut** | **Mizoram** | Spring festival held after clearing jhum (shifting cultivation) forests. |
| **Sangai Festival** | **Manipur** | Named after the state's endemic brow-antlered **Sangai deer** of Loktak Lake. |
| **Surajkund International Crafts Mela** | **Haryana** (Faridabad) | Largest annual Indian handloom & handicraft fair (February). |
| **Rann Utsav** | **Gujarat** (White Rann of Kutch) | Winter desert craft, music and folk culture festival. |
| **Khajuraho Dance Festival** | **Madhya Pradesh** | Premier week-long festival of Indian classical dances against temple backdrops. |
| **Gangasagar Mela** | **West Bengal** (Sagar Island) | Huge Makar Sankranti pilgrimage where the Ganga meets the Bay of Bengal. |

**Memory aid — Four Kumbh Mela Cities & Rivers:** **"P-H-U-N" (*Fun*)** → **P**rayagraj (Sangam), **H**aridwar (Ganga), **U**jjain (Shipra), **N**ashik (Godavari).
""",
    },

    # =========================================================================
    # 6. CLASSICAL & FOLK DANCES, MUSIC, PAINTINGS & ARCHITECTURE
    # =========================================================================
    "P01.T02.S02B": {
        "id": "P01.T02.S02B",
        "title": "Classical & Folk Dances, Indian Music, Traditional Paintings & Temple Architecture",
        "hindi": "शास्त्रीय एवं लोक नृत्य, भारतीय संगीत, पारंपरिक चित्रकला एवं मंदिर स्थापत्य",
        "visual": False,
        "searchTerms": [
            "8 classical dances of India Bharatanatyam Kathak Kathakali Kuchipudi Odissi Manipuri Mohiniyattam Sattriya",
            "folk dances of India state wise",
            "Hindustani Carnatic music instruments",
            "Madhubani Warli Pattachitra Nagara Dravida temple",
            "शास्त्रीय नृत्य लोक नृत्य चित्रकला",
        ],
        "markdown": r"""
Matching **classical/folk dances, painting styles, and musical instruments to their home states** is a staple, high-scoring GK category.

#### 1. The 8 Classical Dances of India (Sangeet Natak Akademi)

| Classical Dance | Home State | Signature Features & Key Notes |
|---|---|---|
| **1. Bharatanatyam** | **Tamil Nadu** | Oldest classical dance (rooted in *Natya Shastra* & temple *Sadir*); crisp geometry, *mudras* & *abhinaya*; exponents: Rukmini Devi Arundale, Yamini Krishnamurthy. |
| **2. Kathak** | **Uttar Pradesh / North India** | Storyteller tradition (*Katha*); fast footwork (*tatkar*), pirouettes (*chakkars*), Lucknow & Jaipur gharanas; **Pandit Birju Maharaj**. |
| **3. Kathakali** | **Kerala** | Dramatic dance-theatre with elaborate painted masks/makeup (*Pacha* green = noble), towering headgear, Ramayana/Mahabharata epics. |
| **4. Mohiniyattam** | **Kerala** | Graceful solo feminine dance (*Lasya* style) in white-and-gold *Kasavu* saree. |
| **5. Kuchipudi** | **Andhra Pradesh** | Named after Kuchipudi village; blends fast rhythms with drama (famed *Tarangam* dance balancing on a brass plate!). |
| **6. Odissi** | **Odisha** | Sculptural ***Tribhanga*** (three-bend) posture inspired by Konark & Jagannath temple carvings; **Kelucharan Mohapatra**. |
| **7. Manipuri** | **Manipur** | Soft, fluid *Raslila* movements with cylindrical embroidered *Potloi* skirt and *Pung* drum; **Jhaveri Sisters**. |
| **8. Sattriya** | **Assam** | Introduced in 15th c. by Vaishnava saint **Srimanta Sankardev** in *Sattras* (monasteries); recognized as classical in **2000**. |

**Exam trap:** Only **Kerala** is home to **TWO** of the 8 Sangeet Natak Akademi classical dances (**Kathakali** and **Mohiniyattam**). **Chhau** (Odisha/Jharkhand/WB) is recognized by the Ministry of Culture as a semi-classical/martial dance, while Sangeet Natak Akademi officially lists the 8 above.

#### 2. Master State-Wise Folk Dances Table (राज्यवार लोक नृत्य)

| State / UT | Iconic Folk Dances |
|---|---|
| **Punjab** | **Bhangra** (men), **Giddha** (women) |
| **Gujarat** | **Garba** *(UNESCO Intangible 2023)*, **Dandiya Raas** |
| **Rajasthan** | **Ghoomar**, **Kalbelia** *(UNESCO Intangible)*, Bhavai, Kathputli |
| **Maharashtra** | **Lavani**, Tamasha, Koli |
| **Assam** | **Bihu**, Bagurumba |
| **Jammu & Kashmir** | **Rouf**, Dumhal, Kud |
| **Himachal Pradesh** | **Nati**, Chham |
| **Uttarakhand** | **Chholiya**, Garhwali, Kumaoni |
| **Uttar Pradesh** | **Nautanki**, Raslila, Kajri, Charkula |
| **Bihar & Jharkhand** | **Jat-Jatin**, Bidesia, **Chhau** (Seraikela), Karma |
| **West Bengal & Odisha** | **Purulia / Mayurbhanj Chhau**, Baul, Ghumura, Gotipua |
| **Madhya Pradesh & Chhattisgarh** | **Matki**, Jawara (MP); **Panthi**, **Pandavani** (Teejan Bai — Chhattisgarh) |
| **Karnataka** | **Yakshagana** (dance-drama), **Dollu Kunitha** |
| **Tamil Nadu & Kerala** | **Karagattam**, Kavadi (TN); **Theyyam**, Oppana (Kerala) |
| **Mizoram & Nagaland** | **Cheraw (Bamboo Dance)** (Mizoram); Chang Lo / War Dance (Nagaland) |
| **Goa** | **Fugdi**, Dekhni, Shigmo |

#### 3. Classical Music, Maestros & Paintings
- **Hindustani (North India)** vs **Carnatic (South India):** Hindustani allows broad improvisation across *Gharanas* and *Khayal/Dhrupad/Thumri* styles (instruments: **Sitar, Sarod, Tabla, Shehnai, Santoor, Bansuri**); Carnatic centers on fixed devotional *Kritis* by the **Trinity (Tyagaraja, Muthuswami Dikshitar, Syama Sastri)** (instruments: **Veena, Mridangam, Violin, Ghatam**).
- **Legendary Maestros:** **Pt. Ravi Shankar** (Sitar), **Ustad Zakir Hussain** (Tabla), **Ustad Bismillah Khan** (Shehnai), **Pt. Hariprasad Chaurasia** (Flute), **Pt. Shivkumar Sharma** (Santoor), **Ustad Amjad Ali Khan** (Sarod), **M.S. Subbulakshmi** (Carnatic vocal — first musician awarded Bharat Ratna!).
- **Famous Folk & Classical Paintings:** **Madhubani / Mithila** (Bihar — natural dyes, geometric borders), **Warli** (Maharashtra — white tribal stick-figures on mud walls), **Pattachitra** (Odisha & WB — cloth scrolls of Jagannath), **Kalamkari** (Andhra Pradesh — hand-painted/block-printed cotton), **Tanjore** (Tamil Nadu — gold-foil deities), **Gond** (Madhya Pradesh — vibrant dots & nature), **Kangra / Pahari** (Himachal — delicate miniature paintings), **Ajanta Murals** (Maharashtra — Buddhist *Jataka* frescoes).
- **Three Temple Architecture Styles:** **Nagara** (North India — curved beehive *Shikhara*, e.g. Khajuraho, Konark), **Dravida** (South India — stepped pyramid *Vimana* & grand gateway *Gopuram*, e.g. Brihadisvara, Meenakshi), **Vesara** (Deccan blend of both — Chalukya & Hoysala temples like Belur/Halebidu).
""",
    },

    # =========================================================================
    # 7. UNESCO WORLD HERITAGE SITES, LANGUAGES & RELIGIONS
    # =========================================================================
    "P01.T02.S02C": {
        "id": "P01.T02.S02C",
        "title": "UNESCO World Heritage Sites (45), Constitutional & Classical Languages & Religions",
        "hindi": "यूनेस्को विश्व धरोहर स्थल, संवैधानिक एवं शास्त्रीय भाषाएँ तथा धर्म",
        "visual": False,
        "searchTerms": [
            "UNESCO World Heritage Sites in India 45 Sarnath Maratha Military Landscapes Moidams",
            "8th schedule 22 languages India",
            "11 classical languages India 2024 Marathi Pali Prakrit Assamese Bengali",
            "religions of India and neighbouring countries",
            "यूनेस्को विश्व धरोहर स्थल शास्त्रीय भाषाएँ धर्म",
        ],
        "markdown": r"""
#### 1. UNESCO World Heritage Sites in India (45 Sites as of 2026 — 6th Highest Worldwide)
India holds **45 UNESCO World Heritage Sites**: **37 Cultural**, **7 Natural**, and **1 Mixed** site. Knowing the **7 Natural sites, the 1 Mixed site, and the latest additions (2021–2026)** covers over 80% of exam questions on this topic!

| Category | Complete / High-Yield Indian Sites | State / Exam Key |
|---|---|---|
| **Mixed Site (Only 1!)** | **Khangchendzonga National Park** (2016) | **Sikkim** — both natural biodiversity & sacred cultural heritage. |
| **All 7 Natural Sites** | 1. **Kaziranga NP** (Assam — one-horned rhino) · 2. **Manas Wildlife Sanctuary** (Assam) · 3. **Keoladeo NP** (Rajasthan — birds) · 4. **Sundarbans NP** (WB — mangroves & Royal Bengal tiger) · 5. **Nanda Devi & Valley of Flowers** (Uttarakhand) · 6. **Western Ghats** (biodiversity hotspot across 4 states) · 7. **Great Himalayan NP** (Himachal Pradesh) | Easy check: if a site is a National Park / Wildlife Sanctuary / Ghats (except mixed Khangchendzonga), it is Natural! |
| **Latest Cultural Additions (2021–2026)** | **45th (2026):** **Ancient Buddhist Site of Sarnath** (UP) · **44th (2025):** **Maratha Military Landscapes** (12 forts: 11 Maharashtra + Gingee Fort, Tamil Nadu) · **43rd (2024):** **Moidams of Ahom Dynasty** (Assam) · **42nd (2023):** **Sacred Ensembles of the Hoysalas** (Belur, Halebidu, Somanathapura — Karnataka) · **41st (2023):** **Santiniketan** (WB — Rabindranath Tagore) · **40th (2021):** **Dholavira** (Gujarat) · **39th (2021):** **Kakatiya Rudreshwara / Ramappa Temple** (Telangana) | **Highest-probability current GK questions!** |
| **Classic Cultural Icons** | **First 4 (1983):** Ajanta Caves, Ellora Caves, Agra Fort, Taj Mahal · Sun Temple Konark (Odisha), Mahabalipuram & Great Living Chola Temples (TN), Khajuraho & Sanchi Stupa (MP), Hampi (Karnataka), Fatehpur Sikri (UP), Qutb Minar, Humayun's Tomb & Red Fort (Delhi), Nalanda Mahavihara (Bihar), Jaipur City & Hill Forts (Rajasthan), Mountain Railways (Darjeeling, Nilgiri, Kalka–Shimla), Rani-ki-Vav & Ahmedabad (Gujarat). | Remember **1983** = first Indian inscriptions; **Maharashtra** has the highest number of sites of any state. |

**UNESCO Intangible Cultural Heritage of India (Selected):** Vedic Chanting, Ramlila, Kutiyattam, Ramman, Mudiyettu, Kalbelia, Chhau, Buddhist Chanting of Ladakh, Sankirtana, Yoga (2016), Nawrouz, **Kumbh Mela (2017)**, **Durga Puja in Kolkata (2021)**, **Garba of Gujarat (2023)**.

#### 2. Languages of India: Eighth Schedule (22) & Classical Languages (11)
- **Official Language:** Article 343 declares **Hindi in Devanagari script** the official language of the Union (with English continuing for official purposes); **India does NOT have a constitutionally designated "National Language"**!
- **Eighth Schedule — 22 Scheduled Languages:** Originally 14 languages in 1950; 8 added via three amendments:
  - **21st Amendment (1967):** **Sindhi** (15th)
  - **71st Amendment (1992):** **Konkani, Manipuri, Nepali** (16th–18th — mnemonic: *KaMaN*)
  - **92nd Amendment (2003):** **Bodo, Dogri, Maithili, Santhali** (19th–22nd — mnemonic: *BDMS*)
  - *Note:* **English** and **Rajasthani** are **NOT** in the Eighth Schedule!
- **11 Classical Languages of India (शास्त्रीय भाषाएँ):**
  - **Original 6:** **Tamil** (first — 2004), **Sanskrit** (2005), **Kannada** (2008), **Telugu** (2008), **Malayalam** (2013), **Odia** (2014).
  - **5 Newly Added (October 2024):** **Marathi, Pali, Prakrit, Assamese, Bengali** — bringing the total to **11 Classical Languages**!
- **Four Major Language Families in India:** **Indo-Aryan** (~78%: Hindi, Bengali, Marathi, Gujarati, Punjabi, Assamese, Odia, Urdu), **Dravidian** (~20%: Tamil, Telugu, Kannada, Malayalam), **Austroasiatic** (Santhali, Munda, Khasi), and **Tibeto-Burman** (Manipuri/Meitei, Bodo, Naga & Himalayan languages).

#### 3. Religions, Indian Philosophies & South Asian Neighbours
- **Major Religions Practised in India:** **Hinduism** (Vedas, Upanishads, Bhagavad Gita; 6 Orthodox schools — *Nyaya, Vaisheshika, Samkhya, Yoga, Mimamsa, Vedanta*), **Islam** (Quran, Five Pillars; Sunni & Shia), **Christianity** (Bible; reached Kerala in 1st century CE via St. Thomas), **Sikhism** (Guru Granth Sahib; 5 Ks), **Buddhism** (Tripitaka), **Jainism** (Agamas), **Zoroastrianism / Parsis** (Zend Avesta, fire temples, Navroz), and **Judaism**.

| Neighbouring Country | Capital | Official / Main Language(s) | Predominant Religious Tradition(s) |
|---|---|---|---|
| **Nepal** | Kathmandu | Nepali | Hinduism (majority), Buddhism (Lumbini — Buddha's birthplace) |
| **Bhutan** | Thimphu | **Dzongkha** | Vajrayana **Buddhism** (Gross National Happiness philosophy) |
| **Bangladesh** | Dhaka | **Bengali** (>98%) | Islam (majority), Hinduism, Buddhism, Christianity |
| **Sri Lanka** | Sri Jayawardenepura Kotte / Colombo | **Sinhala & Tamil** | Theravada **Buddhism** (majority), Hinduism, Islam, Christianity |
| **Pakistan** | Islamabad | Urdu (national), English, Punjabi, Sindhi, Pashto | Islam |
| **Maldives** | Malé | **Dhivehi** | Islam |
| **Myanmar** | Naypyidaw | Burmese | Theravada **Buddhism** |
| **Afghanistan** | Kabul | **Pashto & Dari** | Islam |
""",
    },

    # =========================================================================
    # 8. MOUNTAINS, PASSES, PLATEAUS, PLAINS, DESERTS & ISLANDS
    # =========================================================================
    "P01.T02.S03A": {
        "id": "P01.T02.S03A",
        "title": "Mountains, Passes, Plateaus, Plains, Deserts, International Borders & Islands of India",
        "hindi": "भारत के पर्वत, दर्रे, पठार, मैदान, मरुस्थल, अंतर्राष्ट्रीय सीमाएँ एवं द्वीप समूह",
        "visual": True,
        "searchTerms": [
            "Himalayas ranges peaks Kanchenjunga Nanda Devi Anamudi Guru Shikhar",
            "mountain passes Zoji La Nathu La Shipki La Rohtang Palghat",
            "Bhabar Tarai Bhangar Khadar Northern Plains",
            "Western Ghats Eastern Ghats Deccan Chota Nagpur Thar Desert",
            "India borders Bangladesh China Pakistan Radcliffe McMahon Durand",
            "भारत पर्वत दर्रे मैदान पठार सीमाएँ",
        ],
        "markdown": r"""
#### 1. India's Location, Extremes & International Borders
- **Standard Meridian (IST):** **82°30′ E** (passes near **Mirzapur, UP**; **UTC + 5:30**).
- **Tropic of Cancer (23°30′ N):** Passes through **8 Indian states** — **Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura, Mizoram** *(Mnemonic: "G-R-M-C-J-W-T-M")*.
- **Extreme Points:** Northernmost = **Indira Col** (Ladakh); Southernmost mainland = **Kanyakumari** (TN); Southernmost overall = **Indira Point** (Great Nicobar); Westernmost = **Guhar Moti** (Gujarat); Easternmost = **Kibithu** (Arunachal Pradesh).
- **7 Land Neighbours (Descending Border Length):** **Bangladesh** (longest: **4,096 km**) → **China** (3,488 km) → **Pakistan** (3,323 km) → **Nepal** (1,751 km) → **Myanmar** (1,643 km) → **Bhutan** (699 km) → **Afghanistan** (shortest: **106 km**). *(Mnemonic: **"BaChPaN MBA"** — **Ba**ngladesh, **Ch**ina, **Pa**kistan, **N**epal, **M**yanmar, **B**hutan, **A**fghanistan!)*
- **Key Boundary Lines & Channels:** **Radcliffe Line** (India–Pakistan & India–Bangladesh), **McMahon Line** (India–China, Arunachal), **Durand Line** (Pakistan–Afghanistan / NW boundary), **Palk Strait & Gulf of Mannar** (India–Sri Lanka), **10° Channel** (Andaman vs Nicobar), **9° Channel** (Minicoy vs Lakshadweep), **8° Channel** (Minicoy vs Maldives).

#### 2. Mountain Ranges, Highest Peaks & Strategic Passes (पर्वत एवं दर्रे)
- **Four Longitudinal Divisions of the Himalayas:**
  1. **Trans-Himalayas:** Karakoram (houses **K2 / Godwin-Austen**, 8,611 m & **Siachen Glacier**), Ladakh, Zaskar.
  2. **Greater Himalayas (Himadri):** Continuous snow-bound peaks — **Mount Everest** (8,848.86 m, Nepal–Tibet), **Kanchenjunga** (8,586 m, Sikkim–Nepal — highest peak in India under Indian administration), **Nanda Devi** (7,816 m, Uttarakhand — highest peak wholly inside India!).
  3. **Lesser Himalayas (Himachal):** Pir Panjal, Dhauladhar; famous hill stations (Shimla, Mussoorie, Nainital, Darjeeling) & valleys (Kashmir, Kullu, Kangra).
  4. **Outer Himalayas (Shiwaliks):** Youngest foothills; flat longitudinal valleys called **Duns** (Dehradun, Kotli Dun).
  5. **Purvanchal (Northeast Hills):** Patkai Bum, Naga Hills, Mizo/Lushai Hills; **Garo, Khasi, Jaintia** hills of Meghalaya belong geologically to the **Peninsular Plateau**, not the Himalayas!

| Range / Region | Highest Peak | Exam Highlights |
|---|---|---|
| **Aravalli Range** (Rajasthan–Delhi) | **Guru Shikhar** (Mt. Abu, 1,722 m) | **Oldest fold mountain range** in India (now residual hills). |
| **Satpura Range** (MP–Maharashtra) | **Dhupgarh** (1,350 m, Panchmarhi) | Block mountain flanked by Narmada (north) and Tapi (south) rift valleys. |
| **Western Ghats (Sahyadri)** | **Anamudi** (2,695 m, Kerala) | Highest peak of Peninsular India; UNESCO biodiversity hotspot; continuous wall. |
| **Nilgiri Hills** (Tri-junction TN–KL–KA) | **Doddabetta** (2,637 m) | **Meeting point** of Western Ghats and Eastern Ghats! |
| **Eastern Ghats** | **Jindhagada / Mahendragiri** | Discontinuous hills cut by Mahanadi, Godavari, Krishna & Kaveri. |

| Major Mountain Pass (दर्रा) | Location | Connects |
|---|---|---|
| **Zoji La** | Ladakh | Srinagar ↔ Leh |
| **Banihal Pass** (Jawahar Tunnel) | Jammu & Kashmir | Jammu ↔ Srinagar |
| **Rohtang Pass** (Atal Tunnel) | Himachal Pradesh | Kullu / Manali ↔ Lahaul–Spiti |
| **Shipki La** | Himachal Pradesh | India ↔ Tibet (**Sutlej River** enters India here!) |
| **Lipulekh & Mana Pass** | Uttarakhand | India ↔ Tibet (Kailash–Mansarovar route) |
| **Nathu La & Jelep La** | **Sikkim** | Sikkim ↔ Chumbi Valley (Tibet) |
| **Bomdi La & Diphu Pass** | Arunachal Pradesh | NE India ↔ Tibet / Myanmar tri-junction |
| **Thal Ghat / Bhor Ghat / Palghat** | Western Ghats | Mumbai–Nashik / Mumbai–Pune / Kerala–Tamil Nadu (Coimbatore–Palakkad) |

#### 3. Northern Great Plains, Plateaus, Deserts & Islands
- **Northern Great Plains (उत्तर भारत का विशाल मैदान):** Formed by alluvium of Indus, Ganga & Brahmaputra; divided north-to-south into four belts:
  - **Bhabar (भाबर):** Porous pebble/boulder belt at Shiwalik foothills where streams **disappear underground** (poor for farming).
  - **Tarai (तराई):** Marshy, damp belt south of Bhabar where streams **re-emerge**; now fertile for sugarcane, rice & wheat.
  - **Bhangar (बांगर):** Older, slightly elevated alluvium with calcareous nodules (*Kankar*).
  - **Khadar (खादर):** Younger floodplain alluvium **renewed every flood** — the **most fertile agricultural belt**!
- **Key Plateaus:** **Deccan Plateau** (basaltic lava → fertile **Black / Regur cotton soil**), **Malwa Plateau** (MP), **Chota Nagpur Plateau** (Jharkhand — *"Ruhr of India"* richest in coal & iron ore).
- **Coastal Plains:** **West Coast** (narrow, submerged, estuaries & backwaters/*Kayals*): Gujarat → **Konkan** (MH–Goa) → **Kanara** (KA) → **Malabar** (KL). **East Coast** (broader, emergent, fertile rice deltas): **Northern Circars** (Odisha–AP) → **Coromandel Coast** (TN).
- **Thar Desert & Islands:** Thar lies west of Aravallis (<150 mm rainfall, crescent *Barchan* dunes, inland Luni river). **Andaman & Nicobar** (572 volcanic/tectonic islands in Bay of Bengal; **Barren Island** is India's **only active volcano**); **Lakshadweep** (36 **coral atoll** islands in Arabian Sea, capital Kavaratti).
""",
    },

    # =========================================================================
    # 9. RIVERS, DRAINAGE SYSTEMS, DAMS, WATERFALLS & LAKES
    # =========================================================================
    "P01.T02.S03B": {
        "id": "P01.T02.S03B",
        "title": "Rivers, Drainage Systems, Major Dams, Multipurpose Projects, Lakes & Waterfalls",
        "hindi": "भारत की नदियाँ, अपवाह तंत्र, प्रमुख बाँध, बहुउद्देशीय परियोजनाएँ, झीलें एवं जलप्रपात",
        "visual": True,
        "searchTerms": [
            "Indian rivers Ganga Indus Brahmaputra Godavari Krishna Kaveri Narmada Tapi",
            "tributaries origin mouth",
            "major dams India Tehri Hirakud Bhakra Nangal Sardar Sarovar Nagarjuna Sagar",
            "lakes India Wular Chilika Loktak Sambhar Pulicat Vembanad",
            "भारत की नदियाँ बाँध झीलें जलप्रपात",
        ],
        "markdown": r"""
Indian drainage divides cleanly into **perennial Himalayan rivers** (snow + rain fed, form broad floodplains & deltas) and **seasonal Peninsular rivers** (rain-fed: east-flowing rivers form deltas in the Bay of Bengal; west-flowing Narmada & Tapi flow through rift valleys and form **estuaries** in the Arabian Sea).

#### 1. Master Reference Table of Major Indian Rivers (प्रमुख नदियाँ)

| River | Origin (उद्गम) | Major Tributaries | Flows Into & Key Exam Facts |
|---|---|---|---|
| **Indus (सिंधु)** | Bokhar Chu glacier (near Mansarovar, Tibet) | **Panjnad:** Jhelum, Chenab (largest tributary), Ravi, Beas (wholly in India!), Sutlej | Arabian Sea. **Indus Waters Treaty (1960):** India gets eastern rivers (*Ravi, Beas, Sutlej*); Pakistan gets western (*Indus, Jhelum, Chenab*). |
| **Ganga (गंगा)** | **Gangotri** (Bhagirathi) meets **Alaknanda** at **Devprayag** | **Left:** Ramganga, Gomti, Ghaghara, Gandak, **Kosi ("Sorrow of Bihar")** · **Right:** **Yamuna** (longest tributary — Chambal, Betwa, Ken), **Son**, **Damodar** (via Hooghly) | Bay of Bengal (**Sundarbans** — world's largest delta). Longest river in India (**2,525 km**); called **Padma** in Bangladesh. |
| **Brahmaputra** | Chemayungdung / Angsi glacier (Tibet) | Subansiri, Kameng, Manas, Teesta, Lohit, Dibang | Bay of Bengal. Called **Tsangpo** (Tibet), **Dihang/Siang** (Arunachal), **Jamuna** (Bangladesh). Forms **Majuli** (Assam) — world's largest inhabited river island! |
| **Mahanadi** | Sihawa hills (Chhattisgarh) | Seonath, Jonk, Tel | Bay of Bengal (Odisha delta); **Hirakud Dam** (longest dam in India). |
| **Godavari** | **Trimbakeshwar** (Nashik, Maharashtra) | Penganga, Wainganga, Wardha, Pranhita, Indravati, Sabari | Bay of Bengal. **Longest Peninsular river (1,465 km)**; called ***"Dakshin Ganga" (Vriddha Ganga)***. |
| **Krishna** | **Mahabaleshwar** (Maharashtra) | Koyna, Bhima, **Tungabhadra**, Musi (Hyderabad) | Bay of Bengal; **Nagarjuna Sagar & Almatti Dams**. |
| **Kaveri (Cauvery)** | **Brahmagiri Hills** (Kodagu, Karnataka) | Kabini, Bhavani, Hemavati, Amaravati | Bay of Bengal. Receives BOTH SW & NE monsoon rain, making it nearly perennial! |
| **Narmada** *(West-flowing)* | **Amarkantak Plateau** (MP) | Tawa, Hiran | Arabian Sea (**estuary**, Gulf of Khambhat). Flows west in a **rift valley** between Vindhya & Satpura; **Dhuandhar Falls** & **Sardar Sarovar Dam**. |
| **Tapi (Tapti)** *(West-flowing)* | Multai (Betul, MP) | Purna, Girna | Arabian Sea (estuary near Surat); parallel rift valley south of Satpura. |
| **Mahi** *(West-flowing)* | Vindhyas (MP) | Som, Anas | Arabian Sea — **the ONLY river in India that crosses the Tropic of Cancer TWICE!** |
| **Luni** *(Inland drainage)* | Aravallis (Pushkar, Rajasthan) | Jawai, Sukri | Disappears in the marshy **Rann of Kutch** — never reaches the sea! |

**Exam trap:** **Godavari** is *"Dakshin Ganga"* (by length & basin size), whereas **Kaveri** is often termed *"Ganga of the South"* (for sacredness). **Beas** is the only Indus tributary that both rises and ends completely within India (joins Sutlej at Harike in Punjab).

#### 2. Major Dams & Multipurpose River Valley Projects (प्रमुख बाँध एवं परियोजनाएँ)

| Dam / Project | River | State(s) | Signature Exam Superlative |
|---|---|---|---|
| **Tehri Dam** | **Bhagirathi** | Uttarakhand | **Highest dam in India** (~260.5 m). |
| **Hirakud Dam** | **Mahanadi** | Odisha | **Longest earthen dam in India** (~25.8 km total). |
| **Bhakra Nangal** | **Sutlej** | Himachal Pradesh / Punjab | Highest gravity dam; reservoir is **Gobind Sagar**; feeds Punjab–Haryana–Rajasthan. |
| **Sardar Sarovar** | **Narmada** | Gujarat (benefits GJ, MP, MH, RJ) | Lifeline of dry Saurashtra/Kutch; **Statue of Unity** nearby. |
| **Nagarjuna Sagar** | **Krishna** | Telangana & Andhra Pradesh | World's largest masonry dam. |
| **Mettur Dam** | **Kaveri** | Tamil Nadu | Major Cauvery delta irrigation regulator. |
| **Idukki Dam** | **Periyar** | Kerala | Double-curvature arch dam. |
| **Damodar Valley Corp. (DVC)** | **Damodar** | Jharkhand & West Bengal | **India's first multipurpose project (1948)**, modelled on USA's Tennessee Valley Authority (TVA). |
| **Farakka Barrage** | **Ganga** | West Bengal | Diverts water to Hooghly to keep Kolkata port navigable. |
| **Salal / Baglihar / Dulhasti** | **Chenab** | Jammu & Kashmir | Run-of-the-river hydroelectric projects. |

#### 3. Iconic Lakes & Waterfalls of India (झीलें एवं जलप्रपात)
- **Wular Lake (J&K):** **Largest freshwater lake** in India (tectonic, fed by Jhelum).
- **Chilika Lake (Odisha):** **Largest brackish-water lagoon** in India (and India's first Ramsar site, 1981!).
- **Sambhar Lake (Rajasthan):** **Largest inland saltwater lake** in India.
- **Loktak Lake (Manipur):** Largest freshwater lake in Northeast India; famous for floating vegetation (*Phumdis*) and **Keibul Lamjao** — the world's **only floating National Park** (home of the Sangai deer!).
- **Vembanad Lake (Kerala):** **Longest lake in India** (backwater lagoon, hosts Nehru Trophy Boat Race).
- **Pulicat Lake (AP–TN border):** Second largest brackish lagoon (Sriharikota ISRO launch island sits on its barrier!).
- **Lonar Lake (Maharashtra):** Unique **meteorite impact crater** saline lake in Deccan basalt.
- **Major Waterfalls:** **Kunchikal Falls** (Varahi river, Karnataka — highest tiered waterfall in India), **Jog / Gersoppa Falls** (Sharavathi river, Karnataka), **Dudhsagar** (Mandovi, Goa), **Shivasamudram** (Kaveri, Karnataka), **Dhuandhar** (Narmada, Jabalpur MP), **Hundru** (Subarnarekha, Jharkhand).
""",
    },

    # =========================================================================
    # 10. CLIMATE, MONSOON, VEGETATION, MAJOR CROPS & IRRIGATION GEOGRAPHY
    # =========================================================================
    "P01.T02.S03C": {
        "id": "P01.T02.S03C",
        "title": "Indian Climate, Monsoon, Vegetation, Major Crops & Irrigation Geography",
        "hindi": "भारतीय जलवायु, मानसून, वनस्पति, प्रमुख फसलें एवं सिंचाई भूगोल",
        "visual": True,
        "searchTerms": [
            "Indian climate monsoon southwest northeast western disturbances",
            "El Nino La Nina Loo Mango showers Kal Baisakhi",
            "natural vegetation forests national parks India",
            "major crops geography Kharif Rabi Zaid rice wheat cotton sugarcane tea coffee",
            "irrigation geography canals tubewells tanks Indira Gandhi Canal",
            "भारत जलवायु मानसून प्रमुख फसलें सिंचाई भूगोल",
        ],
        "markdown": r"""
This leaf bridges **General Knowledge Geography (`P01`)** directly with **Indian Agriculture (`P04` & Paper-II)**—covering **Climate & Monsoon**, **Natural Vegetation**, **Geographic Crop Belts**, and **Irrigation Geography of India**.

#### 1. Indian Climate, Monsoon & Local Winds (जलवायु एवं मानसून)
India has a **Tropical Monsoon Climate**. The India Meteorological Department (IMD) divides the year into four seasons: **Winter (Jan–Feb)**, **Pre-Monsoon / Summer (Mar–May)**, **Southwest Monsoon (Jun–Sep — ~75% of India's annual rainfall!)**, and **Post-Monsoon / Retreating Monsoon (Oct–Dec)**.

- **Southwest Monsoon (June–Sept):** Onset hits **Kerala coast around 1 June** and splits into two branches:
  1. **Arabian Sea Branch:** Strikes the Western Ghats causing heavy orographic rain on the windward coast (Konkan–Malabar) and a **rain-shadow dry zone** over interior Deccan/Vidarbha/Rayalaseema. Runs parallel to the Aravallis, leaving Rajasthan dry!
  2. **Bay of Bengal Branch:** Sweeps into Northeast India (**Mawsynram & Cherrapunji**, Khasi Hills, Meghalaya — **wettest places on Earth!**) and turns west up the Ganga plains, decreasing in rainfall from east (Kolkata) to west (Delhi/Punjab).
- **Retreating / Northeast Monsoon (Oct–Dec):** Dry land winds pick up moisture over the Bay of Bengal and deliver **winter rainfall to Tamil Nadu (Coromandel coast)** and southern Andhra Pradesh.
- **Western Disturbances (पश्चिमी विक्षोभ):** Extratropical cyclones originating over the **Mediterranean Sea** bring **winter rain to Punjab, Haryana, UP, Rajasthan** and snow to the Himalayas—**critical for India's Rabi wheat crop!**
- **Global Drivers:** **El Niño** (unusual warming of eastern Pacific) generally **weakens** the Indian monsoon; **La Niña** (cooling) & **positive Indian Ocean Dipole (IOD)** generally **strengthen** it.
- **Pre-Monsoon Local Winds & Showers:**
  - **Loo (लू):** Hot, dry afternoon winds blowing across the Northern Plains in May–June.
  - **Mango Showers:** Pre-monsoon showers in Kerala & coastal Karnataka aiding early ripening of mangoes.
  - **Blossom Showers:** Help **coffee** flowers bloom in Karnataka/Kerala.
  - **Kal Baisakhi / Nor'westers:** Violent evening thunderstorms in West Bengal & Assam (called *Bardoli Chheerha* in Assam) useful for **tea, jute and summer rice**.

#### 2. Natural Vegetation & Iconic Protected Areas (प्राकृतिक वनस्पति)

| Forest Type | Rainfall Zone | Signature Trees & Regions |
|---|---|---|
| **Tropical Evergreen** | $>200\text{ cm}$ | Mahogany, Ebony, Rosewood, Rubber — Western Ghats, NE India, Andaman & Nicobar. |
| **Tropical Deciduous (Monsoon)** | $70text{–}200\text{ cm}$ | **Largest forest cover in India!** Moist: **Teak, Sal, Sandalwood, Bamboo**; Dry: Tendu, Palas, Khair. |
| **Tropical Thorn & Scrub** | $<70\text{ cm}$ | Babool, Kikar, Cactus, Date palm — Rajasthan, Gujarat, dry Deccan. |
| **Montane (Mountain)** | Altitude-zoned | Oak/Chestnut → Pine/Deodar/Spruce/Fir → Alpine meadows (*Bugyals*) in Himalayas. |
| **Mangrove / Littoral** | Tidal coasts & deltas | **Sundari trees** (*Heritiera fomes*) with breathing roots (*pneumatophores*) — **Sundarbans (WB)**, Bhitarkanika (Odisha), Pichavaram (TN). |

**Must-Know National Parks & Wildlife:** **Jim Corbett** (Uttarakhand — India's 1st National Park, 1936), **Kaziranga** (Assam — one-horned rhino), **Gir** (Gujarat — only home of Asiatic Lion), **Sundarbans** (WB — Royal Bengal Tiger), **Keibul Lamjao** (Manipur — floating park, Sangai deer), **Dachigam** (J&K — Hangul/Kashmir stag), **Nilgiri** (TN–KL–KA — India's **first Biosphere Reserve**, 1986), **Silent Valley** (Kerala — Lion-tailed macaque).

#### 3. Major Crops & Agricultural Geography of India (प्रमुख फसलें एवं कृषि भूगोल)
- **Three Cropping Seasons:** **Kharif** (sown Jun–Jul, harvested Sep–Oct: *Rice, Maize, Jowar, Bajra, Tur, Cotton, Jute, Groundnut, Soybean*); **Rabi** (sown Oct–Dec, harvested Mar–Apr: *Wheat, Barley, Gram/Chickpea, Mustard, Pea, Linseed*); **Zaid** (short summer Mar–Jun: *Watermelon, Muskmelon, Cucumber, Moong, Fodder*).

| Crop | Season & Ideal Climate | Preferred Soil | Major Indian Producing Belts |
|---|---|---|---|
| **Rice (धान)** | Kharif (also Aus/Aman/Boro in East); hot & humid ($>25\ ^\circ\text{C}$, $>100\text{ cm}$ rain or assured irrigation) | Clayey / Alluvial loam (retains standing water) | West Bengal, Uttar Pradesh, Punjab, Telangana, Andhra Pradesh, Tamil Nadu, Odisha |
| **Wheat (गेहूँ)** | Rabi; cool growing season ($10text{–}15\ ^\circ\text{C}$), bright warm ripening ($21text{–}26\ ^\circ\text{C}$), $50text{–}75\text{ cm}$ | Well-drained fertile Alluvial loam | Uttar Pradesh, Madhya Pradesh, Punjab, Haryana, Rajasthan |
| **Millets (श्री अन्न)** | Kharif (rainfed/dryland hardy); Jowar, Bajra ($40text{–}50\text{ cm}$), Ragi | Sandy, red, shallow black soils | Rajasthan (Bajra), Maharashtra (Jowar), Karnataka (Ragi) |
| **Pulses (दलहन)** | Gram/Chickpea (Rabi), Tur/Arhar & Moong/Urad (Kharif); fix atmospheric N₂! | Light loamy to black soils | Madhya Pradesh, Maharashtra, Rajasthan, Uttar Pradesh, Karnataka |
| **Sugarcane (गन्ना)** | Annual (10–12 mo); hot & humid ($21text{–}27\ ^\circ\text{C}$, $75text{–}100\text{ cm}$) | Deep rich Alluvial & Black soils | Uttar Pradesh (largest area/output), Maharashtra (higher sucrose recovery in tropical climate!), Karnataka, TN |
| **Cotton (कपास)** | Kharif; high temp, light rain, **210 frost-free days** & bright sunshine at boll-burst | **Black (Regur) soil** & NW alluvial | Gujarat, Maharashtra, Telangana, Rajasthan, Punjab |
| **Jute (जूट — "Golden Fibre")** | Kharif; hot & humid floodplains ($>150\text{ cm}$) | Fresh Khadar alluvial deltas | **West Bengal** (dominant), Bihar, Assam |
| **Tea (चाय)** | Plantation; warm, frost-free, frequent well-distributed showers ($>150\text{ cm}$) | Deep, fertile, **well-drained acidic hill slopes** (stagnant water harms roots!) | **Assam** (Brahmaputra Valley), West Bengal (Darjeeling/Dooars), Tamil Nadu (Nilgiris), Kerala |
| **Coffee (कॉफी)** | Plantation; shade-grown tropical highlands (*Arabica* & *Robusta*) | Rich forest loam on Western Ghats slopes | **Karnataka** (dominant — Kodagu/Chikmagalur), Kerala, Tamil Nadu |
| **Rubber & Spices** | Hot equatorial humidity ($>200\text{ cm}$, $>25\ ^\circ\text{C}$) | Lateritic & forest loams | **Kerala** (rubber, black pepper, cardamom), Tripura (rubber), AP/Telangana (chilli, turmeric) |

#### 4. Irrigation Geography of India (भारत में सिंचाई का भूगोल)
Because India's monsoon is concentrated in just 4 months and varies regionally, **irrigation geography** is vital to both Geography and Agriculture questions:

| Mode of Irrigation | Share & Mechanism | Dominant Indian Regions & Geographic Reason |
|---|---|---|
| **Wells & Tubewells (कुएँ एवं नलकूप)** | **Largest source (~60%+ of net irrigated area)**; pumps groundwater directly on-demand. | **Uttar Pradesh, Punjab, Haryana, Bihar, Gujarat, Rajasthan** — flat Indo-Gangetic alluvial plains with soft strata & high aquifers (but faces severe **groundwater depletion** in Punjab/Haryana!). |
| **Canals (नहरें)** | **Second largest (~23–25%)**; gravity diversion from perennial rivers & barrages. | **Northern Plains (UP, Punjab, Haryana), Rajasthan, Coastal Deltas (AP, TN, Odisha)**. **Indira Gandhi Canal** (longest canal in India, ~650 km, takes off from **Harike Barrage** at Sutlej–Beas confluence) transformed Thar districts of NW Rajasthan! |
| **Tanks (तालाब)** | Traditional rainwater storage in natural/earthen depressions (~3–4%). | **Peninsular India — Tamil Nadu, Andhra Pradesh, Telangana, Karnataka, Odisha** — hard crystalline rocky terrain makes digging wells/canals difficult, while seasonal streams fill tanks. |
| **Micro-Irrigation (Drip & Sprinkler)** | Pressurized precision water delivery (saves 30–60% water; promoted under **PMKSY — Per Drop More Crop**). | **Rajasthan, Maharashtra, Gujarat, Andhra Pradesh, Karnataka, Tamil Nadu** — semi-arid/water-scarce belts & high-value orchards/sugarcane/cotton. |

**Exam trap:** **Wells & Tubewells** (NOT canals!) irrigate the largest share of India's net irrigated area. **Tank irrigation** is historically concentrated in **Peninsular South India** due to undulating hard-rock terrain. And **Western Disturbances** bring winter rain to **Northwest India** (Rabi wheat), while the **Retreating / Northeast Monsoon** brings winter rain to **Tamil Nadu**.
""",
    },
}


EXTRA_GK_REVISION_ROWS = [
    {
        "focus": "Everyday Physics & Chemistry",
        "recall": r"Pressure cooker raises BP; water densest at 4 °C; Mirage = TIR; Baking soda $\text{NaHCO}_3$; Washing soda $\text{Na}_2\text{CO}_3\cdot 10\text{H}_2\text{O}$; POP $\text{CaSO}_4\cdot\frac{1}{2}\text{H}_2\text{O}$; Brass = Cu+Zn, Bronze = Cu+Sn",
        "caution": "Sound cannot travel in vacuum; LPG smell comes from ethyl mercaptan, not butane; temporary hardness = bicarbonates (boiled off), permanent = chlorides/sulphates",
    },
    {
        "focus": "Human Body, Vitamins & Diseases",
        "recall": "Fat-soluble: A, D, E, K; Water-soluble: B-complex, C; Vit A=Night blindness, B₁=Beriberi, C=Scurvy, D=Rickets, K=Clotting; O− universal donor, AB+ universal recipient",
        "caution": "Antibiotics kill bacteria ONLY, never viruses; Dengue = Aedes mosquito (viral); Malaria = female Anopheles (protozoan Plasmodium)",
    },
    {
        "focus": "Ancient India",
        "recall": "IVC (2600–1900 BCE): Lothal dockyard, Dholavira water reservoirs; 4 Vedas; Buddha (Lumbini/Bodh Gaya/Sarnath/Kushinagar); Mauryas (Ashoka Kalinga 261 BCE); Saka Era 78 CE; Gupta Golden Age (Nalanda, Aryabhata, Kalidasa)",
        "caution": "Harappans did NOT know iron; Satyameva Jayate is from Mundaka Upanishad, not Rigveda",
    },
    {
        "focus": "Medieval India",
        "recall": "Delhi Sultanate (S-K-T-S-L, 1206–1526); Vijayanagara (Krishnadevaraya, Hampi); Bhakti/Sufi (Kabir, Nanak, Mirabai, Chishti); Mughals (B-H-A-J-S-A, Todar Mal Dahsala, Sher Shah Rupiya/GT Road); Shivaji (Raigad 1674, Ashtapradhan)",
        "caution": "Panipat I = 1526 (Babur vs Ibrahim Lodi), II = 1556 (Akbar vs Hemu), III = 1761 (Abdali vs Marathas)",
    },
    {
        "focus": "Modern India & Freedom Struggle",
        "recall": "Plassey 1757, Buxar 1764; Permanent (1793), Ryotwari (1820), Mahalwari (1822); 1857 Revolt; Brahmo (1828), Arya (1875), Satyashodhak (1873); INC 1885; Bengal Partition 1905; Champaran 1917; Non-Coop 1920; Dandi 1930; Quit India 1942",
        "caution": "Gandhi's 1st Satyagraha overall = South Africa; 1st in India = Champaran (1917, indigo)",
    },
    {
        "focus": "Festivals, Dances & Culture",
        "recall": "8 Classical Dances: Bharatanatyam (TN), Kathak (UP), Kathakali & Mohiniyattam (KL), Kuchipudi (AP), Odissi (OD), Manipuri (MN), Sattriya (AS); Kumbh 4 sites (P-H-U-N); Harvest: Pongal/TN, Onam/KL, Bihu/AS, Nuakhai/OD, Baisakhi/PB",
        "caution": "Kerala has TWO classical dances; Garba (2023) & Durga Puja (2021) are UNESCO Intangible Heritage",
    },
    {
        "focus": "UNESCO (45), Languages & Religions",
        "recall": "45 UNESCO sites (37 Cultural, 7 Natural, 1 Mixed=Khangchendzonga); Latest: Moidams (43rd, 2024), Maratha Military Landscapes (44th, 2025), Sarnath (45th, 2026); 8th Schedule = 22 languages; Classical Languages = 11 (2024 added Marathi, Pali, Prakrit, Assamese, Bengali)",
        "caution": "English is NOT in the 8th Schedule; India has Official Languages (Art 343), not a single constitutional National Language",
    },
    {
        "focus": "Mountains, Passes, Plains & Borders",
        "recall": "Borders (BaChPaN MBA): Bangladesh longest (4,096 km), Afghanistan shortest (106 km); Tropic of Cancer = 8 states; Peaks: K2, Kanchenjunga, Nanda Devi, Guru Shikhar (Aravalli), Anamudi (Western Ghats); Plains: Bhabar → Tarai → Bhangar → Khadar",
        "caution": "Nilgiris = meeting point of Western & Eastern Ghats; Garo-Khasi-Jaintia are Peninsular Plateau, not Himalayas; Barren Island = only active volcano",
    },
    {
        "focus": "Rivers, Dams & Lakes",
        "recall": "Ganga (2,525 km), Godavari (Dakshin Ganga, longest Peninsular); West-flowing rift rivers = Narmada & Tapi (estuaries); Mahi crosses Tropic of Cancer twice; Tehri (highest), Hirakud (longest); Wular (freshwater), Chilika (brackish), Loktak (floating NP)",
        "caution": "Beas is the only Indus tributary wholly inside India; Luni is inland drainage (never reaches sea)",
    },
    {
        "focus": "Climate, Crops & Irrigation Geography",
        "recall": "SW Monsoon (~75% rain, Jun–Sep); NE Monsoon = TN winter rain; Western Disturbances = NW India Rabi wheat rain; Wells & Tubewells = largest irrigation share (~60%+); Indira Gandhi Canal (Harike Barrage → Thar); Tanks = Peninsular South",
        "caution": "Do not swap Western Disturbances (NW India) with NE Monsoon (Tamil Nadu); Wells/Tubewells exceed Canals in net irrigated area",
    },
]


EXTRA_GK_MCQS: List[Dict[str, Any]] = [
    # Everyday Science (6)
    {
        "topic": "Everyday physics — pressure & boiling",
        "leafId": "P01.T01.S04",
        "stem": "Why does food cook faster inside a sealed pressure cooker than in an open vessel?",
        "options": [
            {"label": "A", "text": "Steam lowers the boiling point of water below 100 °C"},
            {"label": "B", "text": "Increased internal pressure raises the boiling point of water above 100 °C"},
            {"label": "C", "text": "Metal walls eliminate heat conduction"},
            {"label": "D", "text": "Water freezes faster under high pressure"},
        ],
        "answer": "B",
        "explanation": "Higher pressure inside the sealed cooker elevates water's boiling point above 100 °C, transferring heat to food much more rapidly.",
    },
    {
        "topic": "Everyday physics — anomalous expansion",
        "leafId": "P01.T01.S04",
        "stem": "At which temperature does pure water attain its maximum density?",
        "options": [
            {"label": "A", "text": "0 °C"},
            {"label": "B", "text": "4 °C"},
            {"label": "C", "text": "25 °C"},
            {"label": "D", "text": "100 °C"},
        ],
        "answer": "B",
        "explanation": "Water is densest at 4 °C; on cooling further to 0 °C and freezing into ice, it expands and becomes less dense, which is why ice floats and insulates aquatic life below.",
    },
    {
        "topic": "Everyday chemistry — household compounds",
        "leafId": "P01.T01.S04",
        "stem": "Which chemical compound is commonly known as Baking Soda and used in baking cakes as well as mild antacids?",
        "options": [
            {"label": "A", "text": "Sodium carbonate decahydrate (Na₂CO₃·10H₂O)"},
            {"label": "B", "text": "Calcium oxychloride (CaOCl₂)"},
            {"label": "C", "text": "Sodium hydrogencarbonate (NaHCO₃)"},
            {"label": "D", "text": "Calcium sulphate hemihydrate (CaSO₄·½H₂O)"},
        ],
        "answer": "C",
        "explanation": "Baking soda is sodium hydrogencarbonate (NaHCO₃). Washing soda is Na₂CO₃·10H₂O, bleaching powder is CaOCl₂, and Plaster of Paris is CaSO₄·½H₂O.",
    },
    {
        "topic": "Everyday chemistry — alloys",
        "leafId": "P01.T01.S04",
        "stem": "Brass (पीतल) and Bronze (काँसा) are both copper alloys. Which pairing correctly identifies their second principal metal?",
        "options": [
            {"label": "A", "text": "Brass: Copper + Tin; Bronze: Copper + Zinc"},
            {"label": "B", "text": "Brass: Copper + Zinc; Bronze: Copper + Tin"},
            {"label": "C", "text": "Brass: Copper + Lead; Bronze: Copper + Mercury"},
            {"label": "D", "text": "Brass: Copper + Nickel; Bronze: Copper + Iron"},
        ],
        "answer": "B",
        "explanation": "Brass is Copper + Zinc (Cu + Zn), whereas Bronze is Copper + Tin (Cu + Sn).",
    },
    {
        "topic": "Everyday biology — vitamins",
        "leafId": "P01.T01.S04",
        "stem": "Which pair lists ONLY fat-soluble vitamins?",
        "options": [
            {"label": "A", "text": "Vitamin B₁ and Vitamin C"},
            {"label": "B", "text": "Vitamin A and Vitamin K"},
            {"label": "C", "text": "Vitamin C and Vitamin D"},
            {"label": "D", "text": "Vitamin B₁₂ and Vitamin E"},
        ],
        "answer": "B",
        "explanation": "Vitamins A, D, E, and K are fat-soluble; B-complex vitamins and Vitamin C are water-soluble.",
    },
    {
        "topic": "Everyday biology — diseases & vectors",
        "leafId": "P01.T01.S04",
        "stem": "Which disease–causative agent–vector pairing is scientifically correct?",
        "options": [
            {"label": "A", "text": "Malaria — Bacterial — Aedes mosquito"},
            {"label": "B", "text": "Dengue — Viral — Aedes aegypti mosquito"},
            {"label": "C", "text": "Tuberculosis — Viral — Anopheles mosquito"},
            {"label": "D", "text": "Kala-azar — Fungal — Housefly"},
        ],
        "answer": "B",
        "explanation": "Dengue is a viral disease transmitted by day-biting Aedes aegypti mosquitoes; Malaria is caused by the protozoan Plasmodium via female Anopheles mosquitoes.",
    },
    # Ancient India (6)
    {
        "topic": "Ancient India — Indus Valley sites",
        "leafId": "P01.T02.S01A",
        "stem": "Which Harappan site in Gujarat is renowned for its tidal dockyard?",
        "options": [
            {"label": "A", "text": "Kalibangan"},
            {"label": "B", "text": "Harappa"},
            {"label": "C", "text": "Lothal"},
            {"label": "D", "text": "Rakhigarhi"},
        ],
        "answer": "C",
        "explanation": "Lothal (on the Bhogava river in Gujarat) preserves the earliest known Harappan tidal dockyard; Kalibangan is famous for a ploughed field and Dholavira for water reservoirs.",
    },
    {
        "topic": "Ancient India — Vedic texts",
        "leafId": "P01.T02.S01A",
        "stem": "India's national motto 'Satyameva Jayate' (Truth Alone Triumphs) is taken from which ancient text?",
        "options": [
            {"label": "A", "text": "Rigveda"},
            {"label": "B", "text": "Mundaka Upanishad"},
            {"label": "C", "text": "Arthashastra"},
            {"label": "D", "text": "Samaveda"},
        ],
        "answer": "B",
        "explanation": "'Satyameva Jayate' is inscribed beneath the National Emblem and originates from the Mundaka Upanishad.",
    },
    {
        "topic": "Ancient India — Buddhism",
        "leafId": "P01.T02.S01A",
        "stem": "Where did Gautama Buddha deliver his first sermon (Dharmachakra Pravartana)?",
        "options": [
            {"label": "A", "text": "Lumbini"},
            {"label": "B", "text": "Bodh Gaya"},
            {"label": "C", "text": "Sarnath"},
            {"label": "D", "text": "Kushinagar"},
        ],
        "answer": "C",
        "explanation": "Buddha was born at Lumbini, attained enlightenment at Bodh Gaya, gave his first sermon at Sarnath (near Varanasi — India's 45th UNESCO site, 2026), and attained Mahaparinirvana at Kushinagar.",
    },
    {
        "topic": "Ancient India — Mauryan & Kushana eras",
        "leafId": "P01.T02.S01A",
        "stem": "Who started the Saka Era in 78 CE, which serves as the basis of India's official national calendar?",
        "options": [
            {"label": "A", "text": "Ashoka"},
            {"label": "B", "text": "Chandragupta II"},
            {"label": "C", "text": "Kanishka"},
            {"label": "D", "text": "Harshavardhana"},
        ],
        "answer": "C",
        "explanation": "The Kushana ruler Kanishka initiated the Saka Era in 78 CE and patronized the Fourth Buddhist Council in Kashmir.",
    },
    {
        "topic": "Ancient India — Gupta & South India",
        "leafId": "P01.T02.S01A",
        "stem": "Which Imperial Chola ruler constructed the grand Brihadisvara Temple at Thanjavur?",
        "options": [
            {"label": "A", "text": "Rajaraja Chola I"},
            {"label": "B", "text": "Samudragupta"},
            {"label": "C", "text": "Pulakeshin II"},
            {"label": "D", "text": "Krishnadevaraya"},
        ],
        "answer": "A",
        "explanation": "Rajaraja Chola I built the iconic Dravida-style Brihadisvara Temple at Thanjavur (part of the Great Living Chola Temples UNESCO site).",
    },
    # Medieval India (6)
    {
        "topic": "Medieval India — Delhi Sultanate chronology",
        "leafId": "P01.T02.S01B",
        "stem": "Which is the correct chronological order of the five dynasties of the Delhi Sultanate (1206–1526)?",
        "options": [
            {"label": "A", "text": "Slave → Tughlaq → Khilji → Lodi → Sayyid"},
            {"label": "B", "text": "Slave → Khilji → Tughlaq → Sayyid → Lodi"},
            {"label": "C", "text": "Khilji → Slave → Sayyid → Tughlaq → Lodi"},
            {"label": "D", "text": "Slave → Khilji → Sayyid → Tughlaq → Lodi"},
        ],
        "answer": "B",
        "explanation": "Remember S-K-T-S-L: Slave (1206) → Khilji (1290) → Tughlaq (1320) → Sayyid (1414) → Lodi (1451–1526).",
    },
    {
        "topic": "Medieval India — Vijayanagara Empire",
        "leafId": "P01.T02.S01B",
        "stem": "The medieval ruins of Hampi on the Tungabhadra river represent the capital of which empire?",
        "options": [
            {"label": "A", "text": "Bahmani Sultanate"},
            {"label": "B", "text": "Vijayanagara Empire"},
            {"label": "C", "text": "Pallava Kingdom"},
            {"label": "D", "text": "Maratha Confederacy"},
        ],
        "answer": "B",
        "explanation": "Hampi was the magnificent capital of the Vijayanagara Empire (founded 1336 by Harihara & Bukka; peak under Krishnadevaraya).",
    },
    {
        "topic": "Medieval India — Mughal & Suri administration",
        "leafId": "P01.T02.S01B",
        "stem": "Who introduced the silver coin 'Rupiya' and built the Grand Trunk Road across northern India?",
        "options": [
            {"label": "A", "text": "Babur"},
            {"label": "B", "text": "Sher Shah Suri"},
            {"label": "C", "text": "Shah Jahan"},
            {"label": "D", "text": "Aurangzeb"},
        ],
        "answer": "B",
        "explanation": "Sher Shah Suri (1540–1545) standardized the silver Rupiya, reformed land revenue measurement, and constructed the Grand Trunk Road.",
    },
    {
        "topic": "Medieval India — Akbar's revenue reform",
        "leafId": "P01.T02.S01B",
        "stem": "Which minister of Akbar designed the Zabti / Dahsala land revenue system based on 10-year crop yield and price averages?",
        "options": [
            {"label": "A", "text": "Abul Fazl"},
            {"label": "B", "text": "Raja Todar Mal"},
            {"label": "C", "text": "Birbal"},
            {"label": "D", "text": "Tansen"},
        ],
        "answer": "B",
        "explanation": "Raja Todar Mal formulated the scientific Zabti/Dahsala revenue settlement under Akbar.",
    },
    {
        "topic": "Medieval India — Maratha & Sikh history",
        "leafId": "P01.T02.S01B",
        "stem": "In 1699 at Anandpur Sahib, which Sikh Guru founded the Khalsa?",
        "options": [
            {"label": "A", "text": "Guru Nanak Dev"},
            {"label": "B", "text": "Guru Arjan Dev"},
            {"label": "C", "text": "Guru Tegh Bahadur"},
            {"label": "D", "text": "Guru Gobind Singh"},
        ],
        "answer": "D",
        "explanation": "Guru Gobind Singh (the tenth Sikh Guru) established the Khalsa on Baisakhi in 1699.",
    },
    # Modern India (5)
    {
        "topic": "Modern India — British agrarian policy",
        "leafId": "P01.T02.S01C",
        "stem": "Under which British land revenue system was tax collected directly from individual cultivators (ryots) in Madras and Bombay Presidencies?",
        "options": [
            {"label": "A", "text": "Permanent Settlement (Zamindari)"},
            {"label": "B", "text": "Ryotwari System"},
            {"label": "C", "text": "Mahalwari System"},
            {"label": "D", "text": "Iqta System"},
        ],
        "answer": "B",
        "explanation": "Introduced by Thomas Munro & Alexander Read (1820), the Ryotwari system dealt directly with the cultivator, unlike Permanent Settlement (Zamindars) or Mahalwari (village community).",
    },
    {
        "topic": "Modern India — Social reformers",
        "leafId": "P01.T02.S01C",
        "stem": "Match the founder correctly with the 19th-century socio-religious reform organization:",
        "options": [
            {"label": "A", "text": "Satyashodhak Samaj — Jyotirao Phule"},
            {"label": "B", "text": "Arya Samaj — Raja Ram Mohan Roy"},
            {"label": "C", "text": "Brahmo Samaj — Swami Dayananda Saraswati"},
            {"label": "D", "text": "Ramakrishna Mission — Sir Syed Ahmad Khan"},
        ],
        "answer": "A",
        "explanation": "Jyotirao Phule founded Satyashodhak Samaj (1873). Brahmo Samaj was Raja Ram Mohan Roy (1828), Arya Samaj was Swami Dayananda Saraswati (1875), and Ramakrishna Mission was Swami Vivekananda (1897).",
    },
    {
        "topic": "Modern India — Gandhian Satyagraha",
        "leafId": "P01.T02.S01C",
        "stem": "Which was Mahatma Gandhi's FIRST Satyagraha movement on Indian soil (1917), supporting peasants forced to cultivate indigo?",
        "options": [
            {"label": "A", "text": "Kheda Satyagraha"},
            {"label": "B", "text": "Dandi March"},
            {"label": "C", "text": "Champaran Satyagraha"},
            {"label": "D", "text": "Quit India Movement"},
        ],
        "answer": "C",
        "explanation": "Champaran (Bihar, 1917) was Gandhi's first Satyagraha in India (against the tinkathia indigo system). Remember: his first Satyagraha overall was in South Africa.",
    },
    {
        "topic": "Modern India — Freedom timeline",
        "leafId": "P01.T02.S01C",
        "stem": "At which 1929 session did the Indian National Congress adopt the resolution of 'Purna Swaraj' (Complete Independence)?",
        "options": [
            {"label": "A", "text": "Surat Session"},
            {"label": "B", "text": "Lucknow Session"},
            {"label": "C", "text": "Lahore Session"},
            {"label": "D", "text": "Calcutta Session"},
        ],
        "answer": "C",
        "explanation": "Presided over by Jawaharlal Nehru in December 1929, the Lahore Session declared Purna Swaraj and fixed 26 January 1930 as Independence Day.",
    },
    # Culture: Festivals, Dances, UNESCO, Languages (7)
    {
        "topic": "Culture — Fairs & festivals",
        "leafId": "P01.T02.S02A",
        "stem": "Which state hosts the famous annual 'Hornbill Festival' (known as the Festival of Festivals) every December?",
        "options": [
            {"label": "A", "text": "Assam"},
            {"label": "B", "text": "Nagaland"},
            {"label": "C", "text": "Mizoram"},
            {"label": "D", "text": "Sikkim"},
        ],
        "answer": "B",
        "explanation": "The Hornbill Festival is held at Kisama Heritage Village in Nagaland (1–10 December). Mizoram hosts Chapchar Kut and Manipur hosts Sangai Festival.",
    },
    {
        "topic": "Culture — Harvest festivals",
        "leafId": "P01.T02.S02A",
        "stem": "Nuakhai, celebrating the welcoming of the new season's rice harvest, is primarily celebrated in which state?",
        "options": [
            {"label": "A", "text": "Western Odisha"},
            {"label": "B", "text": "Punjab"},
            {"label": "C", "text": "Kerala"},
            {"label": "D", "text": "Gujarat"},
        ],
        "answer": "A",
        "explanation": "Nuakhai ('new food') is a major agricultural harvest festival of Western Odisha.",
    },
    {
        "topic": "Culture — Classical dances",
        "leafId": "P01.T02.S02B",
        "stem": "Sattriya, introduced in the 15th century by saint Srimanta Sankardev, is the classical dance form of which state?",
        "options": [
            {"label": "A", "text": "Manipur"},
            {"label": "B", "text": "Odisha"},
            {"label": "C", "text": "Assam"},
            {"label": "D", "text": "Andhra Pradesh"},
        ],
        "answer": "C",
        "explanation": "Sattriya originated in Assam's Vaishnava monasteries (Sattras) and was recognized as India's 8th classical dance in 2000.",
    },
    {
        "topic": "Culture — Folk dances & paintings",
        "leafId": "P01.T02.S02B",
        "stem": "Which state–folk art pairing is INCORRECT?",
        "options": [
            {"label": "A", "text": "Yakshagana — Karnataka"},
            {"label": "B", "text": "Cheraw (Bamboo Dance) — Mizoram"},
            {"label": "C", "text": "Warli Painting — Maharashtra"},
            {"label": "D", "text": "Lavani — Rajasthan"},
        ],
        "answer": "D",
        "explanation": "Lavani is an iconic folk dance of Maharashtra (not Rajasthan; Rajasthan's signature folk dances are Ghoomar and Kalbelia).",
    },
    {
        "topic": "Culture — UNESCO World Heritage Sites",
        "leafId": "P01.T02.S02C",
        "stem": "Which is India's ONLY 'Mixed' (both Natural and Cultural) UNESCO World Heritage Site?",
        "options": [
            {"label": "A", "text": "Sundarbans National Park"},
            {"label": "B", "text": "Kaziranga National Park"},
            {"label": "C", "text": "Khangchendzonga National Park"},
            {"label": "D", "text": "Western Ghats"},
        ],
        "answer": "C",
        "explanation": "Khangchendzonga National Park (Sikkim, 2016) is India's sole Mixed World Heritage Site among 45 total sites (37 Cultural, 7 Natural, 1 Mixed as of 2026).",
    },
    {
        "topic": "Culture — Latest UNESCO inscriptions",
        "leafId": "P01.T02.S02C",
        "stem": "The 'Moidams — the Mound-Burial System of the Ahom Dynasty' (inscribed by UNESCO in 2024) is located in which state?",
        "options": [
            {"label": "A", "text": "Assam"},
            {"label": "B", "text": "Maharashtra"},
            {"label": "C", "text": "Uttar Pradesh"},
            {"label": "D", "text": "Karnataka"},
        ],
        "answer": "A",
        "explanation": "Charaideo Moidams of the Ahom Dynasty in Assam became India's 43rd UNESCO site (2024), followed by Maratha Military Landscapes (44th, 2025) and Ancient Buddhist Site of Sarnath (45th, 2026).",
    },
    {
        "topic": "Culture — Languages of India",
        "leafId": "P01.T02.S02C",
        "stem": "Following the October 2024 addition of Marathi, Pali, Prakrit, Assamese, and Bengali, how many officially recognized Classical Languages does India have?",
        "options": [
            {"label": "A", "text": "6"},
            {"label": "B", "text": "8"},
            {"label": "C", "text": "11"},
            {"label": "D", "text": "22"},
        ],
        "answer": "C",
        "explanation": "India now has 11 Classical Languages (original 6: Tamil, Sanskrit, Kannada, Telugu, Malayalam, Odia + 5 added in Oct 2024). Twenty-two is the number of Eighth Schedule languages.",
    },
    # Geography: Mountains, Passes, Rivers, Dams, Climate, Crops, Irrigation (9)
    {
        "topic": "Geography — International borders",
        "leafId": "P01.T02.S03A",
        "stem": "With which neighbouring country does India share its LONGEST international land border?",
        "options": [
            {"label": "A", "text": "China"},
            {"label": "B", "text": "Pakistan"},
            {"label": "C", "text": "Bangladesh"},
            {"label": "D", "text": "Nepal"},
        ],
        "answer": "C",
        "explanation": "Remember 'BaChPaN MBA': Bangladesh is longest (4,096 km), followed by China (3,488 km), Pakistan (3,323 km), and Afghanistan is shortest (106 km).",
    },
    {
        "topic": "Geography — Mountains & peaks",
        "leafId": "P01.T02.S03A",
        "stem": "Which is the highest peak of Peninsular India, located in the Western Ghats of Kerala?",
        "options": [
            {"label": "A", "text": "Guru Shikhar"},
            {"label": "B", "text": "Anamudi"},
            {"label": "C", "text": "Doddabetta"},
            {"label": "D", "text": "Dhupgarh"},
        ],
        "answer": "B",
        "explanation": "Anamudi (2,695 m, Kerala) is the highest peak of the Western Ghats and Peninsular India; Doddabetta (2,637 m) is the highest peak of the Nilgiris where Western and Eastern Ghats meet.",
    },
    {
        "topic": "Geography — Mountain passes",
        "leafId": "P01.T02.S03A",
        "stem": "Through which Himalayan mountain pass in Himachal Pradesh does the Sutlej River enter India from Tibet?",
        "options": [
            {"label": "A", "text": "Nathu La"},
            {"label": "B", "text": "Zoji La"},
            {"label": "C", "text": "Shipki La"},
            {"label": "D", "text": "Palghat"},
        ],
        "answer": "C",
        "explanation": "The Sutlej River cuts through Shipki La in Himachal Pradesh; Nathu La is in Sikkim, Zoji La connects Srinagar–Leh, and Palghat lies in the Western Ghats.",
    },
    {
        "topic": "Geography — Indian rivers",
        "leafId": "P01.T02.S03B",
        "stem": "Which river of India uniquely crosses the Tropic of Cancer TWICE?",
        "options": [
            {"label": "A", "text": "Narmada"},
            {"label": "B", "text": "Mahi"},
            {"label": "C", "text": "Luni"},
            {"label": "D", "text": "Godavari"},
        ],
        "answer": "B",
        "explanation": "The west-flowing Mahi River rises in MP, loops north into Rajasthan across the Tropic of Cancer, and flows back south into Gujarat across it a second time.",
    },
    {
        "topic": "Geography — Major dams & lakes",
        "leafId": "P01.T02.S03B",
        "stem": "Which pairing of Indian Dam/Lake and River/State is CORRECT?",
        "options": [
            {"label": "A", "text": "Tehri Dam (Highest) — Bhagirathi River, Uttarakhand"},
            {"label": "B", "text": "Hirakud Dam (Longest) — Krishna River, Tamil Nadu"},
            {"label": "C", "text": "Loktak Lake (Floating National Park) — Rajasthan"},
            {"label": "D", "text": "Chilika Lake (Largest freshwater lake) — Jammu & Kashmir"},
        ],
        "answer": "A",
        "explanation": "Tehri Dam on the Bhagirathi (Uttarakhand) is India's highest dam. Hirakud is on the Mahanadi (Odisha), Loktak is in Manipur, and Chilika (Odisha) is India's largest brackish lagoon (Wular in J&K is largest freshwater).",
    },
    {
        "topic": "Geography — Indian climate & monsoon",
        "leafId": "P01.T02.S03C",
        "stem": "Winter rainfall in Punjab, Haryana and western Uttar Pradesh—highly beneficial to the Rabi wheat crop—is caused primarily by:",
        "options": [
            {"label": "A", "text": "Southwest Monsoon Arabian Sea branch"},
            {"label": "B", "text": "Western Disturbances originating over the Mediterranean Sea"},
            {"label": "C", "text": "Retreating Northeast Monsoon over the Bay of Bengal"},
            {"label": "D", "text": "Local Loo winds"},
        ],
        "answer": "B",
        "explanation": "Western Disturbances bring winter rainfall to Northwest India (aiding Rabi wheat), whereas the Retreating / Northeast Monsoon brings winter rainfall to coastal Tamil Nadu.",
    },
    {
        "topic": "Geography — Crop geography",
        "leafId": "P01.T02.S03C",
        "stem": "Which crop requires deep, fertile, well-drained acidic hill slopes with frequent well-distributed rainfall (>150 cm) and cannot tolerate stagnant water at its roots?",
        "options": [
            {"label": "A", "text": "Lowland Paddy"},
            {"label": "B", "text": "Jute"},
            {"label": "C", "text": "Tea"},
            {"label": "D", "text": "Bajra"},
        ],
        "answer": "C",
        "explanation": "Tea thrives on well-drained acidic hill slopes of Assam, Darjeeling and the Nilgiris because stagnant water damages its roots.",
    },
    {
        "topic": "Geography — Irrigation geography",
        "leafId": "P01.T02.S03C",
        "stem": "Which source currently accounts for the LARGEST share of net irrigated area in India?",
        "options": [
            {"label": "A", "text": "Tanks"},
            {"label": "B", "text": "Canals"},
            {"label": "C", "text": "Wells and Tubewells"},
            {"label": "D", "text": "Sprinkler lagoons"},
        ],
        "answer": "C",
        "explanation": "Wells and tubewells irrigate over 60% of India's net irrigated area (dominant across the Indo-Gangetic alluvial plains), followed by canals (~23–25%) and tanks (concentrated in Peninsular South India).",
    },
    {
        "topic": "Geography — Indira Gandhi Canal",
        "leafId": "P01.T02.S03C",
        "stem": "The Indira Gandhi Canal, which brings irrigation water to the arid Thar region of northwestern Rajasthan, originates from which barrage?",
        "options": [
            {"label": "A", "text": "Farakka Barrage (Ganga)"},
            {"label": "B", "text": "Harike Barrage (Sutlej–Beas confluence, Punjab)"},
            {"label": "C", "text": "Mettur Dam (Kaveri)"},
            {"label": "D", "text": "Hirakud Dam (Mahanadi)"},
        ],
        "answer": "B",
        "explanation": "The Indira Gandhi Canal originates at Harike Barrage in Punjab at the confluence of the Sutlej and Beas rivers.",
    },
]

# Merge Part 2 (Polity, Economy, Static GK, States & UTs) + SSC-Lite & Deep Modules
EXTRA_GK_LEAVES.update(EXTRA_GK_LEAVES_PART2)
EXTRA_GK_LEAVES.update(SSC_P01_LEAVES)
EXTRA_GK_LEAVES.update(DEEP_P01_LEAVES)
EXTRA_GK_REVISION_ROWS.extend(EXTRA_GK_REVISION_PART2)
EXTRA_GK_REVISION_ROWS.extend(SSC_P01_REVISION_ROWS)
EXTRA_GK_REVISION_ROWS.extend(DEEP_PAPER1_REVISION_ROWS["P01"])
EXTRA_GK_MCQS.extend(EXTRA_GK_MCQS_PART2)
EXTRA_GK_MCQS.extend(SSC_P01_MCQS)
EXTRA_GK_MCQS.extend(DEEP_PAPER1_MCQS["P01"])

