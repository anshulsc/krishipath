"""AFO-book style chapter: cell biology and genetics (U10).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts GBPR111, GPBR112, GPBR212
(www.eagri.org) and U10*-*.txt in book_build/01_sources/text.
"""

GENETICS_HISTORY = r"""
### Who found what in genetics

| Scientist | Work | Year |
|---|---|---|
| **Robert Hooke** | Saw and named the cell in cork | 1665 |
| **Robert Brown** | Nucleus | 1831 |
| **Schleiden and Schwann** | Cell theory | 1838-39 |
| **Gregor Mendel** | Laws of heredity, on pea; **father of genetics** | 1866 (published) |
| **Friedrich Miescher** | Nuclein (DNA) | 1869 |
| **Walther Flemming** | Named mitosis | 1882 |
| **Waldeyer** | Word **chromosome** | 1888 |
| **de Vries, Correns, Tschermak** | Found Mendel's work again | **1900** |
| **Sutton and Boveri** | Chromosome theory of heredity | 1902-03 |
| **Bateson** | Words **genetics**, allele, homozygote, heterozygote | 1905 |
| **Farmer and Moore** | Word **meiosis** | 1905 |
| **Johannsen** | Words **gene, genotype, phenotype**; pure line | 1909, 1903 |
| **T. H. Morgan** | Linkage and sex linkage in *Drosophila* | 1910 |
| **Sturtevant** | First linkage map | 1913 |
| **H. J. Muller** | Mutation by **X-rays** in *Drosophila* | **1927** |
| **L. J. Stadler** | X-ray mutation in **barley and maize** | 1928 |
| **Griffith** | Transformation in *Pneumococcus* | 1928 |
| **Beadle and Tatum** | One gene, one enzyme (*Neurospora*) | 1941 |
| **Avery, MacLeod, McCarty** | DNA is the genetic material | 1944 |
| **Barbara McClintock** | **Jumping genes** in maize | 1950 |
| **Hershey and Chase** | DNA proof with phage | 1952 |
| **Watson and Crick** | **Double helix** of DNA | **1953** |
| **Meselson and Stahl** | Semi-conservative replication | 1958 |
| **Jacob and Monod** | *lac* operon | 1961 |
| **Nirenberg, Khorana, Holley** | Genetic code | Nobel 1968 |

### Terms and ratios

| Term | Meaning |
|---|---|
| **Allele** | One of the forms of a gene at the same place (locus) |
| **Homozygous** | Two like alleles (TT) |
| **Heterozygous** | Two unlike alleles (Tt) |
| **Back cross** | F₁ × either parent |
| **Test cross** | F₁ × **recessive** parent |
| **Phenocopy** | Environment copies the effect of a gene |

| Cross or gene action | F₂ ratio |
|---|---|
| Monohybrid | 3 : 1 |
| Dihybrid | **9 : 3 : 3 : 1** |
| Monohybrid test cross | 1 : 1 |
| Dihybrid test cross | 1 : 1 : 1 : 1 |
| **Incomplete dominance** (*Mirabilis*) | **1 : 2 : 1** |
| **Complementary** (sweet pea flower) | **9 : 7** |
| **Supplementary or recessive epistasis** | **9 : 3 : 4** |
| **Dominant epistasis** (summer squash) | **12 : 3 : 1** |
| **Inhibitory** | **13 : 3** |
| **Duplicate** (shepherd's purse) | **15 : 1** |
| **Polymeric (additive)** | **9 : 6 : 1** |
| **Lethal gene** | 2 : 1 |

### One-liners: genetics

- The word **genetics** was given by **Bateson**; the word **gene** by **Johannsen**.
- Mendel worked on **pea** (*Pisum sativum*) with **seven** characters.
- Forms of the same gene are **alleles**.
- Test cross is with the **recessive** parent.
- ABO blood group shows **multiple alleles and codominance**.
"""

