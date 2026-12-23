"""AFO-book style chapters: soil science (U05), soil testing (Prelims) and irrigation (U06).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts (www.eagri.org) SSAC121, SSAC122,
SSAC222, AGRO103, AENG151; Methods Manual: Soil Testing in India (U05A-016) and the other texts in
book_build/01_sources/text.
"""
SOIL_FORMATION = r"""
### Soil and its formation

**Pedology** studies soil as a natural body. **Edaphology** studies soil as a place for plants to grow. **V. V. Dokuchaev** of Russia is the father of soil science (pedology). In India, **J. W. Leather** is called the father of soil science.

$$S = f(cl, o, r, p, t)$$

- **Hans Jenny** gave this equation in **1941**: climate, organisms, relief, parent material and time.
- **Climate and organisms** are **active** factors. **Relief, parent material and time** are **passive** factors.

| Rock | Formed by | Example |
|---|---|---|
| **Igneous** | Cooling of magma | **Granite, basalt** |
| **Sedimentary** | Deposits pressed together | **Sandstone, limestone, shale** |
| **Metamorphic** | Heat and pressure | Marble from limestone, slate from shale, quartzite from sandstone, gneiss from granite |

| Weathering | Process |
|---|---|
| Physical | Heat and cold, water, wind, ice, roots |
| **Chemical** | Hydration, **hydrolysis**, oxidation, reduction, carbonation, solution |
| Biological | Lichens, roots, animals |

### Special processes

| Process | What happens | Result |
|---|---|---|
| **Podzolisation** | Iron and aluminium move down, silica stays | Cold humid forest; Spodosol |
| **Laterisation** | **Silica is lost**; iron and aluminium stay | Hot humid tropics; red laterite |
| **Calcification** | Calcium carbonate collects | Dry areas |
| **Gleization** | Iron is reduced without air | **Blue-grey** colour in waterlogged soil |
| **Salinisation** | Soluble salts collect | Saline soil |
| **Alkalisation (solonisation)** | Sodium enters the clay | Sodic soil |
| **Eluviation** | Washing **out** of material | E horizon |
| **Illuviation** | Washing **in** of material | B horizon |

### Soil profile

| Horizon | Character |
|---|---|
| **O** | Organic layer |
| **A** | Topsoil, dark with humus |
| **E** | Washed out, light colour |
| **B** | Clay, iron and salts collect |
| **C** | Weathered parent material |
| **R** | Hard rock |

- **Solum** is A + B. **Regolith** is A + B + C.

**Memory aid:** **E** for **E**xit (eluviation). **I** for **I**n (illuviation).

### One-liners: soil formation

- Father of soil science: **Dokuchaev**.
- Jenny's equation has **five** factors.
- Laterite forms where silica is washed out.
- Mottled blue-grey colour shows **poor drainage**.
- Marble comes from **limestone**.
"""

SOILS_INDIA = r"""
### Soils of India

| Soil | Order in Soil Taxonomy |
|---|---|
| **Alluvial** | Entisol, Inceptisol, Alfisol; **largest group** |
| **Black (regur)** | **Vertisol** |
| **Red** | Alfisol, Inceptisol, Ultisol |
| **Laterite** | Oxisol, Ultisol, Alfisol |
| **Desert** | **Aridisol**, Entisol |
| **Saline and sodic** | Aridisol and others |
| **Peaty, marshy** | **Histosol** |
| **Forest, hill** | Mollisol, Alfisol |

- Black soil has **montmorillonite (smectite)** clay. It swells when wet, cracks when dry and is called self-ploughing.
- Black soil is rich in calcium, magnesium and potash but poor in **N, P and organic matter**.
- Red colour comes from **ferric oxide (haematite)**; yellow colour from hydrated iron oxide.
- **Tarai** soils are fertile **Mollisols**.
- New alluvium is **khadar**; old alluvium is **bhangar**.

[[fig]]

### Twelve soil orders

| Order | Key point |
|---|---|
| **Alfisol** | Clay-rich B horizon, high base saturation |
| **Andisol** | Volcanic ash |
| **Aridisol** | Dry land |
| **Entisol** | Very young, no horizons |
| **Gelisol** | Permafrost |
| **Histosol** | Organic soil |
| **Inceptisol** | Young, weak horizons; **largest area in India** |
| **Mollisol** | Dark, soft, base-rich topsoil |
| **Oxisol** | Highly weathered, oxides |
| **Spodosol** | Acid sandy forest soil |
| **Ultisol** | Clay-rich B, low base saturation |
| **Vertisol** | Cracking clay |

- Order of classification: **order, suborder, great group, subgroup, family, series**.
- ICAR-National Bureau of Soil Survey and Land Use Planning is at **Nagpur**. ICAR-Indian Institute of Soil Science is at **Bhopal**.

### One-liners: soils of India

- Largest soil group of India: **alluvial**.
- Black soil is a **Vertisol**; its clay is **montmorillonite**.
- Desert soil: **Aridisol**; peat: **Histosol**; volcanic ash: **Andisol**.
- Laterite suits **tea, coffee and cashew**.
- Kari soils of Kerala are **peaty** and very acid.
"""

