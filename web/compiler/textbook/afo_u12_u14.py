"""AFO-book style chapters: seed law and trade (U12), plant nutrition physiology (U13), plant
physiology and biochemistry (U14) and biotechnology (U19, built from the genetics chapters).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts PPHY261, BIC101, GPBR112,
SSAC222 (www.eagri.org) and U12*, U13*, U14*, U19* in book_build/01_sources/text.
"""
from afo_u10 import CELL, CELL_CYCLE, CHROMOSOME, GENETIC_MATERIAL, GENETICS_HISTORY, LINKAGE, REPLICATION
from afo_u11 import OMICS, RDNA

FINGERPRINT = r"""
### DNA fingerprinting

**DNA fingerprinting** gives each variety its own DNA band pattern. **Alec Jeffreys** started it in **1984-85**. In India, **Lalji Singh** of CCMB, Hyderabad, led it.

[[fig]]

| Step | Work |
|---|---|
| **1** | Take DNA (**CTAB** method) |
| **2** | Copy marker regions by **PCR** |
| **3** | Separate by **gel electrophoresis**; small pieces run **faster** toward the **positive** pole |
| **4** | Stain (**ethidium bromide**, silver) and read |
| **5** | Compare with a reference variety |

| Marker | Fit for fingerprinting |
|---|---|
| **SSR** | **Best known choice**: codominant, repeatable |
| **SNP** | Best for large numbers |
| **RAPD** | Cheap, poor repeatability |

| Use | Example |
|---|---|
| **Genetic purity** | Finds off-types and selfed seed in hybrid lots |
| **Variety identity** | Settles disputes |
| **Basmati check** | Mixing of non-Basmati rice |
| **Registration** | Supports DUS data |

- Before DNA tests, purity was seen by a **grow-out test** or by **protein gels**.

### Registration of varieties

**DUS** means **distinctness, uniformity and stability**. A new variety must also be **novel** and have a name.

| Body | Work |
|---|---|
| **PPV&FR Authority**, New Delhi (set up **11 November 2005**) | Registers varieties |
| **ICAR-NBPGR** | Registers germplasm |
| **Central Seed Committee** | Notifies varieties under the Seeds Act |

| Crop | Protection under the PPV&FR Act |
|---|---|
| **Trees and vines** | **18 years** |
| **Other crops** | **15 years** |
| **Notified extant varieties** | **15 years** from notification |

### One-liners: fingerprinting

- DNA fingerprinting was started by **Alec Jeffreys**.
- Father of Indian DNA fingerprinting: **Lalji Singh**.
- DNA is **negatively** charged, so it moves to the positive pole.
- DUS stands for distinctness, **uniformity** and stability.
"""

SEED_SECTOR = r"""
### Seed industry of India

| Year | Event |
|---|---|
| **1928** | Royal Commission on Agriculture advises seed supply |
| **1961** | First **seed testing laboratory**, at IARI, New Delhi |
| **1963** | **National Seeds Corporation (NSC)** |
| **1966** | **Seeds Act** |
| **1968** | **Seeds Rules**; Seed Review Team |
| **1969** | **Tarai Development Corporation**, Pantnagar |
| **1983** | **Seeds (Control) Order** |
| **1988** | **New Policy on Seed Development** |
| **2002** | **National Seeds Policy** |

| Sector | Members | Strength |
|---|---|---|
| **Public** | **NSC**, State Seeds Corporations, ICAR, State Agricultural Universities | Wheat, rice, pulses, oilseeds: **low-value, high-volume** seed |
| **Private** | Indian and foreign companies | **Hybrids**: maize, cotton, vegetables, pearl millet |
| **Farmers, co-operatives** | FPOs, seed villages | Local varieties |

| Term | Meaning |
|---|---|
| **Seed replacement rate (SRR)** | Share of area sown with **certified or quality seed** |
| **Seed multiplication ratio** | Seed produced from one seed sown |
| **Seed village scheme** | Farmers are trained to grow seed |
| **Truthfully labelled seed** | Quality is the seller's own statement |

$$SRR = \frac{\text{quality seed used}}{\text{total seed needed}} \times 100$$

- Target SRR: self-pollinated **33%**, cross-pollinated **50%**, hybrids **100%**.
- **Breeder seed** is indented by the Department of Agriculture and grown by ICAR and the universities.

### Marketing of seed

- Steps: demand forecast, production plan, processing, storage, transport, sale, after-sale advice.
- Seed demand changes each year, so firms keep **carry-over stock**.
- Trade in seed needs a **licence** under the Seeds (Control) Order.

### One-liners: seed industry

- NSC was set up in **1963**.
- Seeds Act was passed in **1966**.
- Hybrid seed must be replaced **every year**.
- Private firms lead in **hybrid and vegetable** seed.
- ICAR-Indian Institute of Seed Science is at **Mau (Uttar Pradesh)**.
"""

IPR = r"""
### Intellectual property rights

| Right | Protects | Law in India | Term |
|---|---|---|---|
| **Patent** | Invention: new, inventive, useful | Patents Act, 1970; product patents from **2005** | **20 years** |
| **Plant variety** | New variety | **PPV&FR Act, 2001** | **15 / 18 years** |
| **Geographical indication** | Product linked to a place | GI Act, 1999 (in force **15 September 2003**) | **10 years**, renewable |
| **Trademark** | Brand | Trade Marks Act, 1999 | **10 years**, renewable |
| **Copyright** | Books, software | Copyright Act, 1957 | **Life + 60 years** |
| **Design** | Shape, look | Designs Act, 2000 | 10 + 5 years |
| **Trade secret** | Hidden know-how, such as **inbred parents** | No separate Act | No limit |
| **Chip layout** | Circuit plan | Act of 2000 | 10 years |

- **Section 3(j)** of the Patents Act: plants, animals, seeds and varieties **cannot be patented**. Micro-organisms can.

### PPV&FR Act

| Group | Right |
|---|---|
| **Breeder** | Sole right to produce, sell and license |
| **Researcher** | Free use for research |
| **Farmer** | **Save, use, sow, resow, exchange, share or sell** farm seed, but **not as branded seed** |

- Farmers pay **no fee**. They can claim **compensation** if a variety fails to give what was promised.
- **Benefit sharing** and the **National Gene Fund** reward those who kept old varieties.
- India did **not** join UPOV. It made its own (*sui generis*) law under **Article 27.3(b)** of TRIPS.
- **UPOV** began in **1961**; its last change was in **1991**. Its office is in **Geneva**.

### Geographical indication

| GI | State |
|---|---|
| **Darjeeling tea** (first GI, 2004-05) | West Bengal |
| **Basmati rice** | Seven northern states and UTs |
| **Alphonso mango** | Maharashtra |
| **Nagpur orange** | Maharashtra |
| **Malabar pepper** | Kerala |
| **Byadagi chilli** | Karnataka |
| **Makhana (Mithila)** | Bihar |

- The GI Registry is at **Chennai**.

| Case | Result |
|---|---|
| **Turmeric** | US patent cancelled, 1997 |
| **Neem** | European patent cancelled, 2000 |
| **Basmati (RiceTec)** | Claims cut, 2001 |
| **PepsiCo potato FL 2027** | Cancelled in **2021**; Delhi High Court gave it back in **2024** |
| **Bt cotton (Monsanto and Nuziveedu)** | Supreme Court, 2019: patent fight sent back for trial |

- **TKDL** is the Traditional Knowledge Digital Library of CSIR.

### One-liners: IPR

- Patent term is **20 years**.
- First GI of India: **Darjeeling tea**.
- Plant varieties are protected by the **PPV&FR Act, 2001**.
- WIPO is at **Geneva**.
- Farmers **cannot** sell protected seed under its brand.
"""

