"""More book material for the short lessons of U05, U06 and U13.

Each entry goes in before the lesson's one-liners; text after "%%" joins the one-liners.
"""

AFO_MORE = {
("U05.T01.S03",): r"""
### The main soil groups in detail

| Soil | Formed by | Where | Rich in | Poor in | Crops |
|---|---|---|---|---|---|
| **Alluvial (जलोढ़)** | Silt laid by rivers | Punjab, Haryana, UP, Bihar, West Bengal, Assam, deltas | **Potash**, lime | **N, P**, humus | Wheat, rice, sugarcane, jute |
| **Black (काली)** | Weathering of **basalt (Deccan trap)** | Maharashtra, MP, Gujarat, Karnataka, Telangana | **Ca, Mg, K, lime** | N, P, organic matter | **Cotton**, sorghum, gram |
| **Red (लाल)** | Old granite and gneiss | Tamil Nadu, Karnataka, Andhra Pradesh, Chhattisgarh, Odisha | Iron | N, P, lime, humus | Groundnut, millets, tobacco |
| **Laterite (लैटेराइट)** | Strong leaching, wet and dry seasons in turn | Kerala, Karnataka, Goa, Odisha, Meghalaya | **Fe, Al** | N, P, K, Ca | Tea, coffee, cashew, rubber |
| **Desert (मरुस्थलीय)** | Wind | West Rajasthan, south Haryana | Salts, phosphate | N, humus | Bajra, guar, moth |
| **Forest, hill** | Leaf litter on slopes | Himalaya, Ghats | Humus | P, K, lime | Apple, tea, spices |
| **Saline and sodic** | Salts rise in dry land | UP, Punjab, Haryana, Gujarat | Sodium, salts | N, Ca | Rice, barley after reclamation |
| **Peaty, marshy** | Plant matter in standing water | Kerala (**kari** soil) | Organic matter | P, K | Rice |

- Black soil **cracks in summer and swells when wet**, so it "ploughs itself". Local names are **regur** and black cotton soil.
- Colour of black soil comes from **titaniferous magnetite** and clay-humus.
- The word laterite is from Latin *later*, **brick**. **F. Buchanan (1807)** named it in Kerala.
- Red soil looks **yellow when the iron oxide is hydrated**.

### Alluvial names

| Name | Meaning |
|---|---|
| **Khadar** | New alluvium near the river; more fertile |
| **Bhangar** | Old alluvium on higher land; has **kankar** (lime nodules) |
| **Bhabar** | Gravel belt at the foot of the Shivaliks |
| **Tarai** | Wet belt south of the bhabar |
| **Diara** | Flooded land between river banks |

### Main orders found in India

| Order | Share of land (approx.) | Indian soil |
|---|---|---|
| **Inceptisol** | About **40%**, the largest | Alluvial, some red |
| **Entisol** | About 28% | Young alluvial, desert |
| **Alfisol** | About 13% | Red soils |
| **Vertisol** | About 8 to 9% | Black soils |
| **Aridisol** | About 4% | Desert |
| **Ultisol** | About 2.5% | Laterite, north-east hills |
| **Mollisol** | About 0.5% | Tarai |

- **Oxisol** is hardly seen in India.

### Care for each soil

| Soil | Main trouble | What to do |
|---|---|---|
| Black | Sticky when wet, hard when dry, poor drainage | **Broad bed and furrow**, plough at the right moisture |
| Red | Thin, crusts, low humus | Manure, tank silt, bunding |
| Laterite | Acid, fixes P | **Lime**, rock phosphate |
| Desert | Wind erosion, low water | Shelterbelts, drip |
| Peaty | Acid, wet | Drainage, lime |

[[fig]]
%%
- Colour of black soil: **titaniferous magnetite**.
- Largest soil order of India: **Inceptisol**.
- **Kankar** is found in **bhangar**.
- Laterite was named by **Buchanan**.
""",

("U05.T03.S02",): r"""
### The three gases

| Gas | From soil by | GWP over 100 years | Life in air (years) |
|---|---|---|---|
| **CO₂** | Roots and microbes breathing | **1** | Centuries |
| **CH₄** | *Methanogens* in flooded soil | **27 to 28** | About **12** |
| **N₂O** | Nitrification and denitrification | **273** (older: 265 to 298) | About **110 to 120** |

- Soil respiration rises about **two times for every 10 °C** (Q₁₀ of about 2).

### Water in soil and gas

| Water-filled pore space | Main gas |
|---|---|
| Below 60% | CO₂; N₂O from **nitrification** |
| **60 to 80%** | **N₂O**, highest |
| Above 80% | N₂ from complete denitrification |
| Flooded for weeks | **CH₄** (redox below **−150 to −200 mV**) |

### How methane leaves a rice field

| Path | Share |
|---|---|
| **Through the rice plant (aerenchyma)** | **About 90%** |
| Bubbles (**ebullition**) | 8 to 9% |
| Diffusion through water | 1 to 2% |

- Methane from Indian rice is about **2.5 to 4 Tg a year**. It is low because most rice soils here are low in organic carbon and are not flooded all the time.

### Ways to cut the gas

| Practice | Works on |
|---|---|
| **Alternate wetting and drying**, mid-season drainage | CH₄ down by about **30 to 50%** |
| **Direct-seeded rice**, SRI | CH₄ |
| **Neem-coated urea, DCD** | N₂O |
| Split and deep N | N₂O, NH₃ |
| **Biochar**, zero tillage, cover crops | Store carbon |
| Composted manure in place of fresh straw | CH₄ |
| No burning of straw | CO₂, CH₄, N₂O, black carbon |

### Working out an emission

$$\text{Emission} = \text{activity data} \times \text{emission factor}$$

- IPCC default: **1%** of applied nitrogen goes out as N₂O-N.
- N₂O-N × **44/28** = N₂O.

**Worked example (N₂O):** 1,000 kg N at 1% gives 10 kg N₂O-N. As gas this is 10 × 44/28 = **15.7 kg N₂O**. At a GWP of 273 it equals about **4,290 kg CO₂**.
%%
- N₂O has the highest warming power of the three soil gases.
- Methane needs a redox potential below about **−150 mV**.
- N₂O-N is changed to N₂O by **44/28**.
""",

("U06.T01.S01",): r"""
### Soil water constants

| Constant | Tension | Meaning |
|---|---|---|
| **Saturation** | 0 bar | All pores full |
| **Field capacity** | **1/3 bar** (0.1 bar in sand) | After free water has drained, 1 to 3 days |
| **Permanent wilting point** | **15 bar** | Plant wilts and does not recover |
| **Hygroscopic coefficient** | **31 bar** | Water held as a thin film |
| Air dry | About 1,000 bar | |

$$\text{Available water} = \text{Field capacity} - \text{Permanent wilting point}$$

$$TAW = (\theta_{FC} - \theta_{PWP}) \times \text{root depth}$$

- **Readily available water** is the part used before stress begins, about half of the total for many crops.

**Worked example (soil water):** field capacity 0.30, wilting point 0.16, root depth 500 mm. Total available water = 0.14 × 500 = **70 mm**. If half may be used, irrigate with **35 mm**, which is **350 m³/ha**.

### Efficiency formulas

$$\text{Gross irrigation} = \frac{\text{Net irrigation}}{\text{Application efficiency}}$$

**Worked example (gross depth):** net 50 mm and efficiency 75%. Gross = 50 ÷ 0.75 = **66.7 mm**.

**Worked example (water productivity):** 5,000 kg/ha from 400 mm of evapotranspiration. Water = 4,000 m³. Productivity = **1.25 kg/m³**, or 12.5 kg/ha-mm.

| Method | Application efficiency (%) |
|---|---|
| **Drip** | **90 to 95** |
| **Sprinkler** | 70 to 80 |
| Border, furrow | 60 to 70 |
| Flood | 30 to 50 |

### Yield loss from water stress

$$1 - \frac{Y_a}{Y_m} = K_y\left(1 - \frac{ET_a}{ET_m}\right)$$

- For maize $K_y$ is **1.25**. If the crop gets only 80% of its water, loss = 1.25 × 0.20 = **25%**.

| Water-use efficiency | Crop |
|---|---|
| High (C₄) | **Finger millet, pearl millet, sorghum, maize** |
| Middle | Wheat, groundnut |
| Low (C₃) | **Rice** |
%%
- Field capacity is **1/3 bar**; wilting point is **15 bar**.
- 1 mm of water on 1 ha is **10 m³**.
- Highest application efficiency: **drip, 90 to 95%**.
- WUE of rice is the **lowest** among cereals.
""",

("U06.T01.S02",): r"""
**Irrigation scheduling (सिंचाई समय-निर्धारण)** answers two questions: **when** to irrigate and **how much** water to give.

### Three kinds of approach

| Based on | Methods |
|---|---|
| **Soil** | Feel, gravimetric (oven at **105 °C for 24 hours**), tensiometer, gypsum block, neutron probe |
| **Plant** | Leaf rolling, leaf water potential, canopy temperature, indicator plant (**sunflower**), critical stages |
| **Climate** | Pan evaporation, **IW/CPE**, Penman-Monteith ET₀ |

| Tool | Range and use |
|---|---|
| **Tensiometer** | **0 to 0.85 bar**; sandy soil |
| **Gypsum block (Bouyoucos)** | 1 to 15 bar; clay soil |
| **Neutron probe** | All range; costly, radioactive |
| **Pressure plate (Richards)** | Field capacity and wilting point in the laboratory |
| **Pressure bomb (Scholander)** | Leaf water potential |
| **Infrared thermometer** | Canopy temperature |
| **USWB class A pan** | Diameter **120.7 cm**, depth 25 cm; pan factor about **0.7** |

### IW/CPE ratio

$$\frac{IW}{CPE} = \frac{\text{Depth of irrigation (mm)}}{\text{Cumulative pan evaporation (mm)}}$$

| Crop | IW/CPE ratio |
|---|---|
| **Wheat** | **0.75 to 0.90** |
| Sugarcane | 0.75 to 1.0 |
| Maize | 0.75 to 1.0 |
| Groundnut | 0.60 to 0.75 |
| Gram, mustard | 0.40 to 0.60 |

- The idea was given by **Parihar and co-workers (1974)** of Punjab.

**Worked example (IW/CPE):** depth 50 mm, ratio 0.50. CPE = 50 ÷ 0.50 = **100 mm**. If the pan loses 5 mm a day, irrigate every **20 days**.

### When water is short, wheat

| Irrigations you can give | Stages |
|---|---|
| **1** | **CRI (21 days)** |
| 2 | CRI, late jointing or boot |
| 3 | CRI, boot, milk |
| 4 | CRI, tillering, boot, milk |
| **6** | CRI (21), tillering (40 to 45), jointing (60 to 65), flowering (80 to 85), milk (100 to 105), dough (115 to 120 days) |

**Worked example (number of irrigations):** a crop needs 718 mm and each irrigation gives 40 mm net. Number = 718 ÷ 40 = **18**. If the crop stands 143 days, the gap is 143 ÷ 18 = about **8 days**.
%%
- IW/CPE for wheat is about **0.75 to 0.90**.
- Oven-drying of soil is at **105 °C for 24 hours**.
- Pan factor of the class A pan is about **0.7**.
- Indicator plant for water stress: **sunflower**.
""",

("U06.T02.S03",): r"""
### What to test in water

$$SAR = \frac{Na^+}{\sqrt{\dfrac{Ca^{2+} + Mg^{2+}}{2}}}$$

$$RSC = (CO_3^{2-} + HCO_3^-) - (Ca^{2+} + Mg^{2+})$$

**Worked example (SAR):** Na 10, Ca 4, Mg 2 me/L. SAR = 10 ÷ √(6/2) = 10 ÷ 1.732 = **5.77**.

**Worked example (RSC):** HCO₃ 6.0, CO₃ 0.5, Ca 3.0, Mg 1.0. RSC = 6.5 − 4.0 = **2.5 me/L**, the upper limit.

### FAO limits for salt

| EC of water (dS/m) | Restriction |
|---|---|
| **Below 0.7** | None |
| 0.7 to 3.0 | Slight to moderate |
| **Above 3.0** | Severe |

| Sodium class | SAR |
|---|---|
| **S1** low | Below 10 |
| S2 medium | 10 to 18 |
| S3 high | 18 to 26 |
| **S4** very high | Above 26 |

### Crops and salty water

| Crop | Limit of soil EC (dS/m) before yield falls |
|---|---|
| **Barley** | **8.0** |
| **Cotton** | 7.7 |
| Sugar beet | 7.0 |
| **Wheat** | 6.0 |
| Soybean | 5.0 |
| **Rice** | **3.0** |
| Maize, sugarcane | 1.7 |
| **Beans, carrot, onion, strawberry** | **1.0 to 1.2** |

$$LR = \frac{EC_w}{5EC_e - EC_w} \qquad \text{Total water} = \frac{ET}{1 - LR}$$

**Worked example (leaching):** EC of water 1.2, soil limit 2.5. LR = 1.2 ÷ (12.5 − 1.2) = **0.106**, about 10%. If ET is 800 mm, water needed = 800 ÷ 0.894 = about **895 mm**.

### Metals in effluent (FAO upper limit in water, mg/L)

| Metal | Limit | Metal | Limit |
|---|---|---|---|
| **Cadmium** | **0.01** | Copper | 0.20 |
| **Arsenic** | 0.10 | Nickel | 0.20 |
| **Chromium** | 0.10 | Zinc | 2.0 |
| Selenium | 0.02 | **Lead** | 5.0 |

### Effluent figures

- **BOD** is the oxygen microbes need to clean the water in **5 days at 20 °C** (India: **3 days at 27 °C**). **COD** is oxygen used by a chemical, and is always higher.
- Indian limit for putting effluent on land: BOD **100 mg/L**, suspended solids 200 mg/L, pH **5.5 to 9.0**.
- **Distillery spent wash** has very high BOD (about **40,000 to 50,000 mg/L**) and much potash. Use it only when diluted or before sowing.
- **Itai-itai** is from **cadmium**; **Minamata** from **mercury**; **blackfoot** from **arsenic**.
%%
- TDS (mg/L) = EC (dS/m) × **640**.
- Most salt-tolerant crop: **barley**; most sensitive: **beans**.
- Cadmium limit in irrigation water is **0.01 mg/L**.
- SAR above **26** is class **S4**.
""",

("U13.T01.S01",): r"""
### Who gave what

| Scientist | Work |
|---|---|
| **Arnon and Stout (1939)** | **Three rules of essentiality** |
| **Justus von Liebig (1840)** | **Law of the minimum**; father of agricultural chemistry |
| **Julius von Sachs, Knop (1860)** | Grew plants in **water culture** |
| **D. J. Nicholas** | The word **functional nutrient** |
| **Mitscherlich (1909)** | Law of diminishing increment |
| **Steenbjerg** | Yield curve with a C shape: the **Steenbjerg effect** |

### Rules of essentiality

1. The plant **cannot finish its life cycle** without the element.
2. **No other element** can take its place.
3. The element acts **directly** in the plant's life.

### The 17 essential elements

| Group | Elements |
|---|---|
| **From air and water** | C, H, O (about **94 to 95%** of dry matter) |
| **Primary** | N, P, K |
| **Secondary** | Ca, Mg, S |
| **Micronutrients** | Fe, Mn, Zn, Cu, B, Mo, Cl, **Ni** |

- **Nickel** was the last to be added (**1987**). It is part of **urease**. Older books count 16 elements without it.
- **Beneficial**: **Na** (sugar beet), **Si** (rice, sugarcane), **Co** (legumes), Se, Al, V.

| Element | First shown essential by | Year |
|---|---|---|
| Iron | E. Gris | 1843 |
| Manganese | J. S. McHargue | 1922 |
| Boron | K. Warington | 1923 |
| **Zinc** | A. L. Sommer and C. B. Lipman | 1926 |
| Copper | A. L. Sommer | 1931 |
| **Molybdenum** | D. I. Arnon and P. R. Stout | 1939 |
| Chlorine | T. C. Broyer and others | 1954 |
| **Nickel** | P. H. Brown and others | 1987 |

### Form taken in and job done

| Element | Form | Main job |
|---|---|---|
| **N** | **NO₃⁻, NH₄⁺** | Protein, chlorophyll, DNA |
| **P** | **H₂PO₄⁻, HPO₄²⁻** | **ATP**, DNA, phospholipid |
| **K** | **K⁺** | **Stomata**, enzyme action, moving sugar; is not part of any compound |
| **Ca** | Ca²⁺ | **Cell wall (calcium pectate)** |
| **Mg** | Mg²⁺ | **Centre of chlorophyll** |
| **S** | SO₄²⁻ | **Cysteine, cystine, methionine**; oil and smell of mustard, onion |
| **Fe** | Fe²⁺ | Cytochrome, ferredoxin; making chlorophyll |
| **Mn** | Mn²⁺ | **Splitting of water** (photosystem II) |
| **Zn** | Zn²⁺ | **Tryptophan and auxin**; carbonic anhydrase |
| **Cu** | Cu²⁺ | Plastocyanin, polyphenol oxidase |
| **B** | **H₃BO₃** | **Pollen tube**, moving sugar |
| **Mo** | MoO₄²⁻ | **Nitrate reductase, nitrogenase** |
| **Cl** | Cl⁻ | Splitting of water |
| **Ni** | Ni²⁺ | **Urease** |

### Levels in the plant

| Zone | Meaning |
|---|---|
| **Deficient** | Yield falls, signs seen |
| **Hidden hunger (गुप्त क्षुधा)** | Yield falls, **no signs** |
| **Critical level** | Yield is about **10% below** the highest |
| **Sufficient** | Best yield |
| **Luxury consumption** | More uptake, no more yield (**K**) |
| **Toxic** | Too much; yield falls |
%%
- Rules of essentiality: **Arnon and Stout, 1939**.
- Element of **urease**: **nickel**.
- **Potassium** is not part of any plant compound.
- Last element proved essential: **nickel (1987)**.
""",

("U13.T01.S02",): r"""
### How ions reach the root

- Law of diffusion: **Fick**. **Barber** named the three ways.

### Paths across the root

- The **Casparian strip** is made of **suberin**.

### Proteins that carry ions

| Protein | How it works | Kind |
|---|---|---|
| **Channel** | An open pore, very fast; K⁺ channel | Passive |
| **Carrier (uniport)** | Changes shape and takes one solute across | Passive (facilitated) |
| **Pump (H⁺-ATPase)** | Pushes H⁺ out, using ATP | **Primary active** |
| **Symport** | H⁺ and an ion go the **same** way: NO₃⁻, sucrose | **Secondary active** |
| **Antiport** | H⁺ and Na⁺ go **opposite** ways | Secondary active |

- The pump makes a **proton motive force**: outside is acid and the inside is negative.
- Uptake follows **Michaelis-Menten** kinetics. A low **Km** means high affinity.

### Ions that fight or help

| Pair | Effect |
|---|---|
| **K⁺ and Mg²⁺, Ca²⁺** | Antagonism |
| **P and Zn**; Fe and Mn; Cu and Mo | **Antagonism** |
| **N and K; Mg and P** | Synergism |
| Ca²⁺ on K⁺ uptake | Helps at low dose (**Viets effect**) |

- **Nitrate uptake raises root-zone pH; ammonium uptake lowers it.**
- Best stage for leaf spray is morning or evening. **Urea spray: 1 to 2%.** Zinc sulphate: **0.5% with 0.25% lime**.
%%
- Casparian strip is made of **suberin** and lies in the **endodermis**.
- Carrier concept: **Van den Honert**; cytochrome pump: **Lundegardh**.
- P and K reach the root by **diffusion**; nitrate by **mass flow**.
- P and Zn show **antagonism**.
""",

("U13.T01.S03",): r"""
### Theories in more detail

| Theory | By | Idea |
|---|---|---|
| **Transpiration pull and cohesion** | **Dixon and Joly (1894)** | Leaf loses water and pulls an unbroken column up |
| Root pressure | Hales (1727) | Root pushes water; about **1 to 2 bar**; seen as **guttation** |
| Pulsation theory | **J. C. Bose (1923)** | Living cells of the inner cortex pump water |
| Relay pump | Godlewski (1884) | Living xylem cells help |
| **Mass flow of sugar** | **Münch (1930)** | Sugar enters at the source, water follows, pressure pushes sap to the sink |
| Protoplasmic streaming | de Vries (1885) | Streaming carries sugar |

- **Aphid stylets** are used to collect pure phloem sap.
- Phloem sap has **10 to 25% sucrose** and a pH of **7.5 to 8.5**. Xylem sap is thin and acid, pH 5 to 6.
- Speed in phloem is about **0.5 to 1 m an hour**.
- **Sucrose** moves because it is **non-reducing**. **Raffinose and stachyose** move in cucurbits. **Sorbitol** moves in **apple**.

### Where hunger signs show first

| First on **old** leaves (mobile) | First on **young** leaves (immobile) |
|---|---|
| **N, P, K, Mg**, Mo | **Ca, B, S, Fe, Mn, Cu, Zn** (Zn in the middle) |

### Nitrate to amino acid

$$NO_3^- + 2H^+ + 2e^- \xrightarrow{\text{nitrate reductase}} NO_2^- + H_2O$$

$$NO_2^- + 8H^+ + 6e^- \xrightarrow{\text{nitrite reductase}} NH_4^+ + 2H_2O$$

$$\text{Glutamate} + NH_3 + ATP \xrightarrow{\text{GS}} \text{Glutamine} + ADP + P_i$$

$$\text{Glutamine} + \text{2-oxoglutarate} + 2H \xrightarrow{\text{GOGAT}} 2\ \text{Glutamate}$$

- In all, **8 electrons** change one nitrate to ammonium: 2 in the first step and 6 in the second.
- **GS has a high affinity** for ammonia, so it works at low levels. **GDH** works only when ammonia is high.
- Nitrate reductase is an **inducible** enzyme: nitrate and **light** switch it on.
- Too much nitrate in fodder (**above 0.2 to 0.3% nitrate-N**) poisons cattle.

### Sulphur and phosphorus

$$SO_4^{2-} + ATP \xrightarrow{\text{ATP sulphurylase}} APS + PP_i$$

$$APS \rightarrow SO_3^{2-} \rightarrow S^{2-} \rightarrow \textbf{cysteine}$$

| Nutrient | Must be reduced first? | First product |
|---|---|---|
| **Nitrate** | **Yes** | Glutamine, glutamate |
| **Sulphate** | **Yes**, after joining ATP | **Cysteine** |
| **Phosphate** | **No** | ATP, sugar phosphates |

- APS is **adenosine 5′-phosphosulphate**; PAPS has one more phosphate.
- N to S ratio in plant protein is about **15:1**.
%%
- Nitrate to ammonium needs **8 electrons**.
- Phosphate is **not** reduced in the plant.
- Sugar that moves in apple phloem is **sorbitol**.
- Pulsation theory: **J. C. Bose**.
- First stable product of sulphate use: **cysteine**.
""",
}