CELL = r"""
### The cell

The **cell (कोशिका)** is the smallest living unit. **Virchow (1855)** said that every cell comes from a cell: *omnis cellula e cellula*.

| Point | Prokaryote | Eukaryote |
|---|---|---|
| Nucleus | No true nucleus | **True nucleus** |
| DNA | **Circular**, without histone | Linear, with **histone** |
| Ribosome | **70S** (50S + 30S) | **80S** (60S + 40S) |
| Membrane-bound organelles | Absent | Present |
| Division | Binary fission | Mitosis, meiosis |
| Example | Bacteria, blue-green algae | Plants, animals, fungi |

| Point | Plant cell | Animal cell |
|---|---|---|
| Cell wall | **Cellulose** | None |
| Plastids | Present | Absent |
| Vacuole | One, large | Small |
| Centriole | Absent in higher plants | **Present** |
| Stored food | Starch | Glycogen |

[[fig]]

### Organelles

| Organelle | Work | Note |
|---|---|---|
| **Nucleus** | Controls the cell | Robert Brown |
| **Nucleolus** | Makes **rRNA and ribosomes** | |
| **Mitochondrion** | **ATP**, respiration | **Power house**; own DNA, 70S ribosome |
| **Chloroplast** | **Photosynthesis** | Own DNA, 70S ribosome; grana and stroma |
| **Ribosome** | **Protein** synthesis | Palade; no membrane |
| **Endoplasmic reticulum** | Rough: protein; smooth: fat | Porter |
| **Golgi body** | Packs and sends out | Dictyosome in plants |
| **Lysosome** | Digests | **Suicide bag**; de Duve |
| **Peroxisome** | **Photorespiration** | |
| **Glyoxysome** | Turns fat to sugar in oilseeds | |
| **Vacuole** | Storage, turgor | Membrane is the **tonoplast** |
| **Plasmodesmata** | Links between plant cells | |

- The membrane follows the **fluid mosaic model** of **Singer and Nicolson (1972)**.
- The middle lamella is made of **calcium pectate**.
- **Leucoplasts** store food: **amyloplast** starch, **elaioplast** fat, **aleuroplast** protein.

### One-liners: the cell

- Power house of the cell: **mitochondrion**.
- Suicide bag: **lysosome**.
- Protein factory: **ribosome**.
- Prokaryotes have **70S** ribosomes.
- Mitochondria and chloroplasts have their **own DNA**.
"""

CELL_CYCLE = r"""
### Cell cycle

| Phase | What happens | DNA |
|---|---|---|
| **G₁** | Growth, RNA and protein; most variable in length | 2C |
| **S** | **DNA is copied** | 2C to 4C |
| **G₂** | Protein for the spindle | 4C |
| **M** | Division | Back to 2C |

- **G₁ + S + G₂ = interphase**. **Howard and Pelc** named the phases in **1953**.
- Cells that stop dividing are in **G₀**.
- **Cyclins and cyclin-dependent kinases** drive the cycle. Main checkpoints are G₁/S and G₂/M.

[[fig]]

### Mitosis (equational division)

| Stage | Key event |
|---|---|
| **Prophase** | Chromosomes become thick; nucleolus goes |
| **Metaphase** | Chromosomes on the **equator**; **best stage to count and study them** |
| **Anaphase** | Centromeres split; chromatids go to the poles; shapes V, L, J, I |
| **Telophase** | Two nuclei form |

- **Colchicine** stops the spindle and holds cells at metaphase.
- Root tips are the usual material for mitosis.

[[fig]]

### Meiosis (reductional division)

| Stage | Event | Look |
|---|---|---|
| **Leptotene** | Threads appear | Beads on a string |
| **Zygotene** | **Synapsis**; synaptonemal complex forms | Bivalents |
| **Pachytene** | **Crossing over** between non-sister chromatids; recombinase | Four strands (tetrad) |
| **Diplotene** | Pairs pull apart; **chiasmata** seen | X shapes |
| **Diakinesis** | Chiasmata move to the ends; nucleolus goes | Short and thick |
| **Metaphase I** | Bivalents at the plate | |

**Memory aid:** **L**azy **Z**ebra **P**ushes **D**irty **D**ishes: Leptotene, Zygotene, Pachytene, Diplotene, Diakinesis.

| Point | Mitosis | Meiosis |
|---|---|---|
| Place | Body cells | Reproductive cells |
| Divisions | One | Two |
| Daughter cells | **2, same as parent** | **4, half the chromosomes** |
| Crossing over | No | **Yes** |

[[fig]]

**Worked example (Number of divisions):** How many meiotic divisions give 100 maize seeds? One pollen mother cell gives 4 pollen grains, so 100 pollen need 25 divisions. One egg needs 1 division, so 100 eggs need 100.

$$25 + 100 = 125$$

### One-liners: cell division

- DNA is copied in the **S** phase.
- Crossing over takes place in **pachytene**.
- Chromosomes are best counted at **metaphase**.
- Meiosis was named by **Farmer and Moore**.
- Chromosome number is halved in **anaphase I**.
"""

