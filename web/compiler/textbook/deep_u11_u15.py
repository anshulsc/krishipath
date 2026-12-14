"""
Deep 3-to-5-Page Flagship Study Chapters — Paper-II Mains Units U11–U15
-----------------------------------------------------------------------
In-depth TNAU/ICAR textbook treatments for:
  - U11.T02.S06 : Heterosis, Hybrid Seed Production Systems (GMS/CGMS), Combining Ability & Breeding
  - U12.T01.S02 : Seed Certification, Generation Classes, IMSCS Tables & ISTA Seed Testing
  - U13.T01.S04 : Soil–Water–Plant Relationships — Water Potential, SPAC, Stomata & Transpiration
  - U14.T01.S02 : Photosynthesis — Light Reactions, Z-Scheme, Calvin C3, C4, CAM & Photorespiration
  - U15.T01.S01 : Major Fruit Crops of India — Orchard Layout, Propagation, Varieties & Disorders
"""

from typing import Dict

DEEP_U11_U15: Dict[str, str] = {
    "U11.T02.S06": r"""
#### Deep Study Guide: Heterosis, Commercial Hybrid Seed Engines, Combining Ability & Crop Breeding Systems

Few discoveries in agricultural science have raised farm yields as dramatically as **Heterosis (Hybrid Vigour)**—the phenomenon in which the $F_1$ hybrid obtained by crossing two genetically diverse parents outperforms both parents in grain yield, biomass, earliness, stress tolerance, or adaptability. First observed systematically by **Kölreuter (1766)** and **Charles Darwin (1876)**, the term **"Heterosis"** was coined by **George Harrison Shull (1914)** during his landmark maize inbreeding and hybridization experiments.

##### 1. Three Quantitative Measures of Heterosis (With Worked Calculations!)
To evaluate whether a new $F_1$ hybrid deserves commercial release, plant breeders compute three exact percentages (let $P_1, P_2$ be the two parents, $\text{MP} = \frac{P_1+P_2}{2}$ the mid-parent value, $\text{BP} = \max(P_1, P_2)$ the better parent, and $\text{CC}$ the best commercial check variety currently grown by farmers):

1. **Average / Mid-Parent (Relative) Heterosis:**
   $$H_{\text{MP}}\ (\%) = \frac{\bar{F}_1 - \text{MP}}{\text{MP}} \times 100$$
2. **Heterobeltiosis (Better-Parent Heterosis — coined by Fonseca & Patterson, 1968):**
   $$H_{\text{BP}}\ (\%) = \frac{\bar{F}_1 - \text{BP}}{\text{BP}} \times 100$$
3. **Standard / Economic / Useful Heterosis (Meredith & Bridge — ONLY measure that matters to farmers!):**
   $$H_{\text{Std}}\ (\%) = \frac{\bar{F}_1 - \text{CC}}{\text{CC}} \times 100$$

**Worked Numerical:** *Parent A yields $40\text{ q/ha}$, Parent B yields $50\text{ q/ha}$, their $F_1$ hybrid yields $63\text{ q/ha}$, and the popular check cultivar yields $56\text{ q/ha}$. Compute all three heterosis values.*
- $\text{MP} = \frac{40+50}{2} = 45\text{ q/ha} \implies H_{\text{MP}} = \frac{63 - 45}{45}\times 100 = \mathbf{+40.0\%}$.
- $\text{BP} = 50\text{ q/ha} \implies H_{\text{BP}} = \frac{63 - 50}{50}\times 100 = \mathbf{+26.0\%}$.
- $\text{CC} = 56\text{ q/ha} \implies H_{\text{Std}} = \frac{63 - 56}{56}\times 100 = \mathbf{+12.5\%}$! *(Note: For **negative traits** like days to flowering/earliness or plant height in dwarf cereals, **negative heterosis** is desirable!)*

**True Heterosis vs Luxuriance (Pseudo-Heterosis):** **True (Eu-) heterosis** increases reproductive fitness and seed/grain yield (useful in cereals, pulses, cotton, oilseeds); **Luxuriance** produces gigantic vegetative shoots/leaves with poor or sterile seed set (often seen in wide interspecific crosses—useful ONLY in fodder or timber trees!).

##### 2. Genetic Theories Explaining Heterosis & Inbreeding Depression
Inbreeding (selfing or mating close relatives) increases homozygosity, exposing hidden deleterious recessive alleles and causing **Inbreeding Depression**—severe in naturally cross-pollinated crops (**Alfalfa/Lucerne, Carrot, Maize, Pearl Millet, Onion**), moderate in **Sorghum & Cotton**, and nearly absent in naturally self-pollinated crops (**Wheat, Rice, Barley, Pea**), which purged lethal recessives millennia ago! Heterosis is essentially the mirror image of inbreeding depression, explained by three classical hypotheses:
1. **Dominance Hypothesis (Davenport 1908; Bruce 1910; Keeble & Pellew; Jones 1917 — Linked Dominant Factors!):**
   - Deleterious alleles are recessive ($a, b, c, d$), while favourable growth alleles are dominant ($A, B, C, D$).
   - Parent 1 carries `$AA BB cc dd$` and Parent 2 carries `$aa bb CC DD$`. Their $F_1$ hybrid **`$Aa Bb Cc Dd$`** masks ALL harmful recessives simultaneously!
   - *Objections & Jones's Answer:* Critics asked why we cannot fix `$AA BB CC DD$` as a pure-breeding line in $F_2$ and why $F_2$ curves aren't skewed. **D.F. Jones (1917)** answered that favourable dominant and harmful recessive alleles are **tightly linked in repulsion phase** on chromosomes, making full recombination almost impossible!
2. **Overdominance Hypothesis (East 1908; Shull 1908; Hull 1945):**
   - The heterozygote **`$Aa$`** is intrinsically superior to **BOTH homozygotes** (`$Aa > AA$` and `$Aa > aa$`) because the two contrasting alleles produce complementary protein isoforms / metabolic versatility ("heterozygote advantage", e.g., sickle-cell trait against malaria, hybrid enzyme multimers).
   - Under overdominance, heterosis can **NEVER be fixed** in a pure homozygous line—it exists *only* in the $F_1$!
3. **Epistasis Hypothesis (Non-Allelic Interaction):** Complementary interactions (`dominant × dominant`, `additive × dominant`) between loci further amplify $F_1$ vigour. Today, genomic studies confirm **Dominance + Epistasis explain the bulk of crop heterosis**, with true single-locus overdominance contributing at specific key loci (such as the tomato *SFT* yield gene!).

##### 3. Commercial Hybrid Seed Production Systems (How Hybrids Are Made at Scale!)
Hand-emasculating millions of tiny rice or pearl millet florets is economically impossible. Breeders rely on **five scalable pollination-control engines**:

| Hybrid Seed Engine | Genetic Mechanism | Crops Using It Commercially | Key Operational Details |
|---|---|---|---|
| **1. Manual Emasculation & Pollination** | Hand removal of anthers (or detasseling maize) | **Cotton** (*H-4*, Gujarat), **Tomato, Brinjal, Okra, Chilli, Maize** (manual detasseling!) | Economical ONLY when **1 manual pollination produces dozens/hundreds of seeds** (high seed-per-fruit ratio) and labour is affordable! |
| **2. Three-Line System (CGMS — Cytoplasmic–Genetic Male Sterility)** | **A-line** (`S rr` — sterile female), **B-line** (`N rr` — fertile maintainer, isogenic to A!), **R-line** (`N/S RR` — fertile restorer!) | **Rice** (*WA — Wild Abortive* cytoplasm!), **Pearl Millet** (*Tift 23A*), **Sorghum** (*Milo / Combine Kafir-60*), **Sunflower, Pigeonpea** (*A2/A4*), **Maize** (*Texas T-cytoplasm* — later abandoned due to *Bipolaris maydis* blight!) | Two isolated plots needed: (i) **`A × B`** multiplies A-line seed; (ii) **`A × R`** produces commercial fertile $F_1$ hybrid seed! Typical row ratio `6A : 2R` or `8A : 2R` with rope pulling / $GA_3$ spray in rice! |
| **3. Two-Line System (TGMS / PGMS — Environment-Sensitive GMS)** | Nuclear sterility controlled by **Temperature (TGMS)** or **Day-length (PGMS)** | **Hybrid Rice** (China & India — eliminates B-line completely!) | Sterile at high temp ($>30\ ^\circ\text{C}$, used for hybrid seed production) and **self-fertile** at cool temp ($<24\ ^\circ\text{C}$, multiplies itself with zero B-line!); widens parental choice! |
| **4. Self-Incompatibility (SI)** | Pollen rejected on stigma carrying matching $S$-allele (**Sporophytic SI** in Brassicas/Radish; **Gametophytic SI** in Solanaceae) | **Cabbage, Cauliflower, Broccoli, Radish, Turnip** | Two SI inbred lines planted side-by-side cannot self-pollinate, so bees produce 100% cross-pollinated $F_1$ hybrid seed! Inbreds maintained by **bud pollination** or $\text{CO}_2$ / NaCl spray! |
| **5. Chemical Hybridizing Agents (CHAs / Gametocides)** | Foliar sprays selectively sterilizing pollen while leaving ovaries fertile | Wheat, Rice, Cotton (experimental/selective commercial) | Examples: **Ethephon (Ethrel)**, **Sodium methyl arsenate**, **Gibberellic acid**, **Clofencet** — eliminates years of backcrossing CMS into new females! |

##### 4. Combining Ability (GCA vs SCA), Synthetics vs Composites & Landmark Indian Hybrids
Before releasing a hybrid, breeders run **Diallel** (Griffing's 4 methods) or **Line × Tester** (Kempthorne) mating designs to separate two genetic abilities (defined by **Sprague & Tatum, 1942**):
- **General Combining Ability (GCA):** Average performance of an inbred line across *many* hybrid combinations — governed primarily by **Additive Genetic Variance ($\sigma^2_A$)** (fixable!). Essential for creating **Synthetic Varieties**!
- **Specific Combining Ability (SCA):** Extraordinary performance of *one specific pair* of parents beyond their GCA average — governed by **Dominance & Epistatic Variance ($\sigma^2_D$)** (non-fixable!). Essential for **Single-Cross $F_1$ Hybrids**!
- **Types of Hybrids (Especially Maize):** **Single Cross** ($A \times B$ — highest yield & uniformity, highest seed cost!), **Three-Way Cross** ($(A \times B) \times C$), **Double Cross** ($(A \times B) \times (C \times D)$ — proposed by **D.F. Jones, 1918** to make hybrid seed affordable!), and **Top Cross** (Inbred × Open-Pollinated Variety — tests GCA!).
- **Synthetic vs Composite Variety (Classic ICAR Question!):** Both are open-pollinated populations of cross-pollinated crops whose seed **farmers can save and resow for 3–4 years** without buying fresh $F_1$ seed! The exact difference: a **Synthetic Variety** is constituted by inter-mating inbred lines **specifically tested for HIGH GCA**, whereas a **Composite Variety** is mixed from diverse germplasm lines **NOT tested for GCA** (e.g., *Vijay, Amber, Kisan, Jawahar, Sona, Vikram* in maize!).
- **Milestone First Indian Commercial Hybrids (Memorize Every Year!):**
  - **Maize:** *Ganga-1, Ganga-101, Ranjit, Deccan* (**1961** — double crosses!)
  - **Sorghum:** ***CSH-1*** (**1964** — *CK60A × IS84*)
  - **Pearl Millet:** ***HB-1*** (**1965** — **Dr. D.S. Athwal**, PAU Ludhiana, *Tift 23A × BIL-3B*!)
  - **Cotton:** ***H-4 (Hybrid-4)*** (**1970** — **Dr. C.T. Patel**, Surat, Gujarat — **world's FIRST commercial intraspecific cotton hybrid!** Followed by *Varalaxmi* in 1972 — first interspecific *G. hirsutum × G. barbadense* hybrid!)
  - **Pigeonpea:** ***ICPH-8*** (**1991** — ICRISAT, world's first GMS pulse hybrid; followed by *ICPH-2671* first CGMS hybrid!)
  - **Rice:** ***APHR-1, APHR-2, MGR-1 (CORH-1), KRH-1*** (**1994** — made India the **2nd country after China** to commercialize hybrid rice; *PRH-10* by IARI is the world's first aromatic superfine Basmati hybrid!).
""",

    "U12.T01.S02": r"""
#### Deep Study Guide: Seed Certification, Generation Classes, IMSCS Benchmarks & ISTA Seed Testing Protocols

Good seed is the cheapest yet highest-return input in agriculture—quality seed alone lifts crop yield by **15–20%** without adding a single extra bag of fertilizer. Yet unlike a tractor or pump, a farmer **cannot judge genetic purity, germination percentage, or hidden seed-borne pathogens merely by looking at a grain**. **Seed Certification** is India's legally backed, third-party quality-assurance system (under the **Seeds Act, 1966** and **Seed Rules, 1968**) that guarantees both **genetic identity** and **physical/physiological quality** from breeder research plots down to the farmer's bag.

##### 1. India's Four-Generation Seed Multiplication Chain & Official Tag Colours (Guaranteed Mains Table!)
Under India's **Generation System** (limited generations prevent genetic drift and mechanical mixture), every certified seed lot traces an unbroken pedigree back to the originating plant breeder:

| Seed Class | Producer / Supervising Agency | Official Tag Colour & Exact Size | Genetic Purity Min. | Core Legal & Operational Role |
|---|---|---|---|---|
| **1. Nucleus Seed** | Originating Plant Breeder at ICAR / SAU | **No tag** (pedigree certificate issued by breeder) | **100%** | Handful of genetically pure original seed from selected true-to-type earheads/plants. |
| **2. Breeder Seed** | Originating Breeder / ICAR / SAU (monitored by Joint Inspection Team — NSC, SSCA, Breeder!) | **Golden Yellow** (`12 × 6 cm`, signed by breeder) | **100%** | Direct progeny of Nucleus seed; **NOT certified by SSCA** (monitored directly by breeder/ICAR!). |
| **3. Foundation Seed** *(Stage I & Stage II)* | **NSC, SFCI, State Seed Corporations, SAUs** — certified by **SSCA** | **White** (`15 × 7.5 cm`) | **99.5%** | Mother seed for commercial certified production; strict isolation & field inspections! |
| **4. Certified Seed** | Registered seed growers / Seed Corporations — certified by **SSCA** | **Azure Blue** (`15 × 7.5 cm`) | **99.0%** | Commercial bag sold to farmers for general grain production! |
| **Truthfully Labelled (TL) Seed** *(Not certified!)* | Any private or public seed company | **Opal Green** (`15 × 10 cm`) | Must meet IMSCS | **Voluntary certification vs Mandatory labelling!** Under Section 7 of Seeds Act 1966, **Certification is VOLUNTARY**, whereas **Truthful Labelling** of notified varieties is **COMPULSORY**! |

*(Note: **Registered Seed** — **Purple tag** — exists in OECD / US schemes between Foundation and Certified, though India normally omits it and uses Foundation Stage-I → Stage-II instead!)*

##### 2. Six Mandatory Phases of Seed Certification (Step-by-Step Field to Bag)
1. **Receipt & Scrutiny of Application:** Grower applies to the **State Seed Certification Agency (SSCA)** before sowing and proves authentic seed source (submitting intact **Golden Yellow** or **White** tags and purchase invoices).
2. **Verification of Land Requirements:** Ensures the plot did NOT grow the same crop (or another variety of the same crop) in the previous season to eliminate **volunteer plants** (unless the previous crop was the exact same variety certified to equivalent standard!).
3. **Field Inspections (Minimum 2 to 4 inspections):** Inspectors enter the field at **Vegetative, Flowering (most critical for cross-pollinated crops!), Pre-harvest, and Harvest** stages to count:
   - **Isolation Distance** (spatial separation from contaminating pollen of other varieties/wild relatives — or *time isolation* where flowering windows do not overlap!).
   - **Off-types** (plants differing morphologically from the notified variety — must be **rogued out before pollen shedding!**).
   - **Inseparable Other Crop Plants** (e.g., barley/oats inside wheat!), **Objectionable Weed Plants** (e.g., *Wild rice / Oryza sativa var. fatua* in paddy, *Convolvulus arvensis* in wheat, *Cuscuta* in lucerne/berseem, *Argemone mexicana* in mustard!), and **Designated Seed-Borne Diseases** (e.g., Loose smut in wheat, Ergot in bajra, False smut in rice!).
4. **Supervision of Harvesting, Threshing & Processing:** Prevents mechanical mixing on threshing floors and oversees air-screen cleaning, gravity separation, and fungicidal seed treatment at registered Seed Processing Plants.
5. **Seed Sampling & Laboratory Testing (ISTA Standards):** Seed Inspector draws a representative composite sample and sends it to the **Notified State Seed Testing Laboratory (SSTL)** for physical purity, germination, moisture, and ODV (Other Distinguishable Varieties) checks.
6. **Grant of Certificate, Tagging & Sealing:** Only lots clearing *both* field standards AND laboratory standards receive tamper-proof **Azure Blue / White** certification tags showing **Lot Number, Date of Test, and Validity Period** (**9 months initially**, extendable by **6 months** upon re-testing!).

##### 3. Indian Minimum Seed Certification Standards (IMSCS) — Complete Comparative Reference Table

| Crop | Mode of Pollination | Isolation Distance: Foundation / Certified (m) | Min. Physical Purity (%) | Min. Germination (%) | Max. Moisture % (Ordinary / Vapour-Proof Pack) |
|---|---|---|---|---|---|
| **Rice (Self-pollinated OPV)** | Self | **3 / 3** *(Hybrid Rice: **200 / 100**!)* | **98%** | **80%** | **13% / 8%** |
| **Wheat & Barley** | Self | **3 / 3** *(150 m if Loose Smut >0.5%!)* | **98%** | **85%** | **12% / 8%** |
| **Maize (Hybrid / Inbred)** | Cross | **400 / 200** *(Inbred: 400 m!)* | **98%** | **90%** *(Inbred: 80%)* | **12% / 8%** |
| **Sorghum (OPV / Hybrid)** | Often cross | OPV: **200 / 100**; Hybrid: **300 / 200** | **98%** | **75%** | **12% / 8%** |
| **Pearl Millet (OPV / Hybrid)** | Cross | OPV: **400 / 200**; Hybrid: **1,000 / 200** | **98%** | **75%** | **12% / 8%** |
| **Cotton (OPV / Hybrid)** | Often cross | **50 / 30** | **98%** | **65%** | **10% / 6%** |
| **Groundnut** | Self | **3 / 3** | **96%** | **70%** | **9% / 5%** |
| **Soybean** | Self | **3 / 3** | **98%** | **70%** *(fragile coat!)* | **12% / 7%** |
| **Pigeonpea (Arhar)** | Often cross | **250 / 100** | **98%** | **75%** | **9% / 7%** |
| **Chickpea, Mung, Urd, Pea** | Self | **10 / 5** | **98%** | **75–85%** | **9% / 7%** |
| **Mustard / Rapeseed** | Often cross / Cross | **50 / 25** (Self-compat) · **100 / 50** (Self-incompat) | **97%** | **85%** | **8% / 5%** |
| **Okra (Bhindi)** | Often cross | **400 / 200** | **99%** | **65%** | **10% / 6%** |
| **Onion / Cole Crops (Cabbage, Cauliflower)** | Cross | **1,000–1,600 / 500–1,000** (highest!) | **98%** | **70%** | **8% / 6%** |

##### 4. ISTA Seed Testing Laboratory Methods & Key Calculations
1. **Sampling Equipment:** **Nobbe Trier** (single tube for bagged free-flowing seeds) and **Sleeve-Type Stick Trier** (compartmentalized for bulk bins) draw **Primary Samples** → combined into **Composite Sample** → reduced via **Boerner Divider** or **Gamet Divider** to **Submitted Sample** → split into **Working Sample** in the lab!
2. **Physical Purity Analysis:** Separates Working Sample into three exact fractions: **(i) Pure Seed**, **(ii) Other Crop/Weed Seed**, and **(iii) Inert Matter** (chaff, stones, broken seeds $\le$ half original size).
   $$\text{Pure Live Seed (PLS \%)} = \frac{\text{Physical Purity \%} \times \text{Germination \%}}{100}$$
   *(Used to adjust actual seed rate upward whenever seed germination is lower than 100%: $\text{Adjusted Seed Rate} = \frac{\text{Recommended Rate} \times 100}{\text{PLS \%}}$!)*
3. **Standard Germination Test:** **400 pure seeds** tested in **4 replicates of 100 seeds** on rolled towel paper (*Between Paper — BP*), *Top of Paper (TP)*, or sterilized *Sand* at controlled temperature/humidity for 7–14 days; **ONLY Normal Seedlings** count toward Germination % (abnormal/hard/dead seeds excluded!).
4. **Quick Viability Test — Tetrazolium (TZ) Test (Georg Lakon, 1942):** Soaked bisected seeds are immersed in colourless **0.1–1.0% 2,3,5-Triphenyl Tetrazolium Chloride (TTC)**. Living respiring embryo cells contain **Dehydrogenase enzymes** that reduce TTC into insoluble **bright red/pink Formazan**! Dead tissue stays colourless! Gives viability answer in **hours** (even for dormant seeds!), though it cannot detect chemical injury or abnormal seedlings.
5. **Grow-Out Test (GOT) & Molecular DNA Fingerprinting:** GOT grows 400 seeds in field plots to verify true **Genetic Purity** (mandatory for **Hybrids** of cotton, castor, bajra, brinjal!). Modern labs supplement GOT with **SSR / SNP DNA fingerprinting** (faster, 100% environment-independent!).
6. **Moisture & Storage Laws (Harrington's Thumb Rules!):**
   - **Rule 1:** For every **$1\%$ decrease in seed moisture** (between 5% and 14%), seed storage life **DOUBLES**!
   - **Rule 2:** For every **$5\ ^\circ\text{C}$ ($10\ ^\circ\text{F}$) decrease in storage temperature** (between $0$ and $50\ ^\circ\text{C}$), seed storage life **DOUBLES**!
   - **Orthodox Seeds** (Rice, Wheat, Maize, Pulses, Oilseeds — tolerate drying to 5–8% moisture and freezing!) vs **Recalcitrant Seeds** (**Mango, Litchi, Citrus, Rubber, Tea, Coconut, Cocoa, Jackfruit** — die immediately if dried below 20–30% moisture or chilled; cannot be stored in conventional gene banks!).
""",

    "U13.T01.S04": r"""
#### Deep Study Guide: Soil–Water–Plant Relationships — Water Potential Physics, SPAC, Ascent of Sap & Stomatal Regulation

Water makes up **80–90%** of growing herbaceous plant tissues, yet **98–99% of all water absorbed by crop roots evaporates straight out through leaf stomata into the atmosphere!** Only 1–2% stays inside the plant for cell expansion and photosynthesis. Understanding the thermodynamic engine driving this continuous flow—the **Soil–Plant–Atmosphere Continuum (SPAC)**—explains everything from drought wilting and irrigation scheduling to salinity stress and stomatal physiology.

##### 1. Thermodynamics of Water Potential ($\Psi_w$) — With Worked Numericals!
Older botany books used **DPD (Diffusion Pressure Deficit)**, **OP (Osmotic Pressure)**, and **TP (Turgor Pressure)** ($\text{DPD} = \text{OP} - \text{TP}$). Modern plant physiology replaces them with **Water Potential ($\Psi_w$)**—the chemical potential of water relative to pure free water at atmospheric pressure, expressed in **MegaPascals ($\text{MPa}$)** or **bars** ($1\text{ MPa} = 10\text{ bars} = 9.87\text{ atm}$).

- **Absolute Benchmark:** Pure free water has the **HIGHEST possible water potential: $\Psi_w = 0\text{ MPa}$**! Adding solutes or matrix surfaces *lowers* water's free energy, so soil and plant water potentials are almost always **NEGATIVE** (e.g., $-0.3\text{ MPa}$ is *wetter/higher* than $-1.5\text{ MPa}$!).
- **Fundamental Law of Water Movement:** Water ALWAYS flows passively from **Higher (less negative) $\Psi_w$** toward **Lower (more negative) $\Psi_w$**!
- **Component Equation:**
  $$\Psi_w = \Psi_s + \Psi_p + \Psi_m + \Psi_g$$
  1. **Solute / Osmotic Potential ($\Psi_s$):** ALWAYS **negative** (or $0$ in pure water). Directly proportional to dissolved solute concentration (van't Hoff equation: $\Psi_s = -iCRT$). More dissolved salts/sugars = more negative $\Psi_s$!
  2. **Pressure / Turgor Potential ($\Psi_p$):** Normally **positive** inside healthy turgid cells (water pushing against rigid cell wall); **$0$** in a flaccid/incipiently plasmolysed cell; **NEGATIVE (tension!)** inside transpiring xylem vessels!
  3. **Matric Potential ($\Psi_m$):** ALWAYS **negative**; caused by capillary/adsorptive attraction of water to soil colloids and dry seed coats (critical in dry soils and **seed imbibition**; negligible inside vacuolated cells!).
  4. **Gravitational Potential ($\Psi_g$):** Significant only in tall trees ($+0.01\text{ MPa}$ per metre height).

**Worked Numerical 1 (Direction of Cell-to-Cell Water Flow):** *Cell A has $\Psi_s = -1.2\text{ MPa}$ and $\Psi_p = +0.5\text{ MPa}$. Adjacent Cell B has $\Psi_s = -0.9\text{ MPa}$ and $\Psi_p = +0.4\text{ MPa}$. Which way does water move?*
- $\Psi_{w(A)} = -1.2 + 0.5 = \mathbf{-0.7\text{ MPa}}$.
- $\Psi_{w(B)} = -0.9 + 0.4 = \mathbf{-0.5\text{ MPa}}$.
- Since $-0.5 > -0.7$, water moves from **Cell B → Cell A** until both reach equilibrium ($\Psi_w = -0.6\text{ MPa}$)!

**Three Classic Cell States (Check Every Exam!):**
- **Fully Turgid Cell** (placed in pure water, $\Psi_w = 0$): Water enters until wall back-pressure equals osmotic pull ($\Psi_p = |\Psi_s|$) $\implies$ **$\Psi_w = 0$** (DPD $= 0$, zero net entry!).
- **Flaccid Cell (Incipient Plasmolysis):** Protoplast barely stops pressing the wall ($\Psi_p = 0$) $\implies$ **$\Psi_w = \Psi_s$** (DPD $=$ OP!).
- **Plasmolysed Cell** (placed in hypertonic salt/sugar solution): Water exits, protoplast shrinks away from wall ($\Psi_p = 0$); reversed by placing in hypotonic water (*deplasmolysis*).

##### 2. The Soil–Plant–Atmosphere Continuum (SPAC) Gradient
Trace how water flows effortlessly uphill to the top of a 30-metre tree without spending a single molecule of ATP:
- **Moist Soil (Field Capacity):** $\Psi_w \approx \mathbf{-0.03\text{ MPa}}$ (Highest!)
- **Root Xylem:** $\Psi_w \approx \mathbf{-0.3\text{ to }-0.6\text{ MPa}}$
- **Leaf Mesophyll Cells:** $\Psi_w \approx \mathbf{-0.8\text{ to }-1.5\text{ MPa}}$
- **Dry Afternoon Air (50% RH at 25 °C):** $\Psi_w \approx \mathbf{-95\text{ MPa}}$ (Huge sucking vacuum!)
Notice the colossal **~95 MPa downward water-potential gradient** from moist soil straight into dry air!

##### 3. Radial Root Water Absorption Pathways & Active vs Passive Uptake
Water enters primarily through microscopic **Root Hairs** (epidermal extensions in the maturation zone — huge surface area!) and travels radially across the root cortex to the central xylem stele via three parallel routes:
1. **Apoplastic Pathway (Fastest, Least Resistance):** Flows through non-living porous **cell walls and intercellular spaces** WITHOUT crossing any plasma membrane—until it hits the **Endodermis**, where a waterproof waxy suberin belt called the **Casparian Strip** blocks the apoplast completely!
2. **Symplastic Pathway:** Moves from cytoplasm to cytoplasm through living **Plasmodesmata** bridges (crosses plasma membrane once at epidermis/cortex, then bypasses membranes cleanly).
3. **Transmembrane Pathway:** Repeatedly crosses plasma membranes and tonoplasts via specialized water-channel proteins called **Aquaporins**!
*(Exam insight: Because the **Casparian strip** forces ALL water and dissolved minerals through the living endodermal plasma membrane before entering xylem, the endodermis acts as the plant's selective **"customs checkpoint"**!)*

**Active vs Passive Absorption:**
- **Passive Absorption (~96–98% of total water uptake during daytime!):** Driven purely by **transpiration pull** originating in the leaves; roots act simply as passive absorbing pipes!
- **Active Absorption (~2–4%, occurs at night/humid dawn when transpiration stops):** Root cells actively pump mineral ions into xylem, lowering xylem $\Psi_s$, pulling water in osmotically and creating positive **Root Pressure** ($+0.1\text{ to }+0.2\text{ MPa}$). Visible proof of root pressure: **Guttation** (exudation of *impure mineral-rich liquid water droplets* from leaf-tip **Hydathodes** on cool humid mornings in grasses, tomato, strawberry — distinct from pure dew and transpiration vapour!) and **Bleeding** (sap oozing from a freshly cut vine/palm stem).

##### 4. Ascent of Sap — Dixon & Joly's Cohesion–Tension–Transpiration Pull Theory (1894)
How does water climb 100 metres up a Redwood or Eucalyptus? Root pressure can barely lift water 1–2 metres! **Henry Dixon & John Joly (1894)** proved the universally accepted physical mechanism resting on three properties of water inside dead hollow **Xylem Vessels & Tracheids**:
1. **Cohesion:** Strong hydrogen bonds hold water molecules tightly to *each other* (tensile strength $> 20\text{ MPa}$!).
2. **Adhesion:** Water molecules cling strongly to hydrophilic cellulose/lignin walls of narrow xylem tubes, resisting gravity.
3. **Transpiration Pull (Tension):** As water evaporates from wet mesophyll cell walls into substomatal air spaces, curved microscopic water menisci generate powerful negative pressure (**Tension**) that pulls the unbroken water column upward as a continuous rope! *(If extreme drought pulls air bubbles into a vessel, **Cavitation / Embolism** breaks the column—narrow tracheids and bordered pits confine embolisms safely!)*

##### 5. Stomatal Mechanism, Transpiration Efficiency & Antitranspirants
Over **90% of transpiration** occurs through microscopic leaf pores (**Stomata**), each flanked by two specialized **Guard Cells** (kidney-shaped in dicots, dumbbell-shaped in grasses/monocots!) with **thick elastic inner walls**, **thin outer walls**, and **radially arranged cellulose microfibrils**. When guard cells absorb water and become **turgid**, their thin outer walls bulge outward and pull the thick inner walls apart → **Stoma OPENS!** When they lose water and become **flaccid** → **Stoma CLOSES!**

- **Modern Accepted Mechanism — Levitt's Active $\text{K}^+$–Malate Ion Influx Theory (1974):**
  - *In Light (Opening):* Blue light activates plasma-membrane **$\text{H}^+$-ATPase proton pumps** in guard cells, pumping $\text{H}^+$ *out*. This electrical gradient drives rapid **$\text{K}^+$ influx** (balanced by $\text{Cl}^-$ uptake and **Malate$^{2-}$** formed from starch breakdown). Solutes accumulate inside guard-cell vacuoles → $\Psi_s$ becomes sharply negative → water rushes in endosmosis → guard cells swell → **Stoma OPENS!**
  - *In Dark or Drought (Closing):* **Abscisic Acid (ABA — the drought hormone!)** triggers rapid **$\text{Ca}^{2+}$ signalling**, opening anion channels and driving **$\text{K}^+$ efflux** out of guard cells → water exits → guard cells go flaccid → **Stoma CLOSES!**
  - *CAM Exception (Scotoactive Stomata):* Pineapple, cactus, and agave open stomata at **NIGHT** (fixing $\text{CO}_2$ into malic acid) and close them tightly in blazing daytime heat!
- **Transpiration Ratio (Water needed per gram of dry matter produced):** **$C_3$ crops = $500\text{–}700$** · **$C_4$ crops = $250\text{–}350$** (double the WUE!) · **CAM crops = $50\text{–}100$** (highest WUE!).
- **Four Classes of Antitranspirants (Used in Dryland / Transplanted Crops — Guaranteed Mains MCQ!):**
  1. **Stomatal Closing Type:** **PMA (Phenyl Mercuric Acetate)**, **Atrazine** (low dose), **Abscisic Acid (ABA)**, high $\text{CO}_2$.
  2. **Film-Forming Type:** **Mobil Leaf**, **Hexadecanol**, **Silicone oils**, **Waxes** (form thin physical coat slowing water vapour escape while letting $\text{CO}_2$ pass).
  3. **Reflectant Type:** **Kaolin (`5%` white clay spray)**, **Celite**, **Lime wash** (raise leaf **albedo**, reflecting incoming solar heat to cool leaves by $3\text{–}5\ ^\circ\text{C}$ without blocking $\text{CO}_2$!).
  4. **Growth Retardants:** **CCC (Cycocel / Chlormequat)** (reduces shoot/leaf area while stimulating deeper root growth!).
""",

    "U14.T01.S02": r"""
#### Deep Study Guide: Photosynthesis — Pigments, Light Reactions (Z-Scheme), Calvin ($C_3$), $C_4$, CAM & Photorespiration

Photosynthesis is the foundational biochemical engine of life on Earth and the direct source of 90–95% of crop dry matter:

$$6\,\text{CO}_2 + 12\,\text{H}_2\text{O} \xrightarrow{\text{Light, Chlorophyll}} \text{C}_6\text{H}_{12}\text{O}_6 + 6\,\text{O}_2\uparrow + 6\,\text{H}_2\text{O}$$

Notice why the balanced equation uses **$12\,\text{H}_2\text{O}$** (NOT $6$): **Ruben, Kamen & Hassid (1941)** proved using heavy oxygen isotope **$\text{H}_2{}^{18}\text{O}$** (confirming **C.B. van Niel's** hypothesis!) that **100% of released $\text{O}_2$ gas comes strictly from splitting WATER**, NEVER from $\text{CO}_2$!

##### 1. Chloroplast Architecture, Photosynthetic Pigments & Emerson's Two Photosystems
Inside mesophyll chloroplasts, photosynthesis runs cleanly across **two spatially separated compartments**:
- **Thylakoid Membranes (Grana stacks & Stroma lamellae):** Host the **Light Reactions** (light absorption, water photolysis, $\text{O}_2$ evolution, ATP & NADPH generation).
- **Aqueous Stroma:** Contains soluble enzymes (**RuBisCO** — the most abundant protein on Earth!) driving the **Dark (Carbon-Fixation) Reactions** (Calvin cycle).

**Photosynthetic Pigments (PAR = Photosynthetically Active Radiation, `$400\text{–}700\text{ nm}$`):**
- **Chlorophyll $a$ ($\text{C}_{55}\text{H}_{72}\text{O}_5\text{N}_4\text{Mg}$ — Blue-Green):** Universal **primary reaction-centre pigment** in all oxygenic plants; porphyrin head with central **Magnesium ($\text{Mg}^{2+}$)** atom + long hydrophobic **phytol tail**; absorbs strongest in **blue (~430 nm) and red (~662 nm)** light!
- **Chlorophyll $b$ ($\text{C}_{55}\text{H}_{70}\text{O}_6\text{N}_4\text{Mg}$ — Yellow-Green):** Accessory antenna pigment (carries `-CHO` aldehyde group instead of `-CH3` in Chl $a$); broadens absorption into blue-green light.
- **Carotenoids (Carotenes — orange; Xanthophylls — yellow):** Accessory light-harvesting pigments AND vital **photoprotective shields** that quench toxic singlet oxygen to stop **photo-oxidation** of chlorophyll!
- **Emerson's Red Drop & Enhancement Effect (1957):** Robert Emerson discovered that photosynthetic quantum yield plunges sharply in far-red light (`>680 nm` — *Red Drop*), yet shining **red (`650 nm`) + far-red (`700 nm`) light TOGETHER** yields a rate *far higher than their sum* (*Emerson Enhancement Effect*)—proving plants operate **TWO cooperating Photosystems in series**:
  - **Photosystem II (PS-II):** Reaction centre **`P680`** (located in **stacked grana appressed membranes**); associated with the **Oxygen-Evolving Complex (OEC)** containing **$\text{Mn}^{2+}, \text{Ca}^{2+}, \text{Cl}^-$** which splits water ($2\text{H}_2\text{O} \to 4\text{H}^+ + 4e^- + \text{O}_2$).
  - **Photosystem I (PS-I):** Reaction centre **`P700`** (located in **unstacked stroma lamellae**); generates powerful reducing electrons for $\text{NADP}^+ \to \text{NADPH}$.

##### 2. Light Reactions: Non-Cyclic (Z-Scheme) vs Cyclic Photophosphorylation & Chemiosmosis
- **Non-Cyclic Electron Flow (Z-Scheme — Hill & Bendall, 1960):**
  $$\text{H}_2\text{O} \xrightarrow{\text{OEC}} \text{PS-II (P680)} \to \text{Pheophytin} \to \text{PQ (Plastoquinone)} \to \text{Cytochrome } b_6f \to \text{PC (Plastocyanin, Cu-protein!)} \to \text{PS-I (P700)} \to \text{Ferredoxin (Fe-S!)} \to \text{FNR} \to \mathbf{\text{NADPH}}$$
  - Produces **ALL THREE outputs**: **$\text{O}_2$ gas + ATP + NADPH**!
  - *(Herbicide link: **DCMU / Diuron / Atrazine** block PQ at PS-II; **Paraquat** steals electrons after PS-I!)*
- **Cyclic Photophosphorylation (PS-I Only, in Stroma Lamellae):** Excited electrons from `P700` loop via Ferredoxin → Cytochrome $b_6f$ → Plastocyanin back to `P700`! Produces **ONLY ATP** (NO $\text{O}_2$, NO NADPH!)—balances the extra ATP needed by the Calvin cycle (which consumes 3 ATP : 2 NADPH!).
- **Peter Mitchell's Chemiosmotic Hypothesis (Nobel Prize 1978):** Water splitting inside the thylakoid lumen + PQ proton pumping creates a sharp **Proton Motive Force ($\Delta\text{pH}$: acidic lumen ~pH 5 vs alkaline stroma ~pH 8)**. Protons rush back to the stroma through the **`CF0–CF1` ATP Synthase** turbine, phosphorylating $\text{ADP} + P_i \to \text{ATP}$!

##### 3. The Calvin–Benson ($C_3$) Cycle & Exact Energy Stoichiometry
Elucidated by **Melvin Calvin, Andrew Benson & James Bassham** (Nobel Prize 1961) using radioactive **${}^{14}\text{CO}_2$** in *Chlorella* algae, the cycle runs in **3 tightly linked phases** inside the stroma:
1. **Carboxylation (Rate-limiting step):** **RuBisCO** attaches $\text{CO}_2$ to 5-carbon **RuBP** (Ribulose-1,5-bisphosphate) → unstable 6-C intermediate immediately cleaves into **two molecules of 3-PGA** (3-Phosphoglyceric acid — first stable 3-carbon product, hence "$C_3$ cycle"!).
2. **Reduction:** 3-PGA is phosphorylated (consuming ATP) and reduced (consuming NADPH) into **Triose Phosphate (G3P / PGAL)** — the building block for glucose, starch, and sucrose.
3. **Regeneration:** Out of 6 G3P formed from 3 $\text{CO}_2$, 1 G3P leaves as net sugar export while 5 G3P are rearranged (consuming ATP) back into 3 RuBP so the cycle keeps spinning!

- **Exact Energy Cost per Molecule of Glucose ($\text{C}_6\text{H}_{12}\text{O}_6$ — 6 turns of Calvin Cycle):**
  - **$C_3$ Plants:** **$18\text{ ATP} + 12\text{ NADPH}$** (`3 ATP + 2 NADPH` per $\text{CO}_2$).
  - **$C_4$ Plants:** **$30\text{ ATP} + 12\text{ NADPH}$** (`5 ATP + 2 NADPH` per $\text{CO}_2$ — extra 2 ATP spent regenerating PEP via PPDK, yet $C_4$ still wins in hot climates because it eliminates photorespiration!).

##### 4. Photorespiration ($C_2$ Glycolate Cycle) — The Costly Flaw of $C_3$ Crops
**RuBisCO** is a dual-function enzyme (*Ribulose-1,5-bisphosphate **Carboxylase–Oxygenase***). In hot, dry, bright conditions, $C_3$ crops close stomata to save water; internal $\text{CO}_2$ drops while $\text{O}_2$ rises, and RuBisCO mistakenly binds **$\text{O}_2$** instead of $\text{CO}_2$! This splits RuBP into one 3-PGA + one toxic **2-Phosphoglycolate** (2-C). Salvaging it requires a 3-organelle detour—**Chloroplast → Peroxisome → Mitochondrion** (*Memory aid: **`CPM`**!*)—which **consumes ATP & $\text{O}_2$**, produces **ZERO ATP/sugar**, and **loses 25–30% of previously fixed carbon as $\text{CO}_2$**!

##### 5. Hatch–Slack ($C_4$) Pathway & CAM — Nature's Carbon-Concentrating Solutions
**M.D. Hatch & C.R. Slack (1966)** (building on Kortschak's sugarcane discovery!) showed how tropical grasses (**Maize, Sugarcane, Sorghum, Pearl Millet, *Amaranthus***) completely shut down photorespiration via **Spatial Separation (Kranz Anatomy)**:
- **Mesophyll Cells (Outer Wreath):** Contain **PEP Carboxylase (PEPcase)**—which has **ultra-high affinity for $\text{HCO}_3^-$** and **ZERO oxygenase activity**! Fixes $\text{CO}_2$ + 3-C PEP into **4-C Oxaloacetic Acid (OAA)** → converted to **Malate / Aspartate** → pumped into inner thick-walled **Bundle Sheath Cells**!
- **Bundle Sheath Cells (Inner Ring, Gas-Tight, Agranular Chloroplasts):** Decarboxylate Malate, flooding RuBisCO with **10–20× concentrated $\text{CO}_2$**! RuBisCO runs at 100% carboxylation with **virtually ZERO photorespiration!**
- **CAM Plants (Pineapple, Cactus, Agave, Aloe, Vanilla):** Achieve the same trick via **Temporal Separation** in the *same* cell—**Night:** stomata open, PEPcase fixes $\text{CO}_2$ into **Malic acid** stored in huge vacuoles (*nocturnal acidification*); **Day:** stomata shut tight against desert heat, malic acid decarboxylates to feed Calvin cycle in bright sunlight!

| Key Physiological Metric | $C_3$ Crops (Wheat, Rice, Pulses) | $C_4$ Crops (Maize, Sugarcane, Bajra) | CAM Plants (Pineapple, Agave) |
|---|---|---|---|
| **$\text{CO}_2$ Compensation Point** | **30–70 ppm** (high — due to photorespiration!) | **0–10 ppm** (near zero!) | 0–5 ppm (in dark) |
| **Optimum Temperature** | **$15\text{–}25\ ^\circ\text{C}$** | **$30\text{–}45\ ^\circ\text{C}$** | $35\ ^\circ\text{C}$ (day) |
| **Light Saturation Point** | Saturates at 30–50% full sunlight | **Does NOT saturate even in full tropical sun!** | Intermediate |
| **ATP per $\text{CO}_2$ Fixed** | 3 ATP + 2 NADPH | 5 ATP + 2 NADPH | 5.5–6.5 ATP + 2 NADPH |
| **Maximum Crop Growth Rate** | Moderate (20–35 $\text{g m}^{-2}\text{ d}^{-1}$) | **Highest (40–55 $\text{g m}^{-2}\text{ d}^{-1}$)** | Slowest (survival specialist) |

##### 6. Blackman's Law of Limiting Factors (1905) & Field Crop Canopy Optimization
**F.F. Blackman** established that when a physiological process depends on multiple factors (light, $\text{CO}_2$, temperature, water, chlorophyll/N), its rate is limited strictly by the **single factor nearest its minimum value**:
- **$\text{CO}_2$:** Primary external limiting factor for well-watered sunlit $C_3$ fields (current ~420 ppm is still below $C_3$ saturation ~800–1,000 ppm, which is why **$\text{CO}_2$ enrichment** works in glasshouses!).
- **Canopy Architecture:** Erect-leaved modern semi-dwarf rice and wheat (*IR-8, HD-2967*) let sunlight penetrate deep into lower leaves, allowing **Leaf Area Index (LAI) = 4–6** without self-shading—boosting net canopy photosynthesis far above droopy traditional tall landraces!
""",

    "U15.T01.S01": r"""
#### Deep Study Guide: Major Fruit Crops of India — Orchard Design, Propagation Science, Packages of Practices & Physiological Disorders

India is the **world's second-largest producer of fruits** (after China), leading globally in **Mango, Banana, Papaya, Guava, Pomegranate, Sapota, and Lime/Lemon**. Because perennial fruit trees occupy the same land for 15–50 years, every upfront decision—climatic zoning, orchard layout, clonal rootstock, vegetative propagation, canopy training, flowering manipulation (*Bahar* treatment), and physiological disorder prevention—directly shapes lifetime profitability and Paper-II Mains exam scoring.

##### 1. Orchard Layout Systems & Plant Density Mathematics
Before planting, orchardists lay out rows using five classic geometries (with exact plant-population formulas!):
1. **Square System** ($N = \frac{\text{Area}}{S \times S}$): Simplest; allows two-way cross-cultivation (Mango, Citrus, Guava).
2. **Rectangular System** ($N = \frac{\text{Area}}{R \times P}$): Wider between rows than within rows; suits tractor inter-cultivation & High-Density Planting (HDP).
3. **Hexagonal (Equilateral Triangle) System:** Trees stand at corners of equilateral triangles—accommodates **15% MORE trees per hectare** than Square system at the same inter-tree distance!
4. **Quincunx (Diagonal / Filler) System:** Square layout PLUS one short-lived **filler tree** (*Papaya, Phalsa, Banana, Peach*) in the exact centre of every square—**nearly DOUBLES (~1.8–2×) early plant count** and generates cash income while main mango/litchi trees mature!
5. **Contour / Terrace System:** Mandatory on hilly slopes (`>10%` slope) in Himachal, Uttarakhand, and NE India to prevent erosion.
6. **High-Density & Meadow Orcharding:** Uses dwarfing cultivars/rootstocks (**Amrapali** mango at **$2.5 \times 2.5\text{ m}$ = 1,600 trees/ha** vs conventional $10 \times 10\text{ m}$ = 100 trees/ha!; **Pusa Nanha** papaya at $1.25 \times 1.25\text{ m}$ = 6,400 plants/ha; **Apple on `M-9` / `M-27`** clonal rootstocks; **Guava Meadow Orcharding** at $2 \times 1\text{ m}$ = 5,000 trees/ha developed at **CISH Lucknow**!).

##### 2. Canopy Training, Pruning & Flowering Regulation (*Bahar* Treatment)
- **Three Training Systems:** **Central Leader** (strong vertical trunk — Apple/Pear traditional), **Open Centre / Vase** (removes central leader to open interior to sunlight — Peach, Plum, Apricot), and **Modified Leader** (best commercial balance — Mango, Apple, Citrus, Guava!).
- **Bahar Treatment (Resting / Crop Regulation in Guava, Pomegranate & Citrus in Central/Western India):** These tropical fruits flower three times a year:
  1. **Ambe Bahar** (Flowers Jan–Feb; harvests Jun–Aug — high yield but **watery, insect-ridden monsoon fruits**!).
  2. **Mrig Bahar** (Flowers Jun–Jul; harvests **Nov–Jan winter** — **BEST QUALITY, sweetest, pest-free fruits!** Preferred commercially!).
  3. **Hasth Bahar** (Flowers Sept–Oct; harvests Feb–Apr — fetches premium off-season price, harder to induce!).
  - *How Farmers Force Mrig Bahar:* Withhold irrigation during April–May (water stress/root exposure), prune shoots, or spray **10% Urea** / **NAA (600–800 ppm)** to drop unwanted Ambe Bahar blossoms, then irrigate & fertilize in June!

##### 3. Comprehensive TNAU / ICAR Field Cultivation Guide to India's 8 Major Fruit Crops

**1. Mango (*Mangifera indica*, Anacardiaceae, $2n = 40$, Allotetraploid — "King of Fruits"):**
- **Origin:** Indo-Burma region. **Fruit:** Fleshy **Drupe** (edible **mesocarp**; richest fruit in **Vitamin A** ~4,800 IU!).
- **Propagation & Rootstocks:** Commercial = **Veneer grafting**, **Softwood / Epicotyl (Stone) grafting** (Konkan region). Polyembryonic rootstocks (*Olour, Bappakai, Kurukkan, 13-1* salt-tolerant!) produce uniform nucellar seedlings; *Vellaikolumban* & *Totapuri Red Small* induce dwarfing.
- **Flagship Varieties & Exact Crosses (Memorize the famous IARI/IIHR crosses!):**
  - ***Amrapali*** = **Dashehari × Neelum** (dwarf, regular bearer, high $\beta$-carotene, HDP star!) — *Memory: `D × N = A`!*
  - ***Mallika*** = **Neelum × Dashehari** (highest Vitamin A, large sweet fruit!) — *Memory: `N × D = M`!*
  - ***Ratna*** = **Neelum × Alphonso** (**free from Spongy Tissue!**)
  - ***Sindhu*** = **Ratna × Alphonso** (**world's FIRST seedless mango** — thin papery stone!)
  - ***Arka Anmol*** = Alphonso × Janardhan Pasand; ***Arka Puneet*** = Alphonso × Banganapalli; ***Alphonso*** (export king, GI Konkan), ***Kesar*** (Gujarat), ***Dashehari & Langra*** (North India), ***Banganapalli*** (AP/Telangana).
- **Major Physiological Disorders (Guaranteed Mains MCQs!):**
  - **Spongy Tissue** (severe in *Alphonso*!): Caused by **convective soil heat** radiating into ripening fruit on the tree (inactivates amylase → sour unripe corky pocket inside!). Controlled by **sod culture / mulching** and harvesting at 75–80% maturity!
  - **Black Tip** (severe near **brick kilns**!): Caused by toxic **$\text{SO}_2, \text{CO}, \text{C}_2\text{H}_4$** brick-kiln fumes → black necrotic fruit tip; cured by spraying **Borax (0.6%)** or **Washing Soda (0.5%)**!
  - **Mango Malformation** (*Vegetative & Floral* — worst in North India, caused by *Fusarium mangiferae* + mites): Managed by deblossoming at bud-burst + spraying **NAA @ 200 ppm** in October!
  - **Alternate (Biennial) Bearing** (heavy "On-year" followed by empty "Off-year" in *Langra, Dashehari, Alphonso*): Managed by **Paclobutrazol (Cultar)** soil drenching (`3–5 g a.i./tree` in Sept–Oct — inhibits GA biosynthesis and forces regular flowering!) or planting regular bearers (*Amrapali, Totapuri, Neelum*).

**2. Banana (*Musa* spp., Musaceae, $2n = 3x = 33$ Triploid — "Apple of Paradise"):**
- **Genomic Classification (Simmonds & Shepherd):** *M. acuminata* (**A** genome — sweet dessert!) × *M. balbisiana* (**B** genome — hardy/starchy!). **`AAA`** = *Grand Naine (G-9)*, *Dwarf Cavendish (Basrai)*, *Robusta*, *Red Banana*; **`AAB`** = *Poovan*, *Rasthali*, *Nendran* (Kerala chips!); **`ABB`** = *Monthan* (culinary/cooking!).
- **Propagation & Operations:** **Sword suckers** (narrow spear-like leaves, vigorous — NOT broad-leaved water suckers!) or **Tissue-Culture plantlets** (virus-free, uniform harvest!). Key field operations: **Desuckering** (leaving only 1 follower sucker), **Propping** (bamboo support against wind), **Denavelling** (removing male bud after last hand opens to boost finger size!), **Bunch covering** (blue polythene sleeve), and **Mattocking** (cutting pseudostem in stages after harvest so nutrients drain into the daughter sucker!).
- **Major Diseases:** **Panama Wilt** (*Fusarium oxysporum f. sp. cubense* — Race 1 & Tropical Race 4!), **Bunchy Top Virus** (vector: **Banana Aphid *Pentalonia nigronervosa***!), **Sigatoka Leaf Spot** (*Mycosphaerella musicola*).

**3. Citrus (*Citrus* spp., Rutaceae — Mandarin, Sweet Orange, Acid Lime):**
- **Fruit:** **Hesperidium** (edible juicy placental hairs); **Propagation:** **T-Budding (Shield budding)** on **Rough Lemon (*C. jambhiri*)**, **Rangpur Lime (*C. limonia*)** (best against **Tristeza virus** & *Phytophthora* root rot!), or **Troyer Citrange**; Acid lime (*Kagzi lime*) grown commercially from **polyembryonic seed**!
- **Key Varieties:** **Kinnow** (King × Willow Leaf — developed by H.B. Frost, USA; dominates Punjab/Rajasthan!), *Nagpur Santra*, *Coorg Mandarin*, *Sathgudi / Mosambi* (Sweet Orange).
- **Disorders & Diseases:** **Granulation** (dry hard juice sacs — controlled by lime/Zn/GA3 spray), **Citrus Decline / Dieback**, **Citrus Canker** (*Xanthomonas citri* — bacterial!), **Citrus Greening / Huanglongbing** (*Candidatus Liberibacter* — vector: **Citrus Psylla *Diaphorina citri***!), **Tristeza** (virus — vector: *Toxoptera* aphid!).

**4. Guava, Grape, Papaya, Pomegranate & Apple — High-Density Comparison Table:**

| Fruit Crop | Commercial Propagation & Key Rootstock | Flagship Exam Varieties | Signature Physiological Disorders / Diseases |
|---|---|---|---|
| **Guava** (*Psidium guajava*, Myrtaceae) | **Stooling (Mound layering)**, Air layering, Wedge grafting | *Allahabad Safeda*, *Lucknow-49 (Sardar)*, *Lalit* & *Arka Kiran* (pink pulp!), *Shweta* | **Guava Wilt** (*Fusarium oxysporum f. sp. psidii* — worst in alkaline/waterlogged soil!), **Bronzing** (Zn + P deficiency). Rich in **Vitamin C** (250–300 mg/100 g) & **Pectin**! |
| **Grape** (*Vitis vinifera*, Vitaceae) | **Hardwood stem cutting**; **Dogridge** rootstock (salt & nematode tolerant!) | *Thompson Seedless* (90% export/raisin!), *Tas-A-Ganesh*, *Sonaka*, *Sharad Seedless*, *Anab-e-Shahi*, *Arka Hans* | **Hen & Chicken** (**Boron** deficiency!), **Pink Berry** (high temp); **Downy Mildew** (*Plasmopara viticola*) & **Powdery Mildew**! **GA3 dip** elongates berries! Training: **Bower / Y-Trellis**; Double pruning (April foundation + Oct fruit pruning in Maharashtra!). |
| **Papaya** (*Carica papaya*, Caricaceae) | **Seed** (dioecious: 10% male plants needed; **gynodioecious** needs NO males!) | *Pusa Nanha* (ultra-dwarf), *Pusa Delicious & Pusa Majesty* (gynodioecious!), *CO-2* (best for **Papain** enzyme!), *Red Lady (Taiwan 786)* | **Papaya Ring Spot Virus (PRSV)** (aphid vector!), **Damping-off** (cannot tolerate 24h waterlogging!). |
| **Pomegranate** (*Punica granatum*, Lythraceae) | **Air layering (Gootee)** & Hardwood cutting | *Bhagwa* (India's #1 export variety!), *Ganesh*, *Mridula*, *Arakta*, *Ruby* | **Fruit Cracking** (**Boron deficiency** + erratic moisture!), **Internal Breakdown**, **Bacterial Blight / Telya** (*Xanthomonas axonopodis pv. punicae*!). |
| **Apple** (*Malus domestica*, Rosaceae — **Pome**, edible **Thalamus**) | **Tongue / Whip grafting**; Clonal dwarfing rootstocks: **`M-27`** (ultra-dwarf), **`M-9`** (dwarf — HDP!), **`MM-106`** (woolly-aphid resistant!) | *Royal Delicious*, *Red Delicious*, *Golden Delicious* (**pollinizer!** — apple is self-incompatible!), *Ambri* (Kashmir), *HRMN-99* (low-chill!) | **Bitter Pit** (**Calcium** deficiency!), **Water Core**, **Apple Scab** (*Venturia inaequalis*), **San Jose Scale** & **Woolly Apple Aphid** (*Eriosoma lanigerum* — controlled by parasitoid *Aphelinus mali*!). Needs **1,000–1,500 chilling hours** ($<7\ ^\circ\text{C}$)! |
""",
}
