"""
Exhaustive Textbook Expansion for General Agriculture (P04)
-----------------------------------------------------------
Modeled on Dr. Nem Raj Sunda (A Competitive Book of Agriculture) and
Arun Katyayan (Fundamentals of Agriculture, Vol. 1 & 2), written in warm,
simple, clear English for students preparing for ICAR T-3 / T-4 (2026) and
agricultural competitive examinations.

Exports:
  - AGRI_EXTRA_TOPIC
  - AGRI_EXTRA_LEAVES   (P04.A01 .. P04.A08)
  - AGRI_ELABORATIONS   (24 official P04 leaves)
  - AGRI_EXTRA_MCQS     (30 General Agriculture MCQs)
  - AGRI_REVISION_ROWS  (10 rapid-revision rows)
"""

from typing import Any, Dict, List

AGRI_EXTRA_TOPIC: Dict[str, Any] = {
    "id": "P04.T00",
    "letter": "A",
    "title": "Complete Foundations of General Agriculture",
    "leaf_order": [
        "P04.A01",
        "P04.A02",
        "P04.A03",
        "P04.A04",
        "P04.A05",
        "P04.A06",
        "P04.A07",
        "P04.A08",
    ],
}

AGRI_EXTRA_LEAVES: Dict[str, Dict[str, Any]] = {
    "P04.A01": {
        "id": "P04.A01",
        "title": "History of Indian Agriculture, Branches, Word Origins, Agricultural Revolutions and Research Institutes",
        "hindi": "भारतीय कृषि का इतिहास, शाखाएँ, शब्द-व्युत्पत्ति, कृषि क्रांतियाँ एवं अनुसंधान संस्थान",
        "visual": False,
        "searchTerms": [
            "history of Indian agriculture Pusa 1905 ICAR 16 July 1929 Royal Commission",
            "word origins etymology Latin Greek agronomy pomology pedology monsoon",
            "agricultural revolutions India Green White Blue Yellow Golden Silver Pink Red Round",
            "fathers of agricultural disciplines Swaminathan Borlaug Kurien Jethro Tull Dokuchaev",
            "15 agro-climatic zones Planning Commission 20 agro-ecological regions NBSS&LUP",
            "ICAR national institutes headquarters CGIAR international centres agricultural days",
            "भारतीय कृषि इतिहास शब्द व्युत्पत्ति कृषि क्रांतियाँ भाकृअनुप संस्थान",
        ],
        "markdown": r"""
Agriculture is far more than sowing seeds and harvesting grain. It is the living science, practical art, and daily livelihood that turns sunlight, water, soil, and human care into food, fibre, fuel, milk, and raw materials for society. When you begin studying **General Agriculture (सामान्य कृषि)** for ICAR examinations, the smartest place to start is its roots: where agricultural terms come from, how scientific farming grew in India, which revolutions transformed food security, and which research institutions guide farmers today.

#### 1. Word Origins in Agriculture (Latin, Greek and Arabic Roots)

Competitive exams frequently test the language root of common agricultural words. A simple memory tip helps right away: almost all words ending in **-culture** come from **Latin**, while most words ending in **-logy** or **-nomy** come from **Greek**. The one famous exception is **Pomology**, which blends a Latin word (*pomum*) with a Greek word (*logos*).

| Agricultural Term | Language | Root Words & Literal Meaning | Plain Meaning in Farming |
|---|---|---|---|
| **Agriculture (कृषि)** | Latin | *Ager* / *Agri* (soil) + *Cultura* (cultivation) | Cultivating soil to grow crops and rear animals |
| **Agronomy (सस्य विज्ञान)** | Greek | *Agros* (field) + *Nomos* (to manage) | Scientific management of field crops and soil |
| **Horticulture (उद्यान विज्ञान)** | Latin | *Hortus* (garden) + *Cultura* (cultivation) | Growing fruits, vegetables, flowers, and spices |
| **Pomology (फल विज्ञान)** | Latin + Greek | *Pomum* (fruit, Latin) + *Logos* (study, Greek) | Science and cultivation of fruit crops |
| **Olericulture (सब्जी विज्ञान)** | Latin | *Oleris* (pot-herb) + *Cultura* (cultivation) | Cultivation of vegetable crops |
| **Floriculture (पुष्प विज्ञान)** | Latin | *Floris* (flower) + *Cultura* (cultivation) | Cultivation of flowers and ornamental plants |
| **Pedology (मृदा उत्पत्ति विज्ञान)** | Greek | *Pedon* (soil/earth) + *Logos* (study) | Study of soil origin, formation, and classification |
| **Edaphology (मृदा उपयोग विज्ञान)** | Greek | *Edaphos* (ground) + *Logos* (study) | Study of soil in relation to plant growth |
| **Soil (मृदा)** | Latin | *Solum* (floor or ground) | Natural loose surface layer supporting plant roots |
| **Tillage (भूपरिष्करण)** | Anglo-Saxon | *Tilian* (to plough or prepare) | Mechanical manipulation of soil for seedbeds |
| **Extension (प्रसार)** | Latin | *Ex* (out) + *Tensio* (stretching) | Reaching out with education beyond campus walls |
| **Entomology (कीट विज्ञान)** | Greek | *Entomon* (insect/cut in parts) + *Logos* | Study of insects and crop pests |
| **Plant Pathology (पादप रोग विज्ञान)** | Greek | *Pathos* (suffering) + *Logos* | Study of plant diseases and their causes |
| **Nematology (सूत्रकृमि विज्ञान)** | Greek | *Nema* (thread) + *Logos* | Study of microscopic thread-like worms |
| **Meteorology (मौसम विज्ञान)** | Greek | *Meteoros* (high in the air) + *Logos* | Study of atmosphere and weather |
| **Monsoon (मानसून)** | Arabic | *Mausim* (season) | Seasonal wind reversal bringing rain |
| **Silviculture / Arboriculture** | Latin | *Silva* (forest) / *Arbor* (tree) | Managing forest trees / individual ornamental trees |
| **Credit / Market** | Latin | *Credo* (I trust) / *Marcatus* (trade) | Farm loans based on trust / place of trade |
| **Fungicide / Herbicide** | Latin | *Fungus* or *Herba* + *Caedo* (to kill) | Chemicals that kill fungi or weeds |

#### 2. Major Branches of Agriculture and Allied Sciences

Modern Indian agriculture works as a connected family of disciplines rather than a single subject:

- **Agronomy (सस्य विज्ञान)** focuses on field crops like rice, wheat, pulses, oilseeds, and sugarcane, along with tillage, sowing, irrigation, and weed management.
- **Soil Science (मृदा विज्ञान)** has two clear sides: **Pedology** studies how rocks weather into soils as natural bodies, while **Edaphology** studies how soil feeds crops.
- **Horticulture (उद्यान विज्ञान)** covers fruits (*Pomology*), vegetables (*Olericulture*), flowers (*Floriculture*), spices, plantation crops, and fruit preservation.
- **Plant Breeding & Genetics (पादप प्रजनन एवं आनुवंशिकी)** develops better crop varieties with higher yield, better quality, and stress resistance.
- **Plant Protection (फसल सुरक्षा)** unites **Entomology** (insects), **Plant Pathology** (fungi, bacteria, viruses), **Nematology** (nematodes), and **Weed Science**.
- **Allied Farming Enterprises** add regular income and nutrition: **Animal Husbandry** (dairy cattle, buffaloes, goats, sheep), **Poultry** (eggs and meat), **Pisciculture / Aquaculture** (fish farming), **Apiculture** (honeybees — *Apis*), **Sericulture** (silkworms), **Lac Culture** (lac insect *Kerria lacca*), **Vermiculture** (earthworm composting), and **Agroforestry** (combining trees with crops and livestock).

#### 3. Complete Historical Timeline of Indian Agriculture (1871 to 2026)

Understanding the timeline makes it easy to connect institutions, schemes, and revolutions in logical order:

| Year | Milestone Event in Indian Agriculture | Why It Matters for Exams |
|---|---|---|
| **1871** | **Department of Revenue, Agriculture and Commerce** created | First formal agricultural department under Lord Mayo |
| **1875** | **India Meteorological Department (IMD)** established | Started weather forecasting (HQ now New Delhi; agri-met at Pune) |
| **1880** | **Famine Commission** recommended separate Agri Departments | Led to provincial departments of agriculture across India |
| **1889** | **Imperial Bacteriological Laboratory** set up at Pune | Later shifted to Mukteswar (1893) and grew into **ICAR-IVRI**, Izatnagar |
| **1901–1905** | First six Agricultural Colleges opened | Poona, Kanpur, Sabour, Nagpur, Lyallpur, and Coimbatore |
| **1905** | **Agricultural Research Institute (ARI)** founded at **Pusa, Bihar** | Set up under Lord Curzon with donation from American philanthropist Henry Phipps; shifted to **New Delhi in 1936** after the 1934 Bihar earthquake (now **IARI**) |
| **1928** | **Royal Commission on Agriculture** submitted report | Headed by **Lord Linlithgow**; recommended creating a central research council |
| **16 July 1929** | **Imperial Council of Agricultural Research (ICAR)** established | Registered society; **16 July** is celebrated as **ICAR Foundation Day**; **Dr. B.P. Pal** became its first Indian Director General in 1965 |
| **1952** | **Community Development Programme (CDP)** launched (2 Oct) | First nationwide rural development and extension initiative |
| **1957** | **All India Coordinated Maize Improvement Project** | First All India Coordinated Research Project (**AICRP**) in India |
| **1960** | **First State Agricultural University (SAU)** opened at **Pantnagar** | GBPUAT, Pantnagar (Uttarakhand), modeled on the US Land-Grant system |
| **1963** | **National Seeds Corporation (NSC)** established | Organized certified seed production across India |
| **1965** | **Agricultural Prices Commission (now CACP)** & **FCI** set up | Started scientific Minimum Support Price (**MSP**) and public food buffer stocks |
| **1966–67** | **Green Revolution & High-Yielding Varieties Programme (HYVP)** | Semi-dwarf Mexican wheat (*Lerma Rojo*, *Sonora 64*) and rice (*TN-1*, *IR-8*) ended food shortages |
| **1970** | **Operation Flood (White Revolution)** launched | Led by **Dr. Verghese Kurien** and NDDB; made India the world's top milk producer |
| **1973** | **Agricultural Research Service (ARS)** & **ASRB** created | Professionalized agricultural scientist recruitment under ICAR |
| **1974** | **First Krishi Vigyan Kendra (KVK)** opened at **Puducherry** | Under TNAU, based on the **Mohan Singh Mehta Committee** report |
| **1979** | **Lab-to-Land Programme** & **NARP** launched | Marked ICAR Golden Jubilee; strengthened zonal research |
| **12 July 1982** | **NABARD** established (HQ Mumbai) | Recommended by **B. Sivaraman Committee** as apex agri-refinance bank |
| **1998** | **Kisan Credit Card (KCC)** introduced | Recommended by **R.V. Gupta Committee** for timely crop credit |
| **2004** | **National Commission on Farmers** chaired by Dr. M.S. Swaminathan | Recommended $C_2 + 50\%$ MSP and farmer-centred welfare |
| **2007** | **NFSM** & **RKVY** launched | Boosted rice, wheat, pulses, and state agricultural investment |
| **2015–2016** | **Soil Health Card (2015), PMKSY (2015), PMFBY (2016), e-NAM (2016)** | Modernized soil nutrition, micro-irrigation, crop insurance, and digital markets |
| **2019** | **PM-KISAN** direct income support launched | Provides ₹6,000 per year directly to eligible farmer families |
| **2023** | **International Year of Millets (*Shree Anna*)** | Global celebration proposed by India to promote nutri-cereals |
| **2024–2026** | **Bharat Ratna to Dr. M.S. Swaminathan (2024)** & **Digital Agriculture Mission** | Launched **AgriStack** (Farmer IDs, Digital Crop Survey) and climate-resilient crop varieties |

#### 4. Agricultural Revolutions in India

| Revolution | Product / Sector | Key Pioneer / Leader |
|---|---|---|
| **Green Revolution (हरित क्रांति)** | Food grains (especially wheat & rice) | **Dr. M.S. Swaminathan** (India); **Dr. Norman E. Borlaug** (World; term coined by **William Gaud**) |
| **White Revolution / Operation Flood** | Milk and dairy products | **Dr. Verghese Kurien** (NDDB, Anand) |
| **Blue Revolution (नीली क्रांति)** | Fish and aquaculture | **Dr. Hiralal Chaudhuri** & **Dr. Arun Krishnan** |
| **Yellow Revolution (पीली क्रांति)** | Oilseeds (mustard, sunflower, soybean) | **Sam Pitroda** (Technology Mission on Oilseeds, 1986) |
| **Golden Revolution (स्वर्ण क्रांति)** | Horticulture (fruits) & honey | **Nirpakh Tutej** / **Dr. K.L. Chadha** |
| **Golden Fibre Revolution** | Jute production | Eastern India jute programme |
| **Silver Revolution (रजत क्रांति)** | Egg and poultry production | **Indira Gandhi** (policy push) |
| **Silver Fibre Revolution** | Cotton production | Hybrid & *Bt* cotton expansion |
| **Pink Revolution (गुलाबी क्रांति)** | Onion, prawns, and pharmaceuticals | **Durgesh Patel** |
| **Red Revolution (लाल क्रांति)** | Meat and tomato production | **Vishal Tewari** |
| **Round Revolution (गोल क्रांति)** | Potato production | CPRI Shimla seed-plot revolution |
| **Grey Revolution (धूसर क्रांति)** | Fertilizer production and use | Green Revolution input expansion |
| **Brown Revolution (भूरी क्रांति)** | Leather, cocoa, and non-conventional energy | **Hiralal Chaudhari** |
| **Black Revolution (काली क्रांति)** | Petroleum and biofuel / ethanol blending | Energy diversification |
| **Evergreen Revolution (सदाबहार क्रांति)** | Sustainable productivity without ecological damage | Term coined by **Dr. M.S. Swaminathan** |
| **Rainbow Revolution (इंद्रधनुष क्रांति)** | Holistic growth of all farm sectors together | National Agriculture Policy (2000) |

#### 5. Pioneers ("Fathers") of Agricultural Disciplines

| Title | Scientist | Major Contribution |
|---|---|---|
| **Father of Agronomy** | Pietro de' Crescenzi | Wrote the first systematic book on field crops (*Opus Ruralium Commodorum*) |
| **Father of Tillage & Seed Drill** | **Jethro Tull** | Invented horse-drawn seed drill; coined the word **weed** (*Horse-Hoeing Husbandry*) |
| **Father of Zero Tillage** | **Glubler B. Triplet** | Demonstrated sowing crops directly without ploughing |
| **Father of Soil Science / Pedology** | **V.V. Dokuchaev** | Explained soil as a natural body shaped by climate, organisms, relief, parent rock, and time |
| **Father of Agricultural Chemistry** | **Justus von Liebig** | Proposed the **Law of the Minimum** (scarcest nutrient limits yield) |
| **Father of Genetics / Modern Genetics** | **Gregor Johann Mendel** / **T.H. Morgan** | Laws of inheritance in garden pea / chromosomal theory in *Drosophila* |
| **Father of World Green Revolution** | **Dr. Norman E. Borlaug** | Semi-dwarf *Norin 10* wheat; won the **1970 Nobel Peace Prize** |
| **Father of Indian Green Revolution** | **Dr. M.S. Swaminathan** | Led HYV wheat/rice adoption; first **World Food Prize (1987)**; **Bharat Ratna (2024)** |
| **Father of Plant Pathology (World / India)** | **Anton de Bary** / **E.J. Butler** | Proved fungi cause late blight / pioneer of Indian mycology at Pusa |
| **Father of Cereal Rusts in India** | **Dr. K.C. Mehta** | Discovered how wheat rust survives summer in the hills and blows down to plains |
| **Father of Hybrid Rice** | **Yuan Longping** | Developed three-line CMS hybrid rice in China |
| **Father of Golden Rice** | **Ingo Potrykus** | Engineered beta-carotene (pro-Vitamin A) rice |
| **Father of Hybrid Cotton** | **Dr. C.T. Patel** | Developed **H-4** (1970), the world's first commercial hybrid cotton, at Surat |
| **Father of Organic Farming** | **Sir Albert Howard** | Developed the Indore aerobic composting method |
| **Father of Field Plot Technique** | **R.A. Fisher** | Founded modern agricultural statistics and randomized experimental design |
| **Father of Extension (World / India)** | **J.P. Leagans** / **Dr. K.N. Singh** | Formalized agricultural extension education and communication |

#### 6. Agro-Climatic Zones (15) vs Agro-Ecological Regions (20)

Students often mix up these two national classifications, so keep the agency and number firmly linked:

- **15 Agro-Climatic Zones (Planning Commission, 1989):** Divided India into 15 broad planning zones based on rainfall, temperature, topography, and cropping patterns — Western Himalayan, Eastern Himalayan, Lower/Middle/Upper/Trans-Gangetic Plains, Eastern/Central/Western/Southern Plateaus & Hills, East Coast, West Coast, Gujarat Plains & Hills, Western Dry (Rajasthan), and Islands. Separately, ICAR under **NARP** subdivided India into **127 agro-climatic sub-zones** for zonal research stations.
- **20 Agro-Ecological Regions (ICAR-NBSS&LUP, Nagpur):** Divided India into **20 AERs** (further split into **60 Agro-Ecological Sub-Regions**) by combining four sharper criteria: **physiography, soils, bioclimate, and Length of Growing Period (LGP)** — the number of days soil moisture supports active crop growth.

#### 7. Major ICAR National Institutes and International CGIAR Centres

ICAR has **4 Deemed Universities** (*IARI New Delhi, IVRI Izatnagar, NDRI Karnal, CIFE Mumbai*) along with specialized national institutes across India:

| Institute | Headquarters | Core Mandate |
|---|---|---|
| **ICAR-IARI** (Pusa Institute) | New Delhi | Premier crop research & postgraduate education |
| **ICAR-IVRI** (Veterinary) | Izatnagar, Bareilly (UP) | Animal health, vaccines, and livestock science |
| **ICAR-NDRI** (Dairy) | Karnal, Haryana | Dairy breeds, cloning, and milk processing |
| **ICAR-CIFE** (Fisheries Education) | Mumbai, Maharashtra | Fisheries science and aquaculture education |
| **ICAR-NRRI** (Rice) / **ICAR-IIRR** | Cuttack (Odisha) / Hyderabad | National Rice Research / Indian Institute of Rice Research |
| **ICAR-IIWBR** & **ICAR-CSSRI** | Karnal, Haryana | Wheat & Barley (**IIWBR**) / Soil Salinity (**CSSRI**) |
| **ICAR-IIPR** (Pulses) | Kanpur, Uttar Pradesh | Chickpea, pigeonpea, lentil, moong, and urd |
| **ICAR-IISR** & **ICAR-SBI** | Lucknow (UP) & Coimbatore (TN) | Sugarcane agronomy (Lucknow) / **Co-series cane breeding** (Coimbatore) |
| **ICAR-CPRI** (Potato) | Shimla, Himachal Pradesh | Potato breeding and virus-free Seed Plot Technique |
| **ICAR-CICR** & **ICAR-NBSS&LUP** | Nagpur, Maharashtra | Cotton Research (**CICR**) / Soil Survey & Land Use (**NBSS&LUP**) |
| **ICAR-CRIDA**, **NAARM** & **IIMR** | Hyderabad, Telangana | Dryland Agri (**CRIDA**), Research Mgmt (**NAARM**), Millets (**IIMR**) |
| **ICAR-IISS** & **ICAR-CIAE** | Bhopal, Madhya Pradesh | Soil Science (**IISS**) / Agricultural Engineering (**CIAE**) |
| **ICAR-IIHR** (Horticulture) | Bengaluru, Karnataka | Fruits, vegetables, flowers, and protected farming |
| **ICAR-CAZRI** (Arid Zone) | Jodhpur, Rajasthan | Desert farming and sand-dune stabilization |
| **ICAR-DWR** (Weed Research) | Jabalpur, Madhya Pradesh | Weed management and biological weed control |
| **ICAR-CIPHET** (Post-Harvest) | Ludhiana, Punjab | Grain storage, processing, and value addition |
| **ICAR-NBPGR** (Plant Genetic Resources) | New Delhi | National Gene Bank and germplasm conservation |
| **ICAR-IGFRI** (Grassland & Fodder) | Jhansi, Uttar Pradesh | Fodder crops and pasture management |
| **ICAR-IIVR** (Vegetable Research) | Varanasi, Uttar Pradesh | Vegetable breeding and production |
| **ICAR-CPCRI** & **IISR (Spices)** | Kasaragod & Kozhikode (Kerala) | Plantation crops (coconut/arecanut) & Spices (pepper/cardamom) |

**Major International Centres (CGIAR & UN):** **IRRI** (Rice — Los Baños, Philippines), **CIMMYT** (Maize & Wheat — Mexico), **ICRISAT** (Semi-Arid Tropics — Patancheru, Hyderabad, India), **ICARDA** (Dry Areas — Beirut/Rabat, formerly Aleppo), **IITA** (Tropical Agriculture — Ibadan, Nigeria), **CIAT** (Tropical Agriculture — Cali, Colombia), **CIP** (Potato — Lima, Peru), **IWMI** (Water Management — Colombo, Sri Lanka), **ILRI** (Livestock — Nairobi, Kenya), **FAO** (Food and Agriculture Organization — Rome, Italy, est. 16 Oct 1945), and **WMO** (World Meteorological Organization — Geneva, Switzerland).

#### 8. Important Agricultural Awards and Observance Days

- **Top Awards:** **World Food Prize** (instituted by Dr. Norman Borlaug; first winner **Dr. M.S. Swaminathan** in 1987), **Rafi Ahmed Kidwai Award** (ICAR's top award for agricultural scientists), **Borlaug Award** (for Indian scientists in agriculture), **Jagjivan Ram Abhinav Kisan Puraskar**, and **Plant Genome Saviour Award** (for farmers conserving landraces).
- **Important Days to Remember:** **22 March** (World Water Day), **23 March** (World Meteorological Day), **22 April** (Earth Day), **22 May** (International Biodiversity Day), **1 June** (World Milk Day), **5 June** (World Environment Day), **16 July** (**ICAR Foundation Day**), **16 October** (**World Food Day**), **26 November** (**National Milk Day** — Dr. Verghese Kurien's birthday), **4 December** (**Women in Agriculture Day**), **5 December** (**World Soil Day**), and **23 December** (**Kisan Diwas** — Chaudhary Charan Singh's birthday).

**Caution:** Do not confuse **ICAR-IISR Lucknow** (Indian Institute of Sugarcane Research) with **ICAR-IISR Kozhikode** (Indian Institute of Spices Research), or **ICAR-SBI Coimbatore** (where *Co* sugarcane varieties are bred because coastal tropical climate lets sugarcane flower!) with Lucknow. Similarly, remember that **15 Agro-Climatic Zones** come from the Planning Commission, while **20 Agro-Ecological Regions** come from NBSS&LUP.
""",
    },
    "P04.A02": {
        "id": "P04.A02",
        "title": "Field Crops Part 1 — Cereals and Millets Complete Cultivation Guide",
        "hindi": "क्षेत्रीय फसलें भाग 1 — अनाज एवं मोटे अनाज (मिलेट्स) की संपूर्ण खेती",
        "visual": False,
        "searchTerms": [
            "rice paddy Oryza sativa puddling SRI Dapog DSR Khaira blast BLB varieties",
            "wheat Triticum aestivum Norin 10 CRI Crown Root Initiation Phalaris minor rust smut",
            "maize Zea mays QPM tasseling silking sorghum jowar HCN dhurrin Striga",
            "pearl millet bajra HB-1 downy mildew ergot barley salt tolerant ragi small millets Shree Anna",
            "अनाज फसलें धान गेहूँ मक्का ज्वार बाजरा जौ रागी मिलेट्स खेती",
        ],
        "markdown": r"""
Cereals and millets belong to the grass family **Poaceae (Gramineae)** and supply the backbone of daily calories across India. All true cereals bear a single-seeded dry fruit called a **caryopsis (कैरिऑप्सिस)**, have fibrous root systems, and show parallel leaf venation. Before studying each crop in detail, keep three helpful agronomic concepts clear:

- **Cropping Seasons:** **Kharif (खरीफ)** crops are sown with the onset of the southwest monsoon (June–July) and harvested in September–October (e.g., rice, maize, sorghum, bajra). **Rabi (रबी)** crops are sown in cool autumn (October–November) and harvested in March–April (e.g., wheat, barley). **Zaid (जायद)** crops fill the hot summer window between March and June.
- **$\text{C}_3$ vs $\text{C}_4$ Cereals:** **Rice, wheat, barley, and oats** are **$\text{C}_3$ plants** (first stable photosynthetic product is 3-carbon PGA; higher photorespiration). **Maize, sorghum, pearl millet, and sugarcane** are **$\text{C}_4$ plants** (first stable product is 4-carbon oxaloacetic acid; Kranz leaf anatomy, minimal photorespiration, much better water-use efficiency in bright heat).
- **Test Weight vs Seed Index:** **Test weight** is the weight of **1,000 seeds** (used for small-seeded crops like rice ~25 g, wheat ~40 g, *Phalaris minor* ~2 g). **Seed index** is the weight of **100 seeds** (used for bold-seeded crops like maize, chickpea, and groundnut).

#### 1. Rice / Paddy (*Oryza sativa*, धान)

Rice is India's largest staple food crop. It has chromosome number $2n = 24$, originated in the **Indo-Burma region (South-East Asia)**, and is a **$\text{C}_3$, short-day, self-pollinated** crop. Cultivated *Oryza sativa* has three subspecies: ***Indica*** (grown in India — tall, awnless, adapted to tropics), ***Japonica*** (temperate Japan/Korea — short, responsive to fertilizer), and ***Javanica*** (Indonesia — bulu/gundil wild-type). The breakthrough semi-dwarfing gene in rice is ***Dee-Geo-Woo-Gen (DGWG)*** from Taiwan.

- **Climate & Soil:** Thrives in warm, humid weather ($21\text{–}37^\circ\text{C}$) and heavy **clay or clay-loam soils** ($\text{pH } 5.5\text{–}6.5$) that hold standing water. **Puddling (पडलिंग)** — ploughing wet soil under shallow water — breaks soil aggregates, creates a compacted subsurface layer, reduces downward percolation loss of water and nutrients, and buries early weeds.
- **Establishment Methods & Seed Rates:**
  - *Conventional Transplanting:* 25–30 day seedlings from a wet-bed nursery; seed rate **30–40 kg/ha** (hybrids **15 kg/ha**); spacing $20 \times 10\text{ cm}$ or $20 \times 15\text{ cm}$.
  - ***Dapog* Method (Philippines):** Seedlings are raised on polythene sheets or banana leaves **without soil** (only moisture and seed reserves); seed rate $3\text{ kg m}^{-2}$; mat seedlings are ready in just **11–14 days**.
  - **SRI (System of Rice Intensification):** Developed in Madagascar by **Fr. Henri de Laulanie**; transplants **single young seedlings (8–12 days old)** at wide square spacing ($25 \times 25\text{ cm}$), using only **5–8 kg/ha seed**, keeping soil moist through **Alternate Wetting and Drying (AWD)** rather than continuous flooding, and aerating soil with a **cono-weeder**. SRI boosts tillering and saves 30–50% irrigation water.
  - **Direct Seeded Rice (DSR):** Sows dry or sprouted seed straight into the main field (drilling 60 kg/ha, broadcasting 80–100 kg/ha), eliminating nursery, puddling, and transplanting labour while lowering methane emissions.
- **Important Varieties:** **TN-1** (first semi-dwarf introduced to India, 1964), **IR-8** ("Miracle Rice", 1966), **Jaya** (India's first indigenous high-yielding semi-dwarf by **Dr. S.V.S. Shastry**, out-yielded IR-8), **Padma**, **IR-36**, **IR-64**, **Pusa Basmati-1**, **Pusa Basmati-1121** (world's longest cooked grain), **Swarna Sub-1** (tolerates 14 days of complete flooding), **CSR-30 / Lunishree** (salt-tolerant), and **PRH-10** (world's first superfine aromatic hybrid).
- **Nutrients & Irrigation:** Recommended NPK is roughly $120:60:40\text{ kg/ha}$. In flooded paddy, place **ammonium fertilizers (ammonium sulphate or urea)** in the **reduced subsurface zone** — applying nitrate fertilizers causes heavy denitrification loss as $\text{N}_2$ gas! Apply **Zinc sulphate ($\text{ZnSO}_4$) @ 25 kg/ha** to prevent **Khaira disease** (discovered by Y.L. Nene at Pantnagar), and supplement with **Blue-Green Algae (BGA)** and ***Azolla*** fern. Critical irrigation stages are **Active Tillering**, **Panicle Initiation (PI)**, and **Booting/Flowering**.
- **Weeds, Pests, Diseases & Harvest:** Major weeds include *Echinochloa crus-galli* (barnyard grass), *E. colona*, and *Cyperus* sedges (controlled by **Butachlor**, **Pretilachlor**, or post-emergence **Bispyribac-sodium**). Key pests are **Yellow Stem Borer** (*Scirpophaga incertulas* — causes *dead heart* in young plants and *white ear* at panicle stage), **Brown Plant Hopper / BPH** (*hopper burn*), **Gundhi bug** (sucks milky grains), and **Gall midge** (*silver shoot* / onion leaf). Major diseases are **Rice Blast** (*Magnaporthe/Pyricularia oryzae* — spindle-shaped leaf spots & neck rot), **Bacterial Leaf Blight (BLB)** (*Xanthomonas oryzae* — *kresek* wilting & yellow marginal streaks), **Brown Spot** (*Bipolaris oryzae* — caused the **1943 Bengal Famine**!), **Sheath Blight**, and **Rice Tungro Virus** (spread by Green Leafhopper). Harvest at **20–22% grain moisture** and dry to **12–14%** for storage. **Hulling percentage** is about **66%**, and milled head rice recovery is **50–55%**.

#### 2. Wheat (*Triticum aestivum*, गेहूँ)

Wheat is India's second largest cereal and chief Rabi staple. Three cultivated species are grown in India: **Common Bread Wheat (*T. aestivum*, hexaploid $2n = 42$, ~87% area)**, **Macaroni / Pasta Wheat (*T. durum*, tetraploid $2n = 28$, ~12% area — rich in yellow carotene, ideal for *suji/semolina*)**, and **Emmer / Khapli Wheat (*T. dicoccum*, tetraploid $2n = 28$, ~1% area)**. Wheat originated in **South-West Asia (Fertile Crescent)**, is a **$\text{C}_3$, long-day, self-pollinated** crop, and contains **gluten** protein that gives chapati and bread dough its elasticity. Its semi-dwarfing gene is ***Norin 10*** (carrying *Rht1* and *Rht2* genes).

- **Climate, Soil & Sowing:** Needs cool weather ($10\text{–}15^\circ\text{C}$) during tillering and warm dry weather ($21\text{–}26^\circ\text{C}$) for grain ripening; best grown in well-drained loam to clay-loam soils ($\text{pH } 6.5\text{–}7.5$). Timely sowing runs from **1 to 20 November** at a seed rate of **100 kg/ha** ($22.5\text{ cm}$ row spacing). Under **late sowing (December)**, increase seed rate to **125 kg/ha** with narrower $18\text{ cm}$ rows. **Sowing depth for dwarf wheat must never exceed 4–5 cm** because dwarf varieties have a short **coleoptile (प्रांकुरचोल)** and fail to emerge if planted deep! **Zero-tillage sowing** immediately after rice saves 10–15 days, cuts diesel cost, and suppresses *Phalaris minor*.
- **Important Varieties:** **Lerma Rojo 64A** & **Sonora 64** (original Mexican introductions), **Kalyan Sona**, **Sonalika**, **Sharbati Sonora** (amber-grained gamma-ray mutant developed by Dr. M.S. Swaminathan), **PBW-343**, **HD-2967**, **HD-3086**, **HD-3226**, **DBW-187 (Karan Vandana)**, **DBW-303**, **Lok-1**, **HI-1544**, and **MACS-6222**.
- **Critical Irrigation Stages (6 Stages):** If a farmer can give only **one** irrigation, it must be at **CRI — Crown Root Initiation (20–25 DAS)**! Missing CRI sharply cuts tiller number and final yield. The complete sequence is: **1. CRI (20–25 DAS)** → **2. Tillering (40–45 DAS)** → **3. Late Jointing (60–65 DAS)** → **4. Flowering (80–85 DAS)** → **5. Milking (100–105 DAS)** → **6. Dough (115–120 DAS)**.
- **Nutrients, Weeds, Pests & Diseases:** General NPK dose is $120:60:40\text{ kg/ha}$ (half N basal, half top-dressed after CRI irrigation). The notorious mimic weed is ***Phalaris minor* (गेहूँसा / गुल्ली डंडा — Canary grass)**, whose tiny seeds have a test weight of only **2 g** compared to **40 g** for wheat! Control *Phalaris minor* with **Sulfosulfuron** or **Clodinafop** (after isoproturon resistance emerged), and broadleaf weeds (*Chenopodium album* bathua, *Melilotus*) with **2,4-D** at 30–35 DAS. Major diseases are the **Three Rusts** — Black/Stem rust (*Puccinia graminis tritici*), Brown/Leaf rust (*P. recondita*), and Yellow/Stripe rust (*P. striiformis*); **Loose Smut** (*Ustilago tritici* — **internally seed-borne**, managed by **Luthra & Sattar's solar heat treatment** or carboxin/Vitavax seed dressing); **Karnal Bunt** (*Tilletia/Neovossia indica* — gives a **rotten-fish smell** from trimethylamine); and **Ear Cockle** (nematode *Anguina tritici*) plus **Tundu** (nematode + bacterium).

#### 3. Maize (*Zea mays*, मक्का)

Known as the **"Queen of Cereals"** because of its highest genetic yield potential among cereals, maize belongs to Poaceae ($2n = 20$), originated in **Central America / Mexico**, and is a **$\text{C}_4$, day-neutral, cross-pollinated** crop. Maize is **monoecious**: the male inflorescence (**tassel / नर मंजरी**) grows at the top of the stalk, while the female inflorescence (**cob with silk / भुट्टा व रेशे**) develops in the middle leaf axils. Pollen sheds slightly before silk appears (**protandry**), ensuring cross-pollination.

- **Maize Types & QPM:** Seven kernel groups exist — **Flint corn** (*indurata*, hardest, most widely grown in India), **Dent corn** (*indentata*, dominant in USA), **Popcorn** (*everta*), **Sweet corn** (*saccharata*), **Flour corn** (*amylacea*), **Waxy corn** (*ceratina*), and **Pod corn** (*tunicata*). Ordinary maize protein (**Zein**) is deficient in two essential amino acids — **Lysine and Tryptophan**. **Quality Protein Maize (QPM)** carries the ***Opaque-2*** mutant gene and doubles lysine and tryptophan levels (varieties: **Shakti-1, Shaktiman-1, HQPM-1, Vivek QPM-9**).
- **Agronomy & Protection:** Sow Kharif/Rabi grain maize at **18–20 kg/ha** ($60 \times 20\text{ cm}$; fodder maize **40–50 kg/ha**). First Indian maize hybrid was **Ganga-1 (1961)**; popular hybrids/composites include **Ganga-11, Deccan-103, Vijay, Amber, Kisan, and Pratap**. **Tasseling and Silking** are the single **most critical irrigation stages** — water stress here dries the silk and leaves bare, unfilled cobs! Also avoid waterlogging at the seedling stage. Pre-emergence **Atrazine** controls weeds effectively. Key pests are **Spotted Stem Borer (*Chilo partellus*)** and **Fall Armyworm (*Spodoptera frugiperda*)**; **White Bud** of maize is caused by **Zinc (Zn) deficiency**.

#### 4. Sorghum / Jowar (*Sorghum bicolor*, ज्वार)

Called the **"Camel Crop"** for its extraordinary drought tolerance (deep fibrous roots, waxy leaf bloom, and ability to pause growth during dry spells), sorghum ($2n = 20$) originated in **East Africa (Ethiopia/Sudan)** and is a **$\text{C}_4$, short-day, often cross-pollinated** crop.

- **Agronomy & Varieties:** Seed rate is **9–12 kg/ha** ($45 \times 12\text{ cm}$). India's first commercial sorghum hybrid was **CSH-1 (1964)**; other major varieties are **CSH-9, CSH-16, CSV-15, CSV-20**, and Rabi favourite **Maldandi (M 35-1)**. Critical irrigation stages are **Booting/Flowering** and **Grain Filling**.
- **Three Famous Exam Facts on Sorghum:**
  1. **HCN (Dhurrin / Prussic Acid) Toxicity:** Young sorghum plants (under 45–50 days) or drought-stressed crops accumulate **Dhurrin** in leaves, which turns into poisonous hydrocyanic acid (HCN) in cattle rumen (toxic above 200 ppm). Always harvest sorghum fodder after **50% flowering** or irrigate well before cutting.
  2. **Sorghum Sickness:** Sorghum stubbles have a wide **C:N ratio**; when ploughed in, soil microbes tie up available nitrogen while decomposing them, causing temporary yellowing in the next crop. Applying extra starter nitrogen prevents it.
  3. **Parasitic Weed & Pests:** Attacked by ***Striga* (witchweed)** — a partial root parasite. **Sorghum Shoot Fly (*Atherigona soccata*)** causes dead hearts in late-sown crops; timely early sowing right after monsoon onset is the best escape!

#### 5. Pearl Millet / Bajra (*Pennisetum glaucum*, बाजरा)

The hardiest drought-tolerant cereal grown in arid Rajasthan, Gujarat, and Haryana, pearl millet ($2n = 14$) originated in **West Africa** and is a **$\text{C}_4$, protogynous** (stigmas emerge before anthers), cross-pollinated crop.

- **Agronomy & Varieties:** Seed rate is only **4–5 kg/ha** ($45 \times 12\text{ cm}$). **HB-1 (1965)** — bred by **Dr. D.S. Athwal** at PAU Ludhiana using the **Tift 23A** male-sterile line — was India's first bajra hybrid! **HHB-67** is famous as an extra-early hybrid maturing in just **60–65 days**, escaping late drought. Other varieties: **Pusa-23, ICMV-221, Raj-171**.
- **Diseases:** **Downy Mildew / Green Ear Disease** (*Sclerospora graminicola* — ears turn into twisted green leaf-like structures; controlled by Metalaxyl/Ridomil seed treatment) and **Ergot** (*Claviceps fusiformis* — honeydew ooze turns into toxic black sclerotia; soak seed in **20% common salt brine** so light sclerotia float and can be skimmed off!).

#### 6. Barley (*Hordeum vulgare*, जौ) and Small Millets (*Shree Anna*)

- **Barley (*Hordeum vulgare*, $2n = 14$, Origin: Abyssinia/SW Asia):** A hardy $\text{C}_3$ Rabi cereal and the **most salt-tolerant cereal crop**, making it invaluable for saline-alkali soils and dryland winters. **Two-row barley (*H. distichon*)** is preferred for brewing/malt, while **six-row barley (*H. vulgare*)** is grown for grain and feed. Seed rate **75–80 kg/ha**; varieties: **Ratna, Jyoti, RD-2552, RD-2035, Dolma** (hull-less); critical irrigation at **Active Tillering (30–35 DAS)**. **Covered Smut (*Ustilago hordei*)** is externally seed-borne, and **Molya disease** is caused by the cereal cyst nematode (*Heterodera avenae*).
- **Small Millets / Nutri-Cereals (*Shree Anna*):** Celebrated globally during the **2023 International Year of Millets**, these climate-smart, low-water crops offer unmatched nutrition:
  - **Finger Millet / Ragi (*Eleusine coracana*, $2n = 36$):** Richest cereal in **Calcium (~344 mg per 100 g!)**; thrives in Karnataka, Tamil Nadu, and Uttarakhand hills (varieties: **GPU-28, Indaf-5, VL Mandua**).
  - **Other Nutri-Millets:** **Foxtail millet / Kangni** (*Setaria italica*), **Kodo millet** (*Paspalum scrobiculatum*), **Proso millet / Cheena** (*Panicum miliaceum* — very short 65-day crop), **Little millet / Kutki** (*Panicum sumatrense*), and **Barnyard millet / Sawa** (*Echinochloa frumentacea*).

#### 7. Quick-Reference Comparison Table of Cereals and Millets

| Crop | Botanical Name | $2n$ | Origin | Seed Rate (kg/ha) | Most Critical Irrigation Stage | Signature Exam Fact |
|---|---|---|---|---|---|---|
| **Rice** | *Oryza sativa* | 24 | Indo-Burma | 30–40 (SRI: 5–8) | Tillering, Panicle Initiation, Flowering | *DGWG* gene; Khaira = Zn; Dapog 11–14 days |
| **Wheat** | *Triticum aestivum* | 42 | SW Asia | 100 (Late: 125) | **CRI (20–25 DAS)** | *Norin 10* gene; *Phalaris minor*; Karnal bunt smell |
| **Maize** | *Zea mays* | 20 | Mexico/C. America | 18–20 | **Tasseling & Silking** | QPM (*Opaque-2*); $\text{C}_4$ day-neutral; White bud = Zn |
| **Sorghum** | *Sorghum bicolor* | 20 | East Africa | 9–12 | Booting & Grain Filling | HCN (Dhurrin); *Striga*; CSH-1 (1964) |
| **Bajra** | *Pennisetum glaucum* | 14 | West Africa | 4–5 | Flowering / Earhead | HB-1 (1965); Green Ear; Ergot brine test |
| **Barley** | *Hordeum vulgare* | 14 | Abyssinia/SW Asia | 75–80 | Active Tillering (30–35 DAS) | Most salt-tolerant cereal; Molya nematode |
| **Ragi** | *Eleusine coracana* | 36 | East Africa/India | 8–10 (4–5 transp.) | Tillering & Flowering | Highest Calcium (~344 mg/100 g) among cereals |

**Caution:** Always double-check **test weight** vs **seed index**, and never confuse **wheat's Loose Smut** (internally seed-borne, needs solar heat or systemic Vitavax) with **barley's Covered Smut** (externally seed-borne, controlled by surface fungicide dressing).
""",
    },
}