REPLICATION = r"""
### DNA replication

DNA is copied in a **semi-conservative** way: each new molecule keeps one old strand. **Meselson and Stahl (1958)** proved it in *E. coli* with **¹⁵N**.

| Enzyme or part | Work |
|---|---|
| **Helicase** | Opens the double helix |
| **SSB protein** | Keeps the strands apart |
| **Topoisomerase (gyrase)** | Removes twist |
| **Primase** | Makes a short **RNA primer** |
| **DNA polymerase III** | Main copying enzyme in bacteria |
| **DNA polymerase I** | Removes the primer; found by **Kornberg** |
| **Ligase** | Joins the pieces |

- New DNA grows only in the **5′ to 3′** direction.
- The **leading strand** is copied without a break. The **lagging strand** is made in **Okazaki fragments**.

[[fig]]

### From gene to protein

$$\text{DNA} \xrightarrow{\text{transcription}} \text{RNA} \xrightarrow{\text{translation}} \text{protein}$$

- This is the **central dogma**, given by **Crick (1958)**.
- **Reverse transcriptase** makes DNA from RNA (**Temin and Baltimore, 1970**).

| Step | Place in eukaryotes | Main enzyme or part |
|---|---|---|
| **Transcription** | Nucleus | **RNA polymerase** |
| **Splicing** | Nucleus | Removes **introns**, joins **exons** |
| **Translation** | Cytoplasm | **Ribosome** |

[[fig]]

### Genetic code

| Property | Meaning |
|---|---|
| **Triplet** | 3 bases make one codon; 4³ = **64** codons |
| **Degenerate** | One amino acid may have several codons |
| **Universal** | Nearly the same in all life |
| **Comma-less, non-overlapping** | Read without a gap |

- Start codon: **AUG (methionine)**. Stop codons: **UAA (ochre), UAG (amber), UGA (opal)**.
- **61** codons stand for the 20 amino acids.

### One-liners: replication and code

- Replication is **semi-conservative**.
- Pieces of the lagging strand: **Okazaki fragments**.
- Start codon: **AUG**.
- Number of codons: **64**; stop codons: **3**.
- Wobble hypothesis: **Crick, 1966**.
"""

GENETIC_MATERIAL = r"""
### DNA and RNA

| Point | DNA | RNA |
|---|---|---|
| Sugar | **Deoxyribose** | **Ribose** |
| Bases | A, T, G, C | A, **U**, G, C |
| Strands | Usually two | Usually one |
| Work | Stores information | Makes protein; genetic material of many plant viruses |

- **Purines** (two rings): **adenine, guanine**. **Pyrimidines** (one ring): **cytosine, thymine, uracil**.
- **Nucleoside** = base + sugar. **Nucleotide** = base + sugar + phosphate.
- A pairs with T by **2** hydrogen bonds. G pairs with C by **3**.

$$A = T \qquad G = C \qquad A + G = T + C$$

- This is **Chargaff's rule**.

[[fig]]

| Form of DNA | Hand | Base pairs per turn |
|---|---|---|
| **B-DNA** (usual) | Right | **10**; one turn is 34 Å, diameter 20 Å |
| **A-DNA** | Right | 11 |
| **Z-DNA** | **Left** | 12 |

| RNA | Share | Work |
|---|---|---|
| **rRNA** | About **80%** | Part of the ribosome |
| **tRNA** | About 15% | Carries amino acids; **clover-leaf** shape (Holley) |
| **mRNA** | About 5% | Carries the message |

**Worked example (Chargaff):** DNA has 20% adenine. How much guanine does it have? T is also 20%, so A + T = 40% and G + C = 60%. Guanine is 30%.

### Gene and its control

| Unit (Benzer) | Meaning |
|---|---|
| **Cistron** | Unit of **function** |
| **Recon** | Unit of **recombination** |
| **Muton** | Unit of **mutation** |

- The *lac* operon has a regulator gene, promoter, operator and three structural genes (**z, y, a**). **Lactose** is the inducer.
- **Exons** are coding parts; **introns** are non-coding parts.

### One-liners: genetic material

- Double helix: **Watson and Crick, 1953**; X-ray picture by **Rosalind Franklin** in Wilkins's laboratory.
- Uracil is found only in **RNA**.
- G and C have **three** hydrogen bonds.
- Left-handed DNA is **Z-DNA**.
- Most abundant RNA: **rRNA**.
- Unit of function is the **cistron**.
"""