SOIL_PROPERTIES = r"""
### Exam facts: soil properties

| Particle (ISSS / USDA) | Diameter in mm, ISSS | USDA |
|---|---|---|
| **Coarse sand** | 2.0 to 0.2 | Sand: 2.0 to 0.05 |
| **Fine sand** | 0.2 to 0.02 | |
| **Silt** | **0.02 to 0.002** | **0.05 to 0.002** |
| **Clay** | **Below 0.002** | **Below 0.002** |

| Property | Value |
|---|---|
| Ideal soil by volume | Mineral 45%, organic matter 5%, water 25%, air 25% |
| **Particle density** | **2.65 g/cm³** |
| **Bulk density**, clay soil | 1.1 to 1.3 g/cm³ |
| **Bulk density**, sandy soil | 1.4 to 1.7 g/cm³ |
| CO₂ in soil air | About **0.25%**, against 0.03% in air |
| Best structure for crops | **Granular and crumb** |

$$\text{Porosity (\%)} = \left(1 - \frac{\text{bulk density}}{\text{particle density}}\right) \times 100$$

**Worked example (Porosity):** Bulk density is 1.325 g/cm³ and particle density is 2.65 g/cm³.

$$\left(1 - \frac{1.325}{2.65}\right) \times 100 = 50\%$$

| Clay | Type | CEC, cmol(p⁺)/kg |
|---|---|---|
| **Kaolinite** | **1:1**, does not swell | 7 to 10 |
| **Illite** | 2:1, limited swelling | 25 to 30 |
| **Montmorillonite** | **2:1**, swells most | **80 to 100** |
| **Vermiculite** | 2:1 | 100 to 150 |
| **Humus** | Organic colloid | 200 to 400 |

| Water constant | Tension |
|---|---|
| Maximum water-holding capacity | 0 |
| **Field capacity** | **-1/3 bar** (-0.1 bar in sand) |
| **Permanent wilting point** | **-15 bar** |
| **Hygroscopic coefficient** | **-31 bar** |

- **Available water** = field capacity minus permanent wilting point.
- **Capillary water** is the main source for plants.
- The normal fertile soil has a pH of **6.5 to 7.0**. Most nutrients are available between 6.5 and 7.5.
- **pF** is the log of soil water tension in cm of water. **Schofield** gave it in 1935.
- C : N ratio of arable soil is about **10:1 to 12:1**.
- Soil organic matter = organic carbon × **1.724** (Van Bemmelen factor).
"""

ORGANIC_MATTER = r"""
### Soil minerals

| Mineral | Gives |
|---|---|
| **Feldspar, mica** | Potassium |
| **Apatite** | **Phosphorus** |
| **Calcite, dolomite** | Calcium; magnesium from dolomite |
| **Gypsum, pyrite** | Sulphur |
| **Tourmaline** | Boron |
| Quartz | No nutrient; hardest to weather |

- The most abundant elements in the earth's crust are **oxygen (about 46.6%), silicon (27.7%), aluminium (8.1%) and iron (5%)**.

### Organic matter

$$\text{Organic matter (\%)} = \text{organic carbon (\%)} \times 1.724$$

- Factor 1.724 comes from organic matter having about **58%** carbon.
- Organic carbon is measured by the **Walkley and Black** method (chromic acid).

| Level of organic carbon | % |
|---|---|
| Low | Below **0.50** |
| Medium | **0.50 to 0.75** |
| High | Above **0.75** |

| Material | C : N ratio |
|---|---|
| Bacteria | About 5:1 |
| **Soil humus** | **10:1 to 12:1** |
| Legume residue | 20:1 to 30:1 |
| **Cereal straw** | **80:1** |
| Sawdust | 400:1 |

- **Mineralisation** turns organic nitrogen into ammonium. **Immobilisation** is the reverse; microbes take the nitrogen.
- Adding straw with a wide C : N ratio (above **30:1**) causes a temporary **nitrogen shortage**.

| Humus part | Soluble in |
|---|---|
| **Fulvic acid** | Acid and alkali |
| **Humic acid** | Alkali only |
| **Humin** | Neither |

### Organic matter and productivity

- It binds soil into crumbs, holds water, feeds microbes and raises CEC.
- It buffers pH and holds micronutrients by **chelation**.

### One-liners: soil constituents

- Phosphorus mineral: **apatite**.
- Carbon to organic matter: multiply by **1.724**.
- Humus C : N ratio is about **10:1**.
- Wide C : N ratio means nitrogen is **immobilised**.
- Organic carbon test: **Walkley and Black**.
"""

NUTRIENTS = r"""
### Essential nutrients

**Arnon and Stout (1939)** gave the three tests of an essential element: the plant cannot finish its life without it, no other element can replace it, and it takes part directly in the plant's nutrition.

There are **17** essential elements.

| Group | Elements |
|---|---|
| **From air and water** | C, H, O; about 94% of dry matter |
| **Primary** | **N, P, K** |
| **Secondary** | **Ca, Mg, S** |
| **Micronutrients (8)** | **Fe, Mn, Zn, Cu, B, Mo, Cl, Ni** |
| **Beneficial** | Na, **Si** (rice, sugarcane), Co (nitrogen-fixing microbes), Se, V |

- **Nickel** was the last one added. It is part of the enzyme **urease**.

| Nutrient | Form taken up |
|---|---|
| Nitrogen | **NO₃⁻, NH₄⁺** |
| Phosphorus | **H₂PO₄⁻, HPO₄²⁻** |
| Potassium | **K⁺** |
| Sulphur | **SO₄²⁻** |
| Boron | **H₃BO₃** |
| Molybdenum | **MoO₄²⁻** |
| Iron | **Fe²⁺** |

### Role and deficiency

| Nutrient | Main role | Deficiency sign |
|---|---|---|
| **N** | Protein, chlorophyll | **Old leaves** turn yellow, V shape from the tip |
| **P** | ATP, roots | **Purple** or dark green old leaves |
| **K** | Stomata, enzymes, sugar movement | **Edges of old leaves scorch** |
| **Ca** | Cell wall (calcium pectate) | **Growing tip dies**; blossom-end rot of tomato |
| **Mg** | **Centre of chlorophyll** | Yellow between veins of **old** leaves |
| **S** | Methionine, cysteine, oil | **Young leaves** turn yellow |
| **Fe** | Chlorophyll synthesis | Yellow between veins of **young** leaves |
| **Zn** | Auxin (tryptophan) | **Khaira of rice**, white bud of maize, little leaf |
| **B** | Pollen, sugar movement | Hollow stem and browning of cauliflower; heart rot of beet; **fruit cracking** |
| **Mo** | **Nitrate reductase, nitrogenase** | **Whiptail** of cauliflower |
| **Cu** | Enzymes | Dieback of citrus |
| **Mn** | Water splitting in photosynthesis | **Grey speck** of oat, marsh spot of pea |

| Moves in plant | Nutrients | Sign first seen on |
|---|---|---|
| **Mobile** | **N, P, K, Mg** | **Old** leaves |
| **Immobile** | **Ca, B, Fe, Cu, Mn, S** | **Young** leaves |

**Memory aid:** Mobile ones are **NPK Mg**: the plant pulls them out of old leaves to feed new ones.

### One-liners: nutrients

- Essentiality was defined by **Arnon and Stout, 1939**.
- Number of essential nutrients: **17**.
- Khaira of rice is due to **zinc**; whiptail of cauliflower to **molybdenum**.
- Fruit cracking in pear is due to **boron**.
- Magnesium is the centre of **chlorophyll**.
- Nickel is part of **urease**.
- Hidden hunger means the crop is short of a nutrient but shows **no sign**.
"""