AGRI_EXTRA_LEAVES.update({
    "P04.A03": {
        "id": "P04.A03",
        "title": "Field Crops Part 2 — Pulses, Oilseeds, Fibre, Sugar and Fodder Crops",
        "hindi": "क्षेत्रीय फसलें भाग 2 — दलहन, तिलहन, रेशेदार, शर्करा एवं चारा फसलें",
        "visual": False,
        "searchTerms": [
            "pulses chickpea gram nipping pigeonpea arhar UPAS-120 ICPH-8 moong urd lentil",
            "oilseeds groundnut pegging gypsum tikka mustard erucic acid soybean sunflower sesame",
            "cotton Gossypium H-4 Bt cotton ginning delinting jute retting bales",
            "sugarcane setts earthing up ratooning Brix red rot potato TPS seed plot solanine",
            "fodder crops berseem lucerne Cuscuta kasni",
            "दलहन तिलहन कपास जूट गन्ना आलू चारा फसलें खेती",
        ],
        "markdown": r"""
Once you understand cereals and millets, the next big pillar of Indian field agronomy is the group of crops that gives us protein, cooking oil, clothing fibre, sugar, and green fodder for livestock. These crops also keep Indian soils healthy: pulses and legume oilseeds fix atmospheric nitrogen, deep-rooted crops break hard soil layers, and cash crops lift farm income.

#### 1. Pulse Crops (Family Fabaceae / Leguminosae — दलहनी फसलें)

India is the world's largest producer and consumer of pulses. Every true pulse forms root nodules housing ***Rhizobium* bacteria**, which convert inert atmospheric nitrogen ($\text{N}_2$) into plant-usable ammonia. Inside healthy, active nodules you will see a **pink-red pigment called Leghaemoglobin**, which absorbs excess oxygen so the oxygen-sensitive **Nitrogenase** enzyme can work smoothly. Pulses contain **20–25% protein** (rich in lysine, though modest in sulphur amino acids like methionine — which is why eating *dal* with rice or *roti* gives a complete balanced protein!).

- **Chickpea / Bengal Gram (*Cicer arietinum*, चना):** Known as the **"King of Pulses"**, chickpea makes up nearly half of India's pulse output. It has two main types: **Desi gram** ($2n = 14$, small brown angular seeds) and **Kabuli gram** ($2n = 16$, large cream-coloured seeds). Originating in **South-West Asia**, it contains about **21% protein**. Have you ever noticed the pleasant sour taste on chickpea leaves in the morning? That comes from **Malic acid (90–96%)** and **Oxalic acid (4–10%)** secreted by glandular hairs, which also repel some insects.
  - *Cultivation:* Rabi crop; seed rate **75–80 kg/ha** (Desi) and **80–100 kg/ha** (Kabuli); spacing $30 \times 10\text{ cm}$. A classic practice is **Nipping (शीर्ष तोड़ना)** — plucking the growing tip at **30–40 DAS** (around 15–20 cm height, or spraying 75 ppm TIBA) to break apical dominance so the plant puts out extra side branches and bears more pods!
  - *Varieties, Irrigation & Protection:* **Pusa-256, Avrodhi (wilt-resistant), JG-11, C-235, Kabuli L-550**. Critical irrigation stages are **Pre-flowering** and **Pod development** (avoid watering during full bloom, or flowers drop!). Chief pest: **Gram Pod Borer (*Helicoverpa armigera*)**, managed by pheromone traps, bird perches, and **HaNPV** spray; chief disease: **Fusarium Wilt**.
- **Pigeonpea / Redgram / Arhar (*Cajanus cajan*, अरहर / तूर):** Chromosome $2n = 22$, protein **21–22%**, with a strong deep taproot that opens up compacted subsoil and resists dry spells. Early-maturing dwarf types (*var. flavus*, Tur) mature in 120–150 days, while tall long-duration types (*var. bicolor*, Arhar) take 180–250 days.
  - *Key Facts:* Seed rate **12–15 kg/ha** ($60 \times 20\text{ cm}$). **UPAS-120** (matures in 120 days) is famous because farmers can harvest it in time to sow Rabi wheat in North India! **ICPH-8**, released by ICRISAT in **1991**, was the **world's first commercial pigeonpea hybrid**. Other popular varieties: **Pusa-992, Bahar, Maruti (ICP-8863, wilt-resistant)**. Major diseases are **Fusarium Wilt** and **Sterility Mosaic Disease** (a viral disease spread by the microscopic eriophyid mite *Aceria cajani*).
- **Greengram / Moong (*Vigna radiata*) and Blackgram / Urd (*Vigna mungo*):** Both originated in **India** ($2n = 22$), carry **24–25% easily digestible protein**, and mature in just **60–70 days** — making them ideal **Zaid catch crops** between wheat harvest and rice transplanting! Seed rate **15–20 kg/ha**. Popular varieties: **Pusa Vishal, SML-668, PDM-11** (Moong); **T-9, Pant U-19, Pant U-31** (Urd). Major disease: **Yellow Mosaic Virus (YMV)**, transmitted by the whitefly (*Bemisia tabaci*).
- **Lentil / Masoor (*Lens culinaris*, मसूर):** A cool-season Rabi pulse with **~25% protein** (seed rate **35–40 kg/ha**; varieties **Pant L-406, DPL-62, Shivalik**). In eastern India, lentil is widely broadcast into standing paddy 10–15 days before harvest — a moisture-saving relay method known as **Utera** (in Chhattisgarh/MP) or **Paira** (in Bihar/West Bengal).

#### 2. Oilseed Crops (तिलहनी फसलें)

Oilseeds provide edible energy, essential fatty acids, and protein-rich oilcakes for cattle feed. Note that **Sulphur (S)** is especially vital for all oilseeds because it helps synthesize oil and sulphur-containing amino acids!

- **Groundnut / Peanut (*Arachis hypogaea*, मूँगफली):** Called the **"King of Oilseeds"**, groundnut is actually a **legume** (Fabaceae, $2n = 40$) that originated in **Brazil (South America)**. Its kernels pack **45–50% oil** and **26% protein**; shelling percentage is roughly **70%**.
  - *Bunch vs Spreading Types:* **Bunch / Spanish** (*subsp. fastigiata*) grows upright, matures in 100–110 days, has **no seed dormancy**, and needs **100–120 kg kernels/ha**. **Spreading / Virginia** (*subsp. hypogaea*) trails along the ground, matures in 125–140 days, shows **seed dormancy** (broken with Ethrel or heat), and needs **80–100 kg kernels/ha**.
  - ***Pegging (खूँटी बनना)* & Gypsum:** After yellow flowers are self-pollinated above ground, a stalk called a **peg (gynophore)** bends downward into the soil (positive geotropism) around **45–55 DAS** and swells into a pod underground! That is why groundnut needs **loose sandy-loam soil**, strictly **no hoeing or weeding after pegging starts**, and **Gypsum ($\text{CaSO}_4 \cdot 2\text{H}_2\text{O}$) @ 250–500 kg/ha** applied in the pegging zone to supply **Calcium** (preventing empty shells called **pops**) and **Sulphur** (boosting oil).
  - *Varieties & Protection:* **JL-24 (Phule Pragati), Kadiri-6, GG-20, Chandra**. Major disease: **Tikka Leaf Spot** (*Cercospora arachidicola* early spot; *C. personata* late spot); storage hazard: **Aflatoxin** produced by the fungus *Aspergillus flavus* in damp pods; soil pest: **White Grub (*Holotrichia consanguinea*)**.
- **Rapeseed and Mustard (*Brassica juncea*, *B. campestris*, सरसों एवं तोरिया):** Belong to **Brassicaceae**; contain **37–42% oil**. Their sharp smell comes from **glucosinolates (sinigrin)** breaking down into allyl isothiocyanate. Traditional Indian mustard oil has high **erucic acid** (40–50%), so modern **"Double Zero" (00 / Canola-quality)** varieties like **Pusa Mustard-30 and Pusa Mustard-31** keep erucic acid below 2% and glucosinolates under $30\text{ }\mu\text{mol/g}$. Seed rate **4–5 kg/ha** ($45 \times 15\text{ cm}$). Famous varieties: **Varuna (T-59), Pusa Bold, Kranti, RH-749**, and **Pusa Jai Kisan (Bio-902)** — India's first mustard variety developed via somaclonal variation by **Dr. V.L. Chopra**. Major pests/diseases: **Mustard Aphid (*Lipaphis erysimi*)**, **Sawfly**, **White Rust (*Albugo candida*)**, **Alternaria Blight**, and the total root-parasitic weed ***Orobanche* (broomrape)**.
- **Soybean (*Glycine max*, सोयाबीन):** Called the **"Wonder Crop"** or **"Yellow Jewel"** because it is both a legume (Fabaceae, $2n = 40$, Origin: **China**) and an oilseed, carrying an astonishing **40–42% protein** and **20% oil**! Madhya Pradesh is called India's **"Soya State"**. Seed rate **75–80 kg/ha**; treat seed with ***Bradyrhizobium japonicum***. Top varieties: **JS-335, JS-95-60, Bragg, NRC-37 (Ahilya-4), Punjab-1**.
- **Sunflower (*Helianthus annuus*, सूरजमुखी):** Family **Asteraceae**; **day-neutral** (can be grown in Kharif, Rabi, or Zaid!); **40–45% oil** rich in heart-friendly polyunsaturated **linoleic acid**. Because it is cross-pollinated by bees, gentle **hand rubbing of flower heads** in the morning raises seed filling in bee-scarce areas. Varieties: **Morden, KBSH-1, Jawalamukhi**.
- **Sesame / Til (*Sesamum indicum*, तिल):** Called the **"Queen of Oilseeds"** (Family **Pedaliaceae**), rich in **46–52% oil** that resists spoilage thanks to the natural antioxidant **Sesamol**. Seed rate **3–4 kg/ha**. Signature disease: **Phyllody** (caused by a **Phytoplasma** spread by leafhopper *Orosius albicinctus*, turning flowers into green leaf-like structures).

#### 3. Fibre Crops — Cotton and Jute (रेशेदार फसलें)

- **Cotton (*Gossypium* spp., कपास):** Known as **"White Gold"** and **"King of Fibres"** (Family **Malvaceae**). Four species are cultivated worldwide, split into two neat groups:
  - *Old World / Desi Cottons (Diploid $2n = 26$):* ***G. arboreum*** and ***G. herbaceum*** (hardy, shorter coarse lint).
  - *New World Cottons (Tetraploid $2n = 52$):* ***G. hirsutum*** (American Upland — covers **over 90%** of India's cotton area!) and ***G. barbadense*** (Egyptian / Sea Island — longest, finest silky lint).
  - *Agronomy & Benchmarks:* Best suited to **Black Cotton Soil (Regur / Vertisols)**. **H-4 (1970)**, bred by **Dr. C.T. Patel** at Surat, was the **world's first commercial cotton hybrid**, and **Varalaxmi** was the first interspecific hybrid (*hirsutum* × *barbadense*). ***Bt* Cotton** (carrying *Bacillus thuringiensis* genes `Cry1Ac` / Bollgard-II `Cry1Ac + Cry2Ab` against bollworms) was approved in India in **2002**. **Delinting** fuzzy cotton seed with commercial $\text{H}_2\text{SO}_4$ makes mechanical drilling easy and kills hiding pink bollworm larvae. **Topping** (nipping the main stem tip at ~1 m height) stops excess vegetative growth. Critical irrigation: **Square formation, Flowering, and Boll development**.
  - *Fibre Measurements:* **1 standard bale of cotton = 170 kg**. **Ginning percentage** $= \frac{\text{Weight of lint}}{\text{Weight of seed cotton}} \times 100$ (normally **30–35%**). Fibre fineness is measured by a **Micronaire**, and maturity by an **Arealometer**. Key pests: **Pink Bollworm** (rosette flowers), **American Bollworm**, **Whitefly** (spreads Cotton Leaf Curl Virus), and **Jassids**. **Tirak** is premature bad boll opening in alkali or water-stressed soils.
- **Jute (*Corchorus* spp., जूट):** Called **"Golden Fibre"** (Family **Malvaceae**, formerly Tiliaceae; $2n = 14$). Two cultivated species: **White Jute (*C. capsularis*)** — tolerates waterlogging, leaves taste bitter (varieties **JRC-212, JRC-321**), and **Tossa Jute (*C. olitorius*)** — finer, stronger golden fibre, grown on uplands (varieties **JRO-524 Navin, JRO-632**). **1 bale of jute = 180 kg**! Harvest at the **small pod stage (120–135 DAS)** for the ideal balance of yield and soft fibre. The defining post-harvest step is **Retting (सड़ाना)** — soaking tied bundles in gentle, slow-moving clean water at around **$34^\circ\text{C}$ for 12–15 days** so microbes dissolve pectin and loosen bark fibre from the woody stalk. **Ribbon retting** strips green bark first, cutting water use and producing brighter Grade-1 fibre.

#### 4. Sugarcane and Potato (शर्करा एवं कंद फसलें)

- **Sugarcane (*Saccharum officinarum*, गन्ना):** A tall perennial **$\text{C}_4$ grass** (Poaceae, $2n = 80$ for noble cane, Origin: **New Guinea**). Planted in three seasons: **Eksali / Spring (Feb–Mar, 12 months)** in North India, **Autumn (Oct, 13–14 months)**, and **Adsali (July–Aug, 18 months)** in Maharashtra (gives the highest cane yield!).
  - *Planting & Special Operations:* Propagated vegetatively using **3-budded stem setts** (**35,000–40,000 setts/ha**, about **6–7 tonnes/ha**). Always take setts from the **top one-third** of immature cane because it holds higher glucose and water for brisk sprouting! Important cultural steps include **Blind Hoeing (अंधी गुड़ाई)** (light hoeing before shoots emerge to break rain crust), **Earthing-up (मिट्टी चढ़ाना)** at 120–150 DAP to anchor stools and form drainage furrows, and **Propping / Wrapping & Tying** so tall canes do not lodge in wind. **Ratooning (पेड़ी लेना)** grows a second crop from harvested stubbles — it saves seed and tillage cost, matures earlier, and requires **20–25% extra nitrogen** plus gap filling.
  - *Maturity, Varieties & Protection:* **Formative Phase (60–130 DAP)** and **Grand Growth Phase** are most critical for water. Cane flowering is called **Arrowing**. Check harvest maturity using a **Hand Refractometer** — a **Brix reading of $18\text{–}20\%$** (and top-to-bottom Brix ratio near 1.0) signals peak sucrose! Famous varieties (bred at ICAR-SBI Coimbatore): **Co-0238 (Karan-4)**, **Co-86032**, **CoJ-64**, and **Co-1148**. Major disease: **Red Rot (*Colletotrichum falcatum*)** — called the **"Cancer of Sugarcane"** (split stalk smells of alcohol and shows red pith crossed by white bands!). Major pest: **Sugarcane Pyrilla**, brilliantly controlled biologically by the parasitoid ***Epiricania melanoleuca***.
- **Potato (*Solanum tuberosum*, आलू):** Called the **"King of Vegetables"** and **"Poor Man's Friend"** (Solanaceae, $2n = 48$, Origin: **Peru, South America**). The edible potato is a **modified underground stem (tuber)**, not a root! Optimal temperature for **tuberization** is cool **$18\text{–}20^\circ\text{C}$** (tuber formation stops above $30^\circ\text{C}$).
  - *Seed Systems & Practices:* Normal seed rate is **25–30 quintals/ha** (tubers of 25–30 g with 2–3 eyes). **True Potato Seed (TPS)**, pioneered by **Dr. S. Ramanujan**, cuts seed requirement dramatically to just **100–150 g/ha**! **Seed Plot Technique**, developed by **Dr. Pushkarnath** at CPRI Shimla, lets North Indian plains produce virus-free seed tubers during the low-aphid **October–January** window, followed by **Dehaulming** (cutting green vines 10–15 days before digging to harden skin and stop late aphid virus entry). **Earthing-up** at 30–35 DAP keeps tubers covered; sunlight turns exposed tubers green and builds toxic **Solanine** (unsafe above 20 mg/100 g).
  - *Varieties & Problems:* **Kufri Jyoti, Kufri Chandramukhi, Kufri Bahar, Kufri Pukhraj, Kufri Sindhuri**, and processing varieties **Kufri Chipsona-1 & 2** (low reducing sugar so chips do not brown!). Diseases: **Late Blight (*Phytophthora infestans* — triggered the 1845 Irish Famine!)**, **Early Blight (*Alternaria solani*)**, and **Black Heart** (oxygen shortage inside hot, poorly ventilated stores).

#### 5. Major Fodder Crops — Berseem and Lucerne (चारा फसलें)

- **Berseem / Egyptian Clover (*Trifolium alexandrinum*, बरसीम):** Known as the **"King of Rabi Fodders"** (Fabaceae, Origin: **Egypt**). Sow at **25–30 kg/ha** in October after inoculating with ***Rhizobium trifolii***; gives 5–6 lush cuttings yielding **800–1,000 q/ha** green fodder. Its signature weed is **Chicory / Kasni (*Cichorium intybus*)** — separate light kasni seeds by floating the seed lot in **10% common salt solution**!
- **Lucerne / Alfalfa (*Medicago sativa*, रिजका):** Called the **"Queen of Fodders"** (Fabaceae, Origin: **South-West Asia**). A deep-rooted perennial legume (seed rate **15–20 kg/ha**, inoculated with ***Rhizobium meliloti***). Its notorious parasitic weed is ***Cuscuta* (Dodder / Amarbel)**. Never feed lush young green lucerne or berseem alone on an empty stomach — it can trigger **bloat (tympanites)** in cattle; always mix with dry wheat or paddy straw. Along with **Oats (*Avena sativa*)** in Rabi and **Napier-Bajra Hybrid** year-round, these legumes keep Indian dairy cattle productive.

**Caution:** Keep two pairs of similar numbers crystal clear: **1 cotton bale = 170 kg**, whereas **1 jute bale = 180 kg**; and **Groundnut** has **45–50% oil & 26% protein**, whereas **Soybean** flips the ratio with **40–42% protein & 20% oil**.
""",
    },
    "P04.A04": {
        "id": "P04.A04",
        "title": "Complete Soil Science, Essential Plant Nutrients, Manures, Fertilizers and Problem Soils",
        "hindi": "संपूर्ण मृदा विज्ञान, आवश्यक पादप पोषक तत्व, खाद, उर्वरक एवं समस्याग्रस्त मृदाएँ",
        "visual": False,
        "searchTerms": [
            "soil formation horizons O A E B C R solum regolith texture structure bulk density porosity",
            "clay minerals kaolinite illite montmorillonite CEC Indian soils alluvial black red laterite",
            "17 essential plant nutrients Arnon Stout nickel deficiency symptoms Khaira whiptail blossom end rot",
            "FYM compost vermicompost green manuring biofertilizers Rhizobium Azotobacter Azolla PSB VAM",
            "fertilizers urea DAP SSP MOP SOP CAN acid saline sodic soil reclamation gypsum lime",
            "Soil Health Card 12 parameters",
            "मृदा विज्ञान पादप पोषक तत्व खाद उर्वरक जैव उर्वरक लवणीय क्षारीय मृदा सुधार",
        ],
        "markdown": r"""
Healthy soil is not dead dirt — it is a living, breathing, three-phase natural body built slowly over thousands of years from weathered rock and decayed plant life. By volume, an **ideal agricultural loam soil** contains **50% solid matter** (**45% mineral particles + 5% organic matter**) and **50% pore space** (**25% soil air + 25% soil water**).

#### 1. Soil Formation and Soil Profile Horizons (मृदा निर्माण और परिच्छेदिका)

Russian pioneer **V.V. Dokuchaev** (Father of Soil Science) and **Hans Jenny** summarized soil formation in the famous equation:

$$S = f(cl, o, r, p, t)$$

Here **Climate ($cl$)** and **Organisms ($o$)** are the **active factors** that drive weathering and humus formation, while **Relief/Topography ($r$)**, **Parent material ($p$)**, and **Time ($t$)** are the **passive factors**.

If you dig a vertical trench down to bedrock, you see distinct horizontal layers called **soil horizons (संस्तर)**:
- **O Horizon:** Surface organic litter layer (fallen leaves and twigs), prominent in forest soils and usually absent in ploughed fields.
- **A Horizon (Topsoil):** Dark, humus-rich mineral layer where most crop roots and soil microbes live.
- **E Horizon (Eluviation Zone):** Pale leached layer in high-rainfall soils from which clay, iron, and organic matter have washed downward.
- **B Horizon (Subsoil / Illuviation Zone):** Layer where leached clay, iron oxides, and salts accumulate. Together, **A + B horizons** form the **Solum (true soil)**.
- **C Horizon:** Partially weathered parent rock material with little biological activity. Together, **A + B + C** form the **Regolith**.
- **R Horizon:** Hard, unweathered consolidated bedrock beneath the soil.

#### 2. Soil Physical Properties and Clay Minerals

- **Soil Texture (मृदा कणाकार):** The relative proportion of **Sand**, **Silt**, and **Clay** particles. Under the widely taught **ISSS classification**: Sand is $2.0\text{–}0.02\text{ mm}$, Silt is $0.02\text{–}0.002\text{ mm}$, and Clay is $<0.002\text{ mm}$ (under USDA, sand goes down to $0.05\text{ mm}$). **Texture is a permanent inherent property** — a farmer cannot economically change a sandy field into a clay field!
- **Soil Structure (मृदा संरचना):** How individual particles clump into aggregates (*peds*). **Granular / Crumb structure** is best for crop cultivation. Unlike texture, **structure can be improved** by adding farmyard manure, green manuring, and timely tillage.
- **Particle Density (PD), Bulk Density (BD) and Porosity:** **Particle density** measures the density of solid mineral grains alone (average **$2.65\text{ g cm}^{-3}$** for quartz-rich soils). **Bulk density** includes both solids and pore spaces (average **$1.33\text{ g cm}^{-3}$**; higher in compact sandy soils ~1.6, lower in porous clay/organic soils ~1.1–1.2). Total pore space is calculated cleanly as:

$$\text{Porosity (\%)} = \left(1 - \frac{\text{BD}}{\text{PD}}\right) \times 100$$

**Worked Example:** If a loam soil has $\text{BD} = 1.33\text{ g cm}^{-3}$ and $\text{PD} = 2.65\text{ g cm}^{-3}$, then $\text{Porosity} = \left(1 - \frac{1.33}{2.65}\right) \times 100 \approx 49.8\% \approx 50\%$.

- **Clay Minerals and Cation Exchange Capacity (CEC):** Clay particles and humus carry negative surface charges that hold positively charged nutrient ions ($\text{Ca}^{2+}, \text{Mg}^{2+}, \text{K}^+, \text{NH}_4^+$) like tiny magnets, preventing leaching.
  - **Kaolinite (1:1 non-expanding):** Dominates red and laterite soils; low CEC ($3\text{–}15\text{ cmol(p}^+\text{)/kg}$); does not swell or crack.
  - **Illite / Hydrous Mica (2:1 limited expansion):** Common in alluvial soils; moderate CEC ($15\text{–}40$); strongly fixes potassium ($\text{K}^+$).
  - **Montmorillonite / Smectite (2:1 freely expanding):** Dominates black cotton soils (Vertisols); very high CEC ($80\text{–}150$); swells when wet and forms wide deep cracks when dry ("self-ploughing"!).
  - **Humus (Organic colloid):** Highest CEC of all ($200\text{–}300\text{ cmol(p}^+\text{)/kg}$)!

#### 3. Major Soil Groups of India (8 ICAR Groups & USDA Orders)

| Indian Soil Group | Approx. Area & USDA Order | Key Regions & Characteristics |
|---|---|---|
| **Alluvial Soils (जलोढ़ मृदा)** | Largest (~43%); **Inceptisols / Entisols** | Indo-Gangetic & coastal plains; fertile, rich in **Potash & Lime**, generally low in **N, P, and Humus**; *Khadar* (new flood plain) & *Bhangar* (older terrace) |
| **Black Cotton / Regur Soils (काली मृदा)** | ~15%; **Vertisols** | Maharashtra, MP, Gujarat, AP; **Montmorillonite** clay; deep cracks in summer, sticky when wet; high water retention; ideal for cotton, soybean, sorghum |
| **Red Soils (लाल मृदा)** | ~18%; **Alfisols** | Tamil Nadu, Karnataka, Odisha, Jharkhand; red colour from **ferric oxide**; **Kaolinite** clay; porous, low N, P, and organic matter |
| **Laterite Soils (लैटेराइट मृदा)** | ~4%; **Ultisols / Oxisols** | Western Ghats, Kerala, Assam, Odisha hills; formed by heavy rainfall leaching silica; acidic, rich in Fe & Al; ideal for **tea, coffee, cashew, rubber** |
| **Desert / Arid Soils** | ~4%; **Aridisols** | Western Rajasthan, Haryana; sandy, calcareous (*kankar* layer below), low organic matter, productive under canal irrigation |
| **Mountain / Forest Soils** | ~8%; Inceptisols / Alfisols | Himalayas & NE hills; acidic, high surface humus, great for apple, tea, and spices |
| **Peaty & Marshy Soils** | Localized; **Histosols** | Kerala (*Kari* soils), Sundarbans; dark, waterlogged, very acidic, high undecomposed organic matter |
| **Saline & Alkaline Soils** | Localized (*Usar / Reh / Kallar*) | UP, Punjab, Haryana, Gujarat, coastal belts; high soluble salts or exchangeable sodium |

#### 4. The 17 Essential Plant Nutrients and Deficiency Symptoms

**Arnon and Stout (1939)** set three strict **Criteria of Essentiality**: (1) a plant cannot complete its life cycle without the element, (2) its role is specific and cannot be replaced by another element, and (3) it participates directly in plant metabolism. Today **17 elements** are confirmed essential (**Nickel [Ni]** was added as the 17th essential nutrient by **Brown et al., 1987** because it is essential for the **urease** enzyme!):

- **Basic / Structural Nutrients (3):** Carbon (C), Hydrogen (H), Oxygen (O) — obtained freely from air and water (~94–96% of plant dry weight).
- **Primary Macronutrients (3):** **Nitrogen (N)**, **Phosphorus (P)**, **Potassium (K)** — needed in largest amounts and most commonly short in Indian soils.
- **Secondary Macronutrients (3):** **Calcium (Ca)**, **Magnesium (Mg)**, **Sulphur (S)**.
- **Micronutrients / Trace Elements (8):** **Iron (Fe)**, **Manganese (Mn)**, **Zinc (Zn)**, **Copper (Cu)**, **Boron (B)**, **Molybdenum (Mo)**, **Chlorine (Cl)**, **Nickel (Ni)**.
- *(Note: **Beneficial elements** like **Silicon [Si]** for rice stem strength, **Cobalt [Co]** for *Rhizobium* $\text{N}_2$ fixation, **Sodium [Na]** for sugarbeet, and **Vanadium [V]** help specific crops without being universally essential.)*

**Where Do Deficiency Symptoms Show Up First?** This depends directly on nutrient mobility inside the plant:
- **Mobile Nutrients (symptoms appear first on OLDER / LOWER leaves):** **N** (uniform yellowing / V-shaped yellowing from leaf tip), **P** (purplish-red older leaves and weak roots — called the *"Key of Life"* because it powers ATP!), **K** (scorched/burnt leaf margins — called the *"Quality Nutrient"* and *"Traffic Policeman"* for opening/closing stomata), **Mg** (interveinal chlorosis on older leaves — Mg is the central atom of chlorophyll!), **Mo** (**Whiptail of cauliflower**).
- **Less Mobile Nutrients (symptoms appear first on YOUNG / UPPER leaves):** **S** (uniform yellowing of *young* leaves — looks like N deficiency, but at the top!), **Fe** (sharp interveinal chlorosis on young leaves while veins remain green), **Mn** (**Grey speck of oat**, **Marsh spot of pea**), **Zn** (**Khaira of rice**, **White bud of maize**, **Little leaf of citrus**), **Cu** (**Die-back & Exanthema of citrus**), **Cl**.
- **Immobile Nutrients (symptoms strike TERMINAL BUDS / GROWING TIPS & FRUITS):** **Ca** (hooked/dying terminal buds, **Blossom End Rot of tomato**, empty **pops** in groundnut) and **B** (death of growing point, **Hollow stem & Browning of cauliflower**, **Fruit cracking** in tomato/pomegranate/litchi, **Heart rot of sugarbeet**, **Hen & Chicken disorder of grape**, **Internal necrosis of aonla**).

#### 5. Organic Manures, Green Manuring and Biofertilizers

- **Bulky Organic Manures:** **Farmyard Manure (FYM)** typically supplies **0.5% N, 0.2% $\text{P}_2\text{O}_5$, and 0.5% $\text{K}_2\text{O}$** while improving soil structure and moisture holding. **Compost** is prepared via the **Indore method** (aerobic, by Albert Howard) or **Bangalore method** (anaerobic trench method, by **C.N. Acharya** — less nitrogen loss!). **Vermicompost** uses epigeic surface-feeding earthworms, especially ***Eisenia fetida*** (red wiggler), producing dark nutrient-rich castings (~1.5–2% N).
- **Concentrated Organic Manures:** Oilcakes (mustard, groundnut, castor, neem — **Neem cake** also acts as a natural nitrification inhibitor!), bone meal (rich in P), and blood meal.
- **Green Manuring (हरी खाद):** Ploughing tender green legume crops into the soil around flowering (~45–50 DAS). **In-situ green manuring** grows **Dhaincha (*Sesbania aculeata* / *S. rostrata*)** or **Sunhemp (*Crotalaria juncea*)** right in the field; **Green leaf manuring (ex-situ)** brings lopped leaves of ***Gliricidia*** or ***Pongamia*** from bunds or wastelands.
- **Biofertilizers (जैव उर्वरक):** Living beneficial microbes applied to seeds or soil:
  - ***Rhizobium*:** Symbiotic $\text{N}_2$-fixer in legume root nodules (crop-specific cross-inoculation groups!).
  - ***Azotobacter*:** Free-living aerobic $\text{N}_2$-fixer for non-legumes (wheat, cotton, vegetables, mustard).
  - ***Azospirillum*:** Associative $\text{N}_2$-fixer for $\text{C}_4$ cereals (sorghum, bajra, maize, sugarcane).
  - **Blue-Green Algae (BGA — *Nostoc, Anabaena*) & *Azolla pinnata*:** Water fern *Azolla* hosts *Anabaena azollae* in its leaf cavities, fixing 30–60 kg N/ha in flooded paddy!
  - **PSB (*Bacillus, Pseudomonas*):** Solubilize locked insoluble soil phosphorus into available forms.
  - **VAM / Arbuscular Mycorrhiza (*Glomus*):** Fungal threads extend root reach to mobilize **Phosphorus, Zinc, and soil water**.

#### 6. Chemical Fertilizers and Nutrient Conversions

| Fertilizer | Nutrient Content | Key Properties & Field Tip |
|---|---|---|
| **Urea** | **46% N** (amide form) | Highest-N solid organic synthetic fertilizer; **Biuret** limit $<1.5\%$ (soil), $<0.5\%$ (foliar spray); **Neem-Coated Urea** slows nitrification & cuts leaching |
| **Ammonium Sulphate** | **20.6% N + 24% S** | Acid-forming; best N source for flooded **rice** and acidic **tea** gardens |
| **CAN (Calcium Ammonium Nitrate)** | **25–26% N** (half $\text{NH}_4^+$, half $\text{NO}_3^-$) | Neutral reaction — affectionately called **"Kisan Khad"** |
| **SSP (Single Super Phosphate)** | **16% $\text{P}_2\text{O}_5$ + 12% S + 19% Ca** | Water-soluble P; excellent for **oilseeds & pulses** thanks to bonus S & Ca |
| **DAP (Di-Ammonium Phosphate)** | **18% N + 46% $\text{P}_2\text{O}_5$** | Most popular complex basal fertilizer |
| **MOP (Muriate of Potash — $\text{KCl}$)** | **60% $\text{K}_2\text{O}$** | Cheapest K source; **avoid in tobacco, potato, and grapes** (chloride harms leaf burning quality & starch!) |
| **SOP (Sulphate of Potash — $\text{K}_2\text{SO}_4$)** | **50% $\text{K}_2\text{O}$ + 17.5% S** | Safe premium K source for chloride-sensitive crops |

**Helpful Conversion Formulae:** $\text{P}_2\text{O}_5 = \text{P} \times 2.29$ (and $\text{P} = \text{P}_2\text{O}_5 \times 0.436$); $\text{K}_2\text{O} = \text{K} \times 1.20$ (and $\text{K} = \text{K}_2\text{O} \times 0.83$). To supply $100\text{ kg N/ha}$ through urea ($46\%$), a farmer applies $\frac{100}{46} \times 100 \approx 217\text{ kg urea/ha}$.

#### 7. Problem Soils, Reclamation and the Soil Health Card (12 Parameters)

| Problem Soil | $\text{pH}$ | $\text{EC (dS m}^{-1}\text{)}$ | $\text{ESP (\%)}$ | Other Name & Exact Reclamation Method |
|---|---|---|---|---|
| **Acidic Soil** | $<6.5$ | $<4$ | $<15$ | Found in heavy rainfall areas; reclaim by applying **Lime** ($\text{CaCO}_3$ / dolomite) |
| **Saline Soil** | $<8.5$ | **$>4$** | $<15$ | **White Alkali (*Solonchak*)** — white salt crust; reclaim by **flooding/leaching with good-quality water + subsurface drainage** (**NOT gypsum!**) |
| **Sodic / Alkali Soil** | **$>8.5$** | $<4$ | **$>15$** | **Black Alkali (*Solonetz*)** — dispersed clay, dark puddle crust; reclaim with **Gypsum ($\text{CaSO}_4 \cdot 2\text{H}_2\text{O}$)** or **Iron Pyrites** + leaching + **Dhaincha** green manure |
| **Saline-Sodic Soil** | $<8.5$ | **$>4$** | **$>15$** | High salts AND high sodium; apply **Gypsum first**, then leach salts carefully so soil does not disperse |

**Soil Health Card (SHC) Scheme** (launched **19 February 2015** from **Suratgarh, Rajasthan**) gives farmers a soil report card every 2 years testing **12 exact parameters**: **3 basic indicators** ($\text{pH}$, $\text{EC}$, Organic Carbon), **3 macronutrients** ($\text{N, P, K}$), **1 secondary nutrient** ($\text{S}$), and **5 micronutrients** ($\text{Zn, Fe, Cu, Mn, B}$).

**Caution:** Never apply **gypsum** to a purely **saline** soil — saline soils already have excess soluble salts, so only leaching and drainage wash them away. Gypsum is specifically needed for **sodic (alkali)** soils so $\text{Ca}^{2+}$ replaces harmful $\text{Na}^+$ on clay surfaces!
""",
    },
    "P04.A05": {
        "id": "P04.A05",
        "title": "Complete Horticulture — Fruits, Vegetables, Flowers, Spices, Plantation Crops and Preservation",
        "hindi": "संपूर्ण उद्यानिकी — फल, सब्जी, फूल, मसाले, प्लांटेशन फसलें एवं परिरक्षण",
        "visual": False,
        "searchTerms": [
            "orchard systems training pruning propagation mango banana citrus guava grape varieties",
            "tomato brinjal chilli onion cole cucurbit okra pea root crop cultivation",
            "climacteric maturity FSSAI jam jelly squash RTS KMS sodium benzoate",
        ],
        "markdown": r"""
Horticulture joins careful plant handling with food, nutrition, beauty and farm income. Because most crops are perishable and many fruits are vegetatively propagated, success depends on planting healthy material, shaping the plant correctly and harvesting at the right maturity.

#### 1. Orchard layout, training and pruning

In a **square system**, a tree stands at each corner of a square; it is simple and permits interculture in two directions. A **rectangular system** has wider between-row than within-row spacing. In a **hexagonal or triangular system**, every plant is equidistant from six neighbours and accommodates about 15% more plants than the square system at equal basic spacing. **Quincunx** is a square with a temporary filler at the centre; remove the filler before crowding. **Contour planting** follows level lines across sloping land and checks erosion. On flat land, an easy estimate is $\text{trees/ha}=10,000/(\text{row spacing in m}\times\text{plant spacing in m})$. Dig and refill pits with topsoil and mature manure well before planting; never set the graft below soil.

**Training** builds a safe, productive framework. **Central leader** retains one main trunk, as in apple; **modified central leader** develops a short leader followed by well-spaced scaffold limbs, as in mango and citrus; **open centre/vase** removes the central shoot to admit sunlight, as in peach and often ber. **Pruning** later removes dead, diseased, crossing, water-shoot and overcrowded wood. Heading shortens a shoot; thinning removes a shoot at its origin. Young branches are best selected with wide crotch angles, while large cuts should be clean and made at an appropriate branch collar. Rejuvenation of an old orchard means staged heading of old limbs, followed by thinning the numerous new shoots and restoring nutrition and plant protection.

#### 2. Vegetative propagation: why it is used

A seed may not reproduce the parent fruit cultivar. Vegetative methods keep the desired type true, often shorten the juvenile period and can combine a disease-free scion with an adapted rootstock. In a **cutting**, a stem, leaf or root forms a new plant; grape, pomegranate, fig, rose and many ornamentals are common examples. **Layering** roots a shoot while it remains attached to the parent: **air layering/gootee** suits litchi, while **stooling/mounding** suits guava and apple rootstocks. **Runners, suckers, slips, corms, bulbs and tubers** are natural propagules. Banana is commonly multiplied by healthy **sword suckers** or tissue-culture plantlets; pineapple by suckers and slips.

In **grafting**, two shoot pieces are joined; in **budding**, the scion is a single bud. Mango is widely propagated by **veneer grafting**, citrus by **T budding**, ber by budding or grafting, and apple by budding/grafting on selected rootstocks. Cambium contact, secure wrapping and suitable moisture are essential. **Tissue culture/micropropagation** grows plants aseptically on nutrient medium from small explants using meristem culture, callus, organogenesis or somatic embryogenesis. Its stages are establishment, multiplication, rooting and hardening. It gives rapid multiplication and, with indexing, clean planting material, but laboratory hygiene and nursery acclimatisation decide survival.

#### 3. Major Indian fruit crops

| Crop | Familiar cultivars | Propagation and a field clue |
|---|---|---|
| **Mango** (*Mangifera indica*) | Alphonso, Dashehari, Langra, Banganapalli, Kesar, Totapuri, Neelam | Veneer grafting; alternate bearing and spongy tissue are important production topics |
| **Banana** (*Musa*) | Grand Naine, Robusta, Rasthali, Poovan, Nendran | Sword suckers/tissue culture; propping, desuckering and bunch covering help |
| **Citrus** | Nagpur and Coorg mandarin, Kinnow, Mosambi, acid lime | Budding on adapted rootstocks; Kinnow is a King × Willowleaf mandarin hybrid |
| **Guava** | Allahabad Safeda, Lucknow-49 (Sardar), Lalit, Shweta | Air layering, stooling or grafting; winter crop usually has better quality than rainy crop |
| **Grape** | Thompson Seedless, Sonaka, Sharad Seedless, Bangalore Blue, Anab-e-Shahi | Hardwood cuttings or grafts; pruning, canopy care and girdling are cultivar-specific |
| **Pomegranate** | Bhagwa, Ganesh, Mridula, Ruby | Stem cuttings; fruit cracking follows irregular moisture and other stresses |
| **Papaya** | Pusa Dwarf, Pusa Majesty, Red Lady, Coorg Honey Dew | Seed; select plants according to sex form, with gynodioecious lines bearing female and bisexual plants |
| **Apple** | Red Delicious, Royal Delicious, Golden Delicious, Gala | Budding/grafting; most commercial cultivars need winter chilling and pollinisers |
| **Litchi** | Shahi, China, Bedana, Dehradun | Air layering; adequate moisture near harvest reduces cracking |
| **Pineapple** | Kew, Queen, Mauritius | Suckers, slips and crowns; flowering can be induced uniformly by approved growth-regulator schedules |
| **Ber** | Umran, Gola, Banarasi Karaka, Seb | Budding/grafting; rootstock seedlings are raised first |

Choose cultivars for the local temperature, rainfall, soil, market and polliniser requirement rather than by name alone.

#### 4. Vegetables, flowers, spices and plantation crops

**Tomato, brinjal and chilli** belong to **Solanaceae** and are transplanted from healthy nursery seedlings. Tomato types include Pusa Ruby, Pusa Rohini and Arka Rakshak; brinjal includes Pusa Purple Long and Pusa Kranti; chilli includes Pusa Jwala and G-4. Stake tomatoes where required, maintain steady moisture to limit blossom-end rot, and avoid planting related crops continuously in sick soil. **Onion** (*Allium cepa*) is raised by seed, seedlings, sets or bulbs depending on purpose; Agrifound Light Red, N-53 and Pusa Riddhi are examples. Cure bulbs after harvest before storage. **Cole crops**—cabbage, cauliflower, knol-khol, broccoli and Brussels sprouts—are mature-floral or leafy **Brassicaceae** vegetables. Cauliflower needs the correct temperature group; heat at curding causes defects. **Cucurbits** include cucumber, pumpkin, bottle gourd, bitter gourd, ridge gourd and melons. Most are vines with separate male and female flowers and need bees for pollination. **Okra** (*Abelmoschus esculentus*, Malvaceae) is picked tender, usually every few days. **Pea** is a cool-season legume; use support for tall types. **Potato, sweet potato, carrot, radish, beet and turnip** represent underground storage organs or enlarged roots: potato is a modified stem (**tuber**), sweet potato a tuberous root, while carrot and radish are tap roots.

Important flowers include rose, marigold, chrysanthemum, gladiolus, jasmine, tuberose and orchids. **Spices** include black pepper (perennial climber), cardamom, ginger and turmeric (rhizomes), chilli, coriander, cumin, fenugreek, clove, nutmeg and cinnamon. Identify the economic part: clove is a dried flower bud, cinnamon bark, and black pepper a dried berry. **Plantation crops** include tea, coffee, rubber, coconut, arecanut, cashew and cocoa. Tea and coffee use shade regulation and skillful pruning; rubber is tapped for latex; coconut and arecanut are tall palms suited to warm humid tracts.

#### 5. Maturity, ripening and fruit preservation

**Climacteric fruits** show a marked rise in respiration and ethylene during ripening: mango, banana, papaya, apple and guava. They can often be harvested mature but unripe and ripened later. **Non-climacteric fruits**—citrus, grape, pineapple, litchi and pomegranate—do not continue the same ripening pattern after harvest and should be picked at proper eating maturity. Maturity is judged by cultivar-specific days from flowering, ground and skin colour, size, firmness, seed colour, total soluble solids (TSS), acid ratio, specific gravity or ease of separation. Never depend on one sign for every fruit. Cool promptly, avoid injury, and use only permitted ripening practice; calcium carbide is not an approved fruit-ripening agent.

Preservation controls microbes, enzymes and oxidation through heat, sugar, acid, drying and hygienic packaging. **Jam** is a thick fruit-pulp product, **jelly** a clear gel from strained juice, **squash** a concentrated juice drink diluted before use, and **RTS** a ready-to-serve beverage. The familiar general examination values are: jam and jelly at least **65% TSS**; squash at least **25% fruit juice and 40% TSS**; RTS at least **10% fruit juice and 10% TSS**. Jam generally requires substantial fruit content, while jelly is based on clarified juice. Current manufacture and sale must meet the relevant **FSSAI product standard and additive limits**; the former Fruit Products Order (FPO) is no longer a separate food-licence system.

**Potassium metabisulphite (KMS)** releases sulphur dioxide, which checks microbes and oxidative browning, so it is especially useful for light-coloured juices and squashes. **Sodium benzoate** works as benzoic acid in acidic foods and mainly checks yeasts and bacteria; it does not bleach colour. Neither chemical excuses dirty fruit, poor hygiene or under-processing. Measure with accurate scales, use only the permitted concentration, keep records and follow current FSSAI limits rather than guessing from a household recipe.
""",
    },
    "P04.A06": {
        "id": "P04.A06",
        "title": "Complete Crop Protection — Entomology, Plant Pathology, Weed Science and Nematology",
        "hindi": "संपूर्ण फसल संरक्षण — कीट विज्ञान, पादप रोग विज्ञान, खरपतवार विज्ञान एवं सूत्रकृमि विज्ञान",
        "visual": False,
        "searchTerms": [
            "insect morphology metamorphosis crop pest symptoms rice wheat cotton stored grains biocontrol",
            "plant disease triangle fungal bacterial viral phytoplasma vectors famine weeds parasitic herbicides",
            "Meloidogyne Anguina ear cockle pesticide red yellow blue green ETL EIL",
        ],
        "markdown": r"""
Crop protection begins with correct diagnosis. A yellow leaf, hole or wilt is a symptom, not a complete identification. Inspect the whole field, roots, both leaf surfaces and recent weather; preserve a fresh specimen and seek local expert confirmation before treatment.

#### 1. Insect structure, development and agricultural orders

An adult insect has **head, thorax and abdomen**, one pair of antennae and normally three pairs of thoracic legs; wings occur on the mesothorax and metathorax. The cuticle forms an exoskeleton, spiracles open into respiratory tracheae, and an open circulatory system carries haemolymph. Mouthparts reveal damage: **biting-chewing** in grasshoppers and caterpillars; **piercing-sucking** in bugs, aphids and hoppers; **rasping-sucking** in thrips; **siphoning** in butterflies; **sponging** in houseflies; and **chewing-lapping** in honeybees. Incomplete development has egg, nymph and adult; nymphs resemble small adults. **Holometabolous** development has egg, larva, pupa and adult, as in butterflies, beetles and flies. Dragonflies have aquatic naiads and metallic-looking adults; silverfish develop without a striking metamorphosis.

**Orthoptera** includes grasshoppers and crickets; traditional **Isoptera** refers to termites, now placed within Blattodea. **Hemiptera** are bugs and sucking hoppers, aphids, scales and whiteflies. **Lepidoptera** includes moths and butterflies, whose larvae are caterpillars. **Coleoptera** are beetles and weevils with hardened forewings called elytra. **Diptera** have one functional wing pair and include flies and midges. **Hymenoptera** includes bees, wasps, ants and sawflies; **Thysanoptera** are thrips. This makes a caterpillar boring a boll very different from a beetle grub, even when both are called a “worm”.

#### 2. Pest and symptom guide

| Crop | Important pests and recognition |
|---|---|
| **Rice** | Yellow stem borer (*Scirpophaga incertulas*): dead heart in vegetative crop and white ear at heading; leaf folder (*Cnaphalocrocis medinalis*): folded, scraped leaves; brown planthopper (*Nilaparvata lugens*): circular hopperburn; gall midge (*Orseolia oryzae*): onion-like silver shoot |
| **Wheat** | Termites cut roots/plants; aphids suck ears and shoots; armyworm cuts leaves and ears; pink stem borer can cause dead hearts in late-sown fields |
| **Maize/sorghum** | Fall armyworm (*Spodoptera frugiperda*): ragged whorl windows, fresh sawdust-like frass; stem borer (*Chilo partellus*): shot holes and dead heart; shoot fly (*Atherigona soccata*): central leaf dries, especially on late-sown sorghum |
| **Cotton** | American bollworm (*Helicoverpa armigera*) bores squares and bolls; pink bollworm (*Pectinophora gossypiella*) causes rosette flowers and stained, locule-bored bolls; jassids turn leaf margins yellow-brown; whiteflies excrete honeydew and transmit cotton leaf curl virus |
| **Sugarcane** | Early shoot borer: dead heart, often at basal internodes; top borer (*Scirpophaga excerptalis*): bunchy top; internode borer: bored internodes with frass; Pyrilla sucks sap and supports sooty mould |
| **Mustard/pulses** | Mustard aphid (*Lipaphis erysimi*) colonies distort tender shoots and siliquae; sawfly larvae eat leaves; painted bug sucks seedlings. Gram pod borer bores pods; tur pod fly (*Melanagromyza obtusa*) damages seeds inside pods; *Maruca vitrata* webs flowers and pods; bruchids make round exit holes in stored pulses |
| **Vegetables** | Brinjal shoot and fruit borer (*Leucinodes orbonalis*); tomato fruit borer (*Helicoverpa*); diamondback moth (*Plutella xylostella*) on cole crops; chilli thrips curl leaves; red pumpkin beetle attacks seedlings; fruit flies sting cucurbit fruits; hadda beetles scrape solanaceous leaves |
| **Stored grain** | Rice weevil (*Sitophilus oryzae*) and lesser grain borer (*Rhyzopertha dominica*) are internal grain feeders; khapra beetle (*Trogoderma granarium*) larvae and cast skins contaminate grain; rust-red flour beetle is a secondary feeder; pulse beetle (*Callosobruchus chinensis*) develops inside pulses |

#### 3. Biological control and integrated decisions

**Trichogramma** wasps parasitise pest eggs; different species are released against particular borers. **Nuclear polyhedrosis virus (NPV)** preparations are host-specific viral biopesticides, such as HaNPV for *Helicoverpa* and SlNPV for *Spodoptera litura*. **Bt** (*Bacillus thuringiensis*) produces insecticidal proteins; target larvae must ingest a suitable formulation. **Beauveria bassiana** is an entomopathogenic fungus that infects insects through the cuticle. **Epiricania melanoleuca** is an external parasitoid of sugarcane Pyrilla. **Trichoderma** is an antagonistic fungus used against several soil-borne plant pathogens—not an insect parasite. Conserve predators and parasitoids by avoiding unnecessary broad-spectrum sprays.

#### 4. Plant disease triangle and major diseases

An infectious disease needs a **susceptible host, virulent pathogen and favourable environment**; sufficient time turns this triangle into a practical disease tetrahedron. **Rice blast** (*Pyricularia oryzae*) gives spindle-shaped grey centres; bacterial leaf blight (*Xanthomonas oryzae* pv. *oryzae*) gives water-soaked lesions turning straw-coloured from leaf tips/margins. Rice tungro requires both **RTBV and RTSV**, carried mainly by green leafhoppers. Wheat **black/stem, brown/leaf and yellow/stripe rusts** are caused respectively by *Puccinia graminis* f. sp. *tritici*, *P. triticina* and *P. striiformis*. **Loose smut** (*Ustilago tritici*) replaces the ear with spores and is internally seed-borne; Karnal bunt is caused by *Tilletia indica*.

Potato **late blight** (*Phytophthora infestans*) causes water-soaked leaf lesions and tuber rot; early blight (*Alternaria solani*) gives target-board rings. The Irish famine of the 1840s is linked with late blight, while the **Bengal famine of 1943** was aggravated by a severe rice brown-spot epidemic caused by *Bipolaris oryzae*. Potato brown rot (*Ralstonia solanacearum*) causes wilt and bacterial ooze. Sugarcane **red rot** (*Colletotrichum falcatum*) gives reddened internodal tissue with crosswise white patches; smut (*Sporisorium scitamineum*) produces a black whip; grassy shoot is phytoplasma-associated. Citrus canker is bacterial (*Xanthomonas citri* pv. *citri*); citrus greening is associated with *Candidatus* Liberibacter and spread by Asian citrus psyllid (*Diaphorina citri*). Citrus tristeza virus is aphid-borne. Papaya ringspot potyvirus spreads non-persistently through aphids; papaya and tomato leaf curl viruses are whitefly-borne. Brinjal little leaf is a phytoplasma disease transmitted by leafhoppers. Banana bunchy top virus travels with infected suckers and the banana aphid, while Panama wilt is caused by *Fusarium oxysporum* f. sp. *cubense*.

Manage with healthy seed/planting material, resistant cultivars, rotation, field sanitation, drainage or irrigation correction, vector control where justified and locally registered chemicals. Pathogen identity matters: an antibiotic or fungicide cannot cure every viral or phytoplasma disease.

#### 5. Weeds, nematodes and safe pesticide reading

Weeds are annual, biennial or perennial; grasses, sedges or broadleaf plants; kharif, rabi or summer species; and terrestrial or aquatic. *Cyperus rotundus* (purple nutsedge) is a perennial sedge, *Echinochloa crus-galli* mimics rice, *Phalaris minor* infests wheat, and *Parthenium hysterophorus* is congress grass. **Cuscuta** is a total stem parasite, **Orobanche** a total root parasite of mustard and tobacco, **Striga** a green semi-parasite on cereal roots, and **Loranthus** a semi-parasitic stem/branch parasite of fruit trees. **2,4-D** is a selective systemic synthetic auxin for broadleaf weeds in cereals; **atrazine** is mainly a pre-/early post-emergence photosystem-II herbicide in maize; **pendimethalin** is a pre-emergence inhibitor of cell division; **glyphosate** is a non-selective systemic EPSPS inhibitor; **paraquat** is a fast contact herbicide. Use only a currently registered product and its label—crop, weed stage, water, protective equipment, disposal instructions and harvest interval cannot be replaced by a general dose. Scout representative spots weekly and record counts.

Root-knot nematodes (*Meloidogyne*) cause root galls and above-ground nutrient/water stress; females induce giant feeding cells, and second-stage juveniles are infective. **Ear cockle of wheat** is caused by *Anguina tritici*, whose seed galls replace grains. Rotation with non-hosts, clean seed, resistant cultivars and solarisation/root sanitation help in suitable settings. Pesticide labels carry toxicity triangles: **red—extremely toxic; yellow—highly toxic; blue—moderately toxic; green—slightly toxic**. Finally, **Economic Injury Level (EIL)** is the pest density at which damage cost equals control benefit; **Economic Threshold Level (ETL)** is the lower, action-triggering density that allows time to stop the pest crossing EIL.
""",
    },
    "P04.A07": {
        "id": "P04.A07",
        "title": "Complete Animal Husbandry, Dairy Science, Poultry, Fisheries and Apiculture",
        "hindi": "संपूर्ण पशुपालन, डेयरी विज्ञान, मुर्गी पालन, मत्स्य पालन एवं मधुमक्खी पालन",
        "visual": False,
        "searchTerms": [
            "indigenous cattle buffalo goat sheep breeds nutrition gestation estrus artificial insemination diseases",
            "milk FSSAI LTLT HTST UHT lactometer Gerber MBRT phosphatase poultry breeds",
            "composite fish culture six carps Apis dorsata florea cerana mellifera apiculture",
        ],
        "markdown": r"""
Animal enterprises convert fodder, crop by-products and household effort into milk, eggs, meat, fibre, manure and regular income. Good production rests on clean water, balanced feed, dry housing, timely breeding, vaccination and prompt veterinary attention—not on breed name alone.

#### 1. Cattle, buffalo, goat and sheep breeds

Indigenous **milch cattle** include **Gir** (Gujarat; convex forehead and drooping ears), **Sahiwal** (reddish, adapted to heat) and **Red Sindhi**. **Dual-purpose** breeds give useful milk and bullock work: **Hariana, Ongole, Kankrej and Tharparkar**. Noted **draught breeds** include **Hallikar, Amritmahal, Kangayam, Khillari, Nagori and Malvi**. Exotic dairy cattle include **Holstein-Friesian**, valued for high milk volume; **Jersey**, smaller and noted for high milk fat; and **Brown Swiss**. Crossbreeding must retain heat tolerance, fertility and a feed supply suitable for the animal's production level.

Important buffaloes are **Murrah** (jet black with tightly curled horns), **Bhadawari** (known for high fat), **Surti** (medium build and sickle-shaped horns), **Mehsana** (developed from Surti and Murrah ancestry), and **Jaffarabadi** (heavy body with broad drooping horns). Nili-Ravi and Nagpuri are also recognised Indian buffalo breeds.

Goats include **Jamunapari** (large Roman nose and long pendulous ears), **Beetal, Barbari, Sirohi, Osmanabadi, Malabari** and the prolific **Black Bengal**. **Chegu/Changthangi** produces pashmina fibre; **Angora** produces mohair. Sheep can be remembered by product and region: **Nellore and Deccani** for meat; **Marwari and Jaisalmeri** largely for carpet wool; **Gaddi and Bhakarwal** in hills; and **Kashmir Merino** for improved apparel wool. Breed suitability must match pasture, climate and market.

#### 2. Nutrition, reproduction and artificial insemination

A ration supplies dry matter, energy, protein, fibre, minerals, vitamins and water. Ruminants have **rumen, reticulum, omasum and abomasum**. Microbes ferment roughage to volatile fatty acids—mainly acetate, propionate and butyrate—and synthesise microbial protein. Acetate supports milk-fat formation; propionate is a major glucose precursor. **Total Digestible Nutrients (TDN)** estimates digestible energy-bearing feed components, while **Digestible Crude Protein (DCP)** describes usable crude protein. Divide allowance into **maintenance and production** requirements. Calcium and phosphorus support bones and milk; salt and clean water are essential. Non-protein nitrogen such as urea requires cautious, limited mixing in ruminant diets and is unsuitable for simple-stomached animals. Never treat a feed chart as a substitute for body-condition and local feed-value assessment.

Typical gestation is **cow about 280–285 days; buffalo about 300–310 days; ewe and doe about 145–150 days; sow 114 days; mare about 330–345 days**. Cattle and buffaloes commonly show oestrus at roughly 21-day intervals, does around 21 days and ewes around 17 days, with individual and seasonal variation. In artificial insemination, healthy animals are detected in standing heat and inseminated at the recommended time, generally near the end of standing heat or within several hours afterwards. Frozen semen is stored in liquid nitrogen at **−196°C**, thawed correctly and deposited in the uterine body by the recto-vaginal technique. Hygiene, accurate heat detection and records of sire, date and repeat breeding matter as much as the procedure.

#### 3. Important livestock and poultry diseases

| Disease | Main cause and warning signs | Prevention principle |
|---|---|---|
| **Foot-and-mouth disease** | Virus of cloven-hoofed animals; fever, salivation and mouth/foot vesicles | Vaccination, movement control and biosecurity; notify suspected cases |
| **Haemorrhagic septicaemia (HS)** | *Pasteurella multocida*; acute fever, swelling and septicaemia, often in buffaloes | Pre-monsoon vaccination and rapid veterinary response |
| **Black quarter (BQ)** | *Clostridium chauvoei*; hot then cold crepitant swelling of heavy muscles in young cattle | Vaccination and proper carcass disposal |
| **Anthrax** | *Bacillus anthracis*; sudden death and unclotted dark blood; zoonotic spore disease | Vaccinate endemic areas; **do not open the carcass** |
| **Brucellosis** | *Brucella abortus* in cattle; late abortion and fertility losses; zoonotic | Testing, vaccination policy, hygiene around aborted material |
| **Mastitis** | Mainly bacterial udder infection; clots, altered milk, heat/pain or subclinical cell rise | Clean milking, teat care, California Mastitis Test and culture-guided treatment |
| **Ranikhet/Newcastle disease** | Viral respiratory, nervous and production disease of poultry | Chick vaccination, often B1 followed by LaSota programmes, with biosecurity |
| **Coccidiosis** | *Eimeria* protozoa; bloody droppings, weakness and enteritis in chicks | Dry litter, hygiene, coccidiosis vaccine or prescribed anticoccidials |

Vaccine type, age, route and withdrawal period must follow the current veterinary schedule. Milk sick or treated animals separately according to the veterinarian's withdrawal advice.

#### 4. Milk quality and processing

Milk contains water, fat, protein (largely casein and whey proteins), lactose and minerals. Buffalo milk generally has more fat than cow milk. General FSSAI minimums commonly cited are **cow milk 3.5% fat and 8.5% SNF; buffalo milk 6.0% fat and 9.0% SNF; standardised milk 4.5% fat and 8.5% SNF; toned milk 3.0%/8.5%; double-toned milk 1.5%/9.0%; skimmed milk not more than 0.5% fat and at least 8.7% SNF**. Always apply the current standard relevant to the product and jurisdiction.

**LTLT pasteurisation** uses **63°C for 30 minutes**, **HTST** about **72°C for 15 seconds**, and **UHT** roughly **135–150°C for a few seconds**, followed by aseptic packaging for long shelf life. Time and temperature are paired. A **lactometer** estimates specific gravity and can flag gross watering or skimming, but cannot alone prove adulteration. The **Gerber test** measures fat using sulphuric acid and amyl alcohol in a butyrometer. **MBRT** records how quickly microbes reduce methylene blue: faster reduction usually signals heavier contamination. The **phosphatase test** checks adequate pasteurisation because alkaline phosphatase is inactivated by proper heating; a positive result suggests inadequate heating or raw-milk contamination. Clean milking and rapid chilling support all these tests.

Housing should provide shade, ventilation, a dry non-slip floor and enough trough and resting space. Dispose of manure through covered storage, composting or biogas-linked use, keeping effluent away from wells and watercourses. New animals need observation and separation before joining the herd; visitors, shared equipment and vehicles can carry infection. Record births, services, milk, feed, disease and treatment for each animal. These records reveal repeat breeders, falling production and uneconomic feeding early. Discuss persistent problems promptly.

#### 5. Poultry, composite fish culture and bees

**White Leghorn** is the principal light-bodied layer breed; **Rhode Island Red** and **Plymouth Rock** are dual-purpose/foundation breeds; broilers commonly combine **Cornish** growth with **White Plymouth Rock** maternal traits. **Aseel** is an Indian game/meat breed, and **Kadaknath** is known for dark tissues. Chicks need brooding warmth, clean litter, balanced starter-grower-layer or broiler feeds, fresh water and vaccination.

Composite freshwater fish culture combines six compatible carps: Indian **catla** (surface feeder), **rohu** (column feeder) and **mrigal** (bottom feeder), with Chinese-origin **silver carp** (surface phytoplankton feeder), **grass carp** (vegetation feeder) and **common carp** (bottom omnivore). Their different feeding niches use pond food efficiently. Pond preparation, liming and manuring according to soil/water tests, suitable stocking ratio, aeration and periodic growth sampling are essential. Induced breeding uses broodstock conditioning and hormonal/pituitary methods, followed by hatchery care of spawn, fry and fingerlings.

Four principal honeybees are **Apis dorsata** (giant/rock bee, open single comb), **A. florea** (little bee), **A. cerana indica** (Indian hive bee) and **A. mellifera** (European bee, widely managed for higher honey yields). A colony has a laying queen, male drones and sterile female workers. Workers gather nectar and pollen and produce wax; bees also provide propolis, royal jelly and crucial crop pollination. Place colonies near clean water and diverse forage, avoid pesticide exposure and inspect calmly without crushing bees.
""",
    },
    "P04.A08": {
        "id": "P04.A08",
        "title": "Agricultural Economics, Farm Management, Extension, Schemes, Acts and Global Institutions",
        "hindi": "कृषि अर्थशास्त्र, फार्म प्रबंधन, प्रसार, योजनाएँ, अधिनियम एवं वैश्विक संस्थान",
        "visual": False,
        "searchTerms": [
            "diminishing equimarginal returns farm budgeting APMC eNAM CACP MSP NABARD KCC cooperatives",
            "extension adoption adopter Etawah CDP NES IADP T&V Lab to Land KVK ATMA",
            "PM KISAN PMFBY PMKSY PKVY SHC MIDH RKVY NFSM Digital Agriculture Mission acts institutions",
        ],
        "markdown": r"""
Farm economics asks how limited land, labour, water and capital can meet family and social goals. Extension then carries useful knowledge through dialogue, while markets, laws and public schemes shape the farmer's real choices.

#### 1. Production laws and farm management

The **Law of Diminishing Returns (Law of Variable Proportions)** states that, with technology and some inputs fixed, adding successive units of one variable input first raises total product at increasing or steady rates and eventually raises it at a decreasing rate; excessive use can reduce total product. Follow three measures: **Total Physical Product (TPP)**, **Average Physical Product (APP = TPP/input)** and **Marginal Physical Product (MPP = change in TPP/change in input)**. In Stage I, APP rises and the fixed input is underused; Stage III has negative MPP and wasted variable input. The rational economic region is **Stage II**, where MPP is falling but remains positive. The exact profit-maximising input level is where the value of marginal product equals marginal input cost.

The **Principle of Equi-marginal Returns** allocates a limited input among enterprises so that the last rupee earns approximately equal marginal returns in each use. For least-cost production of two substitutable inputs, adjust until their technical rate of substitution equals their price ratio. **Opportunity cost** is the return forgone from the next best alternative; **fixed costs** such as land revenue and depreciation continue in the short run, while **variable costs** such as seed and hired labour change with output. **Gross margin = gross returns − variable costs**. Full-enterprise accounting must also include fixed costs, family labour and owned capital.

**Farm budgeting** compares plans before money is spent. A **whole-farm budget** evaluates the complete farm; **partial budgeting** evaluates a small change through added returns, reduced costs, reduced returns and added costs; **enterprise budgeting** examines one crop or animal activity. Important farming types include subsistence and commercial, intensive and extensive, irrigated and dryland, specialised, diversified and mixed. **Mixed farming** combines crops and livestock on one farm; **diversified farming** has several enterprises so no single one dominates. Systems may be arable, pastoral, ranching, plantation, shifting or settled cultivation. Choice depends on soil, rainfall, capital, labour, tenure, technology, market, risk and family goals.

#### 2. Markets, prices, credit and cooperation

**Agricultural Produce Market Committees (APMCs)** regulate notified market yards under state law, including market fees, transactions and dispute handling. **e-NAM**, launched in **2016**, is a national electronic trading network linking existing mandis through online bidding, grading information and payment arrangements; physical quality, logistics and assaying still matter. The **Commission for Agricultural Costs and Prices (CACP)** recommends Minimum Support Prices after considering costs, demand-supply and related factors; the Government takes the final decision. MSP currently covers **22 mandated crops plus Fair and Remunerative Price (FRP) for sugarcane**, commonly remembered as **22+1**.

The 22 comprise **14 kharif crops**—paddy, jowar, bajra, ragi, maize, arhar, moong, urad, groundnut, sunflower seed, soybean, sesamum, niger seed and cotton; **six rabi crops**—wheat, barley, gram, masur, rapeseed/mustard and safflower; and **two commercial crops**—jute and copra. Sugarcane FRP is treated separately. MSP is not a universal legal guarantee that every transaction occurs at that price. Cost concepts also differ: **A2** covers paid-out costs, **A2+FL** adds imputed family labour, and **C2** is more comprehensive, including rental/interest values of owned land and fixed capital.

**NABARD**, established on **12 July 1982** on the B. Sivaraman Committee recommendation, is the apex development bank for agricultural and rural refinance, development and supervision—not an ordinary farmer-facing crop-loan counter. **Kisan Credit Card (KCC)**, introduced in **1998**, gives eligible farmers timely revolving short-term credit for cultivation and eligible allied activities through financial institutions. Cooperatives pool member resources under democratic control. India's cooperative credit law began with the **Cooperative Credit Societies Act, 1904**. The Anand milk pattern links village societies, district unions and state federations; **AMUL** and **Operation Flood**, associated with V. Kurien and NDDB, demonstrate producer ownership with professional procurement, processing and marketing.

#### 3. Extension education and programme history

Agricultural extension is voluntary, problem-oriented education that helps people identify needs and make informed decisions. Good communication joins **source, message, channel, receiver, feedback and noise**. Use demonstrations, farm visits, local language and listening. A method demonstration shows **how** to perform an operation; a result demonstration compares **worth** through outcomes. Common adoption stages are **awareness/ knowledge → interest/persuasion → evaluation/decision → trial/implementation → adoption/confirmation**. Rogers' adopter categories are **innovators 2.5%, early adopters 13.5%, early majority 34%, late majority 34%, laggards 16%**. They describe relative timing within a social system, not the intelligence of farmers.

**Etawah Pilot Project (1948)**, led by Albert Mayer, tested integrated rural development in Uttar Pradesh. The **Community Development Programme (CDP)** began on **2 October 1952**, followed by **National Extension Service (NES) in 1953**. **Intensive Agricultural District Programme (IADP, 1960)** used a package of improved practices in selected districts; the Training and Visit (**T&V**) system popularised by Daniel Benor strengthened regular worker training and farmer contact. **Lab-to-Land (1979)** marked ICAR's Golden Jubilee by taking technology to selected farm families. The first **Krishi Vigyan Kendra (KVK)** opened at **Puducherry in 1974 under TNAU**, following the Mohan Singh Mehta Committee. KVKs conduct on-farm testing, frontline demonstrations and vocational training. **Agricultural Technology Management Agency (ATMA)** supports decentralised, farmer-oriented extension planning at district level with farmer and stakeholder participation.

#### 4. Schemes, laws and global institutions

**PM-KISAN (2019)** provides ₹6,000 per year to eligible landholding farmer families in three instalments, subject to notified exclusions. **PMFBY (2016)** caps farmers' premium at **2% for kharif food/oilseed crops, 1.5% for rabi food/oilseed crops and 5% for commercial/horticultural crops**, with actuarial balance borne as specified and notified risk assessment. **PMKSY (2015)** combines water-access and water-use efforts, including “Per Drop More Crop”. **PKVY (2015)** promotes cluster-based organic farming and certification support; **Soil Health Card (2015)** supplies soil-test-based nutrient advice; **MIDH (2014)** supports holistic horticulture; **RKVY (2007)** strengthens state investment in agriculture and allied sectors; **NFSM (2007)** supports foodgrain and nutri-cereal productivity through approved components. The **Digital Agriculture Mission**, approved in **2024**, builds digital public infrastructure including AgriStack, farmers' registries and decision-support systems; eligibility and implementation must be checked in current official guidelines.

The **Seeds Act, 1966** provides seed labelling, analysis, inspection and voluntary certification for notified kinds and varieties. The **Protection of Plant Varieties and Farmers' Rights Act, 2001 (PPV&FR)** protects registered plant varieties while recognising breeders, farmers and researchers; farmers retain specified rights to save, use, sow and exchange farm-saved seed, but not to sell it as branded seed of the protected variety. The **Insecticides Act, 1968** regulates import, manufacture, sale, transport, distribution and use to prevent risks to humans and animals. The **Biological Diversity Act, 2002**, creates access, conservation and benefit-sharing arrangements through the National Biodiversity Authority, State Boards and local Biodiversity Management Committees; the **2023 amendment** changes provisions including access procedures and treatment of specified domestic AYUSH users. The **Food Safety and Standards Act, 2006** establishes FSSAI and a unified food-safety framework.

Global organisations to locate correctly are **FAO (Rome, 1945)**, **World Food Programme (Rome, 1961)**, **IFAD (Rome, 1977)**, **World Bank Group (Washington, DC)**, **WTO (Geneva, 1995)** and **CGIAR**, a global agricultural research partnership. International crop centres include **CIMMYT** (maize/wheat, Mexico), **IRRI** (rice, Philippines), **ICRISAT** (dryland crops, Hyderabad), **IITA** (tropical agriculture, Ibadan), **CIP** (potato, Lima) and **ICARDA** (dry areas). Their research, standards, finance and humanitarian roles should not be confused.
""",
    },
})