HEREDITY_FACTS = r"""
### Exam facts: laws of heredity

| Mendel's seven characters | Dominant | Recessive |
|---|---|---|
| Seed shape | **Round** | Wrinkled |
| Seed (cotyledon) colour | **Yellow** | Green |
| Flower colour | **Violet** | White |
| Pod shape | **Inflated** | Constricted |
| Pod colour | **Green** | Yellow |
| Flower position | **Axial** | Terminal |
| Plant height | **Tall** | Dwarf |

- The law of **segregation** (purity of gametes) has no exception. The law of **independent assortment** fails when genes are **linked**.

| Number of gene pairs (n) | Formula | For n = 3 |
|---|---|---|
| Kinds of gametes of F₁ | 2ⁿ | 8 |
| Phenotypes in F₂ | 2ⁿ | 8 |
| Genotypes in F₂ | 3ⁿ | 27 |
| Smallest perfect F₂ | 4ⁿ | 64 |

| Type | Example |
|---|---|
| **Pleiotropy** | One gene, many effects: sickle-cell anaemia |
| **Codominance** | AB blood group, roan cattle |
| **Multiple alleles** | ABO blood group, self-incompatibility |
| **Polygenic** | Wheat grain colour (**Nilsson-Ehle, 1909**), human skin colour |
| **Penetrance** | Share of plants with the gene that show it |
| **Expressivity** | How strongly they show it |

- **Hardy-Weinberg law (1908)**: gene frequency stays the same in a large, random-mating population.

$$p^2 + 2pq + q^2 = 1$$

**Worked example (Hardy-Weinberg):** A recessive trait shows in 16% of the population. So q² = 0.16 and q = 0.4, p = 0.6. Heterozygotes are 2 × 0.6 × 0.4 = 0.48, or 48%.
"""

CHROMOSOME = r"""
### Chromosome

| Part | Work |
|---|---|
| **Centromere** (primary constriction) | Spindle fibres join here through the **kinetochore** |
| **Chromatid** | One of two halves |
| **Secondary constriction** | Makes the nucleolus (**nucleolus organiser**) |
| **Satellite** | Small end part; such a chromosome is a **SAT chromosome** |
| **Telomere** | End cap; keeps ends from joining |

[[fig]]

| Type | Place of centromere | Shape at anaphase |
|---|---|---|
| **Metacentric** | Middle | **V** |
| **Submetacentric** | Near the middle | **L** |
| **Acrocentric** | Near one end | **J** |
| **Telocentric** | At the end | **I** |

- The **nucleosome** is the unit of chromatin: an octamer of **H2A, H2B, H3 and H4** (two of each) with about **146** base pairs of DNA around it. **H1** is the linker histone.
- **Euchromatin** is light and active. **Heterochromatin** is dark and mostly inactive.
- **Karyotype** is the full set of chromosomes by number, size and shape. **Idiogram** is its drawing.

| Special chromosome | Found in |
|---|---|
| **Polytene (giant)** | Salivary glands of *Drosophila* larva; **Balbiani, 1881** |
| **Lampbrush** | Egg cells of amphibians, at diplotene |
| **B chromosome** | Extra, as in maize and rye |

| Crop | 2n | Crop | 2n |
|---|---|---|---|
| **Rice** | **24** | **Bread wheat** | **42** |
| **Maize** | **20** | **Durum wheat** | **28** |
| **Barley, rye** | **14** | **Sorghum** | **20** |
| **Pearl millet** | **14** | **Oat** | **42** |
| **Gram** | **16** | **Pea, lentil** | **14** |
| **Pigeon pea, moong** | **22** | **Soybean** | **40** |
| **Groundnut** | **40** | **Sunflower** | **34** |
| **Upland cotton** | **52** | **Desi cotton** | **26** |
| **Potato** | **48** | **Tomato, brinjal, chilli** | **24** |
| **Tobacco** | **48** | **Onion** | **16** |
| **Cabbage, cauliflower** | **18** | **Mango** | **40** |

### One-liners: chromosomes

- Waldeyer coined the word **chromosome**.
- V shape at anaphase means **metacentric**.
- Giant chromosomes are found in **salivary glands**.
- Histone that links nucleosomes: **H1**.
- Chromosome number of bread wheat: **42**; rice: **24**; maize: **20**.
"""