WTO = r"""
### World Trade Organization

| Fact | Answer |
|---|---|
| **GATT** | Signed 1947; in force **1 January 1948**; 23 countries, India among them |
| **Uruguay Round** | **1986 to 1994** |
| **Dunkel Draft** | 1991, Arthur Dunkel |
| **Marrakesh Agreement** | **15 April 1994** |
| **WTO begins** | **1 January 1995** |
| Head office | **Geneva** |
| Members | **166** (2024) |

### Agreement on Agriculture

| Point | Developed countries (1995–2000) | Developing countries (1995–2004) |
|---|---|---|
| **Tariff cut (average)** | **36%** | **24%** |
| Least cut on each item | 15% | 10% |
| **Domestic support (AMS)** | **20%** | **13.3%** |
| **Export subsidy, money** | **36%** | **24%** |
| **Export subsidy, volume** | 21% | 14% |
| Market access | Quotas changed to **tariffs** | Same |

| Box | Meaning | Examples |
|---|---|---|
| **Green** | No or little effect on trade; **no limit** | Research, extension, food stock, **PM-KISAN type income help**, crop insurance |
| **Blue** | Tied to **less production** | Set-aside payments |
| **Amber** | Upsets trade; **limited** | **MSP, cheap fertiliser, power, seed** |
| **Development (Article 6.2)** | For poor farmers of developing countries | Input and investment help |

- **De minimis** limit of support: **5%** of output value for developed and **10%** for developing countries.
- **Special and differential** (development) box: input subsidy to poor farmers (Article 6.2).

| Agreement | Covers | World body |
|---|---|---|
| **SPS** | Food, plant and animal health | **Codex, IPPC, WOAH (OIE)** |
| **TBT** | Labels, packing, quality | ISO |
| **TRIPS** | Patents, varieties, GI (**Articles 22 to 24**) | WIPO |
| **AoA** | Farm trade | |

| SPS body | Field |
|---|---|
| **Codex Alimentarius** | **Food** |
| **WOAH (OIE)** | **Animal** health |
| **IPPC** | **Plant** health |

| Place, year | Result |
|---|---|
| **Singapore, 1996** | Four "Singapore issues" |
| **Doha, 2001** | **Doha Development Round** |
| **Cancún, 2003** | Failed on farm subsidy |
| **Hong Kong, 2005** | End export subsidy |
| **Bali, 2013** | **Peace clause**; trade facilitation |
| **Nairobi, 2015** | **Export subsidies stopped** |
| **Geneva, 2022** | Fisheries subsidy deal |
| **Abu Dhabi, 2024** | No farm deal |

### Effect on Indian farming

| Gain | Worry |
|---|---|
| More export of rice, spices, marine products | Cheap imports, as edible oil |
| Better quality standards | Strict SPS limits block exports |
| Research and seed investment | Seed and gene rights |

### One-liners: WTO

- WTO started on **1 January 1995**.
- MSP falls in the **amber** box.
- Research and extension are in the **green** box.
- Food standards body: **Codex**.
- De minimis for India: **10%**.
"""

NUTRITION_PRINCIPLES = r"""
### Plant physiology in plant nutrition

| Scientist | Work |
|---|---|
| **van Helmont** | Willow tree test: plants grow from water |
| **Stephen Hales** | Father of plant physiology |
| **Justus von Liebig (1840)** | **Law of the minimum**; mineral nutrition |
| **Sachs, Knop** | **Water culture (hydroponics)**, 1860 |
| **Arnon and Stout (1939)** | Tests of an essential element |
| **Hoagland** | Nutrient solution |

| Way | Meaning |
|---|---|
| **Hydroponics** | Plants grown in nutrient solution (**Gericke**) |
| **Aeroponics** | Roots in mist |
| **Sand culture** | Roots in sand with solution |

### Work of nutrients inside the plant

| Work | Nutrients |
|---|---|
| **Building part** | N and S in protein; P in nucleic acid; Ca in wall; Mg in chlorophyll |
| **Energy transfer** | **P** (ATP) |
| **Enzyme helper** | **K** (over 60 enzymes), Mg, Mn, Zn |
| **Electron carrier** | **Fe, Cu, Mo** |
| **Water balance** | **K, Cl** |

| Enzyme | Metal |
|---|---|
| **Nitrate reductase** | **Mo**, Fe |
| **Nitrogenase** | **Mo**, Fe |
| **Urease** | **Ni** |
| **Carbonic anhydrase** | **Zn** |
| **Cytochrome oxidase** | **Cu, Fe** |
| **Oxygen-evolving complex** | **Mn**, Ca, Cl |

### Critical level

- **Critical concentration** is the tissue level that gives **90%** of the highest yield.
- **Steenbjerg effect**: a very poor plant may show a higher nutrient content than a slightly better one.
- **Antagonism**: one ion blocks another (K and Mg; P and Zn). **Synergism**: one helps another (N and P).

### One-liners: mineral nutrition

- Law of the minimum: **Liebig**.
- Father of plant physiology: **Stephen Hales**.
- Metal in urease: **nickel**.
- Zinc is part of **carbonic anhydrase**.
- High phosphorus causes **zinc** shortage.
"""