AGRI_ELABORATIONS: Dict[str, str] = {
    "P04.T01.S02": r"""
#### Agro-meteorology: reading weather with the crop

**Weather** is the short-term state of the atmosphere; **climate** is its long-term pattern for a place. Agro-meteorology connects rainfall, radiation, temperature, humidity, wind and evaporation with sowing, crop growth, pests, irrigation and harvest. A standard observation site should be open and representative, without shade, buildings or a nearby concrete surface distorting readings.

Thermometers screen out direct sunlight in a **Stevenson screen** while allowing ventilation. Maximum and minimum thermometers record daily extremes; dry- and wet-bulb readings in a psychrometer estimate humidity. A **rain gauge** measures depth of rainfall, an **anemometer** wind speed, a **wind vane** direction, a **barometer** atmospheric pressure and a **Campbell–Stokes recorder** bright sunshine. A soil thermometer reports temperature at a stated depth. An evaporation pan indicates open-water loss, but crop water use is not equal to pan evaporation. Always note instrument, exposure, units and observation time.

**Reference evapotranspiration (ET₀)** describes atmospheric water demand for a standard reference surface. A crop coefficient links it with crop evapotranspiration, commonly written $ET_c=K_cET_0$. Values vary with crop stage and local method, so an irrigation schedule also needs effective rainfall, soil storage and system efficiency. **Growing degree days** accumulate useful temperature above a crop-specific base and help compare developmental progress; they do not make all cultivars develop identically under water or nutrient stress.

Weather supports regular farm decisions. Rain forecasts guide spray and harvesting windows; temperature and humidity help disease warnings; heat forecasts guide sowing and livestock protection. A **meteorological drought** concerns rainfall deficit, while **agricultural drought** is inadequate soil water for the crop. Long dry spells can therefore harm crops even when an annual total looks ordinary. Microclimates also differ: bund trees may reduce wind, bare soil warms quickly, and low pockets may collect frost.

Use India Meteorological Department agro-advisories with actual field observations and the forecast's stated period. Forecasts express probabilities and can change. They support preparation rather than guarantee that rain, frost or a pest outbreak will occur.
""",
    "P04.T01.S03": r"""
#### Dryland farming and agroforestry

Dryland agriculture makes productive use of rainfall where irrigation is absent or limited. Traditional teaching often distinguishes **dry farming** in lower-rainfall, mainly arid conditions from **dryland farming** in somewhat higher-rainfall semi-arid conditions. **Rainfed farming** is the broader practical term: yield depends on stored and current rainfall. Always consult the rainfall range used in the selected textbook or regional package rather than treating one number as universal.

The central aim is to receive, store and use water efficiently. Contour and graded bunds, vegetative barriers, contour sowing and broad beds slow runoff where appropriate. A dead furrow or tied ridge may retain water on suitable level land; a safe outlet is needed where intense rain could breach structures. Timely tillage breaks weeds before they consume stored moisture. Surface mulch reduces evaporation and protects soil, while early sowing, suitable plant population, drought-tolerant varieties and balanced—not excessive—fertilisation improve water use. From ridge to valley, a **watershed plan** connects drainage-line safety, common land and individual fields.

Alternate land use recognises that annual cropping is unsuitable on every patch. Shallow or erosion-prone areas may serve pasture, fodder shrubs, fruit trees or silvopasture better than frequent cultivation. **Agroforestry** deliberately manages woody perennials with crops, animals or both. **Agrisilviculture** combines trees with crops; **silvopasture** combines trees, pasture and livestock; **agrosilvopastoral systems** contain all three. Alley cropping grows crops between periodically pruned hedges. Taungya intercrops young forest plantations until closure, while home gardens arrange several canopy layers near dwellings.

Trees can yield fodder, fruit, fuel and timber and reduce wind erosion, but they also compete for light, nutrients and water. Species, spacing, pruning and root management must fit local rainfall and farm needs. A dark, dense boundary or high-water-demand tree is not automatically beneficial.

Judge the system by crop and tree yield, survival, water balance, labour and income over several years. **Land Equivalent Ratio** compares yields of intercropped components with sole stands; a value above one indicates a land-productivity advantage under those measured conditions, not proof of higher profit.
""",
    "P04.T01.S04": r"""
#### Soil testing and fertility management

A laboratory result is useful only when the sample represents the field. Divide areas with visibly different soil, slope, crop history or management into separate sampling units. Walk a zigzag path, collect many small cores at the appropriate plough-layer depth, remove surface litter and mix the cores thoroughly. Reduce the composite by quartering to the quantity requested by the laboratory. Avoid bunds, manure heaps, fertiliser bands, wet patches and freshly amended spots unless those unusual places are deliberately sampled as a separate problem.

Use a clean tool and bag. Air-dry the soil in shade as directed, label field, date, depth and previous crop, and request the intended analysis. A routine report commonly includes **pH, electrical conductivity, organic carbon and available N, P and K**, with sulphur and micronutrients added where required. Electrical conductivity indicates soluble salts. Organic carbon is not the same as total organic matter; the old conversion multiplies carbon by about 1.724, although that factor is approximate. Lime requirement needs a suitable buffer test rather than pH alone.

Recommendations must connect laboratory values with calibration for the crop and region, expected yield, previous crop, manure, irrigation and nutrient already present. **Integrated Nutrient Management** combines mineral fertiliser with FYM/compost, crop residues, green manure, legumes and appropriate biofertiliser. Biofertilisers supplement biological processes; they do not replace every nutrient removed in a large harvest.

Apply the right source at the right rate, place and time. Nitrogen is commonly split to reduce losses, while phosphorus placement near the rooting zone can improve access. Correct sulphur and micronutrients only from evidence, because excess can cause toxicity. Pulse rotation adds biologically fixed nitrogen only when nodulation is active, but harvesting still removes nutrients.

Treatment differs by problem: agricultural lime neutralises acidity; gypsum supplies calcium to displace sodium in suitable sodic soils; saline soils mainly need drainage and leaching with good-quality water. After reclamation, continue organic matter management and monitoring. Retain each report for comparison, resample consistently, and avoid adding fertiliser merely because last year's bag remains.
""",
    "P04.T01.S05": r"""
#### Integrated Farming Systems

An **Integrated Farming System (IFS)** deliberately links two or more farm enterprises so that their land, labour, water, residues, knowledge and cash flows complement one another. A farm that simply owns unrelated cows and fields is not fully integrated. Integration appears when crop by-products become feed or compost safely, animal manure returns nutrients to fields, legumes support soil fertility, and family labour shifts among activities through the year.

Components can include cereals, pulses, oilseeds, vegetables, fruit trees, fodder, agroforestry, dairy, goats, poultry, ducks, fish, bees, mushrooms and biogas. A small farm might combine foodgrain, a fodder strip, dairy cattle, composting and a kitchen garden. A suitable pond area may support fish and duck activity with well-managed nutrient inputs, while a water-short farm may choose small ruminants and drought-tolerant fodder instead. Local resources decide the design; a model should not be copied merely because it works elsewhere.

IFS can spread price and weather risk, provide staggered income, recycle biomass and supply family food. It also needs investment, fencing, veterinary care, skilled management and markets for several products. Crop residues may be wanted simultaneously as feed, mulch, bedding and fuel. Manure does not create nitrogen from nothing, and transporting material from one farm merely shifts nutrients. Keep a simple nutrient and water budget instead of calling every recycling loop closed.

Biosecurity and food safety remain essential. Prevent raw manure from contaminating fresh produce or drinking water, protect ponds from pesticide runoff, isolate sick animals and respect feed, slaughter and milk-withdrawal rules. Tree–crop competition, mosquito risk around neglected water and labour overload also require attention.

Evaluate the whole household rather than one crop's yield. Useful measures include net return over the year, gross margin each month, calorie and protein output, employment days, water productivity and income variability. Land Equivalent Ratio helps compare combined crops with sole cropping, but animal welfare and environmental effects need separate measures. Start with a few compatible enterprises, record inputs and outputs, and expand only after the recycling and marketing arrangements work.
""",
    "P04.T01.S06": r"""
#### Climate change and Indian agriculture

Climate change is a sustained shift in climate conditions, including warming and altered rainfall, rather than one unusual season. Greenhouse gases trap outgoing heat. Indian agriculture both experiences the effects and contributes emissions: methane comes from enteric fermentation in ruminants and continuously flooded rice systems, while nitrous oxide is linked with nitrogen transformations in soils and fertiliser management. Carbon dioxide comes from energy use and land-use change as well as many other sectors.

Effects differ by crop and region. Higher temperature can shorten grain filling, increase evaporation and expose wheat to **terminal heat**. Rice and other crops can suffer poor flowering or grain set during heat events. More intense rain increases erosion and waterlogging, while longer dry spells deepen moisture stress. Coastal salinity, glacier and river-flow changes, shifting pest ranges and heat stress in animals add further risks. Increased carbon dioxide can stimulate some **C₃** plants under adequate water and nutrients, but this does not cancel heat and drought damage or guarantee unchanged grain protein and micronutrients.

**Adaptation** reduces harm from climate effects. Examples include stress-tolerant and suitably short-duration cultivars, adjusted sowing dates, crop diversification, drainage, watershed work, mulching, micro-irrigation and local agro-advisories. Alternate wetting and drying in rice needs careful water control and measurement. Shade, ventilation, cool water and adjusted feeding reduce livestock heat load. Weather-index or crop insurance addresses some financial risk but cannot replace prevention or compensate every kind of loss.

**Mitigation** reduces emissions or increases carbon storage. Efficient nitrogen use, improved ration and manure management, reduced residue burning, renewable energy, agroforestry and soil organic matter can contribute. A practice may have trade-offs: drying rice fields can reduce methane but mismanaged nitrogen may increase nitrous oxide, while a tree plantation can compete for scarce water.

Good planning uses local observations, long-term records and downscaled projections rather than blaming every failure on climate change. Compare yield stability, water, income and emissions together. Early-warning systems, seed security, community water planning and strong extension help farmers turn scientific adaptation options into workable field decisions.
""",
    "P04.T01.S07": r"""
#### Diversity of major crop groups

Crop diversity can be classified by use, season, climate, plant family or economic part. These systems overlap: soybean is botanically a pulse but is frequently handled as an oilseed, while maize can serve as grain, green fodder, silage or a vegetable at baby-corn stage.

**Cereals and millets** are grasses of **Poaceae** whose dry one-seeded fruit is a caryopsis. Rice, wheat, maize, sorghum, pearl millet and barley are major cereals. Ragi, foxtail, little, kodo, proso and barnyard millets broaden adaptation to difficult environments. Wheat and barley are important rabi cereals; rice and most millets are grown mainly in kharif, although irrigation and region can alter the calendar.

**Pulses** include chickpea, pigeonpea, lentil, mung, urd, field pea, cowpea and lathyrus, mostly in **Fabaceae**. Their protein-rich seeds complement cereal diets, and active root nodules can fix atmospheric nitrogen. Major **oilseeds** include groundnut (Fabaceae), rapeseed–mustard (Brassicaceae), sunflower and niger (Asteraceae), sesamum (Pedaliaceae), soybean, safflower, linseed and castor. Oil content and fatty-acid quality vary by species and cultivar, so botanical family alone does not determine nutrition.

**Forage crops** supply grazing, green cut, hay or silage. Berseem and lucerne are legume fodders; oat is a cereal fodder; sorghum and pearl millet serve warm-season feeding; guinea, para and hybrid Napier grasses support cut-and-carry systems under suitable moisture. Some sorghum regrowth accumulates dangerous cyanogenic compounds, and mouldy fodder can poison animals, so growth stage and storage matter.

Horticultural diversity is equally broad. Tomato, brinjal, chilli and potato are **Solanaceae**; cucumber, gourds and melons are **Cucurbitaceae**; cabbage and cauliflower are **Brassicaceae**; onion belongs to the amaryllis family; okra is **Malvaceae**. Fruits occupy tropical, subtropical and temperate climates and are multiplied by seed, grafts, buds, suckers, cuttings or bulbs according to species.

Conserving landraces, wild relatives and cultivars protects traits needed for future breeding. Variety choice should consider consumption or market use, maturity, pollination, local stress and safe production—not just crop name.
""",
}