ABERRATIONS = r"""
### Changes in chromosome structure

| Change | What happens | Seen in meiosis as |
|---|---|---|
| **Deletion (deficiency)** | A piece is lost | **Loop** in the normal chromosome |
| **Duplication** | A piece is repeated | Loop in the changed chromosome |
| **Inversion** | A piece turns round | **Inversion loop** |
| **Translocation** | A piece moves to a **non-homologous** chromosome | **Ring or chain of four** |

[[fig]]

- **Paracentric** inversion does **not** include the centromere. **Pericentric** inversion includes it.
- Crossing over in a paracentric inversion gives a **dicentric bridge** and an acentric fragment.
- Inversions are **crossover suppressors**.
- **Bar eye** of *Drosophila* comes from **duplication**.
- A translocation heterozygote usually has about **50% sterile pollen**. *Oenothera* and *Rhoeo* are natural translocation heterozygotes.
- **Cri-du-chat** in humans comes from a deletion on chromosome 5.

### Changes in number

| Type | Formula | In wheat (2n = 42) | Example |
|---|---|---|---|
| **Nullisomic** | 2n − 2 | **40** | Wheat |
| **Monosomic** | 2n − 1 | **41** | Chinese Spring wheat set (**Sears**) |
| **Double monosomic** | 2n − 1 − 1 | 40 | |
| **Trisomic** | 2n + 1 | **43** | *Datura* (Blakeslee); **Down syndrome** |
| **Double trisomic** | 2n + 1 + 1 | 44 | |
| **Tetrasomic** | 2n + 2 | **44** | Wheat |
| **Haploid** | n | 21 | Anther culture plants |
| **Triploid** | 3x | | Banana, seedless watermelon |
| **Tetraploid** | 4x | | Potato |

[[fig]]

**Exam trap:** Monosomic (2n − 1) lacks **one** chromosome. Monoploid (x) has **one full set**.

### One-liners: chromosome changes

- Ring of four at metaphase I shows **translocation**.
- Dicentric bridge comes from **paracentric** inversion.
- Seedless watermelon is a **triploid** (**Kihara**).
- Wheat monosomics were made by **E. R. Sears**.
"""

LINKAGE = r"""
### Linkage and crossing over

**Linkage (सहलग्नता)** means that genes on the same chromosome stay together. **Bateson and Punnett (1906)** saw it in **sweet pea**. **Morgan** explained it in *Drosophila*.

- **Coupling (cis)**: AB/ab. **Repulsion (trans)**: Ab/aB.
- Number of linkage groups = **haploid chromosome number**: rice 12, maize 10, pea 7, bread wheat 21.
- Linkage is complete in the **male** *Drosophila* and in the female silkworm.

$$\text{Recombination (\%)} = \frac{\text{recombinant plants}}{\text{total plants}} \times 100$$

- 1% recombination = **1 map unit = 1 centimorgan (cM)**. The most it can reach is **50%**.

**Worked example (Map distance):** A test cross gives 1,000 plants. Recombinants are 80. The distance is 80/1000 × 100 = 8%, or 8 cM.

[[fig]]

| Term | Meaning |
|---|---|
| **Three-point test cross** | Gives gene order and distance |
| **Double crossover class** | Smallest class; shows the **middle gene** |
| **Interference** | One crossover stops another nearby (Muller) |
| **Coefficient of coincidence** | Observed ÷ expected double crossovers |

$$\text{Interference} = 1 - \text{coefficient of coincidence}$$

### Use in breeding

- Crossing over makes **new gene combinations**.
- Tight linkage of a good and a bad gene (**linkage drag**) is broken by large populations and repeated back-crossing.
- Linkage lets a marker stand for a gene. This is the base of **marker-assisted selection**.

### One-liners: linkage

- Linkage was first seen in **sweet pea**.
- First linkage map was made by **Sturtevant**.
- Highest recombination frequency is **50%**.
- Crossing over happens between **non-sister** chromatids.
- Maize has **10** linkage groups.
"""