SOIL_TEST = r"""
### Taking a soil sample

- Take **15 to 20** spots in a **zig-zag** path and mix them into one sample.
- Depth is **15 cm** for field crops. For fruit trees sample down to 90 cm or more.
- Cut a **V-shaped** hole and take a thin slice from its side.
- Reduce the sample by **quartering** to about **500 g**.
- Do not sample near bunds, trees, manure heaps or just after fertiliser.
- For the **Soil Health Card**, one sample stands for **2.5 ha** of irrigated land or **10 ha** of rainfed land.

[[fig]]

### Rating of soil tests

| Test | Low | Medium | High | Method |
|---|---|---|---|---|
| **Organic carbon (%)** | Below 0.50 | 0.50 to 0.75 | Above 0.75 | Walkley and Black |
| **Available N (kg/ha)** | Below **280** | 280 to 560 | Above **560** | Alkaline permanganate (Subbiah and Asija) |
| **Available P (kg/ha)** | Below **10** | 10 to 25 | Above **25** | **Olsen** (neutral, alkaline); **Bray** (acid) |
| **Available K (kg/ha)** | Below **110** | 110 to 280 | Above **280** | Neutral normal **ammonium acetate**; flame photometer |

| Micronutrient | Critical level (mg/kg, DTPA) |
|---|---|
| **Zinc** | **0.6** |
| **Iron** | 4.5 |
| **Copper** | 0.2 |
| **Manganese** | 2.0 |
| **Boron** (hot water) | 0.5 |

| Soil pH | Class |
|---|---|
| Below 6.0 | Acid |
| 6.0 to 8.5 | Normal to slightly alkaline |
| Above 8.5 | Sodic tendency |

- The **Soil Health Card scheme** was launched on **19 February 2015** at **Suratgarh, Rajasthan**. The card has **12** parameters: N, P, K, S, Zn, Fe, Cu, Mn, B, pH, EC and organic carbon.
- **STCR** means soil test crop response. It fixes the dose for a target yield.
- **Law of the minimum** (Liebig) and **Mitscherlich's** law are the base of dose fixing.

### Fertilisers and their grade

| Fertiliser | N (%) | P₂O₅ (%) | K₂O (%) | Note |
|---|---|---|---|---|
| **Urea** | **46** | | | Amide form |
| **Ammonium sulphate** | **20.6** | | | 24% S; acid-forming |
| Calcium ammonium nitrate | 25 to 26 | | | Neutral |
| Ammonium chloride | 25 | | | Good for rice, not for tobacco or potato |
| **DAP** | **18** | **46** | | Most used P fertiliser |
| **Single super phosphate** | | **16** | | 12% S and about 20% Ca |
| Triple super phosphate | | 46 | | |
| **Muriate of potash** | | | **60** | Cheapest K source |
| **Sulphate of potash** | | | **50** | For tobacco, potato, fruit |

| Manure | N (%) | P₂O₅ (%) | K₂O (%) |
|---|---|---|---|
| **FYM** | 0.5 | 0.2 | 0.5 |
| **Vermicompost** | 1.5 to 2.5 | 0.9 to 1.7 | 1.5 to 2.4 |
| **Neem cake** | 5.2 | 1.0 | 1.4 |
| **Groundnut cake** | 7.3 | 1.5 | 1.3 |

$$\text{Fertiliser (kg/ha)} = \frac{\text{nutrient dose (kg/ha)} \times 100}{\text{nutrient in fertiliser (\%)}}$$

**Worked example (Urea and DAP):** The dose is 120 kg N and 60 kg P₂O₅ per ha. DAP for 60 kg P₂O₅ is 60 × 100 / 46 = 130 kg. It also gives 130 × 18 / 100 = 23.5 kg N. The remaining 96.5 kg N comes from urea.

$$\text{Urea} = \frac{96.5 \times 100}{46} = 210 \text{ kg per ha}$$

- P = P₂O₅ × **0.44**. K = K₂O × **0.83**.
- Neem oil coating slows the change of urea to nitrate. All urea sold in India has been **neem-coated** since **2015**.
- Ideal N : P₂O₅ : K₂O use ratio for India as a whole is taken as **4 : 2 : 1**.

### One-liners: soil testing and fertility

- Soil sample depth for field crops: **15 cm**.
- Low available N is below **280 kg/ha**.
- Olsen's method is for **phosphorus** in alkaline soil; Bray's for acid soil.
- Flame photometer measures **potassium**.
- Zinc critical level is **0.6 mg/kg**.
- Urea has **46% N**; DAP has **18% N and 46% P₂O₅**.
- Soil Health Card began in **2015** with **12** parameters.
"""

INM = r"""
### Integrated nutrient management

**INM (समेकित पोषक तत्व प्रबंधन)** uses chemical fertiliser, organic manure, crop residue and biofertiliser together.

| Biofertiliser | Crop | Nitrogen fixed (kg/ha) or work |
|---|---|---|
| *Rhizobium* | Legumes | 50 to 200 |
| *Azotobacter* | Wheat, vegetables, cotton | 20 to 25; **free-living, aerobic** |
| *Azospirillum* | Maize, sorghum, millets, sugarcane | 20 to 40; **associative** |
| **Blue-green algae** (*Anabaena*, *Nostoc*) | Rice | 20 to 30 |
| *Azolla* with *Anabaena azollae* | Rice | 40 to 60 |
| **PSB** (*Bacillus megaterium*, *Pseudomonas striata*) | All crops | Dissolves fixed phosphorus |
| **Mycorrhiza (VAM)** | Most crops | Brings **phosphorus**, zinc and water |
| *Gluconacetobacter* | **Sugarcane** | Lives inside cane |

[[fig]]

| Green manure | Nitrogen added (kg/ha) |
|---|---|
| **Dhaincha** (*Sesbania aculeata*) | 75 to 80 |
| **Sunhemp** (*Crotalaria juncea*) | 75 to 90 |
| *Sesbania rostrata* | **Stem nodules**; up to 100 or more |

- Turn green manure in at **flowering**, about 45 to 60 days, before sowing rice.
- Treat seed with fungicide first, then insecticide, and **Rhizobium last**. The order is **FIR**.
- Commercial carrier of biofertiliser is **lignite or peat**.

### One-liners: INM

- *Azotobacter* is **free-living**; *Azospirillum* is **associative**; *Rhizobium* is **symbiotic**.
- Mycorrhiza mainly helps in **phosphorus** uptake.
- Azolla lives with the alga *Anabaena azollae*.
- *Sesbania rostrata* bears nodules on its **stem**.
- Seed treatment order: fungicide, insecticide, *Rhizobium*.
"""