AGRI_ELABORATIONS.update({
    "P04.T01.S08": r"""
#### Principles of plant breeding

Plant breeding creates useful genetic variation and selects plants with desirable combinations of traits. It begins with clear objectives: yield, maturity, quality, resistance, fertiliser response or stress tolerance. Breeders use landraces, released cultivars, wild relatives and other germplasm because selection cannot create a favourable allele that is absent from the available population.

Mating system guides the method. In self-pollinated crops, **pure-line selection** isolates progeny of a single homozygous plant, while **mass selection** mixes selected plants without retaining individual line identity. After controlled hybridisation, the **pedigree method** keeps family records through segregating generations; the **bulk method** advances a mixed population before later individual selection. **Backcross breeding** transfers a relatively simple trait from a donor into an otherwise excellent recurrent parent through repeated crossing and selection. Adequate population size, replication and disease or stress screening are needed so chance appearance is not mistaken for inheritance.

Cross-pollinated crops require control of inbreeding and pollination. **Recurrent selection** repeatedly intermates selected plants to improve a breeding population. **Hybrid varieties** exploit heterosis, the superior performance of an F₁ over its parents. Hybrid seed production often uses male sterility: an **A line** is male sterile, a **B line** maintains it, and an **R line** restores fertility in the production combination. Self-incompatibility is another natural pollination-control mechanism. Farmers generally should not save hybrid F₂ seed when uniformity and expected performance are important.

Polyploidy, induced mutation, wide hybridisation and embryo rescue can add variation. Marker-assisted selection follows linked DNA markers but still needs field evaluation. Genetic engineering introduces defined sequences through transformation or genome-editing methods; it is a different regulatory and technical route from conventional crossing and marker selection.

Promising lines move through replicated preliminary, multi-location and adaptive trials before release. For formal protection or registration, concepts such as distinctness, uniformity and stability are also important. Seed purity, agronomic validation and farmer access finally decide whether a genetic improvement becomes a useful field outcome.
""",
    "P04.T01.S09": r"""
#### Seed production

Quality seed is genetically true to the variety, physically clean, sufficiently pure and viable, with acceptable moisture and freedom from specified seed-borne pests and diseases. Germination percentage alone cannot establish variety or genetic purity.

The Indian multiplication chain starts with **nucleus seed**, the small, highly controlled stock of the originating breeder or institution. **Breeder seed** is produced under the originating institution's supervision and has a **golden-yellow tag**. **Foundation seed** descends from breeder seed and carries a **white tag**; **certified seed**, multiplied under the seed-certification process, has an **azure-blue tag**. Truthfully labelled seed follows a separate labelling route and should not be confused with certification. Registered seed may occur in textbooks as an optional generation; always read the actual class and tag on the container.

A seed-production plan begins with an authentic source and a suitable field. Land requirements limit carry-over from incompatible previous crops and volunteers. **Isolation distance** protects against unwanted pollen or varietal mixture and differs by crop, mating system and seed class; there is no single safe distance for all crops. Remove off-types and designated weeds or diseased plants by **rouging**, ideally before flowering and again when diagnostic characters develop. Field inspection checks standards at the appropriate growth stages.

Harvest at proper maturity, prevent mechanical mixture and dry seed gradually to its recommended safe moisture. Cleaning, grading, approved treatment, sampling, laboratory testing and labelled packaging follow. Records must preserve lot identity throughout processing. A **grow-out test** compares plants from a sample with authentic varietal characters and can reveal genetic contamination that a germination test misses.

Hybrid seed adds male- and female-parent management, pollination control and often synchronisation of flowering by staggered planting or other crop-specific measures. During storage, cool, dry conditions slow deterioration; temperature and relative humidity together affect seed life. Do not expose treated seed to food or feed channels. The final decision to accept a lot rests on relevant standards and test results, not on appearance or an attractive bag alone.
""",
    "P04.T01.S10": r"""
#### Tissue culture and plant propagation techniques

**Plant tissue culture** grows cells, tissues or organs on a sterile nutrient medium. It uses cellular totipotency, the capacity of suitable plant cells to develop and regenerate under controlled conditions. A medium supplies mineral salts, vitamins, a carbon source such as sucrose and a gelling agent where needed. The balance of **auxins and cytokinins** influences rooting, shoot formation or callus development, but the protocol depends on species and explant.

Work has clear stages. First select and, where necessary, index healthy mother plants. Establish a surface-disinfected **explant** aseptically, multiply shoots or other regenerating material, root the shoots, and then harden plantlets gradually under nursery humidity and light. A test-tube plant transferred directly to open sun often dies because its cuticle, roots and water regulation are not yet acclimatised.

**Meristem culture** is valuable in vegetatively propagated crops. Small meristems may help eliminate some viruses when combined with appropriate treatment and indexing; “tissue cultured” is not automatically synonymous with “virus free”. Shoot-tip culture can regenerate directly, while callus may produce shoots by **organogenesis** or embryos by **somatic embryogenesis**. Anther or microspore culture can yield haploids, after which chromosome doubling produces homozygous lines for breeding. Embryo rescue supports some difficult hybrid crosses. Indirect regeneration through callus increases handling steps and can introduce **somaclonal variation**, so commercial lots need fidelity and health checks.

Other propagation methods remain essential. Stem or root cuttings generate plants from detached organs. Layering roots a shoot before separating it; air layering is familiar in litchi. Grafting joins scion and rootstock shoots, whereas budding transfers a single bud. Suckers, slips, runners, bulbs, corms and tubers serve different crops. Select these methods for speed, trueness to type, rootstock effects, health and cost.

Laboratory discipline includes clean benches, sterilised tools and media, labelled cultures and disposal of contaminated vessels. Nursery discipline includes verified identity, gradual hardening, clean substrate and isolation from disease sources. Good tissue culture is therefore a chain from mother plant to field, not merely rapid multiplication in jars.
""",
    "P04.T01.S11": r"""
#### Major crop diseases and their management

Reliable management starts with the causal organism and the way it survives or spreads. Similar leaf spots can have different causes, and treating a viral disease with an antibiotic or ordinary fungicide is ineffective.

| Crop | Disease and cause | Recognition and management anchor |
|---|---|---|
| **Rice** | Blast—*Pyricularia oryzae*; bacterial leaf blight—*Xanthomonas oryzae* pv. *oryzae*; tungro—RTBV + RTSV, green-leafhopper transmitted | Resistant varieties, balanced nitrogen, clean seed/residue and vector management as locally advised |
| **Wheat** | Stem, leaf and stripe rusts—*Puccinia graminis* f. sp. *tritici*, *P. triticina*, *P. striiformis*; loose smut—*Ustilago tritici*; Karnal bunt—*Tilletia indica* | Use resistant cultivars and healthy seed; loose smut is internally seed-borne |
| **Maize** | Turcicum leaf blight—*Exserohilum turcicum*; downy mildews—*Peronosclerospora* species | Seed health, resistant material, rotation and timely removal of infected plants where recommended |
| **Sugarcane** | Red rot—*Colletotrichum falcatum*; smut—*Sporisorium scitamineum*; grassy shoot—phytoplasma | Disease-free setts, resistant varieties, sanitation and rogueing; avoid setts from diseased fields |
| **Potato** | Late blight—*Phytophthora infestans*; early blight—*Alternaria solani*; brown rot—*Ralstonia solanacearum* | Certified healthy tubers, well-drained fields, rotation and destruction or safe disposal of infected material |
| **Citrus** | Canker—*Xanthomonas citri* pv. *citri*; greening—*Candidatus* Liberibacter, psyllid vectored; tristeza—aphid-borne virus | Certified nursery plants, nursery and orchard sanitation, vector monitoring and removal of infected trees under official guidance |
| **Papaya** | Ringspot—aphid-borne potyvirus; leaf curl—whitefly-borne begomovirus | Healthy seedlings, protected nursery production, weed/vector management and early rogueing |

The **late blight of potato** is associated with the Irish famine of the 1840s. The Bengal famine of 1943 involved a severe rice brown-spot epidemic caused by *Bipolaris oryzae* alongside wartime and social conditions; crop pathology was only part of the catastrophe.

Weather often determines whether infection becomes an epidemic. Inspect low and wet areas, keep field records and identify the pathogen before choosing treatment. Fungicides, bactericides and vector-control products must be currently registered for the crop and used exactly as labelled. Resistance, rotation and healthy planting material usually give longer-lasting protection than repeated emergency sprays.
""",
    "P04.T01.S12": r"""
#### Weeds and their management

A **weed** is a plant growing where its negative effects matter in a managed system. Weeds compete for light, water and nutrients; some release allelopathic substances, harbour pests, obstruct canals, contaminate produce or poison animals. Losses include harvest and cleaning costs as well as reduced yield. A plant useful in one setting can be weedy in another.

Identify by life form and life cycle. Annuals complete their life in one season, biennials generally need two, and perennials persist through roots, rhizomes, tubers or other organs. Grasses have narrow leaves, sedges often have triangular solid stems, and broadleaf weeds have a different morphology that supports selective control. *Phalaris minor* and wild oat are common wheat weeds; *Echinochloa* resembles rice; purple nutsedge spreads through underground tubers. *Cuscuta* is a total stem parasite, *Orobanche* a total root parasite and *Striga* a green root semi-parasite.

**Prevention** uses clean seed, clean machinery, well-decomposed manure and inspection of field borders and irrigation channels. Prevent seeds from maturing. **Cultural control** includes competitive cultivars, suitable crop rotation, optimum plant population, stale seedbeds, mulch, cover crops and appropriate water management. Flooding suppresses some rice weeds but does not control every species. **Mechanical control** uses hand hoeing, intercultural implements, mowing or digging, timed before seed set and, for perennials, with attention to regenerating fragments.

Biological agents need host-specific evaluation so that the agent itself does not become harmful. Chemical control requires correct identification and a herbicide currently registered for that crop and situation. Pre-plant, pre-emergence and post-emergence describe timing in relation to planting or weed emergence. Selectivity depends on product, dose, crop stage, placement, formulation and conditions. Observe protective equipment, waterways, drift, re-entry and pre-harvest intervals.

Integrated weed management combines methods before the seed bank builds up. Map patches, count weeds at critical crop stages and compare control cost with expected benefit. A spotless field obtained by unsafe spraying is poor weed management; the aim is economical control with crop, people and environment protected.
""",
    "P04.T02.S02": r"""
#### Livestock, poultry, duckery, small ruminants and beekeeping

Allied animal enterprises suit different resources. Cattle and buffaloes supply milk, work and manure; goats and sheep convert browse and coarse forage into meat, milk or fibre; poultry and ducks produce eggs and meat on a relatively short cycle. Select breeds and herd size according to feed, water, housing, local disease risk and market rather than carrying capacity on paper.

Good husbandry begins with young stock. Newborn ruminants should receive adequate clean **colostrum** as soon as possible, ideally within the first two hours, because antibody absorption falls rapidly. Provide dry bedding, clean water, mineralised balanced feed and enough space. Record heat, service, birth, milk or growth, vaccination and treatment. Quarantine and veterinary examination of incoming animals help prevent introduction of disease. Internal and external parasite programmes should use diagnosis, pasture or litter management and prescribed products rather than fixed calendar dosing alone.

**White Leghorn** is a widely known layer, while commercial broilers derive from breeds such as Cornish and White Plymouth Rock. Chicks need correctly adjusted brooding temperature, clean litter, feed, water and vaccination. Observe their distribution: crowding near the heat suggests cold, while panting at the edges suggests excessive heat. **Khaki Campbell** and **Indian Runner** are noted egg-type ducks. Ducks do not require a large swimming pond for productive rearing, but they need clean drinking water deep enough for rinsing heads and managing wet litter and disease risks.

Goats prefer browsing and need secure dry housing; continuous close herding on free-access browse can damage vegetation. Sheep enterprises may prioritise mutton, carpet wool, fine wool or adaptation to migration. Avoid internal parasite build-up through overcrowded, repeatedly grazed wet ground.

Managed bees commonly include *Apis cerana indica* and *A. mellifera*; *A. dorsata* and *A. florea* are important open-nesting species. Colonies need forage, clean water and protection from drifting insecticides. Besides honey, wax, pollen, propolis and royal jelly, they provide pollination to several fruit, oilseed and vegetable crops. Animal welfare, safe waste disposal and current veterinary or apicultural guidance connect all these enterprises.
""",
})