POLYPLOIDY = r"""
### Ploidy

- **x** is the basic number. **n** is the number in the gamete. In bread wheat, **2n = 6x = 42**, so x = 7 and n = 21.

| Type | Meaning | Example |
|---|---|---|
| **Autopolyploid** | Same genome repeated | **Potato** (4x), **banana** (3x), lucerne, sweet potato (6x) |
| **Allopolyploid (amphidiploid)** | Different genomes joined | **Wheat, cotton, tobacco, mustard**, groundnut |

[[fig]]

| Crop | Genome | Parents |
|---|---|---|
| **Bread wheat** | **AABBDD** | Tetraploid wheat × *Aegilops tauschii* (D) |
| **Durum wheat** | **AABB** | *T. urartu* (A) × *Ae. speltoides* type (B) |
| **Triticale** | AABBRR (2n = **42**), AABBDDRR (2n = **56**) | Wheat × rye; **first man-made cereal** |
| **Upland cotton** | **AADD** | *G. arboreum* type × *G. raimondii* type |
| **Indian mustard** | **AABB** | *B. rapa* × *B. nigra* |
| *Raphanobrassica* | RRCC (2n = 36) | Radish × cabbage; **Karpechenko**, 1927–28 |

- **Colchicine** doubles chromosomes. It comes from *Colchicum autumnale*. Usual strength is 0.01 to 0.5%. **Blakeslee and Avery** used it in **1937**.
- Odd ploidy (3x, 5x) is **sterile**, so it gives **seedless** fruit.
- Autopolyploids have bigger leaves, flowers and fruit (gigas effect), but fewer seeds and slower growth.

| Aneuploid | Use |
|---|---|
| **Monosomic, nullisomic** | Finds which chromosome has a gene |
| **Substitution line** | Swaps one chromosome |
| **Trisomic** | Gene location in diploids |

- **Triploids** used on farms: banana, seedless watermelon, some apple and tea, sugar beet hybrids.

### One-liners: polyploidy

- Bread wheat is an **allohexaploid**.
- First man-made cereal: **triticale**.
- D genome of wheat came from *Aegilops tauschii* (*Ae. squarrosa*).
- Colchicine stops **spindle** formation.
- Seedless watermelon was made in Japan by **Kihara**.
"""

MUTATION = r"""
### Mutation

**Mutation (उत्परिवर्तन)** is a sudden change in the gene that passes to the next generation. **Hugo de Vries** gave the term from work on *Oenothera lamarckiana*. **Seth Wright** saw the first one in 1791: the short-legged **Ancon** sheep.

| Feature | Point |
|---|---|
| Rate in nature | About 10⁻⁵ to 10⁻⁸ per gene |
| Direction | Random; mostly **recessive** and harmful |
| **Transition** | Purine to purine, or pyrimidine to pyrimidine |
| **Transversion** | Purine to pyrimidine, or the reverse |
| **Frame shift** | A base is added or lost |
| **Missense** | Another amino acid |
| **Nonsense** | A **stop** codon |

| Mutagen | Type |
|---|---|
| **X-rays, gamma rays** (⁶⁰Co, ¹³⁷Cs) | Physical, ionising |
| **UV light** | Physical, **non-ionising**; makes **thymine dimers**; for pollen and microbes |
| **EMS, MMS** | Alkylating; **EMS** is the most used |
| **5-bromouracil, 2-aminopurine** | Base analogues |
| **Acridine dyes, proflavin** | Frame shift |
| **Nitrous acid** | Removes the amino group |
| **Sodium azide** | Good in barley |

- **LD₅₀** is the dose that kills half the plants. Use a dose near it.
- **Gustafsson** of Sweden worked on barley mutants. **M. S. Swaminathan** led the work in India.
- **M₁** plants show only dominant changes. **Selection starts in M₂**.

### Mutant varieties

| Crop | Variety | From |
|---|---|---|
| **Wheat** | **Sharbati Sonora** (gamma rays) | Sonora 64; amber grain; IARI, 1967 |
| **Wheat** | NP 836 (awned) | NP 799 |
| **Rice** | **Jagannath**, Reimei (Japan) | T 141; Fujiminori |
| **Castor** | **Aruna** (early, about 120 days) | HC 6 |
| **Groundnut** | **TG series** (BARC) | |
| **Barley** | RDB 1 | |
| **Moong** | Pant Moong 2 | |

- Mutation suits **self-pollinated and vegetatively grown** crops, and the change of one simple character.
- BARC, **Trombay**, leads mutation breeding in India.

### One-liners: mutation

- Term mutation: **Hugo de Vries**.
- X-rays as a mutagen: **Muller, 1927**.
- **Sharbati Sonora** came from **gamma rays**.
- UV light makes **thymine dimers**.
- Aruna is a mutant of **castor**.
- Mutant selection begins in **M₂**.
"""