N_LOSSES = r"""
### Ways nitrogen is lost

| Loss | What goes out | When it is high | How to cut it |
|---|---|---|---|
| **Ammonia volatilisation** | **NH₃** gas | Urea left on the surface, **pH above 7**, lime, heat, wind, sandy soil | Mix into soil, irrigate after urea, split doses |
| **Leaching (निक्षालन)** | **NO₃⁻** with water | Sandy soil, heavy rain, shallow roots | Small doses, ammonium form, deep-rooted crop |
| **Denitrification** | **N₂, N₂O, NO** gas | Waterlogging, no air, much carbon | Drainage, place N in the reduced layer |
| **Run-off, erosion** | Soil and dissolved N | Slopes, bare soil | Cover crop, contour, bunds |
| **Fixation** | NH₄⁺ held in **illite, vermiculite** | Clay soils | |

| Step | Change | Microbe |
|---|---|---|
| **Ammonification** | Organic N to NH₄⁺ | Many microbes |
| **Nitrification, step 1** | NH₄⁺ to NO₂⁻ | *Nitrosomonas* |
| **Nitrification, step 2** | NO₂⁻ to NO₃⁻ | *Nitrobacter* |
| **Denitrification** | NO₃⁻ to N₂ | *Pseudomonas*, *Bacillus* |

### Ways to cut the loss

| Kind | Names |
|---|---|
| **Nitrification inhibitor** | **N-Serve (nitrapyrin)**, AM, **DCD**, neem cake (nimin), karanjin |
| **Urease inhibitor** | **NBPT**, hydroquinone, PPD |
| **Coated or slow-release** | **Sulphur-coated urea**, neem-coated urea, IBDU, urea-form, CDU |
| **Placement** | Urea super granules in the reduced layer |
| **Split doses** | 2 to 4 splits |

### One-liners: nitrogen loss

- Nitrate is lost by **leaching** because it is a negative ion.
- *Nitrosomonas* makes **nitrite**; *Nitrobacter* makes **nitrate**.
- Denitrification needs **no oxygen**.
- N-Serve is a **nitrification inhibitor**.
"""

RICE_N = r"""
### Two layers of a flooded rice soil

| Layer | Condition | Nitrogen |
|---|---|---|
| **Thin surface layer** (about 1 to 10 mm) | **Oxidised**, brown | NH₄⁺ changes to NO₃⁻ |
| **Below it** | **Reduced**, blue-grey | NH₄⁺ is stable; NO₃⁻ is lost as N₂ |

[[fig]]

- Nitrogen use efficiency of rice is only **30 to 40%**. Phosphorus is used at 15 to 20% and potassium at 60 to 80%.
- **Ammonium** fertilisers are best for flooded rice. **Nitrate** fertilisers are lost.
- Order of reduction after flooding: **oxygen, nitrate, manganese, iron, sulphate, carbon dioxide**.
- Flooding moves soil pH toward **6.5 to 7** and frees more **phosphorus and iron**.

| Way to raise efficiency | Point |
|---|---|
| **Deep placement** in the reduced layer | Best method |
| **Split doses** | Basal, active tillering, **panicle initiation** |
| **Urea super granule** | 1 to 2 g granules, placed 7 to 10 cm deep |
| **Leaf colour chart** | Give nitrogen when the leaf is paler than the critical shade |
| **Neem-coated urea** | Slows nitrification |

$$\text{Agronomic efficiency} = \frac{\text{yield with N} - \text{yield without N}}{\text{N applied}}$$

$$\text{Apparent recovery (\%)} = \frac{\text{N uptake with N} - \text{N uptake without N}}{\text{N applied}} \times 100$$

**Worked example (Agronomic efficiency):** Rice gives 5,000 kg/ha with 100 kg N and 3,000 kg/ha without nitrogen.

$$\frac{5000 - 3000}{100} = 20 \text{ kg grain per kg N}$$

### One-liners: rice nitrogen

- Nitrogen recovery in rice is **30 to 40%**.
- Best form for flooded rice: **ammonium**.
- Best place: the **reduced** layer.
- Nitrate is lost from flooded soil by **denitrification**.
"""

N_FIXATION = r"""
### Biological nitrogen fixation

$$N_2 + 8H^+ + 8e^- + 16ATP \rightarrow 2NH_3 + H_2 + 16ADP + 16P_i$$

- The enzyme is **nitrogenase**. It has **iron and molybdenum** and is destroyed by **oxygen**.
- **Leghaemoglobin** in the nodule carries oxygen and makes active nodules **pink**.

| Type | Microbe |
|---|---|
| **Symbiotic, legume** | *Rhizobium, Bradyrhizobium* |
| **Symbiotic, non-legume** | *Frankia* in *Casuarina* and *Alnus* |
| **Symbiotic, fern** | *Anabaena azollae* in *Azolla* |
| **Free-living, aerobic** | *Azotobacter, Beijerinckia* |
| **Free-living, anaerobic** | *Clostridium pasteurianum* |
| **Associative** | *Azospirillum* |
| **Photosynthetic** | Blue-green algae, *Rhodospirillum* |

- The **Haber-Bosch** process fixes nitrogen in the factory.
- *Rhizobium* was isolated by **Beijerinck** in **1888**. **Winogradsky** isolated *Clostridium*.

### One-liners: nitrogen fixation

- Nitrogenase needs **16 ATP** for one molecule of N₂.
- Active nodules are **pink** because of **leghaemoglobin**.
- *Frankia* fixes nitrogen in **Casuarina**.
- *Clostridium* is an **anaerobic** free-living fixer.
"""