AGRI_ELABORATIONS.update({
    "P04.T03.S02": r"""
#### Ergonomics and women-friendly equipment

**Ergonomics** fits work, tools and the environment to the worker's body and abilities. It studies posture, reach, grip, force, repetition, energy expenditure, vibration, heat and mental workload. The purpose is to reduce fatigue and injury while improving accuracy and output. Good design matters for everyone; women-friendly equipment addresses the actual anthropometry, clothing, strength, access and work responsibilities of women rather than merely painting an existing tool differently.

Crop work often combines bending, squatting, prolonged standing and repetitive hand movements. A short handle increases stooping; an awkward grip overloads the wrist; a badly balanced load raises spinal stress. Tools should therefore be tested for adjustable or suitable handle length, comfortable grip, low activation force, useful leverage and safe weight distribution. Wheels can replace head or back carrying where paths permit. A well-designed wheelbarrow, trolley or seed drill places its centre of gravity so that the operator controls rather than constantly supports the load.

Examples for participatory improvement include lightweight or long-handled weeders, wheel hoes, manually operated seeders, suitable sickles, protective harvesting aids and small threshers with safe feeding mechanisms. A lighter tool is helpful only if it remains durable and effective. Reduced weight may increase vibration or require more strokes, so task time and physiological response must be measured.

Safety also involves stable footwear, appropriate gloves, guards on moving parts, safe pesticide handling and freedom from loose entangling clothing near shafts. For lifting, keep the load close, bend the hips and knees, avoid twisting under load and share or mechanically move heavy items. Alternate tasks and rest before pain becomes injury; vibration, noise and heat require their own controls.

Develop equipment with users through observation and field trials. Include women of different ages and sizes, tenant farmers and workers with limited strength. Compare time, output, errors, discomfort, injuries and maintenance needs across soil and crop conditions. Local manufacture and repair, affordable replacement parts and training are part of ergonomic success. The best tool is one that workers can control safely throughout a full working season.
""",
    "P04.T03.S03": r"""
#### Post-harvest technology

Post-harvest management begins at maturity and continues through handling, processing, storage and consumption. Losses arise from mechanical injury, respiration, sprouting, moisture exchange, insects, rodents, microbes and careless loading. Quality includes food safety, nutrition and freedom from foreign matter as well as appearance.

Use the correct maturity. **Physiological maturity** is the stage when development is complete enough for the next storage or propagation role; **harvest maturity** is the stage suitable for the intended market or use. A processing tomato, a distant-market mango and a table grape need different decisions. Fruit firmness, skin colour, TSS–acid balance, seed or kernel characters and days from flowering can help when interpreted by crop and cultivar. Harvest in suitable weather with clean containers and avoid dropping or overfilling.

Cleaning, sorting and grading remove damaged produce and establish consistent lots. Drying must reach a commodity- and storage-specific safe moisture level; there is no single moisture standard for every grain or fruit. Rapid but controlled drying limits fungal growth. Groundnut and maize need particular care against moulds that produce **aflatoxin**, and visibly mouldy material should not be blended into good stock. Aerated structures suit some dry grain; hermetic bags or containers restrict oxygen exchange for suitable dry commodities. Cold storage slows respiration, but chilling-sensitive tropical produce can be injured below its safe temperature.

Primary processing includes threshing, cleaning, milling and simple grading. Secondary processing transforms the raw material into products such as flour, oil, starch, jam or dehydrated food. Packaging protects against moisture, oxygen, light and handling damage; modified-atmosphere or vacuum systems must be designed for the product. Parboiling gelatinises paddy starch through soaking, steaming and drying before milling, changing milling and nutritional behaviour.

Follow current food-safety requirements for water, equipment hygiene, additives, labelling and traceability. Ethylene can be managed for ripening where permitted, but **calcium carbide is not an approved fruit-ripening agent**. Measure loss and value at each stage: sometimes a low-cost crate, shade, clean tarpaulin or timely drying gives a larger benefit than an expensive machine.
""",
    "P04.T03.S04": r"""
#### Information and Communication Technologies in agriculture

**ICT in agriculture** combines communication and computing tools to create, store, share and apply information. Radio, television, telephone and printed call-centre records remain useful alongside smartphones, web portals, sensors, satellites, drones and digital marketplaces. The valuable unit is a timely, verified decision, not merely the device.

Mobile advisories can deliver local weather, sowing, pest alerts, veterinary information and prices in local languages. Interactive voice, SMS and video calls serve different literacy and connectivity conditions. Extension workers can use geo-tagged photographs to seek diagnosis, but the final diagnosis may still need plant samples, animal examination or laboratory confirmation. Digital payment and farmer registries need verified identity, consent, grievance support and secure handling of personal data.

**GPS/GNSS** provides location; a **Geographic Information System (GIS)** stores and analyses layers such as soil, crop, drainage and markets. **Remote sensing** records reflected or emitted energy from aircraft or satellite. Green, healthy vegetation often reflects near-infrared strongly and red light less strongly. The normalised difference vegetation index is $NDVI=(NIR-Red)/(NIR+Red)$. It indicates spectral vegetation condition, not a direct measurement of yield, nutrient deficiency or species; clouds, resolution, ground cover and calibration affect interpretation.

Field sensors can record temperature, humidity, soil moisture or rainfall, helping schedule irrigation and generate warnings. Sensor placement, calibration, battery and communication reliability matter as much as the online dashboard. Decision-support systems combine records, weather and crop models to compare actions. Variable-rate application then requires suitable machinery and a sound prescription.

Drones can image fields or, where legally registered and authorised, deliver farm inputs. Operators must follow current aviation, safety, privacy and pesticide rules. Digital tools should include offline access and assisted service for households without devices or reliable networks.

Before acting, check the source, location, date and assumptions behind an advisory. A price from another market or a generic pest alert cannot replace local observation. Evaluation should measure whether farmers understood, trusted and successfully used the information, and whether error, cost and exclusion fell.
""",
    "P04.T03.S06": r"""
#### Types and systems of farming and factors affecting them

A **type of farming** describes its principal products, intensity, market orientation and organisation. **Subsistence farming** prioritises household consumption, though some surplus may be sold; **commercial farming** produces mainly for the market. **Specialised farming** relies heavily on one enterprise, whereas **diversified farming** maintains several. Mixed farming integrates crops and livestock on the same farm, with recycled feed and manure where practical. Diversification reduces dependence on one output but adds management and market needs.

**Intensive farming** uses comparatively large amounts of labour, capital or purchased inputs per unit land; **extensive farming** uses fewer inputs over a larger area. Neither term by itself indicates high profit or good stewardship. Irrigated farming controls part of crop water supply, while dryland and rainfed farming depend on rainfall and stored soil moisture. Plantation farming manages perennial crops such as tea, coffee or rubber on an organised commercial scale. Shifting cultivation rotates cultivation and fallow on different land parcels; settled cultivation remains on the same managed land.

**Systems of farming** describe the technical organisation more broadly. Arable systems centre on cultivated crops; pastoral systems on livestock and forage; agroforestry integrates woody perennials; integrated crop–livestock or crop–fish systems link enterprises. Organic farming follows specified standards excluding prohibited synthetic inputs and relies on ecological management, but it still requires nutrients, certification where claimed and careful pest control. Precision farming uses site-specific measurements to vary management within fields.

Choice depends on several interacting factors. Rainfall, temperature, soil, slope, groundwater and pests set the biological range. Landholding, tenure, labour, capital, machinery, feed and farmer skill determine feasibility. Price, distance, storage, processing and demand determine marketability. Credit, insurance, research, extension and public policy alter risk and investment. Family food needs, culture, animal preferences and willingness to change also matter.

A change should be assessed through partial budgeting and resource budgets, not a simple comparison of yield. Consider risk across good and bad years, peaks of labour and water use, nutrient flows and time to first income. The appropriate system is the one that remains biologically sound and economically manageable in the farm's own conditions.
""",
    "P04.T04.S01": r"""
#### Role of ICAR, NAARM and agricultural universities

The **Indian Council of Agricultural Research (ICAR)** is the apex society coordinating agricultural research, education and extension within India's National Agricultural Research System. It functions under the Department of Agricultural Research and Education in the Ministry of Agriculture and Farmers Welfare. ICAR was established as the Imperial Council of Agricultural Research on **16 July 1929**, later renamed after Independence.

Its network includes national institutes and bureaus, project directorates, national research centres and **All India Coordinated Research Projects (AICRPs)**. Institutes conduct specialised research on crops, livestock, fisheries, soil, water, engineering and related sciences. AICRPs test technologies across locations and generate regionally relevant findings rather than assuming that one experiment fits the whole country. The Agricultural Scientists Recruitment Board supports scientific recruitment and assessment, while the National Academy of Agricultural Research Management contributes management education.

The **National Academy of Agricultural Research Management (NAARM), Hyderabad**, develops capacity in agricultural research management, leadership, education systems, policy, project planning and institutional evaluation. It is a specialised institution with a systems-level role; it does not replace crop research institutes or the teaching responsibilities of universities.

State Agricultural Universities follow the land-grant pattern that joins **teaching, research and extension education**. **Govind Ballabh Pant University of Agriculture and Technology, Pantnagar**, established in **1960**, is recognised as India's first State Agricultural University. Universities train students, conduct basic and applied research, validate technologies through regional stations and support extension. Central Agricultural Universities and deemed universities add other organisational routes.

**Krishi Vigyan Kendras**, linked with ICAR institutions and host organisations, take technology assessment and training to the district. Their work includes on-farm testing, frontline demonstrations and skill development, creating feedback between farmers and research.

Keep institutional roles clear: ICAR coordinates and supports the national system; individual institutes conduct research; NAARM addresses research management and capacity; universities combine degree education with research and extension; state departments handle many implementation and regulatory duties. Collaboration is strongest when each result includes its location, season and responsible institution.
""",
    "P04.T04.S02": r"""
#### Indigenous Knowledge Systems in agriculture

**Indigenous or local knowledge** is knowledge developed and continued within communities through observation, practice, adaptation and cultural transmission. It covers crop varieties, soil reading, seed storage, water harvesting, mixed cropping, weather signs, grazing, animal care and food processing. It is living and changing rather than a fixed collection of ancient sayings.

Examples include community-managed tanks, check structures and hill water channels; cultivation of locally adapted landraces; mixed or relay planting that spreads weather risk; sorting and sun-drying seed; use of locally known botanical materials; and observing soil texture, earthworms, crop colour or animal behaviour during management. Such knowledge can reveal locally suited crops and low-cost practices that formal surveys overlook. Its value depends on context: a rainfall sign meaningful in one valley may fail elsewhere, and a traditional preparation can be ineffective, toxic or ecologically damaging.

Documentation begins with respect. Record the community's own names, purpose, materials, season, preparation, expected result and known limits. Obtain appropriate consent before recording or publishing, discuss whether information may be shared publicly, and acknowledge collective contributions. Biodiversity, traditional-knowledge and access-benefit-sharing rules may apply; a researcher should not turn community knowledge into a private claim without examining rights.

Validation should use participatory comparison. Farmers and scientists can jointly select meaningful measures, compare the local practice with the existing farm practice or a suitable control, replicate across plots and seasons, and retain observations about labour and risk. A veterinary remedy requires safety and efficacy assessment against current animal-health guidance; an unsafe traditional practice should not be promoted merely because it is old.

Integration can follow several routes: direct continuation of a safe effective practice, improvement of timing or hygiene, scientific explanation of a mechanism, or replacement when testing shows harm or failure. Communities must remain partners in interpretation, not just sources of information.

Reviving locally adapted seeds and farmer seed exchanges can strengthen diversity when legal seed standards and plant health are protected. The central question is not whether knowledge is indigenous or modern, but whether it is locally understood, safe, effective and fairly shared.
""",
})