ABSORPTION = r"""
### How nutrients reach and enter the root

| Way | Share | Nutrients |
|---|---|---|
| **Mass flow** | Largest | **NO₃⁻, Ca, Mg, S, B** |
| **Diffusion** | | **P, K**, Zn, Fe |
| **Root interception** | 1 to 2% of volume | Ca, Mg (part) |

- The root surface takes most ions near the **root hair zone**.

[[fig]]

| Point | **Passive** | **Active** |
|---|---|---|
| Energy (ATP) | **Not needed** | **Needed** |
| Direction | High to low | **Low to high** |
| Stopped by cold or poison | No | **Yes** |
| Theories | **Ion exchange, contact exchange, Donnan equilibrium, mass flow** | **Carrier concept, cytochrome pump** |

| Theory | By |
|---|---|
| **Carrier concept** | **Van den Honert (1937)**; Epstein and Hagen (1952) |
| **Cytochrome pump (anion respiration)** | **Lundegardh and Burstrom (1933)** |
| **Contact exchange** | **Jenny and Overstreet (1939)** |
| **Donnan equilibrium** | F. G. Donnan |
| **Lecithin (phospholipid) carrier** | Bennet-Clark (1956) |

- **Michaelis-Menten** rule fits uptake: a **low Km** means a **high** affinity.

$$V = \frac{V_{max}[S]}{K_m + [S]}$$

| Path | Through | Point |
|---|---|---|
| **Apoplast** | Cell walls and spaces; dead part | Fast; **stops at the Casparian strip** of the endodermis |
| **Symplast** | Living cytoplasm, joined by **plasmodesmata** | Slow, selective |
| **Transmembrane** | In and out of each cell, across membranes | |

### Things that change uptake

- **Aeration, warmth, light**: more respiration, more uptake.
- **pH**: acid soil favours anions; alkaline soil favours cations.
- **Mycorrhiza** widens the root's reach for P and Zn.

| Leaf feeding | Strength |
|---|---|
| **Urea** | **1 to 2%** (biuret below 0.25%) |
| **Zinc sulphate** | **0.5%** + lime 0.25% |
| **Ferrous sulphate** | 0.5 to 1.0% |
| **Boric acid, borax** | 0.1 to 0.2% |

### One-liners: absorption

- Phosphorus and potassium move by **diffusion**.
- Nitrate moves by **mass flow**.
- Casparian strip is in the **endodermis** and has **suberin**.
- Active uptake needs **ATP**.
"""

TRANSLOCATION = r"""
### Movement in the plant

| Tissue | Carries | Direction |
|---|---|---|
| **Xylem** | **Water and minerals** | **Up** |
| **Phloem** | **Sugar (sucrose)**, amino acids | **Both ways**, source to sink |

| Theory of water rise | By |
|---|---|
| **Cohesion-tension (transpiration pull)** | **Dixon and Joly, 1894** |
| **Root pressure** | **Stephen Hales** |

| Theory of phloem flow | By |
|---|---|
| **Pressure flow (mass flow)** | **Münch, 1930** |

- **Ringing (girdling)** shows that food moves in the phloem.
- **Source** makes food (leaf). **Sink** uses it (grain, root, fruit).

[[fig]]

| Mobility in phloem | Nutrients |
|---|---|
| **High** | N, P, K, Mg, Cl |
| **Middle** | S, Zn, Cu, Mo, Fe |
| **Low** | **Ca, B** |

### How plants use nitrogen

$$NO_3^- \xrightarrow{\text{nitrate reductase}} NO_2^- \xrightarrow{\text{nitrite reductase}} NH_4^+$$

| Enzyme | Place | Metal |
|---|---|---|
| **Nitrate reductase** | **Cytoplasm** | **Mo**, Fe |
| **Nitrite reductase** | **Chloroplast** (plastid) | Fe, Cu in some |

- Ammonium joins carbon by the **GS-GOGAT** path. **Glutamate and glutamine** are the first products.
- **Transamination** then makes other amino acids. It needs **pyridoxal phosphate (vitamin B₆)**.
- Sulphate changes into **cysteine**, then methionine.

### One-liners: translocation

- Sugar moves as **sucrose**.
- Transpiration pull theory: **Dixon and Joly**.
- Phloem mass flow: **Münch**.
- Nitrate reductase needs **molybdenum**.
- Calcium does **not** move in phloem.
"""

WATER_RELATIONS = r"""
### Exam facts: soil, water and plant

$$\Psi_w = \Psi_s + \Psi_p + \Psi_m$$

- Water potential of **pure water is 0**, the highest value. It moves from **high to low** potential.
- Old terms: **DPD = OP − TP**. In a flaccid cell TP = 0, so DPD = OP. In a full cell DPD = 0.

| Term | Meaning |
|---|---|
| **Osmosis** | Water crosses a semi-permeable membrane |
| **Imbibition** | Dry material soaks water; seed coat bursts |
| **Plasmolysis** | Cell shrinks in a **hypertonic** solution |
| **Guttation** | **Liquid** water from **hydathodes** at dawn |
| **Transpiration** | Water **vapour** from **stomata** (80 to 90%), cuticle, lenticel |

| Stomata open when | Stomata close when |
|---|---|
| Light, low CO₂ inside, **K⁺ enters the guard cell** | Dark, dry air, **ABA** |

- **Levitt** gave the K⁺ pump theory. Guard cells of grasses are **dumb-bell** shaped.

| Antitranspirant | Example |
|---|---|
| **Closes stomata** | **PMA** (phenyl mercuric acetate), ABA |
| **Film** | Wax, silicone, hexadecanol |
| **Reflecting** | **Kaolin** |
| **Growth retardant** | **Cycocel (CCC)** |
"""

PHYSIOLOGY_BASE = r"""
### Plant physiology at a glance

| Discovery | Scientist |
|---|---|
| **Father of plant physiology** | Stephen Hales |
| **Law of limiting factors** | **Blackman, 1905** |
| **Light reaction (oxygen from chloroplasts)** | **Robert Hill, 1937** |
| **C₃ cycle** | **Calvin**, Benson; Nobel 1961 |
| **C₄ cycle** | **Hatch and Slack, 1966** |
| **Photoperiodism** | **Garner and Allard, 1920** |
| **Auxin** | **F. W. Went, 1928** |
| **Phytochrome** | **Borthwick and Hendricks** |
| **Osmosis measured** | **Pfeffer, 1877** |
| **Krebs cycle** | **Hans Krebs, 1937** |
| **Word hormone** | **Starling, 1905** |

| Point | **C₃** | **C₄** | **CAM** |
|---|---|---|---|
| Crops | Wheat, rice, pulses, cotton, potato | Maize, cane, sorghum, bajra | Pineapple, agave |
| First product | **3-PGA** (3 C) | **OAA** (4 C) | OAA, kept as malic acid at **night** |
| First acceptor | **RuBP** | **PEP** | PEP |
| First enzyme | **RuBisCO** | **PEP carboxylase** | PEP carboxylase (night) |
| Kranz leaf | No | **Yes** | No |
| Photorespiration | High | Almost none | Very low |
| Water-use efficiency | Low | High | **Highest** |

| Hormone | Main work |
|---|---|
| **Auxin** | Roots, apical dominance |
| **Gibberellin** | Stem length, bolting |
| **Cytokinin** | Cell division, delays ageing |
| **Ethylene** | Ripening |
| **ABA** | Stress, dormancy |

### One-liners: physiology

- Limiting factors: **Blackman**.
- Gaseous hormone: **ethylene**. Stress hormone: **abscisic acid**.
- One glucose gives **38 ATP** (older count) or about 30 to 32 (newer count).
- Photorespiration happens in **C₃** plants.
"""