HERITABILITY = r"""
### Heritability

**Heritability (वंशागतित्व)** is the share of the total variation that is due to genes.

$$V_P = V_G + V_E \qquad V_G = V_A + V_D + V_I$$

| Type | Formula | Use |
|---|---|---|
| **Broad sense (H² or h²b)** | $V_G / V_P$ | All gene effects; useful for clones |
| **Narrow sense (h²)** | $V_A / V_P$ | **Additive** effect only; tells the gain from **selection** |

- Vp is phenotypic, Vg genotypic, Ve environmental, Va **additive** (can be fixed), Vd **dominance** (cannot be fixed), Vi **epistatic** variance.
- **Fisher (1918)** divided the genetic variance into these parts.

| Class | Broad-sense heritability |
|---|---|
| **Low** | Below 30% |
| **Medium** | 30 to 60% |
| **High** | Above 60% |

### Genetic advance

$$GA = K \times \sigma_P \times h^2 \qquad R = h^2 \times S$$

- K is the **selection intensity**. At 5% selection, **K = 2.06**. S is the selection differential, and R is the response.

**Worked example (Heritability):** Genotypic variance is 30, additive variance is 18 and environmental variance is 20.

$$V_P = 30 + 20 = 50 \qquad H^2 = \frac{30}{50} = 60\% \qquad h^2 = \frac{18}{50} = 36\%$$

**Worked example (Genetic advance):** Phenotypic standard deviation is 10, heritability is 0.5 and 5% of plants are selected.

$$GA = 2.06 \times 10 \times 0.5 = 10.3$$

| Heritability | Genetic advance | Gene action | Method |
|---|---|---|---|
| **High** | **High** | **Additive** | **Simple selection works** |
| High | Low | Non-additive | Hybrid breeding |
| Low | High | Additive, hidden by environment | Selection in families |
| Low | Low | Environment | Selection fails |

- Seed size, plant height and days to flowering have **high** heritability. **Yield** has **low** heritability.
- **GCV** close to **PCV** means little effect of the environment.
- **G × E interaction** means varieties change rank between places. **Eberhart and Russell (1966)** gave a stability model.

### One-liners: heritability

- Selection gain depends on **narrow-sense** heritability.
- K at 5% selection is **2.06**.
- Additive variance is **fixable**.
- Yield is a trait of **low** heritability.
- **Mahalanobis D²** measures genetic divergence.
"""

STERILITY = r"""
### Male sterility

| Type | Genes | Maintained by | Used in |
|---|---|---|---|
| **Genetic (GMS)** | Nuclear, mostly recessive *ms* | Crossing with **heterozygote (Msms)**; 1 : 1 | Pigeon pea, castor, cotton, safflower |
| **Cytoplasmic (CMS)** | Cytoplasm (mitochondria) | Any fertile line | Crops grown for leaf, root or flower: onion, ornamentals |
| **Cytoplasmic-genetic (CGMS)** | Cytoplasm + nuclear gene | **B line** | **Rice, maize, sorghum, pearl millet, sunflower** |

[[fig]]

| Line | Work | Genetic make-up |
|---|---|---|
| **A line** | Male-sterile female parent | (S) rr |
| **B line** | **Maintainer**; same as A but fertile | (N) rr |
| **R line** | **Restorer**; pollen parent of the hybrid | (S or N) RR |

- A × B gives more A line. A × R gives the **hybrid**.

| Crop | CMS source |
|---|---|
| **Rice** | **WA (wild abortive)**, China |
| **Maize** | **T (Texas)**, C, S. T was hit by **southern corn leaf blight in 1970** |
| **Sorghum** | **Milo** (combine kafir × milo) |
| **Pearl millet** | **Tift 23A** |
| **Sunflower** | *Helianthus petiolaris* (**Leclercq**) |

- **TGMS** is controlled by temperature and **PGMS** by day length. They give **two-line** hybrid rice.
- **Gametocides** such as maleic hydrazide and ethrel kill pollen by chemicals.

### Self-incompatibility

The pollen is good, but the plant's own pistil rejects it.

| Type | Controlled by | Example | Barrier at |
|---|---|---|---|
| **Gametophytic** | Gene of the **pollen** itself | Tobacco, potato, clover, apple | **Style** |
| **Sporophytic** | Gene of the **pollen parent** | **Cabbage, cauliflower**, mustard group, sunflower | **Stigma** |
| **Heteromorphic** | Flowers of different form | *Primula*: pin and thrum | |

[[fig]]

- Ways to pass it: **bud pollination**, end-of-season pollination, high temperature, high CO₂, irradiation.
- **Dichogamy**: anther and stigma ripen at different times. **Protandry**: anther first (maize, sunflower). **Protogyny**: stigma first (**pearl millet**).

| Sexual barrier | Meaning |
|---|---|
| **Cleistogamy** | Flower never opens: selfing |
| **Herkogamy** | A physical barrier between anther and stigma |
| **Dioecy** | Male and female plants: papaya, date palm |

### One-liners: sterility and incompatibility

- Maintainer of CMS line is the **B line**.
- WA cytoplasm is used in **rice**.
- Tift 23A is a male-sterile line of **pearl millet**.
- Cabbage has **sporophytic** self-incompatibility.
- Pearl millet is **protogynous**; maize is **protandrous**.
"""