AGRI_ELABORATIONS.update({
    "P04.T04.S03": r"""
#### KVKs, NGOs and self-help groups in rural development

**Krishi Vigyan Kendras (KVKs)** bridge research and district farming. The first KVK began at **Puducherry in 1974** under the Tamil Nadu Agricultural University, following the Mohan Singh Mehta Committee's recommendation. KVKs are hosted by ICAR institutes, agricultural universities and approved organisations, with a multidisciplinary farm-science team.

Their distinctive work includes **on-farm testing**, which assesses a technology for location-specific suitability; **frontline demonstrations**, which show its performance under farmer management; and vocational training for farmers, rural youth and extension personnel. They also provide diagnostic visits, advisories and, within defined mandates, seed or planting-material multiplication. A demonstration should collect comparison and adoption feedback, not stop at a public field day. Problems that need new research are sent back through the scientific system.

**Non-governmental organisations (NGOs)** may contribute local trust, participatory methods, watershed work, social mobilisation and services that reach marginalised groups. Their quality and accountability vary, so partnerships need transparent roles, finance, technical supervision and clear responsibility for follow-up. Scientific claims still need evidence even when delivery occurs through a trusted local organisation.

**Self-help groups (SHGs)** are small affinity groups that promote regular saving, mutual support, record keeping and access to credit. Groups may internal-lend member savings, develop livelihoods and federate for larger services. Leadership rotation, open accounts, manageable debt and member agreement reduce domination and repayment stress. An SHG is a social-financial group; a **Farmer Producer Organisation** is a producer-owned business institution with procurement, processing or marketing functions, and may be registered as a cooperative or producer company. The two can cooperate without being identical.

KVKs can supply technology and training, NGOs facilitation and NGOs or government agencies institutional support, while SHGs mobilise participation and savings. Banks, line departments, panchayats and FPOs add credit and market links. Set roles in writing and prevent elite control of demonstrations, inputs or benefits.

Judge impact by technology understanding, independent adoption, repayment performance, household benefit, inclusion and continuity after project support ends. Numbers of meetings alone measure activity, not lasting rural development.
""",
    "P04.T04.S04": r"""
#### Human Resource Development in agricultural research

**Human Resource Development (HRD)** builds the knowledge, skills, judgement and working conditions needed for people to perform and grow. Agricultural research depends on scientists, technicians, field assistants, farm managers, statisticians, librarians, extension staff and farmers who collaborate in trials. Supporting only degree-holding scientists would leave important parts of the research chain weak.

Development begins with sound disciplinary education and practical competence. Induction should cover laboratory and field safety, experimental design, sampling, data recording, equipment calibration and institutional responsibilities. Researchers also need statistics, scientific writing, digital data handling, bioinformatics where relevant, intellectual-property awareness and communication with farmers. Extension workers require adult-learning and facilitation skills, while technical staff need regular hands-on updating and safe-maintenance training.

Mentoring links early-career staff with experienced colleagues. Collaborative multi-location work, refresher courses, fellowships, workshops and carefully evaluated online learning help knowledge keep pace with new crops, instruments and analytic methods. NAARM contributes specialised capacity in research management, leadership, project planning and institutional systems; universities provide degree and continuing education across agricultural disciplines.

Research integrity is central HRD. Predefine methods where appropriate, retain raw data and metadata, report failed trials honestly and respect authorship contributions. Fabrication, falsification and plagiarism invalidate learning and evidence. Projects involving people need informed participation and privacy; animal and biosafety work must follow applicable approvals and welfare standards. Teams should make field and laboratory careers accessible to women and under-represented groups through safe transport, facilities and fair evaluation.

Performance assessment should consider reproducible outputs, useful varieties and techniques, training, datasets, extension impact and teamwork. Publication counts or citation measures cannot alone show value, especially for long-duration location-specific work.

Institutions can use training-needs assessment, individual development plans and follow-up at the workplace. The outcome of a course is changed practice—better records, valid experiments, safer work and clearer advice—not attendance alone. Stable career paths and adequate operating support allow these skills to serve agriculture over time.
""",
    "P04.T04.S05": r"""
#### Role of cooperatives in the agricultural economy

A **cooperative** is a member-owned association organised to meet common economic or social needs through a jointly controlled enterprise. Core principles include voluntary and open membership, democratic member control, member economic participation, autonomy and independence, education and training, cooperation among cooperatives and concern for community. Members are users and owners, which distinguishes the model from an ordinary investor-owned trader.

In agriculture, cooperatives supply seed, fertiliser and credit; collect and market produce; run dairies, sugar mills and processing plants; provide equipment and irrigation services; and organise consumers or artisans. Collective action can reduce transaction costs, strengthen bargaining, spread processing investment for many smallholders and return value through member services or surplus distribution.

India's formal cooperative credit history includes the **Cooperative Credit Societies Act, 1904**, followed by the broader **Cooperative Societies Act, 1912**. Rural short-term cooperative credit is traditionally organised through **Primary Agricultural Credit Societies (PACS)** at local level, District Central Cooperative Banks and the State Cooperative Bank. Long-term land-development banking has a different historical structure. Do not mix this three-tier short-term structure with dairy marketing.

The Anand dairy pattern links **village dairy cooperative societies, district unions and a state federation**. It combines producer membership with professional milk testing, chilling, processing and marketing. AMUL and NDDB's Operation Flood illustrate this organisation. A dairy society's transparent measurement and timely payment are as important as processing capacity.

The national livelihood and producer-company movements also promote **Farmer Producer Organisations**. Not every FPO is a cooperative: it may be registered as a producer company or another permitted form. SHGs may support its emergence but remain different institutions.

Weak governance can erase the potential benefits. Audited accounts, informed voting, capable managers, fair member pricing, limits on political interference and working-capital discipline are essential. Evaluate a cooperative by service quality, member participation, recovery, market access and benefit to small producers, not only turnover or buildings. Cooperation succeeds when economic performance and democratic accountability reinforce one another.
""",
    "P04.T04.S06": r"""
#### New Education Policy 2020 and agricultural learning

The **National Education Policy 2020 (NEP 2020)** proposes broad changes from early schooling through higher and vocational education. For school structure, the **5+3+3+4** design replaces the former 10+2 arrangement: five foundational years include three pre-school years and Classes 1–2, followed by preparatory, middle and secondary stages. The policy stresses foundational literacy and numeracy, reduced rigid curricular separation and learning in the home or local language in the early years, with implementation details developed by the appropriate authorities.

Higher education is envisioned as multidisciplinary and flexible. Four-year undergraduate programmes may offer research-rich options, multiple entry and exit points, and credit transfer through the **Academic Bank of Credits**. A degree should combine conceptual knowledge with projects, field practice and ethical judgement. The policy also proposes institutional simplification and a new regulatory architecture; proposals must be distinguished from provisions actually operational in a particular institution or year.

For agriculture, these directions support stronger links among basic sciences, crop and animal sciences, engineering, economics, data skills, ecology and communication. Students can benefit from learning that begins with a village problem, proceeds through measurement and experiment, and ends with honest reporting. Experiential learning through farmers' fields, laboratories, Krishi Vigyan Kendras, agri-businesses and rural internships helps connect classroom ideas with seasons, soils and farmer decisions.

Vocational skills—seed testing, machinery maintenance, food safety, horticultural nursery work, animal care and digital farm records—need assessed competency and pathways into further education. Research training should include statistics, reproducibility, safety, intellectual property and research integrity. Equality and access remain central: rural connectivity, accessible laboratories, scholarships, safe field accommodation and support for regional-language learners influence whether flexibility becomes real opportunity.

Implementation should not reduce education to online content or frequent credentials without substance. Universities need faculty development, adequate practical facilities and meaningful assessment. Agricultural institutions can connect teaching, research and extension while preserving disciplinary depth. NEP's value lies in better learning and mobility, not in changing organisational labels alone.
""",
    "P04.T05.S04": r"""
#### National Biodiversity Authority, PPV&FR Authority and DPPQ&S

These authorities address different objects: biological-resource access, plant-variety rights, and plant protection or quarantine. They often appear together in examinations, but one does not perform the other's duties.

The **National Biodiversity Authority (NBA)** is a statutory body under the **Biological Diversity Act, 2002**, headquartered in **Chennai**. Its central concerns include regulating specified access to biological resources and associated traditional knowledge, advising on conservation and supporting fair and equitable benefit sharing. State Biodiversity Boards handle relevant state-level access and advisory functions. Local **Biodiversity Management Committees (BMCs)** document and promote conservation and sustainable use, including preparation of **People's Biodiversity Registers**. Foreign persons and entities, certain Indian entities and domestic users fall under different procedures, with the 2023 amendment changing several provisions. Current access decisions should therefore use the Act, amendment and official rules rather than a generic statement that everyone needs NBA approval.

The **Protection of Plant Varieties and Farmers' Rights Authority**, based in **New Delhi**, administers registration and rights under the **PPV&FR Act, 2001**. Categories include new, extant, essentially derived and farmers' varieties under applicable criteria. Registration relies on varietal distinctness, uniformity and stability, with additional requirements for new varieties. The law balances breeders' rights with farmers' and researchers' provisions. Farmers can save, use, sow and exchange farm-saved seed within the statutory protection, but cannot market protected seed as branded seed.

The **Directorate of Plant Protection, Quarantine and Storage (DPPQ&S), Faridabad**, under the Department of Agriculture and Farmers Welfare, deals with plant protection, quarantine, locust-related functions, residue and quality-monitoring responsibilities. Plant quarantine checks prevent entry and spread of pests through pathways such as planting material. Imports may require an import permit, inspection, prescribed treatment and an official **phytosanitary certificate** under the Plant Quarantine Order and destination-specific conditions.

The Central Insecticides Board and Registration Committee handle pesticide registration functions under the Insecticides Act; DPPQ&S provides its administrative secretariat context. Clean material alone does not prove freedom from quarantine pests, just as variety registration does not grant biological-resource access clearance.
""",
    "P04.T05.S05": r"""
#### International agricultural research institutions and mandates

Most institutions in this leaf belong to **CGIAR**, a global research partnership founded in 1971. They are independent international research organisations with different histories and host countries; they are not interchangeable departments of FAO. Their centres work with national programmes to develop germplasm, methods and policies for agriculture, natural resources and livelihoods.

**CIMMYT**, the International Maize and Wheat Improvement Center, has its global headquarters at **Texcoco, Mexico**. It works on maize, wheat and associated farming systems and traces its modern history to 1966; Norman Borlaug's wheat programme is closely associated with its work. **IRRI**, the International Rice Research Institute, was founded in **1960** and is headquartered at **Los Baños, Philippines**. Its rice research includes germplasm, crop systems and varieties such as IR8, developed in the Green Revolution period.

**ICRISAT**, founded in **1972**, is headquartered at **Patancheru near Hyderabad, India**. Its semi-arid tropical mandate includes crops such as sorghum, pearl millet, chickpea, pigeonpea and groundnut, together with soils, water and resilient farming systems. **IITA**, the International Institute of Tropical Agriculture, was founded in **1967** at **Ibadan, Nigeria**, and works on African tropical food crops and systems, including cassava, yam, maize, cowpea and plantain/banana.

**CIAT**, the International Center for Tropical Agriculture, was founded in **1967** with its historic centre near **Palmira, Colombia**. It is now part of the **Alliance of Bioversity International and CIAT**, whose institutional headquarters are in Rome; CIAT research includes beans, tropical forages and sustainable agri-food systems. **IWMI**, the International Water Management Institute, is headquartered in **Colombo, Sri Lanka**, and addresses water productivity, irrigation, river basins and water governance. It began as the International Irrigation Management Institute.

**ICARDA**, the International Center for Agricultural Research in the Dry Areas, serves dry-region research on crops such as wheat, barley, lentils, faba bean and chickpea, alongside livestock, rangelands and water. Security conditions changed its operational locations, so cite current official addresses separately from its dry-area mandate. Headquarters questions should use the named centre and current institutional identity.
""",
})