ENZYMES = r"""
### Enzymes

An **enzyme (प्रकिण्व)** is a protein that speeds up a reaction and is not used up. **Kühne (1878)** gave the name. **J. B. Sumner (1926)** first made crystals of one: **urease**, from jack bean.

| Term | Meaning |
|---|---|
| **Apoenzyme** | Protein part only |
| **Coenzyme** | Organic helper: NAD, FAD, CoA |
| **Cofactor** | Metal or organic helper |
| **Holoenzyme** | Apoenzyme + cofactor |
| **Isozyme** | Different form, same work: LDH |
| **Ribozyme** | **RNA** that works as an enzyme (**Cech, Altman**) |

| Class (EC number) | Work | Example |
|---|---|---|
| **1. Oxidoreductase** | Oxidation, reduction | Dehydrogenase |
| **2. Transferase** | Moves a group | Transaminase, kinase |
| **3. Hydrolase** | Breaks with water | Amylase, protease |
| **4. Lyase** | Breaks without water | Aldolase |
| **5. Isomerase** | Rearranges | Isomerase |
| **6. Ligase** | Joins with ATP | Synthetase |
| **7. Translocase** (added 2018) | Moves ions across membranes | ATP synthase |

**Memory aid:** **O**ver **T**he **H**ill **L**ies **I**ndia's **L**ittle **T**own.

[[fig]]

| Model | By |
|---|---|
| **Lock and key** | **Emil Fischer, 1894** |
| **Induced fit** | **Koshland, 1958** |

- **Km** is the substrate level at **half of Vmax**. Low Km means strong binding.
- **Competitive inhibitor**: Km rises, **Vmax is the same**. **Non-competitive**: Vmax falls, **Km is the same**.
- Most enzymes work best at **25 to 40 °C**.

### Plant pigments

| Pigment | Colour | Dissolves in |
|---|---|---|
| **Chlorophyll a** | Blue-green; **C₅₅H₇₂O₅N₄Mg** | Fat solvent |
| **Chlorophyll b** | Yellow-green; **C₅₅H₇₀O₆N₄Mg** | Fat solvent |
| **Carotene** | Orange; beta-carotene gives **vitamin A** | Fat solvent |
| **Xanthophyll** | Yellow | Fat solvent |
| **Lycopene** | **Red of tomato** | Fat solvent |
| **Anthocyanin** | Red, purple, blue | **Water**; in the vacuole |
| **Phycobilin** | Red and blue-green algae | Water |

- Chlorophyll absorbs **blue and red** light and reflects **green**. **Mg** is at its centre.
- **Phytochrome** controls flowering and seed germination.

[[fig]]

### One-liners: enzymes and pigments

- First enzyme made as crystals: **urease**.
- Red colour of tomato: **lycopene**; of apple: **anthocyanin**.
- RNA enzyme is a **ribozyme**.
- Km shows **affinity**.
"""

PHOTOSYNTHESIS = r"""
### Exam facts: photosynthesis

$$6CO_2 + 12H_2O \xrightarrow{\text{light, chlorophyll}} C_6H_{12}O_6 + 6O_2 + 6H_2O$$

- **Oxygen comes from water.** Ruben and Kamen (1941) showed it with ¹⁸O.

| Point | Light reaction | Dark reaction |
|---|---|---|
| Place | **Grana (thylakoid)** | **Stroma** |
| Gives | **ATP, NADPH, O₂** | Sugar |
| Found by | **Hill, 1937** | **Calvin** |

| Photosystem | Reaction centre |
|---|---|
| **PS I** | **P700** |
| **PS II** | **P680**; splits water |

- **Emerson effect (1957)**: red and far-red light together work better than each alone. **Red drop**: yield falls beyond 680 nm.
- **Blackman (1905)**: the slowest factor sets the rate.
- **PAR** is light of **400 to 700 nm**.
- **Compensation point**: light or CO₂ level at which photosynthesis = respiration. CO₂ compensation point is about **50 ppm** in C₃ and **0 to 10 ppm** in C₄ plants.
- **Warburg effect**: high oxygen cuts photosynthesis.
"""

RESPIRATION = r"""
### Respiration

$$C_6H_{12}O_6 + 6O_2 \rightarrow 6CO_2 + 6H_2O + 686 \text{ kcal}$$

| Stage | Place | Main products |
|---|---|---|
| **Glycolysis (EMP path)** | **Cytoplasm** | 2 pyruvate, **2 ATP** net, 2 NADH |
| **Link reaction** | Mitochondrial matrix | 2 acetyl CoA, 2 CO₂, 2 NADH |
| **Krebs (TCA) cycle** | **Matrix** | 2 ATP (GTP), 6 NADH, 2 FADH₂, 4 CO₂ |
| **Electron transport** | **Inner membrane** | Most ATP; oxygen is the last acceptor |

[[fig]]

| Carrier | ATP, older books | ATP, newer books |
|---|---|---|
| **1 NADH** | 3 | 2.5 |
| **1 FADH₂** | 2 | 1.5 |
| **1 glucose** | **38** (36 in eukaryotes) | **30 to 32** |

| Point | Aerobic | Anaerobic |
|---|---|---|
| Oxygen | Needed | **Not needed** |
| Product | CO₂ + water | **Ethanol + CO₂** or **lactic acid** |
| ATP per glucose | **36 to 38** | **2** |

$$RQ = \frac{CO_2 \text{ given out}}{O_2 \text{ taken in}}$$

| Food used | RQ |
|---|---|
| **Carbohydrate** | **1** |
| **Fat** | About **0.7** |
| **Protein** | About 0.8 to 0.9 |
| **Organic acid** | More than 1 (malic 1.33, oxalic 4) |
| **Anaerobic** | **Infinite** |

- **Pasteur effect**: oxygen slows down sugar use.
- **Climacteric fruits** show a sharp rise in respiration on ripening: **mango, banana, apple, tomato, papaya**. **Non-climacteric**: **citrus, grape, litchi, pineapple, strawberry**.
- **Cyanide-resistant** respiration uses the **alternative oxidase** and makes heat.
- **Q₁₀** of respiration is about **2 to 2.5**.

### One-liners: respiration

- Glycolysis takes place in the **cytoplasm**.
- RQ of fat is **less than one**.
- Net ATP of glycolysis: **2**.
- Fermentation gives **ethanol and CO₂**.
- Krebs cycle takes place in the **matrix**.
"""

