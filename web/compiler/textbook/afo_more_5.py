"""More book material for the short lessons of U10 (genetics), U11 (breeding) and U12 (seed).

Each entry goes in before the lesson's one-liners; text after "%%" joins the one-liners.
"""

AFO_MORE = {
("U10.T01.S01",): r"""
### Who found what

| Finding | Scientist | Year |
|---|---|---|
| **Cell** (dead cork cells) | **Robert Hooke** | **1665** |
| **Living cells, bacteria** | **Leeuwenhoek** | 1674–76 |
| **Nucleus** | **Robert Brown** | **1831** |
| **Cell theory** | **Schleiden (1838), Schwann (1839)** | |
| **Cells come from cells** | **Rudolf Virchow** | **1855** |
| **Word protoplasm** | Purkinje | 1839 |
| **Golgi body** | Camillo Golgi | 1898 |
| **Word mitochondria** | Carl Benda | 1898 |
| **Ribosome** | **George Palade** | 1955 |
| **Lysosome** | **Christian de Duve** | 1955 |
| **Fluid mosaic model** | **Singer and Nicolson** | **1972** |

### Cell wall

| Layer | Made of | Point |
|---|---|---|
| **Middle lamella** | **Calcium and magnesium pectate** | Glue between cells; dissolves when fruit ripens |
| **Primary wall** | Cellulose, hemicellulose, pectin | Thin, stretches |
| **Secondary wall** | Cellulose, **lignin**, suberin | Thick, does not stretch |

- Wall of **fungi is chitin**; of **bacteria is peptidoglycan (murein)**.

### Movement through the membrane

| Way | Energy | Example |
|---|---|---|
| **Diffusion** | No | CO₂, O₂ |
| **Osmosis** | No | Water |
| **Facilitated diffusion** | No; needs a carrier or channel | Sugar, ions |
| **Active transport** | **ATP** | Ions against the gradient |

- The membrane is a **double layer of phospholipid with proteins**.

### Skeleton of the cell

| Fibre | Protein | Work |
|---|---|---|
| **Microtubule** (25 nm) | **Tubulin** | **Spindle**, cilia |
| **Microfilament** (7 nm) | **Actin** | Cell movement |
| **Intermediate filament** (10 nm) | Keratin and others | Strength |

### Chromosome

- Named by **Waldeyer (1888)**. DNA winds round **eight histones** to make a **nucleosome** (about 200 base pairs with the linker).

| Kind by centromere | Place of centromere | Shape in anaphase |
|---|---|---|
| **Metacentric** | Middle | **V** |
| **Sub-metacentric** | Near the middle | **L** |
| **Acrocentric** | Near one end | **J** |
| **Telocentric** | At the end | **I** |

| Special chromosome | Found in | By |
|---|---|---|
| **Polytene (giant)** | Salivary gland of *Drosophila* | **Balbiani, 1881** |
| **Lampbrush** | Egg cells of amphibians | Flemming, 1882 |
| **B chromosome** | Maize, rye; extra, no main work | |

| Chromatin | Point |
|---|---|
| **Euchromatin** | Light stain, **active** |
| **Heterochromatin** | Dark stain, mostly inactive; copied late |

- **Karyotype** is the chromosome set of a species; an **idiogram** is its drawing. **Telomere** is the end cap, and **NOR** makes the nucleolus.
%%
- Cell was named by **Robert Hooke, 1665**.
- V-shaped chromosome in anaphase is **metacentric**.
- Nucleosome has **eight** histones.
- Wall of fungi is made of **chitin**.
- Spindle fibres are made of **tubulin**.
""",

("U10.T01.S02",): r"""
### DNA and chromosome count at each stage

For a plant with 2n = 14:

| Stage | DNA | Chromosomes in a cell |
|---|---|---|
| **G₁** | 2C | 14 |
| **After S, G₂** | **4C** | **14** (each with two chromatids) |
| **Anaphase of mitosis** | 4C | 28 for a moment |
| **After mitosis** | 2C | 14 |
| **After meiosis I** | 2C | **7** |
| **After meiosis II** | **1C** | **7** |

- **S phase doubles DNA, not the chromosome number.**

### Who named the stages

| Term | By |
|---|---|
| **Mitosis** | **Walther Flemming, 1882** |
| **Meiosis** | **Farmer and Moore, 1905** |
| **Interphase parts** | Howard and Pelc, 1953 |
| **Crossing over** | **T. H. Morgan** |
| **Chiasma** | **Janssens, 1909** |
| **Synaptonemal complex** | Moses, 1956 |

### Prophase I and metaphase I in detail

- Meiosis in plants takes place in **pollen mother cells** and the **megaspore mother cell**.

### How many divisions?

$$\text{Cells after n mitoses} = 2^n$$

$$\text{Meioses for N seeds} = N + \frac{N}{4}$$

One pollen mother cell gives **four** pollen grains, but one megaspore mother cell gives only **one** egg.

**Worked example (meiosis):** for 100 seeds, 100 divisions for eggs + 25 for pollen = **125**.

**Worked example (mitosis):** 128 cells come from one cell in **7** rounds, as 2⁷ = 128.

### Checks and poisons

| Check point | Asks |
|---|---|
| **G₁ to S** | Is the cell big and healthy? |
| **G₂ to M** | Is DNA fully copied? |
| **Metaphase** | Is each chromosome tied to the spindle? |

| Agent | Effect |
|---|---|
| **Colchicine** | Stops spindle; cells wait at metaphase |
| **Taxol** | Spindle can't break down |
| **8-hydroxyquinoline, PDB** | Shorten chromosomes for counting |
| **Acetocarmine, Feulgen** | Stain chromosomes |

- **Fixative:** ethanol and acetic acid **3:1** (Carnoy or Farmer's fluid).
- **Amitosis** is direct splitting without a spindle.
- **Cytokinesis**: **cell plate** from the centre out in plants; **furrow** from outside in animals.

### Value of meiosis

- Keeps the chromosome number the same from parent to child, and makes new gene mixtures by **crossing over** and **independent assortment**.
- Kinds of gametes from n pairs = **2ⁿ**. With n = 7 there are **128**.
%%
- 100 seeds need **125** meiotic divisions.
- Chiasmata are seen best in **diplotene**.
- S phase doubles **DNA**, not chromosomes.
- Plant cells divide by a **cell plate**.
- Mitosis was named by **Flemming**.
""",

("U10.T01.S04",): r"""
### Proof that DNA is the genetic material

| Year | Scientist | Work |
|---|---|---|
| **1869** | **Friedrich Miescher** | Finds nuclein in pus cells |
| **1928** | **Frederick Griffith** | **Transformation** in *Streptococcus pneumoniae* |
| **1944** | **Avery, MacLeod, McCarty** | The changing material is **DNA** |
| **1952** | **Hershey and Chase** | Phage T2 with **³²P and ³⁵S**; DNA goes in |
| **1953** | **Watson and Crick** | Double helix |
| **1957** | Fraenkel-Conrat | **RNA** is the genetic material of tobacco mosaic virus |
| **1958** | **Meselson and Stahl** | Copying is **semi-conservative**, with ¹⁵N |

### Size of B-DNA

| Measure | Value |
|---|---|
| **Width** | 20 Å (2 nm) |
| **One turn** | **34 Å (3.4 nm)** |
| **Gap between base pairs** | 3.4 Å |
| **Base pairs in a turn** | **10** |

**Worked example (Chargaff):** if A is 20%, T is also 20%. G + C = 60%, so **G = 30% and C = 30%**.

**Worked example (length):** 3,000 base pairs × 0.34 nm = **1,020 nm**.

### Copying of DNA

| Enzyme | Work |
|---|---|
| **Helicase** | Opens the helix |
| **Topoisomerase (gyrase)** | Removes twist |
| **Primase** | Makes RNA primer |
| **DNA polymerase III** | Adds bases in the **5′ → 3′** direction |
| **DNA polymerase I (Kornberg, 1956)** | Removes the primer |
| **Ligase** | Joins **Okazaki fragments** |

- **Leading strand** grows without a break; **lagging strand** grows in pieces.

### From gene to protein

**DNA → (transcription) → RNA → (translation) → protein.** This **central dogma** is by **Crick (1958)**. **Reverse transcriptase** (Temin, Baltimore, 1970) makes DNA from RNA.

| RNA polymerase | Makes |
|---|---|
| **I** | rRNA |
| **II** | **mRNA** |
| **III** | tRNA, 5S rRNA |

- **Work on mRNA** in higher cells: **5′ cap, poly-A tail, splicing**.

### Genetic code

| Property | Meaning |
|---|---|
| **Triplet** | Three bases; **64 codons** |
| **Sense, stop** | **61 and 3** |
| **Start** | **AUG** (methionine) |
| **Stop** | **UAA (ochre), UAG (amber), UGA (opal)** |
| **Degenerate** | One amino acid can have many codons |
| **Non-overlapping, no comma, universal** | |

- Broken by **Nirenberg, Khorana and Holley (Nobel Prize, 1968)**. **Wobble hypothesis: Crick, 1966**.

### Lac operon (Jacob and Monod, 1961)

| Part | Work |
|---|---|
| **i** | Makes the repressor |
| **p, o** | Promoter, operator |
| **z, y, a** | **β-galactosidase, permease, transacetylase** |

- **Lactose** removes the repressor and turns the genes on: an **inducible** operon. **Tryptophan** operon is **repressible**.

### Point mutation

| Kind | Change |
|---|---|
| **Transition** | Purine to purine, or pyrimidine to pyrimidine |
| **Transversion** | Purine to pyrimidine or back |
| **Frame shift** | A base is added or lost |
| **Mis-sense, non-sense, silent** | New amino acid; stop; no change |
%%
- DNA was proved as genetic material by **Avery, MacLeod and McCarty, 1944**.
- Start codon is **AUG**; stop codons are **UAA, UAG, UGA**.
- Semi-conservative copying: **Meselson and Stahl**.
- mRNA is made by **RNA polymerase II**.
- Genetic code has **64** codons.
""",

("U10.T02.S03",): r"""
### Structural changes in detail

| Change | Breaks | In pairing at meiosis | Effect |
|---|---|---|---|
| **Terminal deletion** | One | Loose end | **Pseudodominance**: a recessive gene shows |
| **Interstitial deletion** | Two | **Loop** | Often lethal when both are lost |
| **Tandem duplication** | | Loop | ABC**BC**D |
| **Reverse duplication** | | Loop | ABC**CB**D |
| **Inversion** | Two | **Inversion loop** | Fewer recombinants |
| **Translocation** | Two | **Cross shape; ring or chain of four** | **Semi-sterility** |

- **Pseudodominance** helps to map genes. **Cri-du-chat** in humans is a deletion in **chromosome 5**.
- **McClintock** found the **breakage-fusion-bridge cycle** in maize.

| Inversion | Centromere | Product of crossing over |
|---|---|---|
| **Paracentric** | **Outside** the turned part | **Dicentric bridge and acentric fragment** |
| **Pericentric** | **Inside** | Duplications and deletions; no bridge |

### Way of parting in a translocation

| Way | Gametes |
|---|---|
| **Alternate** | **Fertile** |
| **Adjacent-1, adjacent-2** | Sterile |

- So about **half** the pollen is sterile. *Oenothera* and *Rhoeo* live as permanent translocation heterozygotes.
- **Robertsonian translocation**: two acrocentric chromosomes join at the centromere.
- **Use:** wheat got **rust resistance (1B/1R from rye)** by a translocation: *Lr26, Sr31, Yr9*.

### Numerical changes

- Number of possible primary trisomics or monosomics = **n**. Rice has **12** primary trisomics; wheat has **21** monosomics.

| Trisomic | Extra chromosome |
|---|---|
| **Primary** | Same as a normal one |
| **Secondary** | **Isochromosome** (both arms alike) |
| **Tertiary** | Made of two different chromosomes |

- Cause: **non-disjunction** (Bridges, 1916). *Datura* trisomics were studied by **Blakeslee**.

**Worked example (trisomic ratio):** AAa plant is selfed and extra-chromosome pollen fails. Eggs with only *a* are 1/6, pollen with *a* is 1/3, so aa = 1/18. Ratio = **17:1** in place of 3:1.

### Man and animals

| Condition | Change |
|---|---|
| **Down syndrome** | Trisomy **21** |
| **Klinefelter** | **XXY** (47) |
| **Turner** | **XO** (45) |
| **Edwards, Patau** | Trisomy 18, 13 |
%%
- Recessive gene showing after a deletion is **pseudodominance**.
- Rye segment in wheat is the **1B/1R** translocation.
- Rice has **12** primary trisomics.
- Trisomics of *Datura* were studied by **Blakeslee**.
- Non-disjunction gives **aneuploids**.
""",

("U10.T02.S05",): r"""
### Ploidy of crops

| Crop | 2n | Ploidy | Kind |
|---|---|---|---|
| **Potato** | **48** | 4x | Autotetraploid |
| **Banana (Cavendish)** | **33** | 3x | Triploid, AAA |
| **Lucerne** | 32 | 4x | Autotetraploid |
| **Sugarcane** (*S. officinarum*) | **80** | 8x | High polyploid |
| **Groundnut** | **40** | 4x | Allotetraploid, AABB |
| **Tobacco** | **48** | 4x | *N. sylvestris* × *N. tomentosiformis* |
| **Upland cotton** | **52** | 4x | AADD |
| **Desi cotton** | 26 | 2x | AA |
| **Oat** | 42 | 6x | AACCDD |
| **Bread wheat** | **42** | 6x | AABBDD |

### Triangle of U (Nagaharu U, 1935)

| Species | Genome | 2n |
|---|---|---|
| *Brassica rapa* (toria, sarson) | AA | **20** |
| *B. nigra* (black mustard) | BB | **16** |
| *B. oleracea* (cabbage group) | CC | **18** |
| *B. juncea* (raya) | **AABB** | **36** |
| *B. napus* (gobhi sarson) | **AACC** | **38** |
| *B. carinata* (Ethiopian mustard) | **BBCC** | **34** |

### Making of wheat

*Triticum urartu* (AA) × a wild grass near *Aegilops speltoides* (BB) → **emmer, durum (AABB, 28)**.

Emmer (AABB) × *Aegilops tauschii* (DD) → **bread wheat (AABBDD, 42)**.

### Auto and allo compared

| Point | **Autopolyploid** | **Allopolyploid** |
|---|---|---|
| Genomes | Same (AAAA) | **Different (AABB)** |
| Pairing | Multivalents | **Bivalents** |
| Fertility | Lower | **High when even** |
| Size | **Gigas**: big leaf, seed and stomata | Mix of parents |
| Use | Fodder, roots, flowers | New species |

### Doubling by colchicine

| Part treated | Dose |
|---|---|
| **Seed** | 0.05 to 0.2%, a few hours to days |
| **Shoot tip, bud** | 0.1 to 0.5% drops or cotton |

- Colchicine is from *Colchicum autumnale*; use on plants by **Blakeslee and Avery (1937)**.

### Triticale and others

- First triticale: **Rimpau, 1890**. Triticale has high **lysine**, but shrivelled grain.
- **Seedless watermelon:** 4x (female) × 2x (male) → 3x seed. It needs a **diploid plant nearby** for pollen.

### Haploids

- Made by **anther culture** (**Guha and Maheshwari, 1964**, *Datura*), by **bulbosum method** in barley and by **CENH3** change. Doubling gives **pure lines in one step**.
%%
- *Brassica juncea* is **AABB, 2n = 36**.
- *Brassica napus* is **AACC, 2n = 38**.
- Raphanobrassica was made by **Karpechenko**.
- Potato is an **autotetraploid**, 2n = 48.
- Anther culture was first done in *Datura* by **Guha and Maheshwari**.
""",

("U10.T03.S01",): r"""
### Quantitative and qualitative traits

| Point | **Qualitative** | **Quantitative** |
|---|---|---|
| Genes | One or few (**oligogenes**) | Many (**polygenes**) |
| Classes | Clear | Smooth range |
| Environment | Little effect | **Large effect** |
| Study | Ratios, chi-square | **Mean, variance** |
| Example | Flower colour | **Yield, height** |

- **Nilsson-Ehle (1908)**: red grain of wheat, **15:1 and 63:1**. **East (1916)**: tobacco flower length. **Multiple-factor theory**: many small genes add up.

### Parts of variance

$$V_P = V_G + V_E + V_{GE} \qquad V_G = V_A + V_D + V_I$$

| Part | Meaning | Used by |
|---|---|---|
| **Additive (A)** | Average effect of each allele | **Selection** |
| **Dominance (D)** | Aa differs from the mean of AA and aa | Hybrids |
| **Epistasis (I)** | Genes acting on genes; only A × A is fixable | |

### From an ANOVA table

$$V_g = \frac{MS_g - MS_e}{r} \qquad V_p = V_g + MS_e$$

**Worked example (heritability):** MS of varieties = 50, error MS = 10, replications = 4. $V_g$ = 40 ÷ 4 = **10**. $V_p$ = 10 + 10 = **20**. H² = 10 ÷ 20 = **50%**. Genetic advance = 2.06 × √20 × 0.5 = **4.6 units**.

### From parents and offspring

| Relatives | h² is |
|---|---|
| **Offspring on one parent** | **2 × b** |
| **Offspring on mid-parent** | **b** |
| **Half sibs** | **4 × t** |
| **Full sibs** | About 2 × t; can be too high |

### Response to selection

$$R = h^2 S$$

S is the selection differential: mean of chosen parents − mean of all.

**Worked example (response):** herd mean 10 L, chosen cows 15 L, h² = 0.30. R = 0.30 × 5 = **1.5 L**. The next generation gives about 11.5 L.

| Share selected | K |
|---|---|
| **1%** | 2.64 |
| **5%** | **2.06** |
| **10%** | 1.76 |
| **20%** | 1.40 |

### Coefficients of variation

$$GCV = \frac{\sqrt{V_g}}{\text{mean}} \times 100 \qquad PCV = \frac{\sqrt{V_p}}{\text{mean}} \times 100$$

- GCV classes: **below 10% low, 10 to 20% middle, above 20% high**.

### Stability of varieties

| Model | Rule |
|---|---|
| **Finlay and Wilkinson (1963)** | Regression on environment mean |
| **Eberhart and Russell (1966)** | Best variety: **high mean, b = 1, S²d = 0** |
| **AMMI, GGE biplot** | Picture of G × E |

- **Path analysis** (**Sewall Wright, 1921**; plants: **Dewey and Lu, 1959**) splits a correlation into direct and indirect effects.
- **Heritability is not fixed:** it changes with the population, place and year.
%%
- Response to selection R = **h² × S**.
- Stable variety: high mean, **b = 1**, deviation near zero.
- Path analysis was given by **Sewall Wright**.
- h² = **twice** the regression of offspring on one parent.
- Red grain in wheat: **Nilsson-Ehle**.
""",

("U10.T03.S03",): r"""
### Marks of cytoplasmic inheritance

1. **Reciprocal crosses differ**.
2. Trait comes from the **mother**.
3. No Mendelian ratio in F₂.
4. Trait stays even when the nucleus is changed by back crosses.

| *Mirabilis* branch used as female | Offspring |
|---|---|
| **Green** | Green |
| **White** | White (die) |
| **Variegated** | **Green, white and variegated** |

- The pollen parent has **no effect**.

| Organelle DNA | Size | Shape |
|---|---|---|
| **Chloroplast** | About 120 to 160 kb | Circular |
| **Plant mitochondria** | 200 to 2,500 kb | Circular and others; cause of **CMS** |

### Maternal effect in snails

- Shell coiling of *Limnaea*: **dextral (D)** over **sinistral (d)**. The **mother's genes** decide the coil, not the child's own. A **dd** mother has all sinistral young.

| Point | **Cytoplasmic inheritance** | **Maternal effect** |
|---|---|---|
| Gene in | Organelle | **Mother's nucleus** |
| Lasts | Always | **One generation** |

### Sex-linked traits

| Trait | Species | Found by |
|---|---|---|
| **White eye** | *Drosophila* | **T. H. Morgan, 1910** |
| **Colour blindness, haemophilia** | Man | X-linked recessive |
| **Barred feathers** | Poultry | Z-linked; tells sex of chicks |

**Worked example (colour blindness):** carrier mother (XX^c) × normal father (XY): half of the **sons** are colour blind; half of the daughters are carriers; no daughter is colour blind.

### Genic balance theory (Bridges, 1921)

| X : A ratio | Sex in *Drosophila* |
|---|---|
| **0.5** | Male |
| **0.67** | Intersex |
| **1.0** | Female |
| **1.5** | Super female |
| **0.33** | Super male |

### Sex in plants

| Plant | System |
|---|---|
| *Melandrium (Silene)* | XX female, XY male; **Y** decides |
| **Papaya** | One gene with M₁, M₂, m; **M₁M₁ dies** |
| **Asparagus, date palm** | XX and XY |
| **Hemp, spinach** | XX and XY |

- **Barr bodies = number of X − 1.** Normal woman has **one**, XXY man has one.
%%
- White eye of *Drosophila*: **T. H. Morgan, 1910**.
- Female *Drosophila* has X : A = **1**.
- Number of Barr bodies = **X − 1**.
- Baldness is **sex-influenced**; milk is **sex-limited**.
- Shell coil of *Limnaea* follows the **mother's** genes.
""",

("U11.T00.S01",): r"""
### Methods in one table

| Method | Crop group | Key fact |
|---|---|---|
| **Pure line** | Self | **Johannsen, 1903**, Princess bean |
| **Mass selection** | Both | Oldest; many good plants mixed |
| **Pedigree** | Self | Selection from **F₂** with records |
| **Bulk** | Self | **Nilsson-Ehle, 1908**; nature selects |
| **Single seed descent** | Self | **Goulden, 1939**; fast |
| **Back cross** | Both | **Harlan and Pope, 1922**; one gene moves |
| **Recurrent selection** | Cross | Repeated cycles; **Hull, 1945** |
| **Synthetic** | Cross | Lines tested for GCA; **Hayes and Garber, 1919** |
| **Composite** | Cross | Mixture not tested for GCA |
| **Hybrid** | Cross, some self | Uses heterosis |

### Male sterility

| Type | Genes in | Point |
|---|---|---|
| **GMS** | Nucleus (ms ms) | Half the plants must be pulled out |
| **CMS** | Cytoplasm (S) | All offspring are sterile; for flowers, onion bulbs |
| **CGMS** | Both | **A × B keeps A; A × R gives the hybrid** |
| **TGMS, PGMS** | Nucleus, changed by heat or day length | **Two-line** rice hybrid |

| CMS source | Crop |
|---|---|
| **WA (wild abortive)** | Rice |
| **Texas (T)** | Maize; hit by leaf blight in **1970** |
| **Tift 23A** | **Bajra** |
| **Milo (A₁)** | **Sorghum** |
| **PET-1** | Sunflower |
| *G. harknessii* | Cotton |

### Heterosis

$$\text{Over mid-parent (\%)} = \frac{F_1 - MP}{MP} \times 100$$

$$\text{Heterobeltiosis (\%)} = \frac{F_1 - BP}{BP} \times 100$$

$$\text{Standard heterosis (\%)} = \frac{F_1 - \text{check}}{\text{check}} \times 100$$

**Worked example (heterosis):** parents 40 and 50 q, F₁ 60 q, check 55 q. Mid-parent 45: **33.3%**. Better parent: **20%**. Standard: **9.1%**.

| Theory | By |
|---|---|
| **Dominance** | **Davenport (1908), Bruce, Keeble and Pellew** |
| **Over-dominance** | **Shull and East (1908)** |

- Word **heterosis**: **G. H. Shull, 1914**.

### First hybrids of India

| Crop | Hybrid | Year |
|---|---|---|
| **Maize** | Ganga 1, Deccan | **1961** |
| **Sorghum** | **CSH 1** | **1964** |
| **Bajra** | **HB 1** | **1965** |
| **Cotton** | **H 4** (C. T. Patel); first in the world | **1970** |
| **Arhar** | **ICPH 8** | **1991** |
| **Rice** | APHR 1, CORH 1 | **1994** |
%%
- World's first cotton hybrid: **H 4, 1970**, by **C. T. Patel**.
- CMS of bajra: **Tift 23A**; of sorghum: **Milo**; of rice: **WA**.
- Heterosis over the better parent is **heterobeltiosis**.
- Word heterosis: **Shull, 1914**.
""",

("U12.T01.S04",): r"""
### Ways to test variety purity

| Method | Time | Point |
|---|---|---|
| **Look at seed** | Minutes | Size, colour, awn |
| **Chemical test** | Hours | **Phenol test** (wheat, rice), **NaOH** (wheat), **KOH-bleach** (sorghum) |
| **Protein bands (SDS-PAGE)** | 1 to 2 days | |
| **Grow-out test** | **A full season** | Official test for hybrids |
| **DNA markers (SSR, SNP)** | **2 to 3 days** | Seed or leaf; no effect of season |

$$\text{Genetic purity (\%)} = \frac{\text{true plants}}{\text{total plants}} \times 100$$

**Worked example (purity):** 400 plants with 6 off-types: 394 ÷ 400 × 100 = **98.5%**. A foundation seed lot that needs 99% fails.

| Seed class | Genetic purity (least) |
|---|---|
| **Breeder** | 100% |
| **Foundation** | **99%** |
| **Certified (variety)** | **98%** |
| **Certified hybrid** | **95%**; cotton 90%, castor 85% |

### Hybrid check by SSR

- Female shows band A and male shows band B. A true hybrid shows **both A and B**. A seed with only A is a **selfed female**.

| Standard use | Marker |
|---|---|
| **Basmati mixture test** | SSR; limit for non-Basmati grain in exports is **7%** |
| **Bt gene test** | PCR, **strip (ELISA)** test |
| **Cotton, rice, maize hybrids** | SSR |

### Extraction of plant DNA

| Chemical | Work |
|---|---|
| **CTAB** | Breaks membranes |
| **EDTA** | Holds Mg²⁺, stops DNase |
| **Tris** | Keeps pH 8 |
| **Chloroform : isoamyl alcohol (24:1)** | Takes out protein |
| **Isopropanol, ethanol** | Brings DNA down |
| **A₂₆₀/A₂₈₀ = 1.8** | Pure DNA |

- Gel stain: **ethidium bromide** (seen in UV light).

### Four different acts on a variety

| Act | Meaning | By |
|---|---|---|
| **Release** | Fit to be grown | State or central variety committee |
| **Notification** | Under **Section 5, Seeds Act** | Centre |
| **Registration (PPV&FR)** | **Ownership right** | PPV&FR Authority |
| **Certification** | A **seed lot** meets the standard | State seed certification agency |

- A variety can be certified **only after notification**.

### Steps of PPV&FR registration

**Apply with a name → check → DUS test (two similar seasons) → notice in the Plant Variety Journal → objections (3 months) → certificate.**

| Test | Asks |
|---|---|
| **Distinct** | Differs in at least **one** main trait |
| **Uniform** | Plants look alike |
| **Stable** | Same after repeated growing |
| **Novel** | Not sold earlier than the limit |

- First variety class to be taken up covered **12 crops in 2007**.
- **Germplasm registration** at **NBPGR** is for unusual lines and gives credit, not ownership.
%%
- Certified hybrid seed needs **95%** genetic purity in most crops.
- Pure DNA has A₂₆₀/A₂₈₀ near **1.8**.
- True hybrid shows bands of **both** parents in SSR.
- Only a **notified** variety can be certified.
- Official field test of purity is the **grow-out test**.
""",

("U12.T02.S01",): r"""
### Public and private compared

| Point | **Public** | **Private** |
|---|---|---|
| Aim | Service, food security | Profit |
| Crops | **Wheat, rice, pulses, groundnut** (low value, large bulk) | **Hybrid maize, bajra, cotton, vegetables** |
| Bodies | ICAR, SAUs, **NSC**, state corporations | Mahyco, Nuziveedu, Rasi, Kaveri, Bayer, Syngenta |
| Strength | Breeder seed, reach | Speed, packing, dealers |
| Weak point | Slow, old varieties | Costly; leaves out poor areas |

- The private share of quality seed is **more than 60%** today.

### Seed chain

| Class | Made by | Tag |
|---|---|---|
| **Nucleus** | Breeder | None |
| **Breeder** | ICAR, SAU | **Golden yellow** |
| **Foundation** | NSC, state bodies | **White** |
| **Certified** | Growers | **Azure blue** |
| **Truthfully labelled** | Company | Opal green |

### Seed replacement rate

$$SRR\ (\%) = \frac{\text{Area sown with quality seed}}{\text{Total area}} \times 100$$

| Crop group | Wanted SRR |
|---|---|
| **Self-pollinated** | **33%** |
| **Cross-pollinated** | **50%** |
| **Hybrid** | **100%** |

### Seed multiplication ratio

| Crop | Ratio (1 to) |
|---|---|
| **Wheat** | 20 |
| **Paddy** | 80 to 100 |
| **Maize** | 80 |
| **Bajra** | 200 |
| **Sorghum** | 160 |
| **Groundnut** | **8** |
| **Gram** | 10 |
| **Soybean** | 16 |

**Worked example (seed chain):** 1,000 q of certified wheat seed needs 1,000 ÷ 20 = **50 q** foundation seed, and that needs 50 ÷ 20 = **2.5 q** breeder seed.

### Programmes and laws

| Item | Year |
|---|---|
| **National Seed Project** | 1976–77 |
| **Seeds (Control) Order** | **1983** |
| **New Policy on Seed Development** | 1988 |
| **National Seeds Policy** | **2002** |
| **Seed Village Programme** | 2005-06 |
| **Sub-Mission on Seeds and Planting Material** | 2014-15 |
| **SATHI portal** | 2023; tracks seed by QR code |
| **BBSSL** (co-operative seed) | 2023 |

### Marketing plan for seed

| P | For seed |
|---|---|
| **Product** | Pure, high germination, treated, small packs |
| **Price** | Cost + quality + rival's price |
| **Place** | Dealer close to the village **before sowing** |
| **Promotion** | **Demonstration plots**, field days, word of mouth |

| Channel | Path |
|---|---|
| **Private** | Company → distributor → dealer → farmer |
| **Public** | NSC → state corporation → PACS → farmer |

- Trouble spots: **fake (spurious) seed, old varieties, short selling season, stock left over, bad weather at harvest**.
- **Informal system** (own seed, exchange) still gives most seed of groundnut, potato and pulses. **Contract growers** get a price above the market.
%%
- SRR wanted for self-pollinated crops is **33%**, for hybrids **100%**.
- Groundnut has a low seed multiplication ratio: **1:8**.
- Tag of certified seed is **azure blue**.
- Seeds (Control) Order: **1983**.
- Seed tracking portal: **SATHI**.
""",

("U12.T02.S02",): r"""
### World steps on IPR

| Year | Event |
|---|---|
| **1883** | **Paris Convention** (industrial property) |
| **1886** | **Berne Convention** (copyright) |
| **1961** | **UPOV** |
| **1967** | **WIPO**, Geneva |
| **1970** | Patent Co-operation Treaty |
| **1995** | **TRIPS** (WTO) |
| **24 May 2024** | WIPO treaty on patents, **genetic resources and folk knowledge** |

### Patent

- An invention must be **new, not obvious, and useful in industry**.

| Can't be patented in India | Section |
|---|---|
| **Method of agriculture or horticulture** | **3(h)** |
| **Plants, animals, seeds, varieties** | **3(j)** |
| **Folk knowledge** | **3(p)** |

- **Can be patented:** machines, pesticides, a microbe that man has changed. The first patent on a living microbe went to **Ananda Chakrabarty (USA, 1980)**. **Budapest Treaty**: microbe is kept in a bank (**MTCC, Chandigarh**).

### Farmers' rights in the PPV&FR Act

| Right | Point |
|---|---|
| **Seed** | Save, use, sow, exchange, share, sell (**unbranded**) |
| **Register** | Own varieties; no fee |
| **Reward** | Gene saviour awards |
| **Pay for failure** | Claim when the seed does not perform as told |
| **Innocent use** | No penalty when the farmer did not know |
| **Compulsory licence** | After **3 years**, if seed is not there at a fair price |

### Geographical indications of farm goods

| GI | State |
|---|---|
| **Darjeeling tea** | West Bengal |
| **Naga Mircha (king chilli)** | Nagaland |
| **Kashmir saffron** | Jammu and Kashmir |
| **Bhalia wheat** | Gujarat |
| **Kalanamak rice** | Uttar Pradesh |
| **Gir Kesar mango** | Gujarat |
| **Shahi litchi, Mithila makhana** | Bihar |
| **Coorg orange, Mysore betel leaf** | Karnataka |
| **Lakadong turmeric** | Meghalaya |
| **Malabar pepper, Navara rice** | Kerala |

- GI belongs to a **group of producers**, not to one person. **Basmati** GI is held by **APEDA** (2016).
%%
- Farm methods can't be patented: **Section 3(h)**.
- GI Act came into force on **15 September 2003**.
- First patent on a living microbe: **Chakrabarty**.
- Basmati GI is held by **APEDA**.
- GI lasts **10 years** and can be renewed.
""",

("U12.T02.S03",): r"""
### Promises made in the Agreement on Agriculture

- **Base period** for support prices is **1986–88**. **Tariffication** turned quotas into tariffs. Least developed countries made no cuts.

### AMS

$$AMS = (\text{Support price} - \text{External reference price}) \times \text{Eligible production}$$

**Worked example (AMS):** support price ₹2,000/q, reference price ₹1,500/q, eligible grain 100 lakh q. AMS = 500 × 100 lakh = ₹500 crore. If the crop is worth ₹6,000 crore, this is **8.3%**, below India's **10%** limit.

[[end]]

- India says the 1986–88 reference price is **too old**. India told the WTO that it crossed 10% for **rice**, and used the **peace clause**.

### Safety and standards

- **Article 27.3(b)** of TRIPS asks for plant variety protection by patent, a **sui generis** law, or both. India chose its **own law**.

### India's farm trade

| Exports | Imports |
|---|---|
| **Rice (largest exporter), sea food, buffalo meat, spices, sugar, cotton** | **Edible oil, pulses, fresh fruits, cashew** |

- India's **bound tariffs**: about **100%** raw goods, **150%** processed, **300%** most edible oils.
- India's ways to gain: **better quality, fewer residues, cold chain, grading, tests, GI, and defence tools** (anti-dumping, safeguard duty).
- **WTO Director-General: Ngozi Okonjo-Iweala** (since 1 March 2021). Members: **166**.
%%
- Reference prices in the AoA are of **1986–88**.
- Peace clause came from **Bali, 2013**.
- Export subsidies were ended at **Nairobi, 2015**.
- GI is covered by **Articles 22 to 24** of TRIPS.
- PM-KISAN type direct income help sits in the **green** box.
""",
}