AGRI_EXTRA_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Horticulture — Orchard layout",
        "leafId": "P04.A05",
        "stem": "At the same basic plant spacing, which orchard system accommodates about 15% more plants than the square system?",
        "options": [
            {"label": "A", "text": "Rectangular system"},
            {"label": "B", "text": "Hexagonal or triangular system"},
            {"label": "C", "text": "Contour system"},
            {"label": "D", "text": "Quincunx after the filler is removed"},
        ],
        "answer": "B",
        "explanation": "Each plant is equidistant from six neighbours in a hexagonal layout, giving about 15% higher plant accommodation than a square layout at the same spacing.",
    },
    {
        "topic": "Horticulture — Mango propagation",
        "leafId": "P04.A05",
        "stem": "Which method is widely used commercially to propagate improved mango cultivars true to type?",
        "options": [
            {"label": "A", "text": "Root tubers"},
            {"label": "B", "text": "Seed from a hybrid fruit"},
            {"label": "C", "text": "Veneer grafting"},
            {"label": "D", "text": "Rhizome division"},
        ],
        "answer": "C",
        "explanation": "Veneer grafting joins the desired scion to an established rootstock and preserves the cultivar, whereas mango seedlings frequently vary from the fruit parent.",
    },
    {
        "topic": "Horticulture — Ripening",
        "leafId": "P04.A05",
        "stem": "Which of the following is a non-climacteric fruit?",
        "options": [
            {"label": "A", "text": "Mango"},
            {"label": "B", "text": "Banana"},
            {"label": "C", "text": "Papaya"},
            {"label": "D", "text": "Grape"},
        ],
        "answer": "D",
        "explanation": "Grape is non-climacteric and should be harvested at proper eating maturity. Mango, banana and papaya show climacteric ripening behaviour.",
    },
    {
        "topic": "Fruit preservation — Squash",
        "leafId": "P04.A05",
        "stem": "In the familiar general standard for fruit squash, the minimum fruit-juice content is:",
        "options": [
            {"label": "A", "text": "25%"},
            {"label": "B", "text": "10%"},
            {"label": "C", "text": "40%"},
            {"label": "D", "text": "65%"},
        ],
        "answer": "A",
        "explanation": "Squash generally contains at least 25% fruit juice and 40% TSS. RTS uses the lower values of 10% juice and 10% TSS.",
    },
    {
        "topic": "Fruit preservation — Preservatives",
        "leafId": "P04.A05",
        "stem": "Which preservative releases sulphur dioxide and helps check oxidative browning in suitable acidic fruit products?",
        "options": [
            {"label": "A", "text": "Sodium chloride"},
            {"label": "B", "text": "Potassium metabisulphite"},
            {"label": "C", "text": "Calcium carbonate"},
            {"label": "D", "text": "Sodium benzoate only"},
        ],
        "answer": "B",
        "explanation": "Potassium metabisulphite releases sulphur dioxide, which has antimicrobial and anti-browning action. Its concentration remains subject to current FSSAI limits.",
    },
    {
        "topic": "Spices — Economic plant part",
        "leafId": "P04.A05",
        "stem": "Commercial clove is the dried form of which plant part?",
        "options": [
            {"label": "A", "text": "Seed"},
            {"label": "B", "text": "Bark"},
            {"label": "C", "text": "Unopened flower bud"},
            {"label": "D", "text": "Underground rhizome"},
        ],
        "answer": "C",
        "explanation": "Clove is a dried, unopened flower bud. Cinnamon is bark, while ginger and turmeric are rhizomes.",
    },
    {
        "topic": "Entomology — Rice stem borer",
        "leafId": "P04.A06",
        "stem": "Dead hearts in vegetative rice and white ears near harvest are characteristic damage of:",
        "options": [
            {"label": "A", "text": "Yellow stem borer"},
            {"label": "B", "text": "Mustard aphid"},
            {"label": "C", "text": "Red pumpkin beetle"},
            {"label": "D", "text": "Pulse beetle"},
        ],
        "answer": "A",
        "explanation": "Larvae of the rice yellow stem borer kill central shoots before heading and developing panicles after heading, producing dead hearts and white ears respectively.",
    },
    {
        "topic": "Entomology — Cotton pest",
        "leafId": "P04.A06",
        "stem": "Rosette flowers and larvae boring between locules of cotton bolls indicate infestation by:",
        "options": [
            {"label": "A", "text": "Brown planthopper"},
            {"label": "B", "text": "Shoot fly"},
            {"label": "C", "text": "Mustard sawfly"},
            {"label": "D", "text": "Pink bollworm"},
        ],
        "answer": "D",
        "explanation": "Pectinophora gossypiella, the pink bollworm, produces rosetted flowers and damages seeds and lint by feeding within cotton bolls.",
    },
    {
        "topic": "Biological control",
        "leafId": "P04.A06",
        "stem": "The main crop-protection role of Trichoderma is as:",
        "options": [
            {"label": "A", "text": "An egg parasitoid of moths"},
            {"label": "B", "text": "An antagonist of several soil-borne plant pathogens"},
            {"label": "C", "text": "A caterpillar-specific virus"},
            {"label": "D", "text": "An ectoparasitoid of Pyrilla"},
        ],
        "answer": "B",
        "explanation": "Trichoderma fungi antagonise several plant pathogens. Trichogramma parasitises eggs, NPV infects specific insect larvae, and Epiricania attacks Pyrilla.",
    },
    {
        "topic": "Plant pathology — Rice tungro",
        "leafId": "P04.A06",
        "stem": "Rice tungro disease is mainly transmitted in the field by:",
        "options": [
            {"label": "A", "text": "Whiteflies"},
            {"label": "B", "text": "Citrus psyllids"},
            {"label": "C", "text": "Green leafhoppers"},
            {"label": "D", "text": "Mustard aphids"},
        ],
        "answer": "C",
        "explanation": "Green leafhoppers transmit the rice tungro viruses. Tungro involves the interaction of RTBV and RTSV, so management must consider both virus and vector.",
    },
    {
        "topic": "Plant pathology — Wheat smut",
        "leafId": "P04.A06",
        "stem": "Loose smut of wheat, which replaces the ear with dark spores and survives internally in seed, is caused by:",
        "options": [
            {"label": "A", "text": "Ustilago tritici"},
            {"label": "B", "text": "Tilletia indica"},
            {"label": "C", "text": "Puccinia striiformis"},
            {"label": "D", "text": "Anguina tritici"},
        ],
        "answer": "A",
        "explanation": "Ustilago tritici causes loose smut. Tilletia indica causes Karnal bunt, Puccinia striiformis causes yellow rust, and Anguina tritici causes ear cockle.",
    },
    {
        "topic": "Weed science — Parasitic weeds",
        "leafId": "P04.A06",
        "stem": "Cuscuta, the leafless twining dodder, is classified as a:",
        "options": [
            {"label": "A", "text": "Green root semi-parasite"},
            {"label": "B", "text": "Stem semi-parasite of trees"},
            {"label": "C", "text": "Total root parasite"},
            {"label": "D", "text": "Total stem parasite"},
        ],
        "answer": "D",
        "explanation": "Cuscuta is a total stem parasite dependent on its host. Orobanche is a total root parasite and Striga is a green root semi-parasite.",
    },
    {
        "topic": "Pest management — Decision levels",
        "leafId": "P04.A06",
        "stem": "Which statement correctly relates the Economic Threshold Level (ETL) and Economic Injury Level (EIL)?",
        "options": [
            {"label": "A", "text": "ETL is always higher than EIL"},
            {"label": "B", "text": "ETL triggers action below EIL so there is time to prevent economic injury"},
            {"label": "C", "text": "Both terms mean the highest pest population possible"},
            {"label": "D", "text": "EIL is a pesticide-label toxicity category"},
        ],
        "answer": "B",
        "explanation": "EIL is the density at which damage cost equals the benefit of control; ETL is deliberately lower and prompts timely action.",
    },
    {
        "topic": "Pesticide safety",
        "leafId": "P04.A06",
        "stem": "A green toxicity triangle on an Indian pesticide label denotes which toxicity category?",
        "options": [
            {"label": "A", "text": "Extremely toxic"},
            {"label": "B", "text": "Highly toxic"},
            {"label": "C", "text": "Slightly toxic"},
            {"label": "D", "text": "Harmless in every situation"},
        ],
        "answer": "C",
        "explanation": "The sequence is red—extremely toxic, yellow—highly toxic, blue—moderately toxic and green—slightly toxic. No pesticide is harmless or exempt from label precautions.",
    },
    {
        "topic": "Animal husbandry — Buffalo breeds",
        "leafId": "P04.A07",
        "stem": "A jet-black buffalo breed with short, tightly curled horns is:",
        "options": [
            {"label": "A", "text": "Murrah"},
            {"label": "B", "text": "Bhadawari"},
            {"label": "C", "text": "Surti"},
            {"label": "D", "text": "Jaffarabadi"},
        ],
        "answer": "A",
        "explanation": "Murrah is recognised by its black coat and tightly curled horns. Surti horns are more sickle-shaped and Jaffarabadi is a heavier, broad-horned breed.",
    },
    {
        "topic": "Animal husbandry — Fibre breeds",
        "leafId": "P04.A07",
        "stem": "Mohair is obtained from which breed?",
        "options": [
            {"label": "A", "text": "Jamunapari"},
            {"label": "B", "text": "Black Bengal"},
            {"label": "C", "text": "Barbari"},
            {"label": "D", "text": "Angora"},
        ],
        "answer": "D",
        "explanation": "Angora goats produce mohair. Pashmina comes from specialised Himalayan goats such as Changthangi or Chegu, not from Angora.",
    },
    {
        "topic": "Animal nutrition",
        "leafId": "P04.A07",
        "stem": "Which rumen volatile fatty acid is the major glucose precursor?",
        "options": [
            {"label": "A", "text": "Butyrate"},
            {"label": "B", "text": "Acetate"},
            {"label": "C", "text": "Lactate only"},
            {"label": "D", "text": "Propionate"},
        ],
        "answer": "D",
        "explanation": "Propionate is the principal glucogenic volatile fatty acid. Acetate is important for milk-fat synthesis, and butyrate supports rumen epithelial energy metabolism.",
    },
    {
        "topic": "Animal health",
        "leafId": "P04.A07",
        "stem": "A case of sudden death with unclotted dark blood is suspected to be anthrax. What is the correct immediate field precaution?",
        "options": [
            {"label": "A", "text": "Do not open the carcass; inform veterinary authorities"},
            {"label": "B", "text": "Open the carcass fully to release the spores"},
            {"label": "C", "text": "Send the meat immediately to the market"},
            {"label": "D", "text": "Milk the affected herd into the common can"},
        ],
        "answer": "A",
        "explanation": "Anthrax is zoonotic and spore-forming. Carcasses must not be opened; official veterinary guidance is required for containment and safe disposal.",
    },
    {
        "topic": "Dairy science — Heat treatment",
        "leafId": "P04.A07",
        "stem": "The standard HTST milk-pasteurisation combination is approximately:",
        "options": [
            {"label": "A", "text": "63°C for 30 minutes"},
            {"label": "B", "text": "72°C for 15 seconds"},
            {"label": "C", "text": "50°C for 60 minutes"},
            {"label": "D", "text": "100°C for 30 minutes"},
        ],
        "answer": "B",
        "explanation": "HTST means high-temperature short-time, about 72°C for 15 seconds. LTLT uses 63°C for 30 minutes; UHT uses a much higher temperature for seconds.",
    },
    {
        "topic": "Dairy science — Quality tests",
        "leafId": "P04.A07",
        "stem": "The alkaline phosphatase test in milk is primarily used to check:",
        "options": [
            {"label": "A", "text": "Butterfat percentage"},
            {"label": "B", "text": "Added cane sugar"},
            {"label": "C", "text": "Adequacy of pasteurisation or raw-milk contamination"},
            {"label": "D", "text": "Protein content by Kjeldahl digestion"},
        ],
        "answer": "C",
        "explanation": "Proper pasteurisation inactivates alkaline phosphatase. A positive test suggests inadequate heat treatment or later raw-milk contamination.",
    },
    {
        "topic": "Fisheries — Feeding niches",
        "leafId": "P04.A07",
        "stem": "Which Indian major carp is principally a surface feeder?",
        "options": [
            {"label": "A", "text": "Rohu"},
            {"label": "B", "text": "Mrigal"},
            {"label": "C", "text": "Common carp"},
            {"label": "D", "text": "Catla"},
        ],
        "answer": "D",
        "explanation": "Catla feeds mainly near the surface, rohu in the water column and mrigal near the bottom. Common carp is a bottom omnivore in composite culture.",
    },
    {
        "topic": "Apiculture",
        "leafId": "P04.A07",
        "stem": "Which honeybee is known as the giant or rock bee and usually builds one large exposed comb?",
        "options": [
            {"label": "A", "text": "Apis florea"},
            {"label": "B", "text": "Apis dorsata"},
            {"label": "C", "text": "Apis cerana indica"},
            {"label": "D", "text": "Apis mellifera"},
        ],
        "answer": "B",
        "explanation": "Apis dorsata is the giant or rock bee, with a large open single comb. Apis cerana and A. mellifera are important cavity/hive-managed species.",
    },
    {
        "topic": "Agricultural economics — MSP",
        "leafId": "P04.A08",
        "stem": "Which institution recommends Minimum Support Prices after considering production costs and other specified factors?",
        "options": [
            {"label": "A", "text": "NABARD"},
            {"label": "B", "text": "FCI"},
            {"label": "C", "text": "CACP"},
            {"label": "D", "text": "DPPQ&S"},
        ],
        "answer": "C",
        "explanation": "The Commission for Agricultural Costs and Prices makes MSP recommendations; the Government takes the final decision. FCI has procurement and food-stock functions.",
    },
    {
        "topic": "Agricultural economics — Price support",
        "leafId": "P04.A08",
        "stem": "The commonly quoted '22+1' price-support grouping refers to 22 MSP crops plus:",
        "options": [
            {"label": "A", "text": "Fair and Remunerative Price for sugarcane"},
            {"label": "B", "text": "A guaranteed retail price for milk"},
            {"label": "C", "text": "A floor price for every fruit"},
            {"label": "D", "text": "A universal land lease"},
        ],
        "answer": "A",
        "explanation": "Sugarcane has a Fair and Remunerative Price alongside the 22 mandated MSP crops. MSP is not a universal guarantee of every private transaction price.",
    },
    {
        "topic": "Extension — Adopter categories",
        "leafId": "P04.A08",
        "stem": "In Rogers' adopter distribution, early adopters constitute approximately:",
        "options": [
            {"label": "A", "text": "2.5%"},
            {"label": "B", "text": "34%"},
            {"label": "C", "text": "16%"},
            {"label": "D", "text": "13.5%"},
        ],
        "answer": "D",
        "explanation": "Innovators are 2.5%, early adopters 13.5%, early and late majorities 34% each, and laggards 16%.",
    },
    {
        "topic": "Rural credit — NABARD",
        "leafId": "P04.A08",
        "stem": "NABARD was established in 1982 on the recommendation of which committee?",
        "options": [
            {"label": "A", "text": "Mohan Singh Mehta Committee"},
            {"label": "B", "text": "B. Sivaraman Committee"},
            {"label": "C", "text": "R.V. Gupta Committee"},
            {"label": "D", "text": "Swaminathan Commission"},
        ],
        "answer": "B",
        "explanation": "The B. Sivaraman Committee led to NABARD. The R.V. Gupta Committee is associated with the Kisan Credit Card, and Mohan Singh Mehta with KVKs.",
    },
    {
        "topic": "Extension history — KVK",
        "leafId": "P04.A08",
        "stem": "India's first Krishi Vigyan Kendra was established at:",
        "options": [
            {"label": "A", "text": "Pantnagar in 1960"},
            {"label": "B", "text": "Pusa in 1905"},
            {"label": "C", "text": "Puducherry in 1974"},
            {"label": "D", "text": "Etawah in 1948"},
        ],
        "answer": "C",
        "explanation": "The first KVK began at Puducherry in 1974 under TNAU, following the Mohan Singh Mehta Committee recommendation.",
    },
    {
        "topic": "Agricultural law — PPV&FR",
        "leafId": "P04.A08",
        "stem": "Under the PPV&FR Act, which activity is prohibited for farmers using seed of a protected variety?",
        "options": [
            {"label": "A", "text": "Selling it as branded seed of the protected variety"},
            {"label": "B", "text": "Saving seed from their own crop"},
            {"label": "C", "text": "Sowing farm-saved seed"},
            {"label": "D", "text": "Exchanging farm-saved seed within the statutory provision"},
        ],
        "answer": "A",
        "explanation": "The Act protects specified farmers' rights to save, use, sow and exchange farm-saved seed, but does not permit its sale as branded seed of the protected variety.",
    },
    {
        "topic": "Food law",
        "leafId": "P04.A08",
        "stem": "FSSAI derives its statutory foundation from the:",
        "options": [
            {"label": "A", "text": "Seeds Act, 1966"},
            {"label": "B", "text": "Insecticides Act, 1968"},
            {"label": "C", "text": "PPV&FR Act, 2001"},
            {"label": "D", "text": "Food Safety and Standards Act, 2006"},
        ],
        "answer": "D",
        "explanation": "The Food Safety and Standards Act, 2006 established the food-safety framework and FSSAI. The other Acts regulate seeds, pesticides and plant-variety rights.",
    },
    {
        "topic": "Global institutions — ICRISAT",
        "leafId": "P04.A08",
        "stem": "Which pairing of research centre, headquarters region and mandate is correct?",
        "options": [
            {"label": "A", "text": "IRRI—Mexico—maize and wheat"},
            {"label": "B", "text": "ICRISAT—near Hyderabad—semi-arid tropical crops"},
            {"label": "C", "text": "CIMMYT—Philippines—rice"},
            {"label": "D", "text": "IWMI—Ibadan—cassava and yam"},
        ],
        "answer": "B",
        "explanation": "ICRISAT works from Patancheru near Hyderabad on dryland crops. CIMMYT is in Mexico and IRRI is in the Philippines; IWMI works on water management.",
    },
]