C3C4 = r"""
### C₃, C₄ and CAM plants

| Point | C₃ | C₄ | CAM |
|---|---|---|---|
| **First stable product** | **3-PGA** (3 carbon) | **OAA** (4 carbon) | OAA at night |
| **CO₂ acceptor** | **RuBP** | **PEP** | PEP at night |
| **First enzyme** | **RuBisCO** | **PEP carboxylase** | PEP carboxylase |
| **Leaf** | No Kranz | **Kranz anatomy** | Succulent |
| **Stomata open** | Day | Day | **Night** |
| **Photorespiration** | **High** | Very low | Low |
| **Best temperature (°C)** | 15 to 25 | **30 to 40** | About 35 |
| **CO₂ compensation (ppm)** | 50 to 100 | **0 to 10** | 0 to 5 in dark |
| **ATP per CO₂** | **3** | **5** | 5.5 to 6.5 |
| **NADPH per CO₂** | 2 | 2 | 2 |
| **Water per g dry matter (g)** | 450 to 950 | **250 to 350** | **50 to 55** |

[[fig]]

| Group | Crops |
|---|---|
| **C₃** | **Rice, wheat, barley, oat, pulses, cotton, potato, sunflower, soybean, groundnut** |
| **C₄** | **Maize, sorghum, pearl millet, finger millet, sugarcane**, amaranth, *Cynodon, Cyperus rotundus* |
| **CAM** | **Pineapple, agave, cactus**, *Kalanchoe*, vanilla |

- In C₄ plants the first step is in **mesophyll** cells and the Calvin cycle is in **bundle sheath** cells.
- One glucose costs **18 ATP + 12 NADPH** in C₃ and **30 ATP + 12 NADPH** in C₄.
- **RuBisCO** is the most abundant protein on earth.

### Photorespiration

- **RuBisCO** takes O₂ in place of CO₂ in light, most of all in hot, dry air. It makes no ATP and loses about **25%** of the fixed carbon (up to 50% in very hot, dry air).
- It needs three organelles: **chloroplast, peroxisome, mitochondrion**. **Decker** found it in 1955-59.
- First product is **phosphoglycolate** (2 carbon), so it is called the **C₂ cycle**.

### One-liners: C₃, C₄ and CAM

- Kranz anatomy is a mark of **C₄** plants.
- Pineapple is a **CAM** plant.
- First stable product in rice: **3-PGA**; in maize: **OAA**.
- C₄ plants have almost **no photorespiration**.
- C₄ path is named after **Hatch and Slack**.
"""

WATER_PH = r"""
### Water and pH

| Property of water | Use to plants |
|---|---|
| **High specific heat** | Keeps temperature steady |
| **High heat of vaporisation** (about 540 cal/g at 100 °C) | Transpiration cools leaves |
| **Cohesion and adhesion** | Water column does not break |
| **Universal solvent** | Carries ions |
| **Greatest density at 4 °C** | Ice floats |

- **Pfeffer (1877)** first measured **osmotic pressure** with a membrane of copper ferrocyanide.

$$\pi = iCRT$$

| Solution | Effect on a cell |
|---|---|
| **Hypotonic** | Water enters; cell swells |
| **Isotonic** | No net change; starting (incipient) plasmolysis |
| **Hypertonic** | Water leaves; **plasmolysis** |

[[fig]]

### pH and buffers

$$pH = -\log[H^+] \qquad pH = pK_a + \log\frac{[A^-]}{[HA]}$$

- **Sørensen (1909)** gave the pH scale. The second formula is the **Henderson-Hasselbalch** equation.
- pH **7** is neutral. A change of one unit means **10 times** more or less H⁺.
- A **buffer** resists a change in pH. It is a weak acid with its salt.

| Part or juice | pH |
|---|---|
| **Cytoplasm** | About 7.0 to 7.5 |
| **Vacuole** | About 5 to 5.5 |
| **Stroma in light** | About 8 |
| **Lemon juice** | About 2.2 to 2.4 |

**Worked example (pH):** H⁺ is 0.001 mol/L, or 10⁻³. The pH is 3.

### One-liners: water and pH

- Osmotic pressure was first measured by **Pfeffer**.
- pH scale: **Sørensen**.
- Pickles are kept in **hypertonic** salt solution.
- At pH = pKa, a buffer is **strongest**.
"""

CARBOHYDRATES = r"""
### Carbohydrates

| Class | Examples |
|---|---|
| **Monosaccharide** | **Glucose, fructose, galactose, ribose** |
| **Disaccharide** | **Sucrose** (glucose + fructose), **maltose** (glucose + glucose), **lactose** (glucose + galactose) |
| **Trisaccharide** | **Raffinose** |
| **Polysaccharide** | **Starch, cellulose, glycogen, inulin** (fructose) |

- **Sucrose** is a **non-reducing** sugar. Glucose, fructose, maltose and lactose are **reducing** sugars.
- **Starch** = **amylose** (straight, blue with iodine) + **amylopectin** (branched, red-violet). Waxy maize and sticky rice have nearly **100% amylopectin**.
- **Fructose** is the sweetest natural sugar.

| Bond | In |
|---|---|
| **α-1,4** | Amylose |
| **α-1,6** | Branch of amylopectin |
| **β-1,4** | **Cellulose** |

### Pathways

[[fig]]

| Path | Work | Place |
|---|---|---|
| **Glycolysis** | Glucose to pyruvate | Cytoplasm |
| **TCA cycle** | Energy | Mitochondria |
| **Pentose phosphate path (HMP)** | **NADPH**, ribose for DNA | Cytoplasm, plastid |
| **Gluconeogenesis** | Sugar from non-sugar | Cytoplasm |
| **Glyoxylate cycle** | Fat to sugar in oilseeds; isocitrate lyase, malate synthase | **Glyoxysome** |

| Enzyme | Work |
|---|---|
| **Sucrose phosphate synthase** | Makes sucrose, in the **cytoplasm** |
| **ADP-glucose pyrophosphorylase** | Controls starch, in the **plastid** |
| **α-amylase** | Breaks α-1,4 bonds inside starch; new in germination |
| **β-amylase** | Cuts maltose from the end of starch |
| **Debranching enzyme** | Breaks α-1,6 bonds |
| **Invertase** | Sucrose → glucose + fructose |
| **Sucrose synthase** | Sucrose + UDP → UDP-glucose + fructose; **main in filling grain** |

| Test | Shows |
|---|---|
| **Molisch** | All carbohydrates |
| **Benedict, Fehling** | **Reducing** sugar |
| **Iodine** | **Starch: blue**; glycogen: red |
| **Seliwanoff** | **Fructose** (ketose) |
| **Barfoed** | Single sugars |

### One-liners: carbohydrates

- Table sugar is **sucrose**, a non-reducing sugar.
- Milk sugar is **lactose**.
- Cellulose has **β-1,4** bonds.
- NADPH for fat making comes from the **pentose phosphate path**.
"""

