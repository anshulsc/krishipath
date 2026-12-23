"""More book material for the short lessons of U09 (engineering) and P04 topics 3 to 5.

Each entry goes in before the lesson's one-liners; text after "%%" joins the one-liners.
"""

AFO_MORE = {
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

[[end]]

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