AGRI_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "Soil problem and amendment",
        "recall": "Acid soil: suitable liming; sodic soil: gypsum plus leaching/drainage; saline soil: drainage and good-quality-water leaching.",
        "caution": "Gypsum supplies calcium for sodicity; it does not remove the soluble salts of a purely saline soil.",
    },
    {
        "focus": "Orchard and propagation",
        "recall": "Hexagonal gives about 15% more plants than square at equal spacing; mango—veneer graft; citrus—budding; litchi—air layering; banana—sword sucker/tissue culture.",
        "caution": "Tissue culture does not by itself certify virus freedom; use healthy source material and pathogen indexing.",
    },
    {
        "focus": "Fruit ripening and products",
        "recall": "Climacteric: mango, banana, papaya, apple; non-climacteric: citrus, grape, pineapple, litchi, pomegranate. Jam/jelly 65% TSS; squash 25% juice/40% TSS; RTS 10%/10%.",
        "caution": "KMS releases sulphur dioxide and checks browning; sodium benzoate acts in acid foods. Current FSSAI additive limits govern actual manufacture.",
    },
    {
        "focus": "Pest and disease recognition",
        "recall": "Rice yellow stem borer: dead heart/white ear; pink bollworm: rosette flower; rice blast: Pyricularia; loose smut: Ustilago tritici; late blight: Phytophthora infestans.",
        "caution": "Trichoderma antagonises plant pathogens; Trichogramma parasitises insect eggs; Epiricania attacks sugarcane Pyrilla.",
    },
    {
        "focus": "Crop-protection thresholds and weeds",
        "recall": "EIL = damage cost/control-benefit balance; ETL is the earlier action point. Cuscuta: total stem parasite; Orobanche: total root parasite; Striga: green root semi-parasite.",
        "caution": "Pesticide triangles are red, yellow, blue and green in descending toxicity; every colour still requires full label precautions.",
    },
    {
        "focus": "Breeds and reproduction",
        "recall": "Dairy cattle: Gir, Sahiwal, Red Sindhi; dual: Hariana, Ongole, Kankrej, Tharparkar; buffalo: Murrah, Bhadawari, Surti, Mehsana, Jaffarabadi. Cow gestation about 280–285 days; buffalo about 300–310 days.",
        "caution": "Mohair comes from Angora; pashmina comes from Himalayan fibre goats such as Changthangi.",
    },
    {
        "focus": "Milk, fish and bees",
        "recall": "LTLT 63°C/30 min; HTST 72°C/15 s; Gerber fat; MBRT microbial quality; phosphatase pasteurisation. Catla surface, rohu column, mrigal bottom.",
        "caution": "Apis dorsata is the giant open-nesting bee; A. cerana indica and A. mellifera are principal managed hive species.",
    },
    {
        "focus": "Farm management and prices",
        "recall": "Gross margin = gross return − variable cost. CACP recommends MSP for 22 crops; sugarcane FRP is the '+1'. NABARD gives rural/agricultural refinance; KCC channels working credit.",
        "caution": "MSP is not a universal legal guarantee for every private sale; A2+FL and C2 are different cost measures.",
    },
    {
        "focus": "Extension sequence",
        "recall": "Etawah 1948; CDP 1952; NES 1953; IADP 1960; first KVK Puducherry 1974; Lab-to-Land 1979; innovator 2.5%, early adopter 13.5%.",
        "caution": "Method demonstration shows how to do an operation; result demonstration shows the worth of the resulting practice.",
    },
    {
        "focus": "Schemes and laws",
        "recall": "PM-KISAN 2019; PMFBY 2016; PMKSY and SHC 2015; Seeds Act 1966; Insecticides Act 1968; PPV&FR 2001; Biodiversity 2002/amendment 2023; FSS Act 2006.",
        "caution": "PPV&FR farmers may save and exchange seed within the Act but may not sell protected seed as branded seed.",
    },
]