PROTEIN_FAT = r"""
### Proteins and amino acids

- Proteins are chains of **20** amino acids joined by **peptide** bonds.

| Class | Amino acids |
|---|---|
| **Essential (10, with two semi-essential)** | Phenylalanine, Valine, Threonine, Tryptophan, Isoleucine, Methionine, Histidine, Arginine, Leucine, Lysine |
| **Sulphur-containing** | **Methionine, cysteine** (and cystine) |
| **Aromatic** | Phenylalanine, tyrosine, tryptophan |
| **Simplest** | **Glycine** |

**Memory aid:** **PVT TIM HALL** gives the ten essential amino acids.

**Exam trap:** **Cystine** and cysteine are **not essential**; the body makes them from methionine.

| Food | Short of |
|---|---|
| **Cereals** | **Lysine** |
| **Maize** | **Lysine and tryptophan** |
| **Pulses** | **Methionine** (sulphur) |

| Protein (Osborne) | Dissolves in | Example |
|---|---|---|
| **Albumin** | Water | Egg white |
| **Globulin** | Salt solution | **Pulses** |
| **Prolamin** | **70 to 80% alcohol** | **Zein** (maize), gliadin (wheat), hordein (barley) |
| **Glutelin** | Dilute alkali or acid | **Oryzenin** (rice), glutenin |

- **Gluten** = gliadin + glutenin.

[[fig]]

### Fats

- **Fat** = glycerol + 3 fatty acids (**triglyceride**).

| Fatty acid | Carbon : double bonds | Rich source |
|---|---|---|
| **Palmitic** | 16:0 | Palm oil |
| **Stearic** | 18:0 | Animal fat |
| **Oleic** | **18:1** | Olive, groundnut |
| **Linoleic** (essential, **ω-6**) | **18:2** | **Safflower**, sunflower |
| **Linolenic** (essential, **ω-3**) | **18:3** | **Linseed** |
| **Erucic** | **22:1** | **Mustard** |
| **Ricinoleic** | 18:1, OH | **Castor** |

[[fig]]

| Number | Shows |
|---|---|
| **Iodine value** | **Unsaturation**; high in **drying oils** such as linseed |
| **Saponification value** | Chain length; high in coconut |
| **Acid value** | Free acid; rancidity |

- Fat is made in the **cytoplasm (animals) or plastid (plants)** from **acetyl CoA**. It is broken by **β-oxidation**.
- Fat gives **9 kcal/g**; protein and carbohydrate give **4 kcal/g**.

### One-liners: protein and fat

- Protein of maize: **zein**; of wheat: **gluten**.
- Pulses lack **methionine**; cereals lack **lysine**.
- Iodine value shows **unsaturation**.
- Kjeldahl nitrogen × **6.25** = crude protein.
- Prolamin dissolves in **alcohol**.
"""

GROWTH = r"""
### Growth and development

**Growth** is a permanent increase in size. **Development** is growth plus differentiation.

| Phase of the sigmoid (S) curve | Rate |
|---|---|
| **Lag** | Slow |
| **Log (grand growth)** | **Fastest** |
| **Stationary** | Stops |

[[fig]]

| Measure | Formula | By |
|---|---|---|
| **Crop growth rate (CGR)** | $(W_2 - W_1)/(t_2 - t_1)$ per m² | **Watson, 1952** |
| **Relative growth rate (RGR)** | $(\ln W_2 - \ln W_1)/(t_2 - t_1)$ | **Blackman, 1919** |
| **Net assimilation rate (NAR)** | Dry matter per leaf area per day | **Gregory, 1917** |
| **Leaf area index (LAI)** | **Leaf area ÷ ground area** | **Watson, 1947** |
| **Leaf area duration (LAD)** | LAI × time | Watson |
| **Harvest index (HI)** | Economic ÷ biological yield × 100 | **Donald, 1962** |

- Best LAI: wheat and rice about **4 to 7**; upright leaves allow a higher LAI.

**Worked example (LAI):** A plant has 3,000 cm² of leaf and is spaced 30 × 20 cm.

$$LAI = \frac{3000}{30 \times 20} = 5$$

[[fig]]

**Worked example (CGR):** Dry matter rises from 200 to 500 g/m² in 20 days. CGR is 300/20 = 15 g/m²/day.

| Word | Meaning |
|---|---|
| **Differentiation** | Cells take a fixed form and work |
| **Dedifferentiation** | Old cells divide again: **cork cambium, callus** |
| **Redifferentiation** | New cells become fixed again |
| **Plasticity** | Different leaves in different places: **buttercup, coriander** |
| **Totipotency** | One cell can make a whole plant; **Haberlandt, 1902**; **Steward (carrot), 1958** |
| **Polarity** | Two ends are different |
| **Senescence** | Ageing; nitrogen moves out of leaves |
| **Abscission** | Leaf or fruit drop |

[[fig]]

| Senescence type | Example |
|---|---|
| **Whole plant** | Wheat, rice |
| **Shoot (top)** | Banana, gladiolus, onion |
| **Leaf together (deciduous)** | Poplar |
| **Progressive** | Most plants: old leaf first |

### One-liners: growth

- Growth curve is **sigmoid**.
- LAI has **no unit**.
- NAR shows **leaf efficiency**.
- Blackman's rule of growth is the **compound interest law**.
- Auxanometer measures **growth in length**.
"""

