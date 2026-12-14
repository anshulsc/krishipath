"""
Mains Paper-II High-Yield Topper Deep-Dive Compendia
----------------------------------------------------
Enriches the thinnest high-weightage Paper-II Mains chapters (U05, U09, U10,
U11, U14, U15, U16, U20) with structured master comparison tables, exact
numerical benchmarks, bilingual Hindi terms, exam traps, and practice MCQs —
compiled cleanly without touching read-only `book_build/`.
"""

from typing import Any, Dict, List

MAINS_DEEP_LEAVES: Dict[str, Dict[str, Any]] = {
    "U05": {
        "id": "U05.T00.S01",
        "topicTitle": "Topper Deep-Dive: Soil Science Master Comparison Tables",
        "title": "Soil Science Master Compendium — 8 Indian Soils, Soil Orders, Clay Minerals, Problem Soils & NPK Fertilizers",
        "hindi": "मृदा विज्ञान मास्टर सारणी — भारतीय मृदाएँ, क्ले खनिज, समस्याग्रस्त मृदा सुधार एवं उर्वरक",
        "visual": False,
        "searchTerms": [
            "Indian soil types alluvial black vertisol red laterite desert",
            "clay minerals kaolinite illite montmorillonite CEC",
            "saline alkali sodic soil pH EC ESP gypsum lime reclamation",
            "NPK fertilizer nutrient content urea DAP MOP SSP zinc sulphate",
            "मृदा विज्ञान लवणीय क्षारीय मृदा सुधार उर्वरक",
        ],
        "markdown": r"""
Soil Science (`U05`) carries heavy Paper-II Mains weightage because its numerical thresholds (**pH, EC, ESP, CEC, fertilizer N–P–K%**) are favorite direct MCQs. Master these four master grids before revising individual sections.

#### 1. Soil Texture Classes, Clay Minerals & Cation Exchange Capacity (CEC)

| Clay Mineral | Lattice Type | Expansion / Shrinking | Typical CEC ($\text{cmol(p}^+\text{)/kg}$) | Dominant Indian Soil |
|---|---|---|---|---|
| **Kaolinite** | **1:1** (Non-expanding) | None (fixed H-bonds) | **3–15** (Lowest) | Red & Laterite soils |
| **Illite (Hydrous mica)** | **2:1** (Non-expanding, $\text{K}^+$ locked) | Low | **15–40** | Alluvial soils |
| **Montmorillonite (Smectite)** | **2:1** (Expanding!) | **Very high** (deep cracks!) | **80–150** | **Black Cotton Soils (Vertisols)** |
| **Vermiculite** | **2:1** (Limited expanding) | Moderate | **100–150** (Highest mineral!) | Weathered micaceous soils |
| **Humus (Organic Colloid)** | Amorphous organic | High water-holding | **150–300+** (Highest overall!) | Forest / organic-rich soils |

- **USDA Particle Size Limits (Memorize!):** Sand = $2.0\text{–}0.05\text{ mm}$ · Silt = $0.05\text{–}0.002\text{ mm}$ · **Clay = $<0.002\text{ mm}$** (ISSS fine sand cutoff is $0.02\text{ mm}$).
- **Bulk Density vs Particle Density:** Typical arable soil **Bulk Density (BD)** = **$1.33\text{–}1.50\text{ g/cm}^3$**; **Particle Density (PD)** = **$2.65\text{ g/cm}^3$** (quartz standard); **Porosity (%)** $= \left(1 - \frac{\text{BD}}{\text{PD}}\right)\times 100 \approx \mathbf{50\%}$!

#### 2. Problem Soils Classification & Reclamation (Top Mains Trap!)

| Soil Type | pH | EC ($\text{dS/m}$ at 25 °C) | ESP (%) | Local Name & Exact Reclamation |
|---|---|---|---|---|
| **Acid Soil** | **$<6.5$** | Low | Low | Apply **Agricultural Lime** ($\text{CaCO}_3$ / Dolomite) to raise pH. |
| **Saline Soil** *(White alkali / Solonchak)* | **$<8.5$** | **$>4.0$** | **$<15\%$** | **Leaching with good-quality irrigation water + drainage** (NO gypsum needed!). |
| **Alkali / Sodic Soil** *(Black alkali / Solonetz)* | **$>8.5$** | **$<4.0$** | **$>15\%$** | Apply **Gypsum** ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) — $\text{Ca}^{2+}$ replaces $\text{Na}^+$ on clay — then leach! (Pyrites for calcareous sodic soils.) |
| **Saline–Sodic Soil** | Variable ($\sim 8.5$) | **$>4.0$** | **$>15\%$** | Apply **Gypsum FIRST**, then leach (leaching alone turns it sodic!). |

#### 3. Major Fertilizers — Exact Nutrient Content & Key Exam Facts

| Fertilizer | Nutrient Content (%) | Key Exam Fact |
|---|---|---|
| **Urea** ($\text{CO(NH}_2)_2$) | **46% N** (Amide form) | Highest N among solid fertilizers; **biuret limit $<1.5\%$** (foliar $<0.5\%$); **Neem-coated urea** slows nitrification! |
| **DAP (Di-Ammonium Phosphate)** | **18% N + 46% $\text{P}_2\text{O}_5$** | Most popular complex basal fertilizer in India. |
| **SSP (Single Super Phosphate)** | **16% $\text{P}_2\text{O}_5$ + 12% S + 19% Ca** | Best P source for **oilseeds & pulses** (supplies Sulphur!). |
| **MOP (Muriate of Potash — KCl)** | **60% $\text{K}_2\text{O}$** | Avoid in **tobacco, potato & sugarcane** (chloride hurts quality → use **SOP: 50% $\text{K}_2\text{O}$ + 18% S**!). |
| **Ammonium Sulphate** | **20.6% N + 24% S** | Acid-forming; ideal for **tea & submerged paddy** (ammoniacal N resists leaching!). |
| **Zinc Sulphate Heptahydrate** | **21% Zn + 10% S** | Standard cure for **Khaira disease of rice** (5 kg $\text{ZnSO}_4$ + 2.5 kg lime spray). |

**Exam trap:** **Soil pH** measures **active acidity**, whereas **lime requirement** must neutralize **reserve (exchangeable) acidity**. And **$\text{P}_2\text{O}_5 \times 0.436 = \text{P}$** while **$\text{K}_2\text{O} \times 0.83 = \text{K}$**!
""",
    },

    "U09": {
        "id": "U09.T00.S01",
        "topicTitle": "Topper Deep-Dive: Agricultural Engineering Formula & Machinery Vault",
        "title": "Agricultural Engineering Master Sheet — 2-Stroke vs 4-Stroke, Tillage Implements, Sprayers, Power & Renewable Energy",
        "hindi": "कृषि अभियांत्रिकी मास्टर सारणी — इंजन, भू-परिष्करण यंत्र, स्प्रेयर एवं नवीकरणीय ऊर्जा",
        "visual": False,
        "searchTerms": [
            "agricultural engineering tractor engine diesel petrol compression ratio firing order",
            "primary secondary tillage MB plough disc harrow rotavator seed drill",
            "field capacity field efficiency draft horsepower formula",
            "knapsack sprayer hydraulic nozzle biogas KVIC Deenbandhu",
            "कृषि अभियांत्रिकी ट्रैक्टर हल बायोगैस",
        ],
        "markdown": r"""
Agricultural Engineering (`U09`) yields rapid, clean marks in Paper-II when you keep **engine comparison numbers, implement angles, field-capacity formulas, and biogas plant types** in one crystal-clear reference sheet.

#### 1. Petrol (SI) vs Diesel (CI) Engine & Tractor Quick Facts

| Parameter | Petrol Engine (Spark Ignition — SI) | Diesel Engine (Compression Ignition — CI) |
|---|---|---|
| **Cycle & Fuel Supply** | **Otto Cycle** · **Carburettor** (air + fuel mixed outside) | **Diesel Cycle** · **Fuel Injector** (air compressed alone, fuel sprayed!) |
| **Compression Ratio** | **5:1 to 8:1** | **14:1 to 22:1** (much higher → higher thermal efficiency **32–38%**!) |
| **Ignition** | **Spark plug** | Self-ignition from hot compressed air (~500–700 °C) |
| **4-Cylinder Firing Order** | **1–3–4–2** or **1–2–4–3** | **1–3–4–2** (standard in 4-cylinder Indian tractors!) |
| **Power Strokes** | 4-stroke = **1 power stroke per 2 crankshaft revolutions** (720°); 2-stroke = **1 per 1 revolution** (360°). |

- **Essential Engineering Formulas:**
  - **Theoretical Field Capacity (TFC, ha/h):** $\text{TFC} = \frac{W \times S}{10}$ (where $W$ = width in **m**, $S$ = speed in **km/h**!).
  - **Field Efficiency (%):** $\eta_f = \frac{\text{Effective Field Capacity (EFC)}}{\text{TFC}} \times 100$ (typically 65–85%).
  - **Drawbar Power (kW):** $P = \frac{\text{Draft (kN)} \times \text{Speed (m/s)}}{1}$ · **Metric HP:** $1\text{ HP} = \mathbf{746\text{ W}}$ (British) / **$735.5\text{ W}$** (Metric) · **1 pair of bullocks** $\approx \mathbf{0.75\text{–}1.0\text{ HP}}$ · **1 human worker** $\approx \mathbf{0.1\text{ HP}}$.

#### 2. Primary vs Secondary Tillage, Seeding & Plant-Protection Implements
- **Primary Tillage (opens & inverts deep soil):** **Mouldboard (MB) Plough** (cuts, lifts, inverts furrow slice — key parts: *share, mouldboard, landside, frog*), **Disc Plough** (best for **stony, sticky, stump-filled soils** — **disc angle $42^\circ\text{–}45^\circ$**, **tilt angle $15^\circ\text{–}25^\circ$**!), **Subsoiler** (breaks hardpan below 40–50 cm), **Chisel Plough**.
- **Secondary Tillage (clod crushing & seedbed):** **Disc Harrow**, **Cultivator**, **Rotavator** (PTO-driven — completes primary + secondary tillage in 1 pass!), **Planker / Patela**, **Puddler** (for transplanted paddy!).
- **Seed Drills & Planters:** **Fluted roller** metering for cereals (wheat/barley); **Inclined plate / cup feed** for bold seeds (maize, cotton, groundnut). **Zero-Till Seed-cum-Fertilizer Drill** sows wheat directly into rice stubble (saves time, diesel & stops stubble burning!).
- **Sprayers & Nozzles:** **Flat-fan nozzle** = ideal for **herbicides**; **Hollow-cone nozzle** = ideal for **insecticides & fungicides**! Hydraulic knapsack sprayer pressure = $3\text{–}5\text{ kg/cm}^2$; **Ultra-Low Volume (ULV)** spray volume $<5\text{ L/ha}$.
- **Biogas Plants (Anaerobic Digestion → 55–65% Methane $\text{CH}_4$ + 35–40% $\text{CO}_2$):** **KVIC Model** = **floating steel gas holder** (constant pressure); **Janata & Deenbandhu Models** = **fixed dome** (lower cost, brick masonry, built underground — Deenbandhu is the most popular rural Indian model!).
""",
    },

    "U10": {
        "id": "U10.T00.S01",
        "topicTitle": "Topper Deep-Dive: Cell Biology & Genetics Ratios Master Sheet",
        "title": "Cell Biology & Genetics Master Vault — Mitosis vs Meiosis, Mendelian Ratios, Gene Interactions & Chromosomal Aberrations",
        "hindi": "कोशिका विज्ञान एवं आनुवंशिकी मास्टर सारणी — समसूत्री-अर्धसूत्री विभाजन, मेंडल अनुपात एवं जीन अंतःक्रिया",
        "visual": False,
        "searchTerms": [
            "mitosis vs meiosis prophase I leptotene zygotene pachytene crossing over",
            "Mendelian ratios 3:1 9:3:3:1 test cross back cross",
            "epistasis gene interaction ratios 9:7 12:3:1 9:3:4 15:1 13:3",
            "linkage crossing over Morgan chromosomal aberrations trisomy polyploidy",
            "समसूत्री अर्धसूत्री विभाजन मेंडल अनुपात जीन अंतःक्रिया",
        ],
        "markdown": r"""
Cell Biology & Genetics (`U10`) is one of the highest-scoring Paper-II chapters once you lock down **Meiosis Prophase-I substages**, **DNA/RNA contrasts**, and the **8 famous Modified Di-hybrid Gene Interaction Ratios**.

#### 1. Cell Cycle & Meiosis Prophase-I Substages (`L-Z-P-D-D`)
**Memory aid:** **"Lazy Zebra Pushes Down Doors"** → **L**eptotene → **Z**ygotene → **P**achytene → **D**iplotene → **D**iakinesis!

| Substage of Prophase-I | Signature Cytological Event (Guaranteed Mains MCQ!) |
|---|---|
| **Leptotene** | Chromosomes condense into thin beaded threads (*bouquet stage*). |
| **Zygotene** | **Synapsis** — homologous chromosomes pair up forming **Bivalents / Tetrads** (synaptonemal complex!). |
| **Pachytene** | **Crossing Over (Recombination)** between **non-sister chromatids** of homologous chromosomes! |
| **Diplotene** | Homologues begin separating, remaining joined at **X-shaped Chiasmata**! |
| **Diakinesis** | **Terminalization** of chiasmata; nuclear membrane & nucleolus vanish. |

- **Cell Cycle Phases:** **$G_1$** (growth/RNA & protein synthesis) → **$S$ Phase** (**DNA Replication & histone synthesis!**) → **$G_2$** (preparation) → **$M$ Phase** (**Metaphase** = best stage to count & photograph chromosomes because they align at the equatorial plate; **Colchicine** arrests mitosis at **Metaphase** by blocking spindle fibres to double chromosomes!).
- **Mitosis vs Meiosis:** Mitosis = **Equational** ($2n \to 2n$, 2 identical daughter cells, somatic growth); Meiosis = **Reductional** ($2n \to n$, 4 genetically diverse gametes, sexual reproduction).

#### 2. Classic Mendelian & Modified Epistasis $F_2$ Ratios (Top Paper-II Table!)

| Genetic Cross / Gene Interaction | Classic $F_2$ Phenotypic Ratio | Classic Exam Example |
|---|---|---|
| **Monohybrid Complete Dominance** | **$3 : 1$** (Genotypic **$1:2:1$**) | Mendel's Tall vs Dwarf pea |
| **Incomplete Dominance / Co-dominance** | **$1 : 2 : 1$** | *Mirabilis jalapa* (4 o'clock pink flowers) / ABO blood group |
| **Monohybrid Test Cross** ($Aa \times aa$) | **$1 : 1$** | Checks whether a dominant plant is homozygous or heterozygous! |
| **Dihybrid Independent Assortment** | **$9 : 3 : 3 : 1$** (Test cross: **$1:1:1:1$**) | Yellow-Round × Green-Wrinkled pea |
| **Complementary Gene Action** | **$9 : 7$** | Sweet pea (*Lathyrus odoratus*) purple flower colour |
| **Supplementary / Recessive Epistasis** | **$9 : 3 : 4$** | Coat colour in mice / Onion bulb colour |
| **Dominant Epistasis** | **$12 : 3 : 1$** | Summer squash (*Cucurbita pepo*) fruit colour |
| **Inhibitory Gene Action** | **$13 : 3$** | Rice leaf colour / White Leghorn poultry plumage |
| **Duplicate Dominant Epistasis** | **$15 : 1$** | Shepherd's purse (*Capsella*) seed capsule shape |
| **Duplicate Genes with Cumulative Effect** | **$9 : 6 : 1$** | Barley awn / Squash fruit shape |

- **Chromosomal Variations:** **Aneuploidy** = change in 1–2 chromosomes: **Monosomic ($2n-1$)**, **Nullisomic ($2n-2$)**, **Trisomic ($2n+1$)** (Down syndrome = Trisomy 21), **Tetrasomic ($2n+2$)**. **Euploidy / Polyploidy** = full genome sets: Bread wheat (*Triticum aestivum*) is an **allohexaploid ($2n = 6x = 42$, AABBDD)**; **Triticale** = first man-made cereal (*Wheat × Rye*)!
""",
    },

    "U11": {
        "id": "U11.T00.S01",
        "topicTitle": "Topper Deep-Dive: Plant Breeding Methods & Male Sterility Vault",
        "title": "Plant Breeding Master Compendium — Self vs Cross-Pollinated Methods, Male Sterility (CGMS), Heterosis & Marker-Assisted Selection",
        "hindi": "पादप प्रजनन मास्टर सारणी — प्रजनन विधियाँ, नर बंध्यता (CMS/CGMS), संकर ओज एवं आणविक प्रजनन",
        "visual": False,
        "searchTerms": [
            "plant breeding pure line mass pedigree bulk backcross recurrent selection",
            "male sterility GMS CMS CGMS A line B line R line hybrid seed",
            "heterosis hybrid vigour Shull dominance overdominance hypothesis",
            "self incompatibility sporophytic gametophytic mutation breeding",
            "पादप प्रजनन शुद्ध वंशक्रम वंशावली नर बंध्यता संकर ओज",
        ],
        "markdown": r"""
Plant Breeding (`U11`) has 22 compact syllabus leaves in Paper-II—this master synthesis connects **every breeding method, male-sterility line (`A / B / R`), heterosis theory, and crop pollination group** so you never mix them up.

#### 1. Breeding Methods Matched to Crop Pollination Mode

| Method | Best Crop Group | Core Principle & Exam Keyword |
|---|---|---|
| **Pure Line Selection** *(Johannsen, 1903 — Princess bean!)* | **Self-pollinated** | Progeny of a **single homozygous self-pollinated plant** → completely uniform, narrow adaptability; zero genetic variation inside a pure line! |
| **Mass Selection** | Self & Cross-pollinated | Bulk seeds from many superior-looking plants (phenotypic selection, retains broader adaptability). |
| **Pedigree Method** | **Self-pollinated** (after hybridization) | Individual plant selection from $F_2$ onwards with **complete ancestry record** (best for **qualitative & quantitative** traits). |
| **Bulk Method** *(Nilsson-Ehle)* | **Self-pollinated** | $F_2$–$F_5$ grown in bulk with **natural selection**; cheap & simple; single-plant selection starts in $F_6$. |
| **Single Seed Descent (SSD)** | **Self-pollinated** | Advances 1 seed per plant rapidly in greenhouse/off-season to produce **Recombinant Inbred Lines (RILs)** quickly. |
| **Backcross Method** | Self & Cross-pollinated | Transfers **1–2 specific oligogenic genes** (e.g., rust resistance!) from Donor Parent into an elite **Recurrent Parent**! |
| **Recurrent Selection** *(Simple, GCA, SCA, Reciprocal)* | **Cross-pollinated** | Repeated cycles of selection + intermating to raise frequency of favourable alleles while keeping genetic variability alive. |
| **Synthetic vs Composite Variety** | **Cross-pollinated** | **Synthetic** = open-pollinated mix of lines **tested for GCA**; **Composite** = mix of lines **NOT tested for GCA** (farmers can save composite seed!). |

#### 2. Male Sterility Systems & The `A · B · R` Hybrid Seed Engine (High-Yield Mains!)
- **GMS (Genetic Male Sterility):** Controlled by nuclear genes (usually recessive $msms$); requires roguing 50% fertile plants; **TGMS / PGMS** (Thermo-/Photo-sensitive) powers **two-line hybrid rice**!
- **CMS (Cytoplasmic Male Sterility):** Controlled ONLY by **mitochondrial cytoplasm** — useful for **vegetative/ornamental crops** (e.g., onion) where seed isn't harvested.
- **CGMS (Cytoplasmic–Genetic Male Sterility — Three-Line System, used in Rice, Pearl Millet, Sorghum, Sunflower!):**
  - **`A-Line` (Male Sterile Female Parent):** Sterile cytoplasm ($S$) + recessive nuclear ($rr$) → produces hybrid seed when crossed with `R-line`!
  - **`B-Line` (Maintainer Line):** Normal cytoplasm ($N$) + recessive nuclear ($rr$) → **isogenic to A-line**; crossed with `A-line` ($A \times B$) strictly to **multiply/maintain A-line seed**!
  - **`R-Line` (Restorer Line):** Dominant nuclear fertility-restorer genes ($RR$) → crossed with `A-line` ($A \times R$) to produce **fertile $F_1$ commercial hybrid seed**!
- **Heterosis (Hybrid Vigour — term coined by G.H. Shull, 1914):** Superiority of $F_1$ over parents: **Average/Mid-parent heterosis**, **Heterobeltiosis** (over **better parent**), **Standard / Economic heterosis** (over **best commercial check** — most useful to farmers!). First Indian hybrid crops: **Maize** (*Ganga-1*, 1961), **Sorghum** (*CSH-1*, 1964), **Pearl Millet** (*HB-1*, 1965), **Cotton** (*H-4*, C.T. Patel, 1970 — world's first commercial cotton hybrid!), **Pigeonpea** (*ICPH-8*, 1991), **Rice** (*APHR-1/CORH-1*, 1994).
""",
    },

    "U14": {
        "id": "U14.T00.S01",
        "topicTitle": "Topper Deep-Dive: Biochemistry, PGRs & Stress Physiology Vault",
        "title": "Plant Biochemistry & PGR Master Chart — C3/C4/CAM Comparison, Respiration ATP Yield, 5 Hormones & Abiotic Stress",
        "hindi": "पादप जैव रसायन एवं वृद्धि नियामक सारणी — C3/C4/CAM, श्वसन ATP, पादप हार्मोन एवं तनाव",
        "visual": False,
        "searchTerms": [
            "C3 C4 CAM photosynthesis Kranz anatomy RuBisCO PEPcase photorespiration",
            "glycolysis Krebs cycle ATP yield respiratory quotient RQ",
            "plant growth regulators auxin gibberellin cytokinin ABA ethylene bioassay",
            "vernalization photoperiodism short day long day phytochrome proline drought",
            "प्रकाश संश्लेषण पादप हार्मोन श्वसन गुणांक",
        ],
        "markdown": r"""
#### 1. $C_3$ vs $C_4$ vs CAM Photosynthesis — Complete Exam Comparison

| Feature | $C_3$ Plants | $C_4$ Plants *(Hatch–Slack Pathway)* | CAM Plants *(Crassulacean Acid Metabolism)* |
|---|---|---|---|
| **Examples** | **Wheat, Rice, Barley, Pulses, Cotton, Potato** | **Maize, Sugarcane, Sorghum, Pearl Millet, *Amaranthus*** | **Pineapple, Agave, Cactus, Aloe vera, Opuntia** |
| **First Stable Product** | **3-PGA** (3-Carbon) | **OAA** (Oxaloacetic Acid, 4-Carbon) | **Malic acid** (stored in vacuole at **night**!) |
| **Primary $\text{CO}_2$ Enzyme** | **RuBisCO** | **PEP carboxylase** (mesophyll) → RuBisCO (bundle sheath) | PEPcase (night) → RuBisCO (day) |
| **Kranz Anatomy** | Absent | **Present** (dimorphic chloroplasts!) | Absent |
| **Photorespiration** | **High** (reduces net yield!) | **Negligible / Absent** | Very low |
| **Water Use Efficiency (WUE)** | Low | **High** | **Highest** (stomata open at **NIGHT — scotoactive!**) |

#### 2. Respiration ATP Yield & Respiratory Quotient ($\text{RQ} = \text{CO}_2 / \text{O}_2$)
- **Sites:** **Glycolysis** = Cytoplasm (2 net ATP + 2 NADH); **Link reaction & Krebs (TCA) Cycle** = Mitochondrial matrix; **ETC / Oxidative phosphorylation** = Inner mitochondrial membrane (cristae). Total aerobic yield from 1 glucose $\approx \mathbf{30\text{–}32\text{ ATP}}$ (classic 36–38 ATP).
- **Respiratory Quotient (RQ) Benchmarks:** **Carbohydrates = $1.0$** · **Fats / Oilseeds = $\approx 0.7$** ($<1$) · **Proteins = $\approx 0.8\text{–}0.9$** · **Organic acids = $>1$** (Oxalic $= 4.0$, Malic $= 1.33$) · **Anaerobic respiration = $\infty$ (Infinity)** · **Succulents (CAM) at night = $0$**!

#### 3. Five Plant Hormones, Precursors, Bioassays & Practical Uses

| Hormone | Chemical Precursor | Classic Bioassay | Practical Agricultural Use |
|---|---|---|---|
| **Auxin** (IAA, IBA, NAA, 2,4-D) | **Tryptophan** (needs **Zn**!) | *Avena* coleoptile curvature | **IBA** for cutting rooting; **NAA** prevents fruit drop; **2,4-D** broadleaf herbicide (>20 ppm) & fruit set. |
| **Gibberellin ($GA_3$)** | Acetyl-CoA / Mevalonic acid | Barley endosperm $\alpha$-amylase | **Grape berry elongation**, bolting, breaks seed/bud dormancy, malting in barley. |
| **Cytokinin** (Kinetin, Zeatin) | Adenine (Purine) | Tobacco pith callus / Chlorophyll retention | **Delays leaf senescence (Richmond–Lang effect)**, stimulates shoot buds in tissue culture! |
| **Abscisic Acid (ABA)** | Violaxanthin (Carotenoid) | Stomatal closure test | **"Stress hormone"** — closes stomata during drought, induces bud/seed dormancy. |
| **Ethylene** (Gaseous!) | **Methionine** | Pea triple-response test | **Fruit ripening** (Ethephon), pineapple flowering, latex flow in rubber, promotes female flowers in cucurbits. |

- **Stress Physiology & Photoperiodism:** **Proline** is the classic osmolyte accumulating in drought/saline-stressed leaves! **Short-Day Plants (SDP)** = Rice, Soybean, Sugarcane, Tobacco, Chrysanthemum; **Long-Day Plants (LDP)** = Wheat, Barley, Oat, Pea, Spinach; **Day-Neutral** = Tomato, Maize, Cotton, Sunflower. **Vernalization** = cold treatment promoting flowering (perceived by **shoot apex/embryo**, hormone *vernalin*).
""",
    },

    "U15": {
        "id": "U15.T00.S01",
        "topicTitle": "Topper Deep-Dive: Horticulture & Post-Harvest Master Charts",
        "title": "Horticulture Master Vault — Fruit Types, Propagation Methods, Famous Varieties, Climacteric vs Non-Climacteric & Processing",
        "hindi": "उद्यान विज्ञान मास्टर सारणी — फल प्रकार, प्रवर्धन विधियाँ, प्रमुख किस्में एवं तुड़ाई-उपरांत तकनीक",
        "visual": False,
        "searchTerms": [
            "horticulture fruit types drupe berry hesperidium pepo syconus sorosis",
            "vegetative propagation mango veneer grafting citrus air layering banana sword sucker",
            "famous fruit vegetable varieties mango Amrapali Mallika Arka Pusa",
            "climacteric non climacteric fruits jam jelly TSS pectin Brix",
            "उद्यान विज्ञान फल प्रवर्धन किस्में जेली जैम",
        ],
        "markdown": r"""
#### 1. Major Indian Fruits — Botanical Fruit Type, Edible Part & Commercial Propagation

| Fruit Crop | Fruit Type | Edible Part | Commercial Propagation Method | Famous Exam Varieties |
|---|---|---|---|---|
| **Mango** (*King of Fruits*) | **Drupe** | **Mesocarp** | **Veneer grafting** / Softwood grafting | *Alphonso* (spongy tissue!), ***Amrapali*** (Dashehari × Neelum — high-density dwarf!), *Mallika*, *Ratna*, *Sindhu* (seedless!) |
| **Banana** | **Berry** | Mesocarp & Endocarp | **Sword suckers** / Tissue culture | *Grand Naine (G-9)*, *Dwarf Cavendish*, *Poovan*, *Nendran* |
| **Citrus** (Mandarin/Lime) | **Hesperidium** | Juicy placental hairs | **T-budding (Shield budding)**; Acid lime by seed | *Kinnow* (King × Willow Leaf), *Nagpur Santra*, *Kagzi Lime* |
| **Guava** (*Apple of Tropics*) | **Berry** | Thalamus & Pericarp | **Stooling (Mound layering)** / Air layering | *Allahabad Safeda*, *L-49 (Sardar)*, *Lalit* (pink pulp) |
| **Grape** | **Berry** | Pericarp & Placenta | **Hardwood stem cutting** | *Thompson Seedless*, *Anab-e-Shahi*, *Arka Hans* |
| **Pomegranate** | **Balausta** | **Juicy aril** (seed coat) | **Air layering (Gootee)** / Hardwood cutting | *Bhagwa*, *Ganesh*, *Mridula* |
| **Apple** | **Pome** *(False fruit)* | **Fleshy thalamus** | **Tongue / Whip grafting** (M-9 dwarf rootstock!) | *Red Delicious*, *Royal Delicious*, *Chaubattia Anupam* |
| **Papaya** | **Berry** | Mesocarp | **Seed** (papain from raw fruit latex!) | *Pusa Nanha* (ultra-dwarf!), *Pusa Delicious* (gynodioecious), *Red Lady* |
| **Litchi** | **Nut** | **Fleshy aril** | **Air layering (Gootee)** | *Shahi*, *China*, *Muzaffarpur* |
| **Pineapple / Jackfruit** | **Sorosis** (Multiple) | Bracts/Perianth | Slips & Suckers (Pineapple) | *Kew*, *Queen* |
| **Strawberry** | **Etaerio of achenes** | Fleshy thalamus | **Runners** | *Chandler*, *Camarosa* |

#### 2. Climacteric vs Non-Climacteric Fruits & Post-Harvest Processing Benchmarks
- **Climacteric Fruits** *(ripen AFTER harvest with a sharp ethylene & respiration burst!)*: **Mango, Banana, Papaya, Guava, Apple, Sapota, Tomato, Avocado, Fig**.
- **Non-Climacteric Fruits** *(MUST ripen on the plant — no post-harvest ripening burst!)*: **Citrus (Orange/Lime), Grape, Pomegranate, Litchi, Pineapple, Strawberry, Watermelon, Ber**.
- **FPO / FSSAI Fruit Preservation Standards (Guaranteed Paper-II Numbers!):**
  - **Jam:** Minimum **68% TSS (°Brix)** & **45% fruit pulp** (acid 0.5–0.6%).
  - **Jelly:** Minimum **65% TSS** & **45% fruit extract** — requires **Pectin (0.5–1%) + Sugar (60–65%) + Acid (pH 3.2)** (Guava & Apple are pectin-rich! **Jelmeter** tests pectin; **Sheet/Flake test** checks endpoint at 105.5 °C!).
  - **Squash:** **40–50% TSS** & **25% fruit juice** · **RTS (Ready-to-Serve):** **10% TSS** & **10% juice**.
  - **Chemical Preservatives:** **KMS (Potassium Metabisulphite — releases $\text{SO}_2$)** for **colourless/light juices** (lime, mango, litchi — bleaches anthocyanin!); **Sodium Benzoate** for **coloured juices** (tomato, jamun, phalsa, pomegranate!).
""",
    },

    "U16": {
        "id": "U16.T00.S01",
        "topicTitle": "Topper Deep-Dive: Crop Pests, Diseases & Pesticides Master Vault",
        "title": "Entomology & Plant Pathology Master Sheet — Insect Orders, Major Pests, Fungal/Bacterial/Viral Diseases, Biocontrol & Pesticide Color Codes",
        "hindi": "कीट एवं पादप रोग विज्ञान मास्टर सारणी — प्रमुख कीट, रोग, जैव नियंत्रण एवं कीटनाशक त्रिकोण रंग",
        "visual": False,
        "searchTerms": [
            "major insect pests rice stem borer BPH cotton bollworm mustard aphid gram pod borer",
            "plant diseases rice blast wheat rust tikka blight red rot",
            "biocontrol Trichogramma Trichoderma NPV Beauveria Bt",
            "pesticide toxicity label triangle color red yellow blue green LD50",
            "कीट विज्ञान पादप रोग जैव नियंत्रण कीटनाशक लेबल रंग",
        ],
        "markdown": r"""
#### 1. High-Yield Crop Pests, Damage Symptoms & Biocontrol Agents

| Crop | Major Insect Pest | Signature Field Symptom | Key Biocontrol / IPM Tool |
|---|---|---|---|
| **Rice** | **Yellow Stem Borer** (*Scirpophaga incertulas*) | **Dead heart** (vegetative) & **White earhead** (reproductive) | ***Trichogramma japonicum*** (egg parasitoid!) |
| **Rice** | **Brown Planthopper (BPH)** (*Nilaparvata lugens*) | **Hopper burn** (circular drying patches); transmits Grassy stunt | Avoid excess N; **alleyways**; Mirid bug predator |
| **Rice** | **Gall Midge** (*Orseolia oryzae*) | **Silver shoot / Onion leaf** | Resistant varieties (*Phalguna, Surekha*) |
| **Cotton** | **Pink Bollworm** (*Pectinophora gossypiella*) | **Rosette flowers**, double-seed formation | Pheromone traps (*Gossyplure*), early termination |
| **Cotton / Gram** | **American Bollworm / Gram Pod Borer** (*Helicoverpa armigera*) | Circular bore holes on pods/bolls (head inside, body outside!) | **HaNPV** (250 LE/ha), ***Bt* (Cry1Ac)**, bird perches, marigold trap crop |
| **Mustard** | **Mustard Aphid** (*Lipaphis erysimi*) | Curling, honeydew + sooty mould | Early sowing, **Ladybird beetle (*Coccinella*)** |
| **Sugarcane** | **Pyrilla** (*Pyrilla perpusilla*) | Yellowing + black sooty mould | ***Epiricania melanoleuca*** (classic Indian biocontrol success!) |
| **Stored Grains** | **Rice Weevil** (*Sitophilus oryzae*) / **Khapra Beetle** (*Trogoderma granarium*) | Internal grain hollowing / **Khapra** thrives in dry hot stores! | Dry grain to **$<10\text{–}12\%$ moisture**; hermetic storage |

#### 2. Top Crop Diseases & Causal Agents
- **Rice:** **Blast** (*Magnaporthe oryzae* — fungus, spindle spots with grey centre), **Bacterial Leaf Blight — BLB** (*Xanthomonas oryzae* — **ooze test** positive, *kresek* wilt!), **Brown Spot** (*Bipolaris oryzae* — caused **1943 Bengal Famine!**), **Tungro** (Virus — transmitted by **Green Leafhopper *Nephotettix***).
- **Wheat:** **Black/Stem Rust** (*Puccinia graminis tritici* — alternate host **Barberry**), **Brown/Leaf Rust** (*P. triticina*), **Yellow/Stripe Rust** (*P. striiformis*), **Loose Smut** (*Ustilago segetum tritici* — **internally seed-borne** → **Solar heat treatment** by Luthra & Sattar / Carboxin!), **Karnal Bunt** (*Tilletia indica* — fishy trimethylamine smell!).
- **Other Must-Know Classics:** **Late Blight of Potato** (*Phytophthora infestans* — **1845 Irish Famine!**; **Bordeaux Mixture** $\text{CuSO}_4 + \text{Lime} + \text{Water}$ by Millardet!), **Red Rot of Sugarcane** (*Colletotrichum falcatum* — alcoholic smell & white cross-bands inside cane), **Tikka of Groundnut** (*Cercospora*), **Panama Wilt of Banana** (*Fusarium oxysporum*), **Citrus Canker** (*Xanthomonas citri* — bacteria), **Yellow Vein Mosaic of Okra (Bhindi)** (Virus — vector **Whitefly *Bemisia tabaci***!).

#### 3. Pesticide Toxicity Triangle Colors (Insecticides Rules — Guaranteed MCQ!)

| Label Triangle Colour | Toxicity Class | Oral $\text{LD}_{50}$ (mg/kg) | Warning Word |
|---|---|---|---|
| **Bright Red** | **Extremely Toxic** | **1–50** | **POISON** (Skull & crossbones) |
| **Bright Yellow** | **Highly Toxic** | **51–500** | **POISON** |
| **Bright Blue** | **Moderately Toxic** | **501–5,000** | **DANGER** |
| **Bright Green** | **Slightly Toxic** | **$>5,000$** | **CAUTION** |

**Memory aid:** **"Red–Yellow–Blue–Green" = *Really Yucky Bugs Go* (Most → Least Toxic!)**. And **ETL (Economic Threshold Level)** is ALWAYS **lower** than **EIL (Economic Injury Level)** — spray AT ETL so pests never cross EIL!
""",
    },

    "U20": {
        "id": "U20.T00.S01",
        "topicTitle": "Topper Deep-Dive: Food Microbiology, Dairy & Safety Master Sheet",
        "title": "Food Microbiology & Processing Master Vault — Pasteurization Temps, Milk Standards, Spoilage Microbes, Fermentation & HACCP/FSSAI",
        "hindi": "खाद्य सूक्ष्मजीव विज्ञान एवं प्रसंस्करण सारणी — पाश्चुरीकरण, दुग्ध मानक, किण्वन एवं HACCP/FSSAI",
        "visual": False,
        "searchTerms": [
            "pasteurization LTLT HTST UHT phosphatase test methylene blue MBRT",
            "milk composition fat SNF cow buffalo toned double toned",
            "food spoilage Clostridium botulinum Salmonella flat sour canning",
            "fermentation yoghurt dahi cheese kefir vinegar sauerkraut",
            "HACCP 7 principles FSSAI 2006 ISO 22000 water activity",
            "पाश्चुरीकरण दुग्ध मानक खाद्य सुरक्षा HACCP FSSAI",
        ],
        "markdown": r"""
#### 1. Thermal Processing & Milk Pasteurization Benchmarks (Exact Exam Numbers!)

| Method | Exact Temperature & Holding Time | Target Organism & Verification Test |
|---|---|---|
| **LTLT (Batch / Holding)** | **$63\ ^\circ\text{C}$ for 30 minutes** | Destroys ***Coxiella burnetii*** (most heat-resistant non-spore pathogen in milk!) & *Mycobacterium tuberculosis*. |
| **HTST (Continuous Flash)** | **$72\ ^\circ\text{C}$ for 15 seconds** | Standard commercial dairy pasteurization — verified by **Negative Alkaline Phosphatase Test**! |
| **UHT (Ultra-High Temp)** | **$135\text{–}150\ ^\circ\text{C}$ for 2–4 seconds** | Commercial sterility (aseptic Tetra Pak — lasts months unrefrigerated!). |
| **Blanching** (Vegetables) | $80\text{–}100\ ^\circ\text{C}$ for 1–5 min | Inactivates browning enzymes (**Peroxidase / Catalase / Polyphenol Oxidase**) before freezing/canning! |
| **Canning Sterilization** | **$121.1\ ^\circ\text{C}$ ($250\ ^\circ\text{F}$)** (15 psi retort) | Destroys ***Clostridium botulinum*** spores (**12D process** in low-acid foods with $\text{pH} > 4.6$!). |

- **Indian Milk Standards (FSSAI — Fat % / SNF %):** **Buffalo milk** = **6.0% Fat / 9.0% SNF** · **Cow milk** = **3.5% Fat / 8.5% SNF** · **Standardized milk** = **4.5% / 8.5%** · **Toned milk** = **3.0% / 8.5%** · **Double Toned milk** = **1.5% / 9.0%** · **Skimmed milk** = **$\le 0.5\%$ Fat / 8.7% SNF**.
- **Dairy Quick Tests:** **Lactometer** checks specific gravity (cow milk ~1.028–1.030, buffalo ~1.030–1.032 — adding water lowers density!); **Gerber Method** measures **milk fat %**; **MBRT (Methylene Blue Reduction Test)** checks **microbial load** (faster decolourization = poorer milk quality!).

#### 2. Beneficial Fermentations, Foodborne Pathogens & Water Activity ($a_w$)
- **Beneficial Starters:** **Dahi / Curd** = *Lactobacillus* & *Lactococcus lactis*; **Yoghurt** = ***Streptococcus thermophilus* + *Lactobacillus delbrueckii* subsp. *bulgaricus*** (1:1); **Swiss Cheese eyes** = *Propionibacterium freudenreichii* ($\text{CO}_2$ gas!); **Vinegar** = Yeast (ethanol) → ***Acetobacter aceti*** (acetic acid); **Idli / Dosa** = *Leuconostoc mesenteroides* (leavening) + *Lactobacillus*; **Sauerkraut** = *Leuconostoc* → *Lactobacillus plantarum*.
- **Water Activity ($a_w$) Growth Cutoffs:** Most **Bacteria** stop below **$a_w < 0.90$** (*Staphylococcus aureus* tolerates down to $0.86$); **Yeasts** $\sim 0.88$; **Moulds** grow down to **$0.70\text{–}0.80$**; **NO microbial growth below $a_w < 0.60$**!
- **Key Pathogens & Spoilage:** ***Clostridium botulinum*** (anaerobic neurotoxin in under-processed low-acid cans — swollen cans); ***Bacillus stearothermophilus*** (**Flat Sour spoilage** — sour acid without gas swelling!); ***Aspergillus flavus*** (**Aflatoxin** in moist groundnut/maize — carcinogenic!).
- **Food Safety Frameworks:** **FSSAI** established under **Food Safety and Standards Act, 2006** (HQ New Delhi, under Ministry of Health & Family Welfare); **AGMARK** (Agricultural Produce Grading & Marking Act, **1937**, HQ Faridabad, DMI); **Codex Alimentarius** (joint **FAO / WHO**, 1963); **HACCP** has **7 Principles** (1. Hazard analysis → 2. Identify CCPs → 3. Critical limits → 4. Monitoring → 5. Corrective actions → 6. Verification → 7. Record-keeping); **ISO 22000** = international Food Safety Management System!
""",
    },
}