P_AND_K = r"""
### Phosphorus

| Soil | Phosphorus is fixed as |
|---|---|
| **Acid soil** | **Iron and aluminium** phosphate |
| **Alkaline or calcareous soil** | **Calcium** phosphate |

- Phosphorus is most available at pH **6.5 to 7.5**.
- Only **15 to 20%** of applied phosphorus is used by the first crop.
- It hardly moves in soil, so **place it near the root** in one basal dose.
- **Rock phosphate** suits **acid** soils and long-duration crops.

| P fertiliser | Soluble in |
|---|---|
| **SSP, TSP, DAP** | **Water** |
| Dicalcium phosphate, basic slag | **Citrate** |
| **Rock phosphate, bone meal** | Strong acid only |

### Potassium

| Form in soil | Share |
|---|---|
| **Mineral (unavailable)** | 90 to 98% |
| **Fixed (slowly available)** | 1 to 10% |
| **Exchangeable and solution (available)** | 1 to 2% |

- **Luxury consumption** means a plant takes more potassium than it needs.
- **Illite** and vermiculite fix potassium.
- Potassium gives **disease resistance**, strong stems and good quality.
- India imports all its potash.

[[fig]]

### One-liners: P and K

- Acid soil fixes phosphorus as **iron and aluminium** phosphate.
- Luxury consumption is linked with **potassium**.
- Rock phosphate is best for **acid soil**.
- Phosphorus is given as a **basal** dose.
"""

PROBLEM_SOILS = r"""
### Saline, sodic and acid soils

| Point | **Saline** | **Sodic (alkali)** | **Saline-sodic** |
|---|---|---|---|
| EC (dS/m) | **Above 4** | Below 4 | Above 4 |
| ESP (%) | Below 15 | **Above 15** | Above 15 |
| pH | Below 8.5 | **Above 8.5** | Below or near 8.5 |
| Old name | White alkali, solonchak | Black alkali, solonetz | |
| Structure | Good | Poor, dispersed | |
| Cure | **Leaching** with good water, drainage | **Gypsum**, then leaching | Gypsum, then leaching |

$$SAR = \frac{Na^+}{\sqrt{\dfrac{Ca^{2+} + Mg^{2+}}{2}}} \qquad ESP = \frac{\text{exchangeable Na}}{CEC} \times 100$$

- Gypsum need is found by **Schoonover's** method. **Pyrite** and sulphur are used where the soil has lime.
- **Lime** cures acid soils. Lime need is found by the **Shoemaker (SMP) buffer** method.
- Acid soils cover about **49 million ha** of India; salt-affected soils cover about **6.73 million ha**.

| Crop tolerance | Crops |
|---|---|
| **Tolerant of salt** | **Barley, sugar beet, cotton**, date palm |
| Semi-tolerant | Wheat, rice, mustard |
| **Sensitive** | **Pulses**, bean, onion, carrot |

- First crop on reclaimed sodic soil: **rice**. **Dhaincha** is the best green manure there.
- **Acid sulphate soils** form from pyrite. They are found in Kerala and the Sundarbans.
- Central Soil Salinity Research Institute (CSSRI): **Karnal**.

**Exam trap:** Saline soil needs only **leaching**. Sodic soil needs **gypsum** first; leaching alone makes it worse.
"""

GHG_SOIL = r"""
### Soil and greenhouse gases

| Gas | Microbe and condition | Raised by | Cut by |
|---|---|---|---|
| **Methane** | **Methanogens**, no oxygen, Eh below **-150 mV** | Flooding, fresh straw | **Alternate wetting and drying**, direct-seeded rice, sulphate fertiliser |
| **Nitrous oxide** | Nitrification and **denitrification** | High nitrogen, wet-dry cycles (60 to 80% water-filled pores) | Split doses, neem-coated urea, inhibitors |
| **Carbon dioxide** | Respiration of microbes and roots | Ploughing, residue burning | Zero tillage, residue return |

- **Methanotrophs** are bacteria that **use up** methane in the oxidised layer.
- About **90%** of methane leaves a rice field through the **plant's air spaces (aerenchyma)**.
- Soil holds more carbon than the air and plants together.

| Soil factor | Effect |
|---|---|
| Temperature | Higher temperature gives more gas |
| pH | Methane is highest near **neutral** pH |
| Texture | Heavy clay traps methane |
| Organic matter | Food for the microbes |

### One-liners: greenhouse gases from soil

- Methane forms **without oxygen**.
- Methanogens **make** methane; methanotrophs **eat** it.
- Alternate wetting and drying cuts methane but may raise **nitrous oxide**.
- Methane leaves through the **rice plant**.
"""

WATERSHED = r"""
### Watershed

A **watershed (जलसंभर)** is an area from which all rain water drains to one common outlet.

| Unit | Area (ha) |
|---|---|
| **Mini-watershed** | 1 to 100 |
| **Micro-watershed** | 100 to 1,000 |
| **Milli-watershed** | 1,000 to 10,000 |
| Sub-watershed | 10,000 to 50,000 |
| Watershed | 50,000 to 2,00,000 |

- The aim is to work from **ridge to valley**: treat the top first.
- Parts: land treatment, water harvesting, crop plan, trees and people's groups.

| Structure | Use |
|---|---|
| **Contour bund** | Slopes up to **6%**, rain **below 600 to 800 mm**, light soil |
| **Graded bund** | Slopes of 2 to 10% (often up to 8%), rain **above 700 to 800 mm**, clay soil |
| **Bench terrace** | Slopes of **16 to 33%** |
| **Check dam, gabion** | Slows water in gullies |
| **Percolation tank** | Recharges groundwater |
| **Grassed waterway** | Safe outlet |

| Programme | Year |
|---|---|
| Drought Prone Areas Programme (DPAP) | 1973-74 |
| Desert Development Programme (DDP) | 1977-78 |
| **NWDPRA** (National Watershed Development Project for Rainfed Areas) | 1990-91 |
| Integrated Watershed Management Programme | 2009-10 |
| Watershed part of **PMKSY** | 2015-16 |

- Famous village models: **Sukhomajri** (Haryana), **Ralegan Siddhi** and **Hiware Bazar** (Maharashtra).

### One-liners: watershed

- Watershed work goes from **ridge to valley**.
- Bench terraces are for slopes of **16 to 33%**.
- Ralegan Siddhi is linked with **Anna Hazare**.
- Indian Institute of Soil and Water Conservation: **Dehradun**.
"""

