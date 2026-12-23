"""More book material for the short lessons of U14 (physiology, biochemistry) and U15 (horticulture).

Each entry goes in before the lesson's one-liners; text after "%%" joins the one-liners.
"""

AFO_MORE = {
("U14.T00.S01",): r"""

### Respiration in short

| Step | Place | ATP made directly |
|---|---|---|
| **Glycolysis** | **Cytoplasm** | 2 net |
| **Krebs cycle** | **Mitochondrial matrix** | 2 |
| **Electron transport** | **Inner membrane (cristae)** | About 26 to 28 |

| Food | RQ |
|---|---|
| **Carbohydrate** | **1.0** |
| **Fat** | **About 0.7** |
| **Protein** | 0.8 to 0.9 |
| **Organic acid** | **More than 1** (malic 1.33, oxalic 4) |

### Hormones in short

| Hormone | Made from | Test | Use on farm |
|---|---|---|---|
| **Auxin** | **Tryptophan** (needs zinc) | *Avena* curvature | Rooting, stops fruit drop |
| **Gibberellin** | Acetyl-CoA (mevalonic acid) | **Barley half-seed, dwarf pea** | Bigger grapes, breaks dormancy |
| **Cytokinin** | Adenine | **Tobacco pith** | Delays ageing (**Richmond-Lang effect**) |
| **ABA** | Carotenoid (violaxanthin) | Stomata closing | Stress |
| **Ethylene** | **Methionine** | **Triple response of pea** | Ripening |

### Light and cold

| Group | Crops |
|---|---|
| **Short day** | **Rice, soybean, cotton (some), sugarcane, jute, tobacco (Maryland Mammoth)** |
| **Long day** | **Wheat, barley, oat, pea, mustard, spinach** |
| **Day-neutral** | **Tomato, maize, sunflower, cucumber** |

- **Proline** collects in dry and salty conditions. **Vernalisation** is flowering after cold, sensed by the **shoot tip or embryo**.

### Essential elements in short

| Group | Elements |
|---|---|
| **Moves in the plant** (old leaves show first) | **N, P, K, Mg** |
| **Does not move** (young leaves show first) | **Ca, B, S, Fe, Mn, Cu, Zn (partly)** |
%%
- Auxin is made from **tryptophan**; ethylene from **methionine**.
- Triple response of pea is a test for **ethylene**.
- RQ of organic acids is **more than one**.
- Delay of leaf ageing by cytokinin is the **Richmond-Lang** effect.
""",

("U14.T01.S01",): r"""
### Features of enzymes

- Enzymes are **proteins** that speed up a reaction by lowering the **activation energy**. They are not used up. The word was given by **Kühne (1878)**; **Buchner (1897)** found **zymase** in yeast juice; **J. B. Sumner (1926)** made **urease** crystals.

| Feature | Point |
|---|---|
| **Specific** | One enzyme, one kind of substrate |
| **Best temperature** | 25 to 40 °C in plants; most die above 60 °C |
| **Best pH** | Pepsin 2, amylase 6.8, trypsin 8 |
| **Works both ways** | Speeds both sides; does not change the balance |

### Speed of an enzyme

$$v = \frac{V_{max}[S]}{K_m + [S]}$$

This is the **Michaelis-Menten equation (1913)**. $K_m$ is the **substrate level that gives half of** $V_{max}$. A low $K_m$ means **strong liking** for the substrate.

**Worked example (Michaelis-Menten):** $V_{max}$ = 120, $K_m$ = 4, [S] = 12. v = 120 × 12 ÷ (4 + 12) = **90**. When [S] = 4, v = **60**, half of $V_{max}$.

[[end]]

- **Q₁₀ is about 2**: speed doubles for each 10 °C rise in the usual range.

### Inhibitors

| Kind | $K_m$ | $V_{max}$ | Example |
|---|---|---|---|
| **Competitive** | **Rises** | **Same** | **Malonate** on succinate dehydrogenase |
| **Non-competitive** | Same | **Falls** | **Cyanide** on cytochrome oxidase |
| **Uncompetitive** | Falls | Falls | |
| **Feedback (allosteric)** | End product stops the first enzyme | | Isoleucine on threonine deaminase |

### Metal helpers

| Enzyme | Metal |
|---|---|
| **Nitrate reductase, nitrogenase** | **Mo, Fe** |
| **Carbonic anhydrase, alcohol dehydrogenase** | **Zn** |
| **Urease** | **Ni** |
| **Ascorbic acid oxidase, polyphenol oxidase** | **Cu** |
| **Catalase, peroxidase, cytochromes** | **Fe** |
| **Water splitting** | **Mn, Cl, Ca** |
| **Hexokinase, RuBisCO** | **Mg** |

| Coenzyme | Vitamin |
|---|---|
| **NAD, NADP** | **Niacin (B₃)** |
| **FAD, FMN** | **Riboflavin (B₂)** |
| **TPP** | **Thiamine (B₁)** |
| **Coenzyme A** | **Pantothenic acid (B₅)** |
| **PLP** | **Pyridoxine (B₆)** |

### Chlorophyll

| Point | **Chlorophyll a** | **Chlorophyll b** |
|---|---|---|
| Formula | **C₅₅H₇₂O₅N₄Mg** | **C₅₅H₇₀O₆N₄Mg** |
| Group at one place | **CH₃** | **CHO** |
| Colour | Blue-green | Yellow-green |
| Peaks (nm) | About 430, 662 | About 453, 642 |

- Head is a **porphyrin ring with Mg**; tail is **phytol**. Making it needs **light, Fe, Mg and N**.
- **Absorption spectrum**: light taken in. **Action spectrum**: rate of photosynthesis; first by **Engelmann**.
- **Emerson enhancement effect (1957)** showed **two photosystems**: **PS I (P700)** and **PS II (P680)**. **Red drop** is the fall in rate beyond 680 nm.
%%
- $K_m$ is the substrate level at **half** of $V_{max}$.
- Malonate is a **competitive** inhibitor.
- Metal of urease: **nickel**; of nitrate reductase: **molybdenum**.
- Lock and key model: **Fischer**; induced fit: **Koshland**.
- Reaction centre of PS II is **P680**.
""",

("U14.T01.S03",): r"""
### Glycolysis

- It is the **EMP path** (Embden, Meyerhof, Parnas): **10 steps in the cytoplasm, no oxygen needed**.

| Part | Event |
|---|---|
| **Energy used** | 2 ATP (hexokinase, phosphofructokinase) |
| **Energy made** | 4 ATP, 2 NADH |
| **Net** | **2 ATP, 2 NADH, 2 pyruvate** |

- **Phosphofructokinase** is the main control enzyme.

### Krebs (TCA, citric acid) cycle

- By **Hans Krebs, 1937** (Nobel Prize 1953). First product is **citric acid (6 C)**. Order: **citrate → isocitrate → α-ketoglutarate → succinyl-CoA → succinate → fumarate → malate → oxaloacetate**.
- **Succinate dehydrogenase** is the only enzyme fixed in the **inner membrane**.

### Balance sheet for one glucose

| Stage | ATP | NADH | FADH₂ |
|---|---|---|---|
| **Glycolysis** | 2 | 2 | 0 |
| **Pyruvate to acetyl-CoA** | 0 | 2 | 0 |
| **Krebs cycle (two turns)** | 2 | 6 | 2 |
| **Total** | **4** | **10** | **2** |

| Count | 1 NADH | 1 FADH₂ | Total ATP |
|---|---|---|---|
| **Old** | 3 | 2 | **38** (36 with the shuttle loss) |
| **New** | 2.5 | 1.5 | **32** (or 30) |

**Worked example (ATP):** new count = 4 + 10 × 2.5 + 2 × 1.5 = **32**.

### Electron transport and ATP making

| Complex | Name | Stopped by |
|---|---|---|
| **I** | NADH dehydrogenase | **Rotenone** |
| **II** | Succinate dehydrogenase | Malonate |
| **III** | Cytochrome bc₁ | **Antimycin A** |
| **IV** | **Cytochrome oxidase** | **Cyanide, CO, azide** |
| **V** | **ATP synthase (F₀F₁)** | **Oligomycin** |

- **Chemiosmotic theory: Peter Mitchell, 1961** (Nobel Prize 1978). H⁺ flows back through F₀F₁ and makes ATP. **2,4-DNP** breaks this link (uncoupler).
- **Cyanide-resistant (alternative) path** makes heat, as in *Arum* and ripening fruit.

### With and without oxygen

| Point | **Aerobic** | **Anaerobic (fermentation)** |
|---|---|---|
| Place | Cytoplasm and mitochondria | Cytoplasm only |
| End product | CO₂, water | **Ethanol and CO₂**, or lactic acid |
| ATP | 32 to 38 | **2** |
| Energy | 686 kcal | About 50 kcal |

- **Pasteur effect**: oxygen slows sugar use and alcohol making. **Extinction point**: oxygen level at which anaerobic respiration stops.

$$RQ = \frac{CO_2\ \text{given out}}{O_2\ \text{taken in}}$$

**Worked example (RQ of tripalmitin):** 102 ÷ 145 = **0.70**.

### Things that change respiration

| Factor | Effect |
|---|---|
| **Heat** | Doubles for each 10 °C, up to about 35 °C |
| **Moisture** | Dry seed breathes slowly; **safe storage** |
| **Wound** | Rises |
| **CO₂** | High level slows it; used in fruit stores |
| **Age** | Highest in young tissue; **climacteric rise** in ripening fruit |

- **Growth respiration** makes new tissue; **maintenance respiration** keeps old tissue alive.
%%
- Net gain of glycolysis: **2 ATP and 2 NADH**.
- Cyanide stops **cytochrome oxidase**.
- Chemiosmotic theory: **Peter Mitchell**.
- First product of the Krebs cycle is **citric acid**.
- Main control enzyme of glycolysis: **phosphofructokinase**.
""",

("U14.T01.S04",): r"""
### Light reaction

| Point | **Non-cyclic** | **Cyclic** |
|---|---|---|
| Photosystems | **PS II and PS I** | **PS I only** |
| Water split | Yes | No |
| Oxygen | **Yes** | No |
| Makes | **ATP and NADPH** | **ATP only** |

- Place: **thylakoid (grana)**. Dark reaction: **stroma**. **Hill reaction (1937)** showed that oxygen comes from chloroplasts in light; **Ruben and Kamen (1941)**, with ¹⁸O, showed it comes from **water**.
- **Photophosphorylation**: **Arnon, 1954**.

### Calvin cycle (C₃)

- Found by **Calvin, Benson and Bassham** with ¹⁴C, *Chlorella* and paper chromatography; Nobel Prize **1961**.

| Step | Event |
|---|---|
| **Fixing** | CO₂ + **RuBP (5 C)** → 2 PGA |
| **Reducing** | PGA → triose phosphate; uses ATP and NADPH |
| **Making RuBP again** | Uses ATP |

- One glucose needs **6 turns, 18 ATP and 12 NADPH**. In C₄ plants it needs **30 ATP and 12 NADPH**.
- **RuBisCO** is the **most abundant protein on earth**.

### C₄ path in steps

1. **Mesophyll:** CO₂ + PEP → **OAA**, by PEP carboxylase.
2. OAA becomes malate or aspartate and moves to the **bundle sheath**.
3. CO₂ comes out there and enters the **Calvin cycle**.
4. Pyruvate goes back and becomes PEP (**PPDK** enzyme).

| Kind of C₄ | Breaking enzyme | Crops |
|---|---|---|
| **NADP-ME** | NADP-malic enzyme | **Maize, sorghum, sugarcane** |
| **NAD-ME** | NAD-malic enzyme | **Bajra**, *Amaranthus* |
| **PEP-CK** | PEP carboxykinase | Guinea grass |

| Chloroplast | Grana | Has |
|---|---|---|
| **Mesophyll** | Yes | PEP carboxylase (cytoplasm) |
| **Bundle sheath** | **Few or none** | **RuBisCO** |

- First seen by **Kortschak (1965)** in sugarcane; worked out by **Hatch and Slack (1966)**.

### CAM

| Time | Event |
|---|---|
| **Night** | Stomata **open**; malic acid collects; pH falls |
| **Day** | Stomata **close**; malic acid gives CO₂ to the Calvin cycle |

- Named after the family **Crassulaceae**. Crops: **pineapple, sisal, dragon fruit, vanilla**.

### Steps of the C₂ cycle

| Organelle | Step |
|---|---|
| **Chloroplast** | Phosphoglycolate |
| **Peroxisome** | Glycine |
| **Mitochondria** | **Glycine → serine + CO₂** |

| Factor | Effect on C₃ and C₄ |
|---|---|
| **More CO₂** | C₃ gains **much**; C₄ little |
| **More light** | C₃ stops rising at about one-third to half of full sun; C₄ goes on |
| **Heat** | C₃ best at 20 to 25 °C; C₄ at 30 to 40 °C |
%%
- Oxygen of photosynthesis comes from **water**.
- One glucose in C₃ plants needs **18 ATP and 12 NADPH**; in C₄ plants **30 ATP**.
- CO₂ is lost in photorespiration in the **mitochondria**.
- Most abundant protein on earth: **RuBisCO**.
- Cyclic photophosphorylation makes only **ATP**.
""",

("U14.T01.S05",): r"""
### Ways water moves

| Way | Meaning |
|---|---|
| **Diffusion** | From more to fewer particles |
| **Osmosis** | Water through a **semi-permeable membrane** |
| **Imbibition (अंतःशोषण)** | Dry solid soaks water and swells: seeds, wood |
| **Mass flow** | Pushed by pressure |

### Water potential

$$\Psi_w = \Psi_s + \Psi_p + \Psi_m$$

- **Pure water is 0**, the highest. Water moves from **high (less negative) to low (more negative)** potential.

**Worked example (water potential):** cell A: −0.9 + 0.6 = **−0.3 MPa**. Cell B: −1.2 + 0.4 = **−0.8 MPa**. Water moves from **A to B**.

| State of cell | Ψp | Ψw |
|---|---|---|
| **Fully turgid** | Equal and opposite to Ψs | **0** |
| **Plasmolysed** | 0 | **= Ψs** |
| **Wilted** | 0 | Negative |

$$\text{Osmotic pressure} = CRT$$

- DPD (old name) = OP − TP. DPD is **zero** in a fully turgid cell.

### Rise of water

| Idea | By |
|---|---|
| **Cohesion-tension (transpiration pull)** | **Dixon and Joly, 1894**; accepted |
| **Root pressure** | **Stephen Hales; Priestley**; up to about 0.2 MPa |
| **Capillary** | Boehm |
| **Pulsation** | **J. C. Bose** |

| Root path | Through |
|---|---|
| **Apoplast** | Cell walls; stopped by **Casparian strip** in endodermis |
| **Symplast** | Living cells, plasmodesmata |

### Transpiration

| Kind | Share |
|---|---|
| **Stomatal** | **About 90 to 95%** |
| **Cuticular** | 5 to 10% |
| **Lenticular** | About 0.1% |

- **Guttation** is loss of **liquid** water from **hydathodes** in the morning.
- Stomata open when **K⁺ enters guard cells** (**Levitt, 1974**) and close with **ABA**.

| Antitranspirant | Kind |
|---|---|
| **PMA, atrazine (low dose)** | Closes stomata |
| **Wax, silicone, Hexadecanol** | Film |
| **Kaolin** | **Reflects light** |
| **CCC** | Slows growth |

### pH

$$pH = -\log[H^+]$$

$$pH = pK_a + \log\frac{[A^-]}{[HA]}$$

The second is the **Henderson-Hasselbalch equation**.

**Worked example (buffer):** pKa 7.2 and ratio 10. pH = 7.2 + 1 = **8.2**. **[H⁺] = 10⁻⁵ M** means pH **5**.

[[end]]

- Buffer works best within **pKa ± 1**. **Phosphate** is the main buffer inside cells.
- Acid soil solution harms roots by **Al and Mn**; alkali soil hides **Fe, Zn, Mn, P**.
%%
- Water potential of pure water is **zero**.
- Accepted theory of sap rise: **Dixon and Joly**.
- Liquid water lost from leaf tips is **guttation**.
- Stomata open when **potassium** enters guard cells.
- Kaolin is a **reflecting** antitranspirant.
""",

("U14.T01.S06",): r"""
### Kinds of sugar

| Group | Members |
|---|---|
| **Triose (3 C)** | Glyceraldehyde |
| **Pentose (5 C)** | **Ribose, deoxyribose, xylose**, RuBP |
| **Hexose (6 C)** | **Glucose, fructose, galactose, mannose** |
| **Aldose, ketose** | Glucose; **fructose** |

| Disaccharide | Made of | Bond | Reducing? |
|---|---|---|---|
| **Sucrose** | Glucose + fructose | **α-1,2** | **No** |
| **Maltose** | Glucose + glucose | α-1,4 | Yes |
| **Lactose** | Glucose + galactose | β-1,4 | Yes |

| Polysaccharide | Made of | Bond | Work |
|---|---|---|---|
| **Starch: amylose** (20 to 30%) | α-glucose | α-1,4 | Food |
| **Starch: amylopectin** (70 to 80%) | α-glucose | α-1,4 and **α-1,6** | Food; **waxy (sticky) rice has almost only this** |
| **Cellulose** | β-glucose | **β-1,4** | Wall; most abundant organic matter |
| **Glycogen** | α-glucose | α-1,4, α-1,6 | Food of animals |
| **Inulin** | **Fructose** | β-2,1 | Dahlia, chicory |
| **Chitin** | N-acetyl glucosamine | β-1,4 | Insects, fungi |
| **Pectin** | Galacturonic acid | α-1,4 | Middle lamella |

### Making of sucrose and starch

| Point | **Starch** | **Sucrose** |
|---|---|---|
| Place | **Chloroplast, amyloplast** | **Cytoplasm** |
| Sugar donor | **ADP-glucose** | **UDP-glucose** |
| Main enzyme | **ADP-glucose pyrophosphorylase**, starch synthase | **Sucrose phosphate synthase** |

- High phosphate in the cytoplasm favours **sucrose**. Low phosphate favours **starch** in the chloroplast.
- Plants move sugar in the **phloem as sucrose**. **Pressure-flow theory: Ernst Münch, 1930**.

### Tests

- Sucrose gives Benedict's test only **after acid breaks it**.
%%
- Starch is made from **ADP-glucose**; sucrose from **UDP-glucose**.
- Phloem carries sugar as **sucrose**.
- Waxy rice has mostly **amylopectin**.
- Ketose test: **Seliwanoff**.
- Inulin is made of **fructose**.
""",

("U14.T01.S07",): r"""
### Structure of protein

| Level | Held by |
|---|---|
| **Primary** | Peptide bonds; order of amino acids |
| **Secondary** | **Hydrogen bonds**: α-helix, β-sheet (**Pauling**) |
| **Tertiary** | Disulphide, hydrophobic, ionic bonds |
| **Quaternary** | Two or more chains: haemoglobin, **RuBisCO (8 large + 8 small)** |

### Nitrogen into amino acids

**NO₃⁻ → (nitrate reductase) → NO₂⁻ → (nitrite reductase) → NH₄⁺ → (GS, GOGAT) → glutamine, glutamate**

| Enzyme | Place | Metal |
|---|---|---|
| **Nitrate reductase** | Cytoplasm | **Mo, Fe** |
| **Nitrite reductase** | Chloroplast, plastid | Fe, sirohaem |
| **GS–GOGAT** | Chloroplast, cytoplasm | Mg |

| Reaction | What happens |
|---|---|
| **Transamination** | Amino group moves to another acid; needs **vitamin B₆** |
| **Deamination** | Ammonia is removed |
| **Reductive amination** | α-ketoglutarate + NH₄⁺ → glutamate |

| Family | Made from |
|---|---|
| **Aspartate** | Lysine, methionine, threonine, isoleucine |
| **Shikimate** | **Phenylalanine, tyrosine, tryptophan**; stopped by **glyphosate** |

### Making a protein

| Step | Event |
|---|---|
| **Activation** | Amino acid + tRNA + ATP |
| **Start** | AUG; small ribosome part |
| **Growth** | Peptide bond; GTP used |
| **Stop** | Stop codon |

### Making and breaking fat in plants

| Point | **Making** | **Breaking (β-oxidation)** |
|---|---|---|
| Place | **Plastid**; oil put together in ER | **Glyoxysome, peroxisome** |
| Carrier | **ACP** | CoA |
| Uses or gives | **NADPH** used | NADH, FADH₂ given |
| Unit | **Malonyl-CoA** (2 C added) | Acetyl-CoA (2 C cut) |
| Key enzyme | **Acetyl-CoA carboxylase** (biotin); stopped by **"fop" and "dim" herbicides** | Acyl-CoA oxidase |

**Worked example (palmitic acid, 16 C):** 7 rounds give 8 acetyl-CoA. New count: 8 × 10 + 7 × 4 − 2 = **106 ATP**. Old count: **129 ATP**.

### Fat facts

| Oil | Main acid |
|---|---|
| **Groundnut, olive** | Oleic |
| **Sunflower, safflower, soybean** | **Linoleic** |
| **Linseed** | **Linolenic** |
| **Coconut** | **Lauric** |
| **Palm** | Palmitic |
| **Castor** | **Ricinoleic** (about 90%) |
| **Mustard** | Erucic; **canola: below 2% erucic acid, below 30 µmol glucosinolate** |

- **Energy:** fat **9 kcal/g**, protein and carbohydrate **4 kcal/g**.
- **Saturated** fat has no double bond and is solid. **Hydrogenation** (nickel) turns oil into vanaspati and makes **trans fat**.

| Rancidity | Cause |
|---|---|
| **Hydrolytic** | Water and lipase |
| **Oxidative** | Oxygen; stopped by **vitamin E, BHA, BHT** |

| Test | For |
|---|---|
| **Biuret, ninhydrin, xanthoproteic** | Protein, amino acids |
| **Sudan III, acrolein** | Fat |
%%
- Fat is made in the **plastid** and broken in the **glyoxysome**.
- Amino group transfer needs vitamin **B₆**.
- Glyphosate stops the **shikimate** path.
- Main acid of coconut oil: **lauric**.
- Canola has **less than 2%** erucic acid.
""",

("U14.T02.S01",): r"""
### Two kinds of growth

$$\text{Arithmetic: } L_t = L_0 + rt$$

$$\text{Geometric: } W_1 = W_0 e^{rt}$$

**Worked example (arithmetic):** root 12 mm grows 2.5 mm a day. After 4 days it is 12 + 10 = **22 mm**.

**Worked example (geometric):** 5 g plant, r = 0.10 a day, 7 days. W = 5 × e^0.7 = **10.1 g**.

### Growth measures

| Measure | Formula | Unit |
|---|---|---|
| **AGR** | (W₂ − W₁) ÷ (t₂ − t₁) | g/day |
| **CGR** | (W₂ − W₁) ÷ [area × (t₂ − t₁)] | g/m²/day |
| **RGR** | (ln W₂ − ln W₁) ÷ (t₂ − t₁) | g/g/day |
| **NAR** | CGR ÷ LAI | g/m² leaf/day |
| **LAI** | Leaf area ÷ land area | None |
| **LAD** | Mean LAI × days | Days |
| **SLA** | Leaf area ÷ leaf weight | cm²/g |
| **Harvest index** | Grain ÷ total dry matter × 100 | % |

**Worked example (CGR):** dry matter rises from 200 to 350 g/m² in 10 days. CGR = 150 ÷ 10 = **15 g/m²/day**. With LAI 3, NAR = **5 g/m²/day**.

| Term by | Scientist |
|---|---|
| **LAI, NAR (as used)** | **D. J. Watson, 1947; Gregory, 1917–26** |
| **RGR** | Blackman, 1919 |
| **CGR** | Watson |

| Crop | Best LAI |
|---|---|
| **Wheat, rice** | 4 to 6 |
| **Maize** | 4 to 5 |
| **Pulses, cotton** | 3 to 4 |

### Ageing and leaf fall

- **Abscission**: leaf falls at a layer where **cellulase and pectinase** break the walls. **Ethylene** helps it; **auxin** from the blade stops it.
- **Monocarpic** plants flower once and die: **wheat, bamboo**. **Polycarpic** plants flower each year: mango.

### Source and sink

- **Source** makes food: green leaf, **flag leaf** in wheat. **Sink** uses it: grain, root. **Yield is limited by the source** in some crops and by the **sink** in others.
%%
- NAR = **CGR ÷ LAI**.
- Development = growth + **differentiation**.
- Totipotency was thought of by **Haberlandt**.
- Leaf fall is helped by **ethylene** and stopped by **auxin**.
- Bamboo is **monocarpic**.
""",

("U14.T02.S02",): r"""
### Discovery

- **Garner and Allard (1920)** at Beltsville, USA, worked with **Maryland Mammoth tobacco** and **Biloxi soybean**. The word **photoperiodism** is theirs.
- **Hamner and Bonner (1938)** used *Xanthium*: the **night** length counts.

### Critical day length

| Plant | Critical length (h) | Flowers when day is |
|---|---|---|
| *Xanthium* | **15.6** | **Shorter** |
| **Maryland Mammoth tobacco** | 12 | Shorter |
| *Hyoscyamus* (henbane) | **11** | **Longer** |

**So a short-day plant can need a longer day than a long-day plant.** The rule is **below or above** its own limit, not 12 hours.

### More groups

| Group | Example |
|---|---|
| **Long-short day** | *Bryophyllum* |
| **Short-long day** | Winter rye, some wheat |
| **Intermediate day** | Some sugarcane |

### Light break at night

| Treatment | Short-day plant | Long-day plant |
|---|---|---|
| **Long night** | Flowers | No flower |
| **Red flash in the night** | **No flower** | **Flowers** |
| **Red, then far-red** | Flowers | No flower |

- **The last flash decides.**

$$P_r \xrightarrow{\text{red, 660 nm}} P_{fr} \qquad P_{fr} \xrightarrow{\text{far-red, 730 nm}} P_r$$

- **Phytochrome** was found by **Borthwick and Hendricks (1952)** in **lettuce seed**; named by **Butler (1959)**. **Pfr also turns to Pr in the dark.**

| Light sensor | Light | Work |
|---|---|---|
| **Phytochrome** | Red, far-red | Flowering, seed, stem |
| **Cryptochrome** | Blue | Stem, clock |
| **Phototropin** | Blue | **Bending**, stomata |

### Florigen

- Named by **Chailakhyan, 1937**. It is made in the leaf and moves through a graft. Today it is known to be the **FT protein (Hd3a in rice)**.

### More on vernalisation

| Rye or wheat | Type |
|---|---|
| **Winter** | Needs cold |
| **Spring** | No need |

- Range: **0 to 10 °C (best 1 to 7 °C)** for about **4 to 8 weeks**. Needs **water, oxygen and living, dividing cells**. **30 °C or more** right after it undoes the effect.
- Genes in wheat: *VRN1, VRN2, VRN3*.

### Use on the farm

| Use | Example |
|---|---|
| **Control flowering** | **Chrysanthemum**: black cloth for early flower, lights for late |
| **Stop flowering of cane** | Light break at night |
| **Two crops a year** | Day-neutral, short-duration rice |
| **Choose sowing time** | **Soybean, jute, potato** |
| **Speed breeding** | **22 hours of light**; up to 6 wheat generations a year |
| **Bolting** | Onion, carrot bolt after cold |
%%
- Critical day length of *Xanthium*: **15.6 hours**.
- Red flash in a long night **stops** flowering of short-day plants.
- Florigen is now known as the **FT protein**.
- Early chrysanthemum flowers come from **black cloth**.
- Vernalisation was named by **Lysenko**.
""",

("U14.T02.S03",): r"""

### Auxin to cytokinin ratio in culture

| Ratio | Gives |
|---|---|
| **High auxin** | **Roots** |
| **High cytokinin** | **Shoots** |
| **Equal, middle** | **Callus** |

- Shown by **Skoog and Miller, 1957**.

### Doses used on farms

| Use | Chemical | Dose (ppm) |
|---|---|---|
| **Rooting of cuttings** | **IBA** | 100 to 500 (soak); **1,000 to 5,000 (dip)** |
| **Stop drop: mango, cotton, chilli** | **NAA** | **10 to 20** |
| **Bigger seedless grapes** | **GA₃** | 20 to 60 |
| **Hybrid rice seed (panicle out)** | **GA₃** | 45 to 90 g/ha |
| **Break potato dormancy** | GA₃; thiourea 1% | 1 to 5 |
| **Pineapple flowering** | **Ethephon; NAA** | 25 to 100; 10 to 20 |
| **Female flowers in cucurbits** | **Ethephon** | 150 to 250 |
| **Male flowers in cucumber** | GA₃; silver nitrate | 1,500; 250 to 500 |
| **Ripening banana, mango** | **Ethylene gas** | Up to 100 |
| **Lodging of wheat** | **CCC (chlormequat)** | 1,000 to 2,000 |
| **Mango flowers each year** | **Paclobutrazol** | 5 to 10 g a tree in soil |
| **Leaf fall in cotton** | Thidiazuron, ethephon | |
| **Rubber latex** | Ethephon | 2.5 to 10% paste |
| **Stop sprouting: onion, potato** | **Maleic hydrazide, CIPC** | 2,000 to 2,500 |

- Read the label for the crop and stage. The wrong dose or time can **cut yield**.

### Path of each

| Hormone | Moves |
|---|---|
| **IAA** | **From tip to base (polar)** |
| **GA** | Both ways |
| **Cytokinin** | Up from the **root** in xylem |
| **Ethylene** | As a gas |

- **Growth retardants**: **CCC, AMO-1618, phosphon-D, paclobutrazol**; they stop **gibberellin** making.
- **Newer hormones**: **salicylic acid** (disease defence), **jasmonic acid** (insect defence), **strigolactone** (branching; wakes *Striga* seed), polyamines.
%%
- High auxin to cytokinin gives **roots**; low gives **shoots**.
- NAA at **10 to 20 ppm** stops fruit drop.
- Ethephon makes more **female** flowers in cucurbits.
- CCC and paclobutrazol block **gibberellin**.
- *Striga* seed is woken by **strigolactone**.
""",

("U14.T02.S04",): r"""
### Making of the embryo sac and seed

| Fact | Number |
|---|---|
| **Usual embryo sac** (*Polygonum* type) | **7 cells, 8 nuclei** |
| **Megaspore that works** | The one at the **chalazal** end |
| **Endosperm** | **3n** |

| Seed | Main food store | Example |
|---|---|---|
| **Endospermic (albuminous)** | Endosperm | **Wheat, maize, castor, coconut** |
| **Non-endospermic** | **Cotyledons** | **Gram, pea, groundnut, bean** |
| **Perispermic** | Nucellus left over | **Black pepper, beet, coffee (part)** |

| Word | Meaning |
|---|---|
| **Aleurone** | Protein layer round the endosperm; makes **α-amylase** |
| **Scutellum** | Single cotyledon of cereals |
| **Coleoptile, coleorhiza** | Cover of the shoot; of the root |
| **Polyembryony** | Many embryos: **citrus, mango, jamun** (Leeuwenhoek, 1719) |
| **Xenia** | Pollen changes the **endosperm**: maize grain colour |
| **Metaxenia** | Pollen changes the fruit: **date palm** |

### Path of seed filling

- **Physiological maturity**: highest dry weight; moisture about **30 to 35%**. **Black layer in maize** is its sign.
- **LEA proteins and sugars** protect the drying embryo. **ABA rises** and keeps it asleep.

### Water uptake and vigour

| Phase | Water uptake | Event |
|---|---|---|
| **I** | Fast (**imbibition**) | Physical; dead seed also swells |
| **II** | Stops | Enzymes, repair |
| **III** | Fast again | **Radicle comes out** |

- **Hydropriming, osmopriming** (PEG, KNO₃) take seed to phase II and then dry it, so it comes up fast.

| Water needed (% of seed weight) | Crop |
|---|---|
| **Rice** | 25 to 30 |
| **Maize** | 30 to 35 |
| **Soybean** | **50 or more** |

| Barley or wheat grain | Step |
|---|---|
| **1** | Embryo sends **gibberellin** |
| **2** | **Aleurone** makes α-amylase |
| **3** | Starch turns to sugar |
| **4** | Embryo grows |

$$\text{Germination (\%)} = \frac{\text{normal seedlings}}{\text{seeds sown}} \times 100$$

$$\text{Vigour index I} = \text{germination \%} \times \text{seedling length}$$

**Worked example (vigour):** 90% germination, seedling 25 cm. Index = **2,250**.

### Breaking dormancy

| Cause | Cure | Crop |
|---|---|---|
| **Hard coat** | Scratch, hot water, sulphuric acid | Subabul, lucerne, *Acacia* |
| **Inhibitor** | Wash with water | Beet, coriander |
| **Chilling need** | Moist cold, 3 to 5 °C | Apple, peach, walnut |
| **Light need** | Red light | Lettuce, tobacco |
| **After-ripening** | Dry store; 50 °C for rice | Rice, barley, wheat |
| **General** | **GA₃, KNO₃ 0.2%, thiourea** | Potato, grasses |

- **Dormancy is useful:** it stops **sprouting on the ear** in rain. Groundnut **Spanish types have none**; Virginia types do.
- **Viability limits:** life falls by half for each **1% rise in moisture** and each **5 °C rise in heat** (**Harrington**).
%%
- Usual embryo sac has **7 cells and 8 nuclei**.
- Effect of pollen on endosperm is **xenia**.
- Sign of maturity in maize: **black layer**.
- Rule of seed storage life: **Harrington**.
- Spanish groundnut has **no** dormancy.
""",

("U14.T02.S05",): r"""
### Words

| Word | Meaning |
|---|---|
| **Stress** | Outside factor that harms |
| **Strain** | Change in the plant |
| **Elastic, plastic strain** | Goes back; stays |
| **Acclimation** | Hardening in one life |
| **Adaptation** | Inherited |
| **Priming** | First mild stress prepares the plant |

- **J. Levitt (1972)** gave the stress and strain view.

### Measures of drought tolerance

| Measure | Meaning |
|---|---|
| **Relative water content** | (Fresh − dry) ÷ (turgid − dry) × 100 |
| **Canopy temperature depression** | Air − canopy temperature; **higher is better** |
| **Water-use efficiency** | Dry matter ÷ water used |
| **Carbon isotope discrimination** | **Low value = high WUE** in C₃ plants |
| **Drought susceptibility index** | Below 1 is good (**Fischer and Maurer, 1978**) |

**Worked example (relative water content):** fresh 5 g, turgid 6 g, dry 1 g. (5 − 1) ÷ (6 − 1) × 100 = **80%**.

**Worked example (CTD):** air 32 °C, canopy 29 °C: CTD = **+3 °C**.

[[end]]

- **Critical stage:** flowering and grain setting. In maize, dry weather widens the **gap between tassel and silk**.

### Salt: crops and varieties

| Harm | Sign |
|---|---|
| **Osmotic** | Plant can't drink |
| **Ion (Na⁺, Cl⁻)** | Burnt leaf tips |
| **Imbalance** | Low K, Ca |

| Group | Crops |
|---|---|
| **Tolerant** | **Barley, sugar beet, cotton, date palm** |
| **Middle** | Wheat, rice, sorghum, mustard |
| **Sensitive** | **Gram, moong, bean, onion, most fruits** |

- Good varieties keep **K⁺/Na⁺ high**. *Saltol* (from **Pokkali**, chromosome 1) works in rice; gene *HKT1;5*.
- **Varieties:** rice **CSR 30, CSR 36**; wheat **KRL 210, KRL 213**; mustard CS 58.

### Flooding: changes and genes

| Change | Detail |
|---|---|
| **In soil** | Oxygen gone in 1 to 3 days; Fe²⁺, Mn²⁺, H₂S collect; N lost |
| **In plant** | Low ATP, ethanol, yellow leaves, **epinasty** |
| **Fit plants** | **Aerenchyma, adventitious roots, barrier to oxygen loss** |

| Rice gene | Way |
|---|---|
| *Sub1A* (chromosome 9; from **FR 13A**) | **Waits (quiescence)** for up to **14 days** |
| *SNORKEL1, 2* | **Grows fast** in deep water |

### Heat limits of crops

| Crop stage | Harmful heat (°C) |
|---|---|
| **Rice at flowering** | **Above 35**: empty grain |
| **Wheat in grain filling** | Above 30 to 32: **terminal heat** |
| **Tomato fruit set** | Above 35 |

- **Heat shock proteins** act as chaperones. **Cold:** more **unsaturated fat** keeps membranes soft; **CBF/DREB** genes switch on.

### Defence against active oxygen

| Enzyme | Work |
|---|---|
| **SOD** | O₂⁻ → H₂O₂ |
| **Catalase, peroxidase, APX** | H₂O₂ → water |
| **Not enzymes** | Vitamins C and E, glutathione, carotene |

- **Farm helpers:** mulch, potash, **KNO₃ or thiourea spray**, salicylic acid, seed priming, windbreaks, light irrigation against frost.
%%
- *Sub1A* came from the rice **FR 13A**.
- Salt gene *Saltol* came from **Pokkali**.
- Deep roots are a way of drought **avoidance**.
- Rice sets empty grain above **35 °C** at flowering.
- Stress and strain idea: **Levitt**.
""",

("U15.T01.S03",): r"""
### Groups by the part we eat

| Part | Vegetables |
|---|---|
| **Fruit** | Tomato, brinjal, chilli, okra, cucurbits |
| **Leaf** | Spinach, amaranth, cabbage |
| **Flower** | **Cauliflower (curd is pre-floral), broccoli** |
| **Root** | Carrot, radish, turnip, beet |
| **Tuber (stem)** | **Potato** |
| **Bulb** | Onion, garlic |
| **Corm, rhizome** | Colocasia, ginger |
| **Seed, pod** | Pea, beans |

| Life | Vegetables |
|---|---|
| **Annual** | Tomato, okra, pea |
| **Biennial** | **Onion, cabbage, carrot** |
| **Perennial** | **Pointed gourd, ivy gourd, drumstick, asparagus** |

### Seed and spacing

| Crop | Seed (per ha) | Spacing (cm) | Nursery days | Yield (t/ha) |
|---|---|---|---|---|
| **Tomato** | 400 to 500 g; hybrid 125 to 175 g | 60 × 45 | **25 to 30** | 25 to 60 |
| **Brinjal** | 375 to 500 g | 75 × 60 | 30 to 35 | 25 to 40 |
| **Chilli** | 1 to 1.5 kg | 60 × 45 | 35 to 45 | 10 to 15 green |
| **Onion** | **8 to 10 kg** | 15 × 10 | 45 to 55 | 25 to 35 |
| **Garlic** | 400 to 500 kg cloves | 15 × 7.5 | Direct | 8 to 12 |
| **Cabbage** | 400 to 500 g | 45 × 45 | 25 to 30 | 25 to 40 |
| **Cauliflower (early; late)** | 600 to 750 g; 375 to 400 g | 45 × 45; 60 × 45 | 25 to 30 | 15 to 30 |
| **Okra** | 8 to 10 kg summer 15 to 20 kg | 45 × 30 | Direct | 10 to 15 |
| **Pea** | 80 to 100 kg | 30 × 5 to 10 | Direct | 8 to 12 green |
| **Potato** | **25 to 30 q** | 60 × 20 | Direct | 25 to 35 |

### Disorders

| Crop | Disorder | Cause |
|---|---|---|
| **Cauliflower** | **Whiptail** | **Molybdenum** lack |
| **Cauliflower** | **Browning, hollow stem** | **Boron** lack |
| **Cauliflower** | **Buttoning** | Old seedlings, low N, wrong variety |
| **Cauliflower** | **Riceyness, blindness** | Heat; cold or insect on tip |
| **Tomato** | **Blossom-end rot** | **Calcium** lack |
| **Tomato** | **Cracking** | Boron lack, uneven water |
| **Tomato** | **Puffiness, cat face** | Bad pollination |
| **Potato** | **Black heart** | Low oxygen, high heat |
| **Potato** | **Greening** | Light; **solanine** |
| **Potato** | **Hollow heart** | Too fast growth |
| **Radish, carrot** | **Pithiness, forking** | Late harvest; hard soil |

### Varieties

- **Potato seed plot technique**: **Pushkarnath, 1959**; seed crop is grown when aphids are few and the **haulm is cut by early January**.
- India is **second in vegetables**, after China. **Potato, onion and tomato** lead.
%%
- Whiptail of cauliflower: **molybdenum**; browning: **boron**.
- Blossom-end rot of tomato: **calcium**.
- Seed plot technique of potato: **Pushkarnath**.
- Okra resistant to yellow vein mosaic: **Parbhani Kranti**.
- Curd of cauliflower is **pre-floral** tissue.
""",

("U15.T01.S05",): r"""
### Steps in any package

**Site → variety → healthy plant → layout → feeding and water → weeds, pests → training, pruning → harvest at the right stage → grading, packing.**

### Layout of an orchard

$$\text{Trees per ha} = \frac{10000}{\text{row} \times \text{plant spacing (m)}}$$

**Worked example (trees):** mango at 10 × 10 m: **100**. Hexagonal: **115**. High density at 5 × 5 m: **400**.

### Fruit packages

| Fruit | Spacing (m) | Manure and NPK a year for a grown tree | Harvest |
|---|---|---|---|
| **Mango** | 10 × 10; high density 5 × 5 | 50 kg FYM; about 1 kg N, 0.5 kg P₂O₅, 1 kg K₂O | 4 to 5 months from flowering |
| **Banana** | 1.8 × 1.8 | 200 g N, 60 g P₂O₅, 300 g K₂O a plant | 11 to 14 months |
| **Guava** | 6 × 6; meadow 2 × 1 | 0.6 kg N, 0.4 kg P₂O₅, 0.4 kg K₂O | 4 to 5 months from flowering |
| **Citrus (mandarin)** | 6 × 6 | 0.6 to 0.8 kg N | 8 to 9 months |
| **Grape** | 3 × 2 | Heavy K | TSS 18 to 22° |
| **Papaya** | 1.8 × 1.8 | 250 g each of N, P₂O₅; 500 g K₂O | 9 to 10 months |
| **Pomegranate** | 5 × 5 | 0.6 kg N | 5 to 6 months from flowering |

### Special work

| Work | Crop | Why |
|---|---|---|
| **Bahar treatment** | **Guava, pomegranate, citrus** | Flowers in the season we want |
| **Bending of branches** | Guava | More shoots |
| **Thinning of fruit** | Apple, peach, grape | Bigger fruit |
| **Top working** | Old mango, ber | Better variety |
| **Smudging** | Mango (Philippines) | Early flowers |
| **Denavelling** | Banana | Male bud is cut |
| **Mattocking** | Banana | Old stem is cut in stages |
| **Rejuvenation** | Old mango; cut at 3 to 4 m in December | New head |

| Bahar | Flowers | Harvest |
|---|---|---|
| **Ambe** | **February–March** | July–August (rainy) |
| **Mrig** | **June–July** | **November–January; best for guava in north India** |
| **Hasta** | September–October | February–April; best price |

### Harvest signs

| Crop | Sign |
|---|---|
| **Turmeric** | Leaves dry; 7 to 9 months |
| **Ginger** | 8 months; 5 to 6 for green |
| **Black pepper** | **One or two berries turn red**; dry to about 10% moisture |
| **Cut rose** | Tight bud |
| **Marigold** | Fully open |
| **Coconut** | 11 to 12 months |

- **Good records** (spray, water, harvest date) are needed for **GAP certificate** and export.
%%
- Guava in north India is best from **Mrig bahar** (winter crop).
- Peach is trained to **open centre**; apple to **modified leader**.
- Quincunx has a **filler tree** in the middle.
- Black pepper is picked when **one or two berries turn red**.
- Cutting the male bud of banana is **denavelling**.
""",

("U15.T02.S01",): r"""
### Kinds of greenhouse

| By cost | Equipment | Control |
|---|---|---|
| **Low** | Bamboo or pipe, open sides | None |
| **Medium** | GI pipe, **exhaust fan and pad** | Heat, humidity |
| **High** | Sensors, computers, CO₂ | All |

| By shape | Fits |
|---|---|
| **Quonset** | Small, cheap |
| **Gothic arch** | Snow or rain slides off |
| **Saw-tooth** | **Hot places; natural air flow** |
| **Gable (even, uneven span)** | Level land; hills |
| **Ridge and furrow** | Large area |

- **Direction:** single span **east to west**; multi-span **north to south** (gutters).
- Height at the centre: **4 to 6.5 m**. Vents: **15 to 25% or more** of the floor area.
- Area under protected cropping in India is **small**, but it is growing. **Israel, the Netherlands, Spain and China** lead.

### Covers

| Cover | Light let in | Life |
|---|---|---|
| **Polythene, 200 micron** | About 85 to 90% | **3 to 4 years** |
| **Glass** | 90% | 20 years or more |
| **Polycarbonate sheet** | 80 to 85% | 10 years |
| **FRP** | 80 to 85% | 7 to 12 years |

| Shade net | For |
|---|---|
| **35%** | Capsicum, tomato in summer |
| **50%** | Nursery, vegetables |
| **75%** | **Orchids, anthurium, ferns** |

| Insect net | Mesh |
|---|---|
| **40 mesh** | Fruit fly, moths |
| **50 mesh** | **Whitefly, thrips** |

### Climate inside

| Factor | Good range |
|---|---|
| **Day heat** | 22 to 30 °C |
| **Night heat** | 15 to 20 °C |
| **Humidity** | 60 to 80% |
| **CO₂** | **800 to 1,000 ppm** gives more yield |
| **Fogging** | Cools without wet leaves |

### Soilless culture

| System | How |
|---|---|
| **NFT (nutrient film)** | Thin film flows in a sloping channel; **Allen Cooper** |
| **Deep flow (DFT)** | 2 to 3 cm or deeper solution |
| **Aeroponics** | Roots hang in **mist**; **potato mini-tubers** |
| **Aquaponics** | **Fish and plants** |
| **Media (cocopeat, perlite, rockwool)** | Drip fed |

- Solution: **pH 5.5 to 6.5; EC 1.5 to 3 dS/m**. Common recipes: **Hoagland, Cooper**. The word **hydroponics** is by **W. F. Gericke (1929)**.

### Good crops for polyhouse

| Crop | Yield (kg/m²) | Point |
|---|---|---|
| **Tomato (indeterminate)** | 10 to 20 | Train on string, one stem |
| **Capsicum** | 8 to 12 | Two to four stems; **Indra, Bomby, Orobelle** |
| **Cucumber** | 10 to 15 | **Parthenocarpic**; no bees needed |
| **Rose** | 150 to 250 stems | Bending of shoots |
| **Gerbera** | 150 to 220 stems | |
| **Strawberry** | 3 to 6 | Hydroponic towers |

- **Soil trouble:** nematodes, wilt, salt. Cure: **solarisation**, *Trichoderma*, **grafting, media**.

### Fertigation and high density

| Point | Value |
|---|---|
| **Water saving by drip** | 30 to 60% |
| **Fertiliser saving** | 25 to 40% |
| **Good fertiliser** | **Urea, 19:19:19, MAP 12:61:0, KNO₃ 13:0:45, SOP 0:0:50** |
| **Don't mix** | **Calcium nitrate with phosphate or sulphate** |

| Fruit | High-density spacing (m) |
|---|---|
| **Mango** | 5 × 5; ultra 3 × 2 |
| **Guava meadow** | **2 × 1**: 5,000 plants |
| **Apple on M9** | 3 × 1: about 3,300 |
| **Banana** | 1.2 × 1.2 to 1.5 × 1.5 |

- **Help:** Mission for Integrated Development of Horticulture (**MIDH, 2014-15**) gives about **50%** of the cost of a polyhouse.
%%
- Saw-tooth greenhouse suits **hot** places.
- Potato mini-tubers are raised by **aeroponics**.
- Hydroponic solution needs pH **5.5 to 6.5**.
- Whitefly is kept out by **50-mesh** net.
- Word hydroponics: **Gericke**.
""",

("U15.T02.S03",): r"""
### Garden design

| Principle | Meaning |
|---|---|
| **Rhythm** | Same thing repeated |
| **Balance** | Equal weight on both sides |
| **Proportion** | Sizes fit each other |
| **Focal point (accent)** | Fountain, statue, one fine tree |
| **Harmony, unity** | All parts look like one |
| **Mobility** | Changing colours with season |

| Garden | Marks |
|---|---|
| **Mughal (Persian)** | **High wall, gate, terrace, running water, char-bagh**; Babur brought it |
| **English** | Lawn, herbaceous border, rockery |
| **Japanese** | **Hill, pond, stone lantern, bridge**; tea, sand gardens |
| **Italian, French** | Formal, stairs, clipped hedge; **Versailles (Le Nôtre)** |

### Plants for each use

| Use | Plants |
|---|---|
| **Shade tree** | Neem, *Ficus*, siris |
| **Flower tree** | **Gulmohar** (*Delonix regia*), **amaltas** (*Cassia fistula*), *Jacaranda*, **kachnar** |
| **Avenue** | *Polyalthia*, silver oak, *Lagerstroemia* |
| **Hedge** | *Duranta*, *Clerodendron inerme*, henna |
| **Edging** | *Alternanthera*, *Iresine* |
| **Climber** | *Bougainvillea*, *Quisqualis*, *Bignonia venusta* |
| **Ground cover** | *Wedelia*, *Setcreasea* |
| **Topiary** (cut into shapes) | *Duranta*, *Casuarina*, *Cupressus* |
| **Indoor** | *Dieffenbachia*, *Philodendron*, ferns |
| **Against pollution** | Neem, *Alstonia*, peepal, *Ficus* |

### Lawn

| Point | Detail |
|---|---|
| **Grass** | **Doob**; Bermuda (Selection 1), **Korean grass** (*Zoysia*), St. Augustine (shade), Mexican |
| **Ways** | Seed (25 to 30 kg/ha), **dibbling (best cheap way)**, **turfing (fastest)**, plastering |
| **Care** | Mowing, rolling, scraping and raking, top dressing |
| **Pest** | Termites, dog-tail grass, *Cyperus* |

### Commercial flowers

| Flower | Spacing (cm) | Special work | Yield |
|---|---|---|---|
| **Rose (cut)** | 60 × 20 to 30 | **Bending, pinching, wintering** | 150 to 250 stems/m² |
| **Chrysanthemum** | 30 × 30 | **Pinching, disbudding**, day-length control | 10 to 20 t/ha |
| **Marigold** | 40 × 40 (African) | **Pinching at 30 to 40 days** | 10 to 20 t/ha |
| **Gladiolus** | 30 × 20 | Corm; earthing up | 2 to 2.5 lakh spikes/ha |
| **Tuberose** | 30 × 20 | Bulb; single for oil, double for cut | 10 to 15 t loose |
| **Carnation** | 15 × 15 | **Netting; calyx splitting** when temperature swings | 250 to 300 stems/m² |
| **Jasmine** | 1.5 × 1.5 m | Prune in the last week of November | 8 to 10 t/ha |
| **Orchid** | Pots | Coco husk; **Sikkim, Assam, Kerala** | |

- **Vase life:** cut in the cool morning, **sugar 2 to 4% + 8-HQC**, keep at 2 to 4 °C, use **silver thiosulphate** against ethylene.
- **Marigold** also keeps down **root-knot nematodes** and gives **lutein**.

### Styles of flower art

**Ikebana** (Japan), **bouquet, garland, rangoli, dry flowers**.
%%
- Mughal gardens came to India with **Babur**.
- Fastest way to a lawn: **turfing**.
- Carnation shows **calyx splitting**.
- Marigold is a source of **lutein**.
- Shaping plants by cutting is **topiary**.
""",

("U15.T02.S04",): r"""
### How to grow main medicinal plants

| Plant | Sowing | Harvest | Yield (dry, kg/ha) |
|---|---|---|---|
| **Ashwagandha** (*Withania somnifera*) | Late kharif; 5 to 12 kg seed | **Roots, 150 to 180 days** | 300 to 500 |
| **Isabgol** (*Plantago ovata*) | November; 4 to 8 kg seed | 110 to 130 days; husk 25 to 30% of seed | 800 to 1,500 seed |
| **Senna** (*Cassia angustifolia*) | Any dry season; 15 to 25 kg | Leaves and pods from 60 to 90 days | 1,000 to 2,000 leaf |
| **Safed musli** (*Chlorophytum borivilianum*) | June; fleshy roots | 90 to 120 days | 300 to 500 |
| **Sarpagandha** (*Rauvolfia serpentina*) | Seed, root cutting | Roots, **18 months or more** | 1,200 to 2,000 |
| **Periwinkle** (*Catharanthus roseus*) | Nursery | Roots at 12 months; leaves earlier | 750 roots |
| **Glory lily** (*Gloriosa superba*) | **V-shaped tuber** | Seeds; 170 to 180 days | 200 to 300 seed |
| **Coleus** (*Plectranthus forskohlii*) | Cutting | Roots, 150 to 180 days | 1,500 to 2,000 |
| **Aloe vera** | Sucker, 60 × 60 cm | Leaves from 8 months | 50 to 60 t fresh |

| Active part | Plant |
|---|---|
| **Withanolides** | Ashwagandha |
| **Reserpine** | Sarpagandha |
| **Sennosides** | Senna |
| **Vincristine, vinblastine** | Periwinkle |
| **Colchicine** | **Glory lily** |
| **Forskolin** | Coleus |
| **Morphine, codeine** | Opium poppy; licence needed (**MP, Rajasthan, UP**) |
| **Artemisinin** | *Artemisia annua*; **Tu Youyou, Nobel Prize 2015** |
| **Diosgenin** | *Dioscorea*, fenugreek |

### How to grow main aromatic plants

- First cut of lemongrass is at about **90 days**; then each 45 to 60 days. Wilt it for a day in shade before distilling.
- **CIMAP varieties:** mint **Kosi, Himalaya, CIM-Kranti**; lemongrass **Krishna**; citronella **Bio-13**.

### Taking out the oil

| Method | For |
|---|---|
| **Steam distillation** | Grasses, mint |
| **Water (hydro) distillation** | Rose, kewra |
| **Solvent** | **Jasmine, tuberose**; gives **concrete**, then **absolute** |
| **Enfleurage** (cold fat) | Jasmine, old way |
| **Supercritical CO₂** | Spices; best quality |
| **Clevenger unit** | Test in the laboratory |

- Store oil **full, dry, in aluminium or dark glass**, away from light.

### Bodies and schemes

- Herbs need **GACP** (good farming and collection practice), correct plant name, clean drying at **below 40 to 50 °C**.
%%
- Colchicine for medicine comes from the **glory lily**.
- Purple Revolution is **lavender** farming in Jammu and Kashmir.
- CIMAP is at **Lucknow**; DMAPR at **Anand**.
- Jasmine gives **concrete** by solvent.
- Artemisinin work won the Nobel Prize for **Tu Youyou**.
""",

("U15.T02.S05",): r"""
### How much to eat (ICMR-NIN, 2024; for a 2,000 kcal diet)

| Food | Grams a day |
|---|---|
| **Green leafy vegetables** | **100** |
| **Other vegetables** | **250** |
| **Roots and tubers** | 50 |
| **Fruits** | **100** |
| **World advice (WHO, FAO)** | **400 in all**, in five parts of 80 g |

- NIN: **vegetables 400 g and fruits 100 g**, about half of the plate.

### Vitamins: source and lack

| Vitamin | Name | Best plant source | Lack causes |
|---|---|---|---|
| **A** | Retinol; carotene in plants | Carrot, mango, papaya, **drumstick leaf** | **Night blindness, xerophthalmia** |
| **B₁** | Thiamine | Cashew, walnut, pea | **Beri-beri** |
| **B₂** | Riboflavin | **Bael**, papaya, leaves | Cracked lips |
| **B₃** | Niacin | Groundnut, mushroom | **Pellagra** |
| **B₆** | Pyridoxine | Banana | Skin trouble |
| **B₉** | Folic acid | **Spinach, beans** | **Anaemia; birth defects** |
| **C** | Ascorbic acid | **Aonla (600 mg/100 g), guava (about 210)** | **Scurvy** |
| **E** | Tocopherol | Nuts, avocado | Nerve damage |
| **K** | Phylloquinone | **Cabbage, spinach** | Slow clotting |

- **B and C dissolve in water**; **A, D, E, K in fat**. **B₁₂ and D are not in plants** in useful amounts.

### Minerals

- **Vitamin C with the meal helps to take in iron.** **Oxalate** (spinach) and **phytate** hold calcium and iron back.

### Other gains

| Part | Food | Good for |
|---|---|---|
| **Fibre** | Guava, leaves, peas | Gut, sugar, cholesterol |
| **Lycopene** | Tomato, watermelon | Prostate, heart |
| **Anthocyanin** | Jamun, black carrot | Eyes, vessels |
| **Sulforaphane** | Broccoli | May guard against cancer |
| **Papain, bromelain** | Papaya, pineapple | Digestion |
| **Pectin** | Apple, guava | Gut |
| **Charantin** | Bitter gourd | Blood sugar |

### Save the vitamins

1. **Wash before you cut**, not after.
2. Cut into **large** pieces just before cooking.
3. Cook covered, in little water, for a short time.
4. Use the cooking water; don't add **baking soda** (it kills B₁ and C).
5. Eat some food raw and fresh.

- **Kitchen garden:** 200 to 250 m² gives vegetables for a family of five all year.
- **Biofortified:** **Pusa Beta Kesari** cauliflower, **Bhu Sona** sweet potato (carotene), Bhu Krishna (anthocyanin), **Solapur Lal** pomegranate.
%%
- NIN advice: **400 g vegetables and 100 g fruits** a day.
- Aonla has about **600 mg** vitamin C in 100 g.
- Lack of vitamin K slows **clotting** of blood.
- Baking soda destroys vitamins **B₁ and C**.
- Orange sweet potato of CTCRI: **Bhu Sona**.
""",
}