PHOTOPERIOD = r"""
### Photoperiodism

**Garner and Allard (1920)** found it in **Maryland Mammoth tobacco** and Biloxi soybean.

| Group | Flowers when | Crops |
|---|---|---|
| **Short-day plant** | Day **shorter** than critical length | **Rice, soybean, tobacco, cotton, sorghum, maize, sugarcane, cowpea**, chrysanthemum, *Xanthium* |
| **Long-day plant** | Day **longer** than critical length | **Wheat, barley, oat, mustard, spinach, radish, lettuce, sugar beet**, onion (bulb), berseem |
| **Day-neutral plant** | Any day length | **Tomato, sunflower, cucumber, cotton (some), buckwheat** |

- Dark counts more than light: a short-day plant is a **long-night** plant. A flash of **red** light at night stops it flowering.
- The **leaf** senses day length. **Florigen** (**Chailakhyan, 1937**) carries the message; it is the **FT protein**.

[[fig]]

| Phytochrome | Absorbs | Fact |
|---|---|---|
| **Pr** | **660 nm** (red) | Inactive |
| **Pfr** | **730 nm** (far-red) | **Active**; helps long-day plants flower and lettuce seed germinate |

- *Xanthium* needs only **one** short day.

### Vernalisation

**Vernalisation (वसन्तीकरण)** is cold treatment that brings flowering. **Lysenko (1928)** gave the word. **Klippart** saw it in 1857. **Gassner** studied it in **1918**.

| Point | Detail |
|---|---|
| Temperature | **0 to 5 °C** (up to about 10) |
| Time | About 30 to 60 days |
| Sensed by | **Shoot tip**, embryo |
| Message | **Vernalin** (**Melchers**) |
| Undone by | High temperature, **devernalisation** (above about 30 to 35 °C) |
| Replaced by | **Gibberellin** in some plants |

- Plants: winter wheat, cabbage, carrot, sugar beet, henbane.

### One-liners: photoperiodism and vernalisation

- Rice, soybean and cotton are **short-day** plants.
- Wheat, mustard and barley are **long-day** plants.
- Pfr is the **active** form.
- Day length is sensed by the **leaf**; cold by the **shoot tip**.
- Vernalisation: **Lysenko**.
"""

HORMONES = r"""
### Plant hormones

**Starling (1905)** first used the word **hormone** (for animals). **Thimann** gave the word **phytohormone**. Plants need them in very small amounts.

| Hormone | Found by | From | Main work |
|---|---|---|---|
| **Auxin (IAA)** | Darwin, 1880; **F. W. Went, 1928** (oat coleoptile) | **Tryptophan** | Apical dominance, rooting, bending, seedless fruit; high dose kills broad leaves |
| **Gibberellin (GA₃)** | **Kurosawa, 1926**; Yabuta, 1935; *Gibberella fujikuroi*, bakanae (foolish seedling) disease of rice | Mevalonate | Stem length, **bolting**, α-amylase in seed, bigger grapes, male flowers in cucumber |
| **Cytokinin** | **Miller and Skoog, 1955** (kinetin, herring sperm DNA); zeatin from maize, **Letham**, 1963 | Adenine | Cell division, delays ageing (**Richmond-Lang effect**), breaks apical dominance |
| **Ethylene** | Neljubow, 1901 (pea near a gas lamp); R. Gane, 1934 | **Methionine** | **Ripening**, leaf fall, female flowers in cucumber, flowering of pineapple |
| **ABA** | Addicott (cotton bolls), Wareing (tree buds), 1963–65 | Carotenoid | **Stress hormone**, closes stomata, dormancy, works against GA |
| **Brassinosteroid** | **Mitchell, 1970**; rape pollen | Sterol | Cell length, stress |

[[fig]]

| Synthetic regulator | Type | Use and dose |
|---|---|---|
| **NAA** (Planofix) | Auxin | **Stops fruit and flower drop**: mango, cotton, chilli; 10 to 50 ppm |
| **IBA** | Auxin | **Best for rooting of cuttings**: 500 to 5,000 ppm |
| **2,4-D** | Auxin | Weed killer; tissue culture |
| **2,4,5-T** | Auxin | Fruit drop; brush killer |
| **GA₃** | Gibberellin | Seedless **grapes** 25 to 100 ppm; hybrid rice seed |
| **BAP, kinetin** | Cytokinin | Shoots in tissue culture |
| **Ethephon (Ethrel)** | Ethylene | **Ripening**; flowering of pineapple; latex; **female flowers in cucumber** |
| **Cycocel (CCC)** | Retardant | Stops **lodging of wheat** |
| **Paclobutrazol (Cultar)** | Retardant | **Regular bearing of mango** |
| **Maleic hydrazide (MH)** | Inhibitor | **Stops sprouting of onion, potato**; suckers of tobacco |
| **TIBA** | Auxin blocker | More branches in soybean |
| **Mepiquat chloride (Pix)** | Retardant | Short cotton plants |

- **AVG and AgNO₃** block ethylene. AgNO₃ makes **male** flowers in gynoecious cucumber. **1-MCP** keeps fruit fresh.
- Auxin : cytokinin ratio: **high gives roots, low gives shoots**.

| Bioassay | Hormone |
|---|---|
| *Avena* **curvature** | Auxin |
| **Barley endosperm, dwarf maize** | Gibberellin |
| **Tobacco pith** | Cytokinin |
| **Triple response of pea** | Ethylene |

### One-liners: hormones

- Word hormone: **Starling**.
- Only gaseous hormone: **ethylene**.
- Stress hormone: **ABA**.
- Best rooting hormone: **IBA**.
- Natural auxin is **IAA**.
- Bakanae disease of rice led to **gibberellin**.
- Coconut milk has **cytokinin**.
"""