EROSION = r"""
### Soil erosion

**Soil erosion (मृदा अपरदन)** is the wearing away of topsoil by water or wind.

| Stage of water erosion | Point |
|---|---|
| **Splash (raindrop)** | First stage; a drop breaks the soil |
| **Sheet** | Thin even layer is lost; hard to notice, **most harmful to fields** |
| **Rill** | Small channels; ordinary ploughing removes them |
| **Gully** | Large channels; ploughing cannot remove them |
| **Ravine** | Network of deep gullies, as in the **Chambal** |

| Wind erosion | Particle size | Share |
|---|---|---|
| **Saltation** | 0.1 to 0.5 mm, jumps | **50 to 70%** |
| **Suspension** | Below 0.1 mm, carried in air | 30 to 40% |
| **Surface creep** | 0.5 to 1.0 mm, rolls | 5 to 25% |

$$A = R \times K \times LS \times C \times P$$

- This is the **Universal Soil Loss Equation (USLE)** of **Wischmeier and Smith**. R is rain, K is soil erodibility, LS is slope length and steepness, C is crop cover and P is conservation practice.
- India loses about **16.35 t of soil per ha per year**.
- Permissible soil loss is about **4.5 to 11.2 t/ha/year**.

### Control

| Agronomic | Mechanical |
|---|---|
| **Contour farming**: plough across the slope | Contour bund, graded bund |
| **Strip cropping**: erosion-permitting and resisting crops in strips | Bench terrace |
| **Cover crops**: cowpea, groundnut | Check dam, gully plug |
| **Mulching** | Contour trench |
| **Shelterbelts** against wind | Sand-dune fixing |

- Close-growing legumes and grasses **resist** erosion. Maize, cotton and tobacco **permit** it.

### One-liners: erosion

- First stage of water erosion: **splash**.
- Most of the soil blown by wind moves by **saltation**.
- USLE was given by **Wischmeier and Smith**.
- Chambal valley is known for **ravines**.
- Universal agronomic control: **contour farming**.
"""

WATER_USE = r"""
### Water-use terms

| Term | Meaning |
|---|---|
| **Evapotranspiration (ET)** | Evaporation from soil plus transpiration from plants |
| **Consumptive use (Cu)** | ET plus the small amount of water kept in the plant |
| **Potential ET** | ET from a short green crop that never lacks water |
| **Transpiration ratio** | Water transpired per unit of dry matter made |
| **Irrigation requirement** | Water requirement minus effective rain and stored soil water |

$$ET_c = K_c \times ET_0$$

$$\text{Water-use efficiency} = \frac{\text{yield (kg/ha)}}{\text{water used (ha-mm or ha-cm)}}$$

**Worked example (Water-use efficiency):** Wheat gives 4,500 kg/ha with 450 mm of water used in ET.

$$\frac{4500}{450} = 10 \text{ kg per ha-mm}$$

| Efficiency | Formula |
|---|---|
| **Conveyance (Ec)** | Water reaching the field ÷ water let out of the canal × 100 |
| **Application (Ea)** | Water stored in the root zone ÷ water reaching the field × 100 |
| **Storage (Es)** | Water stored ÷ water needed in the root zone × 100 |
| **Distribution (Ed)** | (1 − y/d) × 100; y is mean deviation, d is mean depth |
| **Crop WUE** | Yield ÷ evapotranspiration |
| **Field WUE** | Yield ÷ all water applied |

### Water needs of crops

| Crop | Duration (days) | Water requirement (mm) | Irrigations |
|---|---|---|---|
| **Rice** | 135 | **1,250** | 18 |
| **Sugarcane** | 365 | **2,000** | 24 |
| **Cotton** | 165 | 550 | 11 |
| **Groundnut** | 105 | 550 | 10 |
| **Maize** | 110 | 500 | 8 |
| **Sorghum** | 100 | 350 | 6 |
| **Finger millet** | 100 | 350 | 6 |
| **Pulses** | 65 | 350 | 4 |

- These are Tamil Nadu figures. Wheat in north India needs about 450 to 650 mm.
- **C₄** crops such as maize and pearl millet use water better than **C₃** crops such as rice and wheat.
- To make 1 kg of rice grain, a flooded field takes about **3,000 to 5,000 litres** of water.

### Raising water-use efficiency

| Way | Example |
|---|---|
| Better method | Drip, sprinkler, furrow |
| Right time | Irrigate at critical stages |
| Less loss | Lined channels, laser levelling, mulch |
| Crop choice | Millets and pulses in dry areas |
| Good nutrition | Fertiliser raises yield without much more water |

### One-liners: water use

- Evapotranspiration is **evaporation plus transpiration**.
- Sugarcane has the **highest** seasonal water need.
- One ha-cm of water is **1,00,000 litres**.
- WUE unit: **kg per ha-mm**.
- Crop coefficient links **ETc** with **ET₀**.
"""

SCHEDULING = r"""
### When to irrigate

[[fig]]

| Crop | Critical stage for water |
|---|---|
| **Wheat** | **Crown root initiation (CRI), 21 days after sowing** |
| **Rice** | Panicle initiation, booting, **flowering** |
| **Maize** | **Tasselling and silking** |
| **Sorghum** | Booting, flowering |
| **Groundnut** | **Pegging**, pod filling |
| **Soybean** | Flowering, pod filling |
| **Gram** | Branching, pod filling |
| **Mustard** | Pre-flowering, pod filling |
| **Cotton** | Flowering, boll formation |
| **Sugarcane** | **Formative (tillering)** stage |
| **Potato** | Stolon formation, tuber growth |
| **Sunflower** | Bud, flowering, seed filling |

- Wheat with only one irrigation should get it at **CRI**. With six, give them at CRI, tillering, late jointing, flowering, milk and dough stages.

### Tools and approaches

| Approach | How |
|---|---|
| **Soil moisture depletion** | Irrigate when about 50% of available water is used |
| **IW/CPE ratio** | Irrigation depth ÷ cumulative pan evaporation |
| **Tensiometer** | Soil water tension; works only up to about **0.8 bar** |
| **Gypsum block** | Electrical resistance; good in drier soil |
| **Neutron probe** | Slow neutrons counted; quick and accurate |
| **TDR** | Electrical pulse in soil |
| **Plant signs** | Leaf rolling, colour, canopy temperature |
| **Leaf water potential** | **Pressure bomb** |

**Worked example (IW/CPE):** Irrigation depth is 60 mm and the best ratio for wheat is 0.75. When should you irrigate?

$$CPE = \frac{60}{0.75} = 80 \text{ mm}$$

- Irrigate each time the pan has lost 80 mm of water.

### One-liners: irrigation scheduling

- Most critical stage of wheat: **CRI at 21 days**.
- Most critical stage of maize: **tasselling and silking**.
- Tensiometer works up to **0.8 bar**, so it suits sandy soil and vegetables.
- IW/CPE is a **climate-based** approach.
"""