CYTOPLASMIC = r"""
### Cytoplasmic inheritance

Genes in **mitochondria and chloroplasts** pass only through the **mother**. Reciprocal crosses give different results and there is no Mendelian ratio.

| Case | Scientist |
|---|---|
| **Leaf variegation** in *Mirabilis jalapa* | **Correns, 1909** |
| Variegation in *Pelargonium* | **Baur, 1909** |
| **Iojap** in maize | **Rhoades** |
| **Kappa particles** in *Paramecium* | **Sonneborn** |
| **Poky** in *Neurospora* | Mitchell |
| Petite yeast | Ephrussi |
| **Male sterility** | Mitochondria |

[[fig]]

- **Maternal effect** is different: the mother's **nuclear** gene acts. The example is **shell coiling** in the snail *Limnaea*.

### Sex and inheritance

| Kind | Gene on | Shows in | Example |
|---|---|---|---|
| **Sex-influenced** | Autosome | Both, but dominant in one sex | **Baldness; horns in Dorset × Suffolk sheep** |
| **Sex-limited** | Autosome | **One sex only** | **Milk, eggs, beard, hen and cock feathers** |
| **Sex-linked** | X chromosome | Mostly males | Colour blindness, haemophilia, white eye of *Drosophila* |
| **Y-linked (holandric)** | Y chromosome | Males only | Hairy ear |

[[fig]]

| Sex system | Male | Female | Example |
|---|---|---|---|
| **XX-XY** | XY | XX | Humans, cattle, *Drosophila*, papaya type |
| **XX-XO** | XO | XX | Grasshopper |
| **ZZ-ZW** | ZZ | **ZW** | **Poultry**, silkworm |
| **Haploid-diploid** | n | 2n | **Honey bee** |

- X-linked genes show **criss-cross** inheritance: father to daughter to grandson.
- **Barr body** is an inactive X chromosome. **Mary Lyon** explained it.

### One-liners: cytoplasmic and sex inheritance

- Cytoplasmic inheritance was found by **Correns** in *Mirabilis*.
- Snail coiling shows a **maternal effect**.
- Colour blindness is **X-linked recessive**.
- Milk yield is **sex-limited**.
- In poultry, the **female** decides the sex (ZW).
"""

AFO_REPLACE = {
    "U10.T00.S01": GENETICS_HISTORY,
    "U10.T01.S01": CELL,
    "U10.T01.S02": CELL_CYCLE,
    "U10.T01.S03": REPLICATION,
    "U10.T01.S04": GENETIC_MATERIAL,
    "U10.T02.S02": CHROMOSOME,
    "U10.T02.S03": ABERRATIONS,
    "U10.T02.S04": LINKAGE,
    "U10.T02.S05": POLYPLOIDY,
    "U10.T02.S06": MUTATION,
    "U10.T03.S01": HERITABILITY,
    "U10.T03.S02": STERILITY,
    "U10.T03.S03": CYTOPLASMIC,
}
AFO_APPEND = {"U10.T02.S01": HEREDITY_FACTS}