SEED_PHYSIOLOGY = r"""
### Seed development

- **Double fertilisation** (**Nawaschin, 1898**): one sperm + egg = **zygote (2n)**; the other + two polar nuclei = **endosperm (3n)**.

| Part of ovule | Becomes |
|---|---|
| **Ovule** | Seed |
| **Ovary** | Fruit |
| **Integument** | Seed coat |
| **Zygote** | Embryo |

- **Physiological maturity** is the stage of **highest dry weight**. The black layer shows it in maize.

[[fig]]

### Germination

| Type | Seed leaves | Crops |
|---|---|---|
| **Epigeal** | Come **above** the ground (hypocotyl grows) | **Castor, bean, cotton, groundnut (half), mustard, onion, moong** |
| **Hypogeal** | Stay **below** the ground (epicotyl grows) | **Pea, gram, rice, wheat, maize, pigeon pea** |

[[fig]]

| Step | What happens |
|---|---|
| **1. Imbibition** | Water enters |
| **2. Respiration rises** | Energy |
| **3. Enzymes** | **GA** makes **α-amylase** in the **aleurone** layer |
| **4. Radicle comes out** | Germination is complete |

- Needs: **water, oxygen, right temperature**; light for lettuce and tobacco.

| Test | Finds |
|---|---|
| **Tetrazolium (TZ)** | **Living seed: red** (formazan) |
| **Electrical conductivity** | Vigour |
| **Cold test, accelerated ageing** | Vigour |

### Dormancy

| Cause | Crop | Cure |
|---|---|---|
| **Hard seed coat** | *Cassia*, clover, lucerne | **Scarification**: rubbing, H₂SO₄ |
| **Young embryo** | Orchid, *Anemone* | After-ripening |
| **Cold need** | **Apple, peach** | **Stratification** at 0 to 10 °C |
| **Inhibitors** | Tomato (**coumarin, ABA**) | Washing |
| **Light need** | **Lettuce**, tobacco | Red light |
| **General** | Rice, barley, potato tuber | **KNO₃, GA₃, thiourea** |

| Type | Meaning |
|---|---|
| **Primary (innate)** | From the mother plant |
| **Secondary (induced)** | Comes later, by bad conditions |
| **Enforced** | Only for want of water or warmth |

[[fig]]

- **Harper (1957)** sorted dormancy into innate, induced and enforced.

### One-liners: seed physiology

- Endosperm of flowering plants is **triploid**.
- Living seed turns **red** in tetrazolium.
- Gram and pea show **hypogeal** germination.
- Scarification is for a **hard coat**; stratification is **cold** treatment.
- Gibberellin makes **α-amylase** in cereal seed.
"""

STRESS = r"""
### Stress physiology

**Stress (प्रतिबल)** is any condition that keeps a plant from its full growth. **Jacob Levitt** wrote the main work on it.

| Way | How | Crop |
|---|---|---|
| **Escape** | Finishes early | **Moong, short bajra** |
| **Avoidance, saves water** | Closes stomata, rolls leaves, wax | **Sorghum** |
| **Avoidance, finds water** | **Deep roots** | **Arhar, cotton, safflower** |
| **Tolerance** | Works when dry: osmotic adjustment | Gram, *Craterostigma* (resurrection plant) |

[[fig]]

### Drought

- First sign: **cell growth (turgor) stops**, then stomata close by **ABA**.
- **Proline** and **glycine betaine** collect. They are **osmolytes**.
- **LEA proteins, HSP, aquaporins** protect the cell.
- Cures: early varieties, mulch, KCl or CaCl₂ seed hardening, **kaolin** spray.

### Salt

| Effect | Detail |
|---|---|
| **Osmotic** | Plant cannot draw water (**physiological drought**) |
| **Ionic** | Na⁺ and Cl⁻ poison; K⁺ falls |

- **Halophytes** live in salt; **glycophytes** (most crops) cannot. Tolerant plants keep a **high K⁺/Na⁺** ratio.
- *SOS1* pumps Na⁺ out. **NHX** puts it in the **vacuole**. *Saltol* is a rice QTL from **Pokkali**.

### Waterlogging

- Oxygen falls, so roots use **anaerobic** respiration; ethanol rises.
- **ACC** made in roots becomes **ethylene** in shoots: leaves droop (**epinasty**) and yellow.
- Rice forms **aerenchyma** and adventitious roots. *Sub1A* saves it under full flood for about **two weeks**.

### Heat and cold

| Stress | Damage | Help |
|---|---|---|
| **Heat** | Pollen dies; membrane leaks | **Heat-shock proteins** |
| **Chilling** (0 to 15 °C) | Membrane turns stiff | Unsaturated fat |
| **Freezing** (below 0 °C) | **Ice in the cell** | Cold hardening |

- **ROS** such as superoxide and H₂O₂ harm cells. **SOD, catalase and peroxidase** remove them.

### One-liners: stress

- Amino acid of drought: **proline**.
- Stress hormone: **ABA**.
- *Sub1* is for **flood**; *Saltol* is for **salt**.
- First enzyme against ROS: **SOD**.
- Salt stress is a **physiological drought**.
"""

GENE_THERAPY = r"""
### Uses of genetic engineering

| Field | Use |
|---|---|
| **Medicine** | **Human insulin** (Humulin, **1982**), hepatitis B vaccine, **gene therapy** |
| **Farm** | Bt cotton, Golden Rice |
| **Industry** | **Chymosin** for cheese, enzymes |
| **Environment** | **Superbug** for oil: *Pseudomonas*, **Ananda Mohan Chakrabarty**, 1980 patent |

- **Gene therapy** puts a good gene in place of a faulty one. The first case was **ADA deficiency** in **1990**.
- **PCR** was made by **Kary Mullis (1983)**; Nobel Prize **1993**.

| PCR step | Temperature |
|---|---|
| **Denaturation** | **94 to 95 °C** |
| **Annealing** | **50 to 65 °C** |
| **Extension** | **72 °C** |

$$\text{Copies after } n \text{ cycles} = 2^n$$

**Worked example (PCR):** One DNA molecule after 10 cycles gives 2¹⁰ = 1,024 copies.
"""

AFO_REPLACE = {
    "U12.T01.S04": FINGERPRINT,
    "U12.T02.S01": SEED_SECTOR,
    "U12.T02.S02": IPR,
    "U12.T02.S03": WTO,
    "U13.T01.S01": NUTRITION_PRINCIPLES,
    "U13.T01.S02": ABSORPTION,
    "U13.T01.S03": TRANSLOCATION,
    "U14.T00.S01": PHYSIOLOGY_BASE,
    "U14.T01.S01": ENZYMES,
    "U14.T01.S03": RESPIRATION,
    "U14.T01.S04": C3C4,
    "U14.T01.S05": WATER_PH,
    "U14.T01.S06": CARBOHYDRATES,
    "U14.T01.S07": PROTEIN_FAT,
    "U14.T02.S01": GROWTH,
    "U14.T02.S02": PHOTOPERIOD,
    "U14.T02.S03": HORMONES,
    "U14.T02.S04": SEED_PHYSIOLOGY,
    "U14.T02.S05": STRESS,
    "U19.T01.S01": CELL + CELL_CYCLE,
    "U19.T01.S02": GENETICS_HISTORY + LINKAGE + CHROMOSOME,
    "U19.T01.S03": GENETIC_MATERIAL + REPLICATION,
    "U19.T01.S04": OMICS,
}
AFO_APPEND = {
    "U13.T01.S04": WATER_RELATIONS,
    "U14.T01.S02": PHOTOSYNTHESIS,
    "U19.T01.S05": RDNA.replace("### Recombinant DNA technology", "### Exam facts: recombinant DNA technology").replace("[[fig]]\n\n", "") + GENE_THERAPY,
}