RUNOFF = r"""
### Surface irrigation methods

| Method | Point |
|---|---|
| **Flood** | Cheap, most waste; rice, pasture |
| **Check basin** | **Most common in India** |
| **Border strip** | Long strips with a gentle slope |
| **Furrow** | Only **1/5 to 1/2** of the surface gets wet |
| **Alternate furrow** | Saves about **25 to 35%** water; cotton, maize |
| **Ring basin** | Water around the tree only |
| **Surge** | Water in on-off pulses in long furrows |
| **Corrugation** | Small shallow furrows on rolling land |

### Cutting run-off and seepage

[[fig]]

| Loss | How to cut |
|---|---|
| **Seepage**, 20 to 40% in unlined channels | Brick, concrete or plastic lining; underground pipe |
| **Run-off at the tail** | Cut the stream back when water reaches three-fourths of the length; recycle tail water |
| **Deep percolation** | Shorter runs, bigger stream, puddling in rice |
| **Evaporation** | Mulch, night irrigation, drip |
| **Uneven wetting** | **Laser land levelling** |

### One-liners: surface irrigation

- Most common surface method in India: **check basin**.
- **Furrow** method suits row crops.
- Lining a channel cuts **seepage**.
- Laser levelling makes water spread **evenly**.
"""

HARVESTING = r"""
### Rainwater harvesting

**Rainwater harvesting (वर्षा जल संचयन)** collects rain where it falls or from a catchment and stores it for later use.

| Type | Example |
|---|---|
| **In situ** (in the field) | Contour bund, ridge and furrow, **broad bed and furrow**, compartmental bund |
| **Ex situ** (stored elsewhere) | **Farm pond**, check dam, percolation tank, roof tank |

| Local system | State |
|---|---|
| **Tanka, kund, khadin, johad** | **Rajasthan** |
| **Baoli, stepwell (vav)** | Rajasthan, Delhi, Gujarat |
| **Ahar-pyne** | **Bihar** |
| **Zing** | **Ladakh** |
| **Kul (kuhl)** | Himachal Pradesh, Spiti |
| **Zabo** | **Nagaland** |
| **Bamboo drip** | **Meghalaya** |
| **Eri (tank)** | **Tamil Nadu** |
| **Surangam** | Kerala, Karnataka |
| **Phad** | Maharashtra |

$$\text{Water collected (litres)} = \text{roof area (m}^2) \times \text{rainfall (mm)} \times \text{run-off coefficient}$$

**Worked example (Roof water):** A roof of 100 m² gets 800 mm of rain. The run-off coefficient is 0.8.

$$100 \times 800 \times 0.8 = 64000 \text{ litres}$$

- **Life-saving (supplemental) irrigation** of about 5 cm from a farm pond at a critical stage saves a dryland crop.
- Farm ponds are lined with 500 micron plastic film to stop seepage.

### One-liners: rainwater harvesting

- Khadin and tanka belong to **Rajasthan**; ahar-pyne to **Bihar**; zabo to **Nagaland**.
- Bamboo drip irrigation is from **Meghalaya**.
- One mm of rain on one m² gives **1 litre**.
- Broad bed and furrow is **in situ** harvesting.
"""

MICRO_IRRIGATION = r"""
### Exam facts: drip and sprinkler

| Point | Drip | Sprinkler |
|---|---|---|
| Developed by | **Simcha Blass**, **Israel** | USA |
| Efficiency | About **90%** | About **70 to 80%** |
| Pressure | Low, about 1 to 1.5 kg/cm² | 2 to 4 kg/cm² |
| Wets | Root zone only | Whole surface |
| Best for | Fruit, vegetables, sugarcane, cotton | Wheat, gram, groundnut, tea, undulating and sandy land |
| Not for | Close crops | **Rice, jute**; windy places |
| Main trouble | **Clogging** of emitters | Wind drift |

- Parts of a drip set in order: pump, filter, fertiliser tank, main, sub-main, **lateral, emitter (dripper)**.
- Clogging by salts is cleaned with **acid**; by algae with **chlorine**.
- **Fertigation** gives fertiliser with the water. Use fully soluble grades such as 19:19:19. It saves about 25% fertiliser or more.
- A centrifugal pump works for a suction lift of up to about **6 m**.
"""

DRAINAGE = r"""
### Waterlogging and drainage

A field is **waterlogged (जलभराव)** when the root zone is full of water and short of oxygen.

| Effect | Detail |
|---|---|
| Air | Oxygen falls; roots stop respiring |
| Nitrogen | **Denitrification**; leaves turn yellow |
| Toxic ions | Fe²⁺, Mn²⁺ and H₂S increase |
| Hormone | **Ethylene** builds up and leaves droop |
| Salt | Salts rise to the surface |

| Drainage | Type | Point |
|---|---|---|
| **Surface** | Open ditches, bedding, field drains | Cheap; takes some land |
| **Subsurface** | **Tile drains, perforated pipes, mole drains** | No land lost; costly |
| **Vertical** | Tube wells | Lowers the water table |
| **Bio-drainage** | *Eucalyptus*, poplar | Trees pump water out |

[[fig]]

- **Drainage coefficient** is the depth of water to be removed in **24 hours**.
- **Hooghoudt's equation** gives the spacing of drains.
- **Mole drains** suit **clay** soil.

| Crop | Stand against waterlogging |
|---|---|
| **Tolerant** | **Rice, jute** (*capsularis*), sugarcane, dhaincha |
| **Sensitive** | **Maize, cotton, tobacco**, pulses, sesame |

### One-liners: drainage

- Mole drainage suits **clay** soil.
- Tree for bio-drainage: **Eucalyptus**.
- Drainage coefficient is for **24 hours**.
- Maize and pulses **cannot** stand waterlogging.
"""