MAINS_DEEP_MCQS: Dict[str, List[Dict[str, Any]]] = {
    "U05": [
        {
            "topic": "Problem soils — Sodic soil reclamation",
            "leafId": "U05.T00.S01",
            "stem": "A soil sample tests pH = 9.3, EC = 2.1 dS/m, and ESP = 28%. How is this soil classified and what is its primary chemical amendment?",
            "options": [
                {"label": "A", "text": "Saline soil — leaching with water only"},
                {"label": "B", "text": "Alkali (Sodic) soil — Gypsum (CaSO₄·2H₂O) followed by leaching"},
                {"label": "C", "text": "Acid soil — Agricultural lime (CaCO₃)"},
                {"label": "D", "text": "Normal neutral soil — Urea only"},
            ],
            "answer": "B",
            "explanation": "pH > 8.5, EC < 4 dS/m, and ESP > 15% define an Alkali/Sodic soil, reclaimed by adding Gypsum so Ca²⁺ replaces Na⁺ on the clay complex before leaching.",
        },
        {
            "topic": "Clay minerals — CEC & swelling",
            "leafId": "U05.T00.S01",
            "stem": "Which 2:1 expanding clay mineral gives Indian Black Cotton Soils (Vertisols) their characteristic high CEC (80–150 cmol/kg) and deep summer shrinkage cracks?",
            "options": [
                {"label": "A", "text": "Kaolinite"},
                {"label": "B", "text": "Illite"},
                {"label": "C", "text": "Montmorillonite (Smectite)"},
                {"label": "D", "text": "Chlorite"},
            ],
            "answer": "C",
            "explanation": "Montmorillonite (2:1 expanding clay) dominates Vertisols; Kaolinite (1:1 non-expanding) dominates Red/Laterite soils with low CEC (3–15).",
        },
    ],
    "U09": [
        {
            "topic": "Farm machinery — Disc plough angles",
            "leafId": "U09.T00.S01",
            "stem": "What are the standard recommended disc angle and tilt angle for a tractor-drawn disc plough?",
            "options": [
                {"label": "A", "text": "Disc angle 15–25°; Tilt angle 42–45°"},
                {"label": "B", "text": "Disc angle 42–45°; Tilt angle 15–25°"},
                {"label": "C", "text": "Disc angle 60–75°; Tilt angle 5–10°"},
                {"label": "D", "text": "Disc angle 30°; Tilt angle 30°"},
            ],
            "answer": "B",
            "explanation": "Standard disc plough settings are Disc angle = 42–45° (controls width of cut) and Tilt angle = 15–25° (controls penetration depth).",
        },
        {
            "topic": "Field capacity formula",
            "leafId": "U09.T00.S01",
            "stem": "A 2.5 m wide seed drill operates at a forward speed of 4 km/h. What is its Theoretical Field Capacity (TFC)?",
            "options": [
                {"label": "A", "text": "0.5 ha/h"},
                {"label": "B", "text": "1.0 ha/h"},
                {"label": "C", "text": "1.5 ha/h"},
                {"label": "D", "text": "2.0 ha/h"},
            ],
            "answer": "B",
            "explanation": "TFC = (W × S) / 10 = (2.5 × 4) / 10 = 1.0 ha/h.",
        },
    ],
    "U10": [
        {
            "topic": "Cytogenetics — Crossing over stage",
            "leafId": "U10.T00.S01",
            "stem": "During Meiosis Prophase-I, in which exact substage does Crossing Over occur between non-sister chromatids of homologous chromosomes?",
            "options": [
                {"label": "A", "text": "Leptotene"},
                {"label": "B", "text": "Zygotene"},
                {"label": "C", "text": "Pachytene"},
                {"label": "D", "text": "Diakinesis"},
            ],
            "answer": "C",
            "explanation": "Zygotene = synapsis (pairing); Pachytene = crossing over; Diplotene = chiasmata become visible; Diakinesis = terminalization.",
        },
        {
            "topic": "Gene interactions — Epistasis ratios",
            "leafId": "U10.T00.S01",
            "stem": "A dihybrid F₂ phenotypic ratio of 9:7 is characteristic of _____, whereas 12:3:1 indicates _____.",
            "options": [
                {"label": "A", "text": "Complementary gene action; Dominant epistasis"},
                {"label": "B", "text": "Duplicate epistasis; Inhibitory gene action"},
                {"label": "C", "text": "Recessive epistasis; Incomplete dominance"},
                {"label": "D", "text": "Inhibitory gene action; Complementary gene action"},
            ],
            "answer": "A",
            "explanation": "9:7 = Complementary genes (sweet pea); 12:3:1 = Dominant epistasis (summer squash); 9:3:4 = Recessive/Supplementary; 13:3 = Inhibitory; 15:1 = Duplicate dominant.",
        },
    ],
    "U11": [
        {
            "topic": "Hybrid seed production — CGMS A/B/R lines",
            "leafId": "U11.T00.S01",
            "stem": "In a three-line CGMS hybrid seed production system, which cross is used strictly to MAINTAIN/MULTIPLY the male-sterile A-line?",
            "options": [
                {"label": "A", "text": "A-line × R-line"},
                {"label": "B", "text": "A-line × B-line"},
                {"label": "C", "text": "B-line × R-line"},
                {"label": "D", "text": "R-line × R-line"},
            ],
            "answer": "B",
            "explanation": "A × B maintains male-sterile A-line seed (B-line is the isogenic maintainer); A × R produces fertile commercial F₁ hybrid seed.",
        },
        {
            "topic": "Plant breeding — Pure line theory",
            "leafId": "U11.T00.S01",
            "stem": "Which breeding method is specifically designed to transfer 1–2 desirable oligogenic traits (such as disease resistance) from a donor parent into an otherwise superior recurrent variety?",
            "options": [
                {"label": "A", "text": "Mass selection"},
                {"label": "B", "text": "Backcross method"},
                {"label": "C", "text": "Bulk method"},
                {"label": "D", "text": "Synthetic breeding"},
            ],
            "answer": "B",
            "explanation": "Backcross breeding repeatedly crosses progeny back to the elite recurrent parent to recover its genome while retaining only the transferred target gene.",
        },
    ],
    "U14": [
        {
            "topic": "Photosynthesis — C4 pathway",
            "leafId": "U14.T00.S01",
            "stem": "Which combination correctly describes a C₄ crop like Maize or Sugarcane?",
            "options": [
                {"label": "A", "text": "First product 3-PGA; High photorespiration; No Kranz anatomy"},
                {"label": "B", "text": "First product OAA (4-C); Kranz anatomy present; Negligible photorespiration"},
                {"label": "C", "text": "Stomata open at night only; Malic acid stored in vacuoles"},
                {"label": "D", "text": "Primary CO₂ acceptor is RuBP in mesophyll cells"},
            ],
            "answer": "B",
            "explanation": "C₄ plants fix CO₂ via PEPcase in mesophyll into 4-C OAA, feature Kranz anatomy, and show negligible photorespiration with high WUE.",
        },
    ],
    "U15": [
        {
            "topic": "Post-harvest — Fruit preservatives",
            "leafId": "U15.T00.S01",
            "stem": "Why is Sodium Benzoate preferred over Potassium Metabisulphite (KMS) for preserving coloured juices like pomegranate, jamun, and tomato?",
            "options": [
                {"label": "A", "text": "KMS releases SO₂ which bleaches red/purple anthocyanin pigments"},
                {"label": "B", "text": "Sodium benzoate lowers TSS below 10°Brix"},
                {"label": "C", "text": "KMS cannot dissolve in water"},
                {"label": "D", "text": "Sodium benzoate acts as a pectin gelling agent"},
            ],
            "answer": "A",
            "explanation": "SO₂ from KMS bleaches anthocyanin pigments and darkens tin cans, so KMS is used for colourless/light juices while Sodium Benzoate preserves dark/coloured juices.",
        },
    ],
    "U16": [
        {
            "topic": "Pesticide labels — Toxicity colors",
            "leafId": "U16.T00.S01",
            "stem": "What is the correct descending order of toxicity (from Extremely Toxic to Slightly Toxic) represented by Indian pesticide label triangles?",
            "options": [
                {"label": "A", "text": "Red → Yellow → Blue → Green"},
                {"label": "B", "text": "Red → Blue → Yellow → Green"},
                {"label": "C", "text": "Yellow → Red → Green → Blue"},
                {"label": "D", "text": "Blue → Red → Yellow → Green"},
            ],
            "answer": "A",
            "explanation": "Red = Extremely toxic (LD₅₀ 1–50), Yellow = Highly toxic (51–500), Blue = Moderately toxic (501–5000), Green = Slightly toxic (>5000).",
        },
    ],
    "U20": [
        {
            "topic": "Dairy technology — HTST pasteurization",
            "leafId": "U20.T00.S01",
            "stem": "Standard HTST milk pasteurization heats milk to _____ for _____, and its adequacy is verified by the _____ test.",
            "options": [
                {"label": "A", "text": "63 °C for 30 min; MBRT"},
                {"label": "B", "text": "72 °C for 15 seconds; Alkaline Phosphatase test"},
                {"label": "C", "text": "100 °C for 10 min; Gerber test"},
                {"label": "D", "text": "135 °C for 30 min; Catalase test"},
            ],
            "answer": "B",
            "explanation": "HTST pasteurization runs at 72 °C for 15 seconds; a negative Alkaline Phosphatase test confirms proper pasteurization because that enzyme is inactivated just above the lethal point of Coxiella burnetii.",
        },
    ],
}