WATER_QUALITY = r"""
### Quality of irrigation water

| Test | Tells |
|---|---|
| **EC** (dS/m) | **Total salt** |
| **SAR** | **Sodium** danger to soil structure |
| **RSC** (me/L) | Carbonate left after Ca and Mg |
| **Boron, chloride, nitrate** | Direct harm to the plant |
| **TDS** (mg/L) | EC × **640** |

| Class (USDA) | EC (dS/m) | Class | SAR |
|---|---|---|---|
| **C1** low | Below 0.25 | **S1** low | Below 10 |
| **C2** medium | 0.25 to 0.75 | **S2** medium | 10 to 18 |
| **C3** high | 0.75 to 2.25 | **S3** high | 18 to 26 |
| **C4** very high | Above 2.25 | **S4** very high | Above 26 |

$$RSC = (CO_3^{2-} + HCO_3^{-}) - (Ca^{2+} + Mg^{2+})$$

| RSC (me/L) | Water |
|---|---|
| Below **1.25** | Safe |
| 1.25 to 2.5 | Marginal |
| Above **2.5** | Not suitable |

**Worked example (RSC):** Water has CO₃ 1.0, HCO₃ 5.0, Ca 2.0 and Mg 1.5 me/L.

$$(1.0 + 5.0) - (2.0 + 1.5) = 2.5 \text{ me/L}$$

- **Eaton** gave RSC in **1950**. Water with high RSC is treated with **gypsum**.
- Boron above **2 mg/L** harms most crops; sensitive crops such as citrus suffer above about 0.5 to 1 mg/L.

### Using poor water

- Grow salt-tolerant crops: **barley, cotton, sugar beet, mustard**.
- Mix it with canal water or use the two in turn.
- Give extra water to wash salts down. This is the **leaching requirement**.
- Use drip irrigation and plant on the **side of the ridge**, since salts collect on top.

$$LR = \frac{EC_{iw}}{EC_{dw}} \times 100$$

### Factory effluent and sewage

| Effluent | Problem |
|---|---|
| **Distillery spent wash** | Very high **BOD**, potassium, dark colour; dilute before use |
| **Paper mill** | Sodium and lignin |
| **Tannery** | **Chromium**, salt |
| **Dairy, sugar mill** | High BOD |
| **Sewage** | N and P, but **heavy metals** (Cd, Pb) and germs |

- Do not grow leafy vegetables with raw sewage.

### One-liners: water quality

- SAR shows the **sodium** hazard; EC shows the **salt** hazard.
- RSC above **2.5** me/L is unfit.
- Gypsum corrects water with **high RSC**.
- Tannery waste has **chromium**.
- C1-S1 is the **best** class of water.
"""

PROJECTS = r"""
### Types of irrigation projects

| Class | Culturable command area |
|---|---|
| **Major** | More than **10,000 ha** |
| **Medium** | **2,000 to 10,000 ha** |
| **Minor** | Up to **2,000 ha** |

- **Tube wells and wells** water the largest share of India's irrigated area, over 60%. **Canals** come next.
- **Gross command area** is all land a canal could reach. **Culturable command area** is the part fit for crops.

### Main projects

| Project | River | State |
|---|---|---|
| **Bhakra Nangal** | **Satluj** | Himachal Pradesh, Punjab |
| **Hirakud** | **Mahanadi** | Odisha; longest earthen dam in India |
| **Nagarjuna Sagar** | **Krishna** | Telangana, Andhra Pradesh |
| **Sardar Sarovar** | **Narmada** | Gujarat |
| **Indira Gandhi Canal** | Satluj and Beas (Harike) | **Rajasthan**; longest canal in India |
| **Tehri** | **Bhagirathi** | Uttarakhand; **highest** dam in India |
| **Damodar Valley** | Damodar | Jharkhand, West Bengal; the **first** multipurpose project of free India |
| **Tungabhadra** | Tungabhadra | Karnataka |
| **Rihand** | Rihand | Uttar Pradesh |
| **Gandhi Sagar, Rana Pratap Sagar** | **Chambal** | MP, Rajasthan |
| **Mettur** | **Kaveri** | Tamil Nadu |
| **Kosi** | Kosi | Bihar |
| **Ukai, Kakrapar** | Tapi | Gujarat |
| **Polavaram** | Godavari | Andhra Pradesh |

[[fig]]

### Schemes

| Scheme | Year | Point |
|---|---|---|
| **Command Area Development Programme** | 1974-75 | Uses the water already created |
| **Accelerated Irrigation Benefits Programme** | 1996-97 | Finishes delayed projects |
| **PMKSY** | **2015** | "**Har Khet Ko Pani**", "**More Crop Per Drop**" |
| **Atal Bhujal Yojana** | 2019-20 | Groundwater management |

### One-liners: irrigation projects

- Highest dam: **Tehri**, on the Bhagirathi.
- Longest canal: **Indira Gandhi Canal**.
- Hirakud is on the **Mahanadi**; Nagarjuna Sagar on the **Krishna**.
- A major project covers more than **10,000 ha**.
- PMKSY began in **2015**.
- Main source of irrigation in India: **wells and tube wells**.
"""

AFO_REPLACE = {
    "P04.T01.S04": SOIL_TEST,
    "U05.T01.S02": SOIL_FORMATION,
    "U05.T01.S03": SOILS_INDIA,
    "U05.T01.S04": ORGANIC_MATTER,
    "U05.T02.S01": NUTRIENTS,
    "U05.T02.S02": SOIL_TEST,
    "U05.T02.S03": INM,
    "U05.T02.S04": N_LOSSES,
    "U05.T02.S05": RICE_N,
    "U05.T02.S06": N_FIXATION,
    "U05.T02.S07": P_AND_K,
    "U05.T03.S02": GHG_SOIL,
    "U05.T03.S03": WATERSHED,
    "U05.T03.S04": EROSION,
    "U06.T01.S01": WATER_USE,
    "U06.T01.S02": SCHEDULING,
    "U06.T01.S03": RUNOFF,
    "U06.T01.S04": HARVESTING,
    "U06.T02.S02": DRAINAGE,
    "U06.T02.S03": WATER_QUALITY,
    "U06.T02.S04": PROJECTS,
}
AFO_APPEND = {
    "U05.T01.S01": SOIL_PROPERTIES,
    "U05.T03.S01": PROBLEM_SOILS,
    "U06.T02.S01": MICRO_IRRIGATION,
}
