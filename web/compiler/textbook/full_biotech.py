"""Biotechnology written in full: U11.T03.S01-S04, S06, S08, U19.T01.S04, S05 (U11.T03.S05 and S07 are in full_tissue / full_propagation).

Conventions: see full_diseases.py. Sources: ICAR e-Course GPBR311 lectures 19-29 (genetic engineering, enzymes,
vectors, cloning, gene transfer, transgenics, blotting, markers, QTL, MAS); tables kept from the earlier short
text (afo_u11, afo_more_5, afo_more_8, afo_u12_u14).

From general knowledge, not from a lecture: cut sites of PstI, SmaI and NotI, frequency-of-cut example, blue-white
colours, acetosyringone, binary vector by Hoekema, reporter gene sources, steps of Cry toxin action, refuge rule,
pink bollworm resistance, GM area by country, Golden Rice gene sources, shikimate pathway, cis-genesis, RNA
interference, sequencing generations, most "why" sentences.
"""

import re

RDNA = r"""
### What recombinant DNA technology is

A breeder can cross only plants that are related. But a useful gene may sit in a bacterium. **Recombinant DNA (rDNA) technology (पुनर्योगज डीएनए तकनीक)** cuts such a gene out, joins it to a carrier and puts it in a new host. It works because **DNA is the same chemical in all living things**, so any cell can read a gene from any other.

Other names: **genetic engineering, gene cloning, gene manipulation**.

- **Paul Berg** made the first recombinant DNA in **1972** (Nobel Prize, 1980).
- **Stanley Cohen and Herbert Boyer** put it in *E. coli* and cloned it in **1973**.
- **Arber, Smith and Nathans** got the Nobel Prize (1978) for restriction enzymes.

**Five steps**

1. **Get the gene:** cut it from the donor DNA, copy it from mRNA, or make it in a machine.
2. **Cut the vector** with the same enzyme.
3. **Join** the two with ligase. This is the **recombinant DNA**.
4. **Put it in a host** cell, mostly *E. coli*. This is **transformation**.
5. **Select** the few cells that took it, and let them multiply.

### Restriction enzymes: the scissors

**Restriction endonucleases (प्रतिबंधन एंजाइम)** cut DNA at a **fixed base sequence**. Bacteria make them to cut up the DNA of attacking viruses. The bacterium saves its own DNA by putting **methyl** groups on the same sites.

**Nuclease** is the general word. An **exonuclease** eats DNA from its **ends**. An **endonuclease** cuts **inside**.

| Type | Cuts | Used? |
|---|---|---|
| **I** | Far from its site, at random | No |
| **II** | **Exactly at its site** | **Yes** |
| **III** | About 25 bases away | No |

The site is a **palindrome**: both strands read the same from 5′ to 3′. For example:

- 5′ **GAATTC** 3′
- 3′ **CTTAAG** 5′

[[fig]]

| Enzyme | Bacterium | Site (cut at ^) | Ends |
|---|---|---|---|
| **EcoRI** | *Escherichia coli* | **G^AATTC** | Sticky |
| **BamHI** | *Bacillus amyloliquefaciens* | G^GATCC | Sticky |
| **HindIII** | *Haemophilus influenzae* | A^AGCTT | Sticky |
| **PstI** | *Providencia stuartii* | CTGCA^G | Sticky (3′) |
| **SmaI** | *Serratia marcescens* | CCC^GGG | **Blunt** |
| **NotI** | *Nocardia* | GC^GGCCGC | Sticky; rare cutter |

- **Sticky ends** have a short single strand that pairs with its match, so joining is easy. **Blunt ends** have none.
- **How to read a name:** in **EcoRI**, *E* is the genus, *co* the species, **R** the strain and **I** the first enzyme found in it. **Smith and Nathans (1973)** gave this rule.
- **Isoschizomers** are enzymes from different bacteria with the **same site**: MboI and Sau3A both read GATC.
- **Star activity:** in a wrong buffer an enzyme cuts at sites that are only nearly right.
- First enzyme that cut at a fixed place: **HindII, 1970**.

**Worked example (how often it cuts):** A site of n bases comes once in 4ⁿ bases.

- EcoRI, 6 bases: 4 × 4 × 4 × 4 × 4 × 4 = once in **4,096** bases.
- NotI, 8 bases: once in **65,536** bases. So NotI gives **bigger** pieces.

### Other enzymes

| Enzyme | Work |
|---|---|
| **DNA ligase** | **Glue**: seals the sugar-phosphate chain. T4 ligase needs **ATP** and can join blunt ends; that of *E. coli* needs NAD⁺ |
| **Reverse transcriptase** | Makes **cDNA** from **mRNA** |
| *Taq* **polymerase** | Copies DNA in PCR; bears heat; from *Thermus aquaticus* |
| **Alkaline phosphatase** | Takes the 5′ phosphate off, so the vector **cannot close on itself** |
| **Terminal transferase** | Adds bases to a 3′ end (tailing) |
| **Polynucleotide kinase** | Puts a phosphate on |

**Joining blunt ends:** a short man-made piece with a restriction site is added. A **linker** must then be cut to give sticky ends. An **adaptor** already has one sticky end.

**Why use cDNA?** Plant genes have **introns** (parts that carry no message). Bacteria cannot remove them. mRNA has lost its introns already, so cDNA copied from it works in bacteria.

### Vectors: the carriers

A bare gene cannot copy itself in a cell. A **vector (वाहक)** gives it this power. A good vector has:

- its own **origin of replication (ori)**;
- a **multiple cloning site (MCS)**, a short stretch with sites for many enzymes;
- **small size** and many copies in a cell;
- a **single** site for each common enzyme;
- a **marker gene**, such as resistance to an antibiotic.

| Vector | What it is | Insert (kb) |
|---|---|---|
| **Plasmid** (pBR322, pUC19) | Small ring of DNA in bacteria | Up to about **10** |
| **Phage λ** | Virus of *E. coli*; 48.5 kb; its middle part can be replaced | About 20 |
| **Cosmid** | Plasmid with the **cos** site of λ | About **45** |
| **Phagemid** | Plasmid with phage origin | About 10 |
| **BAC** | From the F plasmid | 75 to 300 |
| **YAC** | Yeast chromosome with centromere and telomeres | Up to **1,000** |

**Memory aid:** From small to big: **P**lasmid, **P**hage, **C**osmid, **B**AC, **Y**AC.

**pBR322** is the classic plasmid (about 4,360 base pairs; made by **B**olivar and **R**odriguez). It has two resistance genes: **ampicillin** and **tetracycline**. A gene put in the BamHI site breaks the tetracycline gene. So the right cell **lives on ampicillin but dies on tetracycline**. This is **insertional inactivation**.

**pUC19** uses colour. Its *lacZ* gene turns the chemical X-gal blue. An insert breaks *lacZ*. So **blue** colonies are empty and **white** colonies have the gene.

- **Shuttle vector** lives in two hosts, e.g. *E. coli* and yeast. **Expression vector** has a strong promoter to make protein.

### Putting DNA in the host and finding it

[[fig]]

- *E. coli* is made **competent** with cold **calcium chloride**, then given a **heat shock** of 42 °C for about 90 seconds.
- Bacteria can also take DNA through a virus (**transduction**) or from each other (**conjugation**).

| Gene library | Has |
|---|---|
| **Genomic library** | **All** DNA pieces of an organism, with introns |
| **cDNA library** | Only genes **working** in that tissue; no introns |

- A **probe** is a labelled piece of DNA that sticks to its match and shows where the gene is.

### One-liners: recombinant DNA

- First recombinant DNA: **Paul Berg, 1972**.
- Restriction enzymes are **molecular scissors**; ligase is **molecular glue**.
- EcoRI cuts at **GAATTC**; used enzymes are **type II**.
- YAC carries the **largest** insert; plasmid the smallest.
- pBR322 has **ampicillin and tetracycline** genes.
- White colonies of pUC carry the **insert**.
- cDNA has **no introns**.
- Alkaline phosphatase stops the vector from **closing**.

"""

BLOT = r"""
### Blotting: finding one piece among thousands

DNA pieces run through a **gel** by electric current. DNA is negative, so it moves to the **positive** pole. Small pieces go faster. The bands are then moved to a membrane and searched with a labelled **probe**.

[[fig]]

**Southern blot, step by step:** cut DNA with an enzyme; run on **agarose** gel; make it single-stranded with **alkali**; move to a nitrocellulose or nylon sheet; fix by baking at 80 °C or by UV; add the probe; wash; see the bands on X-ray film.

| Blot | Finds | By |
|---|---|---|
| **Southern** | **DNA** | **E. M. Southern, 1975** |
| **Northern** | **RNA**, so it tells whether a gene is **working** | Alwine, Kemp and Stark, 1977 |
| **Western** | **Protein**, by **antibody**, after SDS-PAGE | Burnette gave the name |

**Memory aid:** **SNoW DRoP**: **S**outhern-**D**NA, **N**orthern-**R**NA, **W**estern-**P**rotein.

"""

PCR = r"""
### PCR: copying one piece of DNA

The **polymerase chain reaction (PCR)** copies one chosen piece of DNA millions of times in two or three hours. **Kary Mullis** made it in **1983** (Nobel Prize, 1993).

[[fig]]

| Step | Temperature (°C) | What happens |
|---|---|---|
| **Denature** | **94 to 95** | Two strands open |
| **Anneal** | 50 to 65 | Two **primers** sit at the ends |
| **Extend** | **72** | *Taq* **polymerase** builds new strands |

**RT-PCR** starts from RNA, which is first turned to cDNA; it shows whether a gene is working. **Real-time PCR (qPCR)** measures the amount as it grows.

It needs template DNA, two primers, four dNTPs, Mg²⁺ and *Taq*. The enzyme comes from a hot-spring bacterium, so the 95 °C step does not kill it.

$$\text{Copies after n cycles} = 2^n$$

**Worked example (PCR):** One molecule after 10 cycles gives 2¹⁰ = **1,024** copies. After 30 cycles it gives about **100 crore**.

"""

MARKERS_1 = r"""
### What a marker is

To pick a plant with a resistance gene, a breeder must infect it, and wait. A **marker (चिह्नक)** is an easily seen sign that sits **close to the gene** and goes with it to the offspring. See the marker, and you know the gene is there, even in a seedling.

| Type | Based on | Weak point |
|---|---|---|
| **Morphological** | Colour, shape | Few; changed by weather and other genes |
| **Biochemical (isozyme)** | Forms of an enzyme | Few |
| **Cytological** | Bands on chromosomes | Few |
| **Molecular (DNA)** | Differences in **base sequence** | Cost; but **very many** and free of weather |

**K. Sax (1923)** first showed the idea in **bean**: seed size went with seed coat colour.

**A good marker** is **codominant**, very variable, spread over all chromosomes, free of environment, cheap, and the same in every laboratory.

**Key fact:** **Codominant** means that both alleles are seen, so **Aa looks different from AA**. A **dominant** marker shows only band or no band, so Aa and AA look alike.

"""

MARKERS_2 = r"""
### Kinds of DNA markers

**RFLP** (restriction fragment length polymorphism). Two varieties differ at a cutting site, so the enzyme gives pieces of different length. They are seen by Southern blot. It is exact but slow, and needs much DNA. **Botstein (1980)** used it first for maps.

**RAPD** (random amplified polymorphic DNA). One short primer of **10 bases** is used without knowing any sequence. Cheap and quick, but results change from laboratory to laboratory.

**AFLP** (amplified fragment length polymorphism). DNA is cut with two enzymes, adaptors are joined, and only some pieces are copied. One run gives very many bands.

**SSR or microsatellite.** Repeats of 1 to 6 bases, such as (CA)ₙ. The **number of repeats** differs from variety to variety. It is the common choice for **fingerprinting** and hybrid testing.

**SNP** (single nucleotide polymorphism). A change of **one base**. The most common of all, and read by machine.

| Point | **RFLP** | **RAPD** | **AFLP** | **SSR** | **SNP** |
|---|---|---|---|---|---|
| By | Botstein, 1980 | Williams, 1990 | Vos, 1995 | Litt and Luty, 1989 | Lander, 1996 |
| PCR | **No** | Yes | Yes | Yes | Yes |
| Dominance | **Codominant** | **Dominant** | Dominant | **Codominant** | Codominant |
| DNA needed | **Much (5 to 10 µg)** | Little | Middle | Little | Little |
| Prior sequence | Probe | **Not needed** | Not needed | **Needed** | Needed |
| Repeats well | High | **Poor** | High | High | High |

| Smaller types | Point |
|---|---|
| **SCAR** | A RAPD band made exact with longer primers |
| **CAPS** | PCR piece cut with an enzyme; codominant |
| **ISSR** | Copies the part between two SSRs; dominant |
| **EST** | From cDNA, so from working genes |

**Exam trap:** RFLP, SSR and SNP tell a **heterozygote** from a homozygote. RAPD and AFLP do not.

### Linkage and maps

Two genes near each other on a chromosome stay together. The more often they part, the farther they are.

$$\text{Recombination (\%)} = \frac{\text{recombinants}}{\text{total}} \times 100$$

**1%** recombination is **1 centimorgan (cM)**.

**Worked example (map distance):** 2 recombinants in 50 plants is 4%, so the marker is about **4 cM** from the gene.

[[end]]

- Linkage is accepted when the **LOD** score is **3 or more**. This means odds of 1,000 to 1.
- A marker within **5 cM** is useful; **1 cM** or a marker inside the gene is best.

[[fig]]

| Mapping population | Type |
|---|---|
| **F₂, back cross** | Quick; cannot be grown again |
| **RIL** (recombinant inbred lines), **DH** (doubled haploids), **NIL** (near-isogenic lines) | **Permanent**: same plants can be grown for years |

**QTL (quantitative trait locus) mapping.** Yield, height and drought tolerance are ruled by many small genes. To find them:

1. Cross two parents that differ greatly in the trait.
2. Raise a mapping population of 100 to 300 lines.
3. **Genotype** them with markers and make a map.
4. **Phenotype** them in the field at many places.
5. Look for markers where lines with allele A and lines with allele B differ in yield. A QTL lies near.

| Other methods | Meaning |
|---|---|
| **GWAS (association)** | Uses many varieties, no cross |
| **Bulked segregant analysis** | Compares two pools of extreme plants; **Michelmore, 1991** |

### Marker-assisted selection

**Marker-assisted selection (MAS)** picks plants by the marker, not by the trait.

*It is worth the cost when:*

- the trait shows late (fruit quality) or needs a pest attack or drought to show;
- it is **recessive**, so ordinary back crossing needs extra selfing;
- **many genes** are to be joined in one plant (**gene pyramiding**), because a plant with one resistance gene looks the same as a plant with three.

**Marker-assisted back crossing** has three selections:

| Step | Looks for |
|---|---|
| **Foreground** | **Target gene** |
| **Recombinant** | Short donor piece near the gene, to cut linkage drag |
| **Background** | Most of the **recurrent parent** |

With markers, about **3 back crosses** do the work of 6.

| Gene | Trait | Variety |
|---|---|---|
| *xa5, xa13, Xa21* | Bacterial blight | **Improved Pusa Basmati 1** (*xa13, Xa21*), **Improved Samba Mahsuri** (all three) |
| *Sub1*, from FR 13A | Flood | **Swarna-Sub1** |
| *Pi2, Pi54* with *xa13, Xa21* | Blast and bacterial blight | Pusa Basmati 1847, 1885, 1886 |
| *qDTY* | Drought | DRR Dhan 42 |
| *Saltol* | Salt | Pusa Basmati lines |
| *opaque-2* | Lysine | **Vivek QPM 9** maize |
| Downy mildew QTLs | Downy mildew | **HHB 67 Improved** bajra; first MAS variety of India (2005) |
| *Lr24, Yr10* | Rust of wheat | Many |

**Other uses:** **DNA fingerprinting** (word by **Alec Jeffreys, 1985**) for variety identity and plant breeders' rights; hybrid purity in days; study of diversity in gene banks.

### One-liners: molecular markers

- First DNA marker: **RFLP**; it needs **no PCR**.
- Most abundant marker: **SNP**.
- SSR is **codominant** and PCR-based; RAPD is **dominant** and needs **no sequence knowledge**.
- DNA is found by a **Southern** blot, RNA by **Northern**, protein by **Western**.
- PCR: **Kary Mullis, 1983**; extension at **72 °C**.
- LOD score for linkage: **3 or more**.
- Selecting for the target gene is **foreground** selection.
- *Sub1* gives rice **flood** tolerance.
- RIL and DH are **permanent** populations.

"""

GM = r"""
### What a transgenic plant is

A **transgenic or GM plant (पराजीनी पौधा)** carries a gene put in by genetic engineering, mostly from an unrelated organism. The added gene is the **transgene**.

| Ordinary breeding | Genetic engineering |
|---|---|
| Only related plants can be crossed | Gene from **any** living thing |
| Thousands of genes mix; bad ones come too | **One or a few** known genes |
| 8 to 12 years | Gene is put in fast, but testing takes 6 to 15 years |

**What is joined to the gene?** A gene alone does not work in a new plant. It is made into a **gene cassette** of three parts.

| Part | Work | Common one |
|---|---|---|
| **Promoter** | Switch that starts reading | **CaMV 35S**, from cauliflower mosaic virus; works in all parts |
| **Gene** | Makes the protein | *cry1Ac* |
| **Terminator** | Stops reading | *nos*, from *Agrobacterium* |

| Helper gene | Work | Examples |
|---|---|---|
| **Selectable marker** | Only changed cells live on the medium | *npt II* (**kanamycin**), *hpt* (hygromycin), *bar* (herbicide) |
| **Reporter** | Shows by colour or light that the gene works | *GUS* (blue), *GFP* (green, from jellyfish), **luciferase** (firefly) |

### Way 1: *Agrobacterium*

*Agrobacterium tumefaciens* is a soil bacterium that makes **crown gall** on wounded plants. It does this by putting a part of its own DNA in the plant. So it is called the **natural genetic engineer**.

**How it works in nature**

1. A wounded root gives out **acetosyringone**.
2. The bacterium feels it and its **vir genes** wake up.
3. They cut out the **T-DNA**, a part of the big **Ti (tumour-inducing) plasmid**. T-DNA lies between two borders of **25 base pairs**.
4. T-DNA enters the plant cell and joins its chromosome.
5. Its genes make **auxin and cytokinin**, so a gall grows, and **opines**, which only the bacterium can eat.

**How we use it.** The tumour genes are taken out (**disarmed** plasmid) and our gene is put between the borders. Everything between the borders goes to the plant. Today two plasmids are used, one with T-DNA and one with vir genes: the **binary vector**.

[[fig]]

**Steps:** cut leaf discs; dip in the bacterium; co-culture 2 to 3 days; kill the bacterium with an antibiotic; grow shoots on a medium with **kanamycin**; root them; harden; test by PCR and **Southern blot**.

- Best for **dicots**. Rice and maize can now also be done, with acetosyringone added.
- *A. rhizogenes* has the **Ri** plasmid and causes **hairy root**; used to make drugs in root culture.

### Way 2: direct transfer

| Method | How | Point |
|---|---|---|
| **Gene gun (biolistics)** | Gold or tungsten grains coated with DNA are shot into cells | **Sanford; Klein, 1987**; any plant, good for **cereals**; many broken copies |
| **PEG** | Makes holes in the skin of **protoplasts** | Krens, 1982 |
| **Electroporation** | Short high-voltage pulse opens pores | Fromm, 1986 |
| **Microinjection** | Fine glass needle into the nucleus | Crossway, 1986; slow |
| **Liposome** | DNA in a fat bubble | Protoplasts |
| **Floral dip** | Flowers dipped in *Agrobacterium* | *Arabidopsis*; no tissue culture |

**Chloroplast transformation** puts the gene in the plastid, not the nucleus, with a gene gun. One cell has thousands of plastid genomes, so very much protein is made. Plastids mostly come from the **mother only**, so the gene does **not escape through pollen**.

**Exam trap:** *Agrobacterium* is a **vector-mediated** (indirect) method. Gene gun, PEG and electroporation are **direct**, without a vector.

### Traits given to crops

**1. Insect resistance.** *Bacillus thuringiensis* (**Bt**) makes a crystal protein called **Cry**. In the plant it works like this:

1. A caterpillar eats the leaf.
2. Its gut is **alkaline**. The crystal dissolves and enzymes make it active.
3. It fixes on receptors of the gut wall and makes **holes**.
4. The insect stops eating and dies in 2 to 3 days.

Humans have an **acid** stomach and no such receptor, so the protein does not harm them.

| Gene | Kills |
|---|---|
| *cry1Ac, cry2Ab* | **Bollworms**, borers (Lepidoptera) |
| *cry3A* | Beetles |

**2. Herbicide tolerance.** **Glyphosate** blocks the enzyme **EPSPS**, and the plant cannot make three amino acids. A bacterial form of the enzyme (**CP4**) is not blocked. The *bar* gene breaks down **glufosinate**. The farmer can spray the whole field, and only weeds die.

**3. Virus resistance.** The **coat protein** gene of the virus is put in the plant, and the real virus cannot grow. **Papaya** of Hawaii was saved from ringspot virus. This is **pathogen-derived resistance**.

**4. Quality.** **Golden Rice** (**Potrykus and Beyer, 2000**) makes **beta-carotene** in the grain with *psy* (plant) and *crtI* (bacterial) genes. **Flavr Savr** tomato (**1994**) ripens slowly, as **antisense RNA** stops **polygalacturonase**, the enzyme that softens fruit.

**5. Hybrid seed.** **Barnase** kills the anther's food layer (tapetum), so the plant is **male sterile**. **Barstar** blocks barnase and **restores** pollen. Used in mustard **DMH 11**.

**6. Drought:** *cspB* in maize.

- First transgenic plant: **tobacco, 1983**. First GM food sold: **Flavr Savr, 1994**.
- GM crops grew from 1.7 million ha in 1996 to about **190 million ha** in 2019. **USA** is first, then Brazil, Argentina, Canada and **India**. Main crops: **soybean**, maize, cotton, canola.

### GM crops in India

| Fact | Answer |
|---|---|
| Only GM crop grown by farmers | **Bt cotton**, approved in **2002** |
| **Bollgard I** | *cry1Ac* (event **MON 531**) |
| **Bollgard II** (2006) | *cry1Ac + cry2Ab* (MON 15985) |
| **Bt brinjal** | Event EE-1; on hold since **February 2010**; grown in Bangladesh |
| **GM mustard DMH 11** | **Deepak Pental**, Delhi University; GEAC release for environment in **October 2022**; case in the Supreme Court |
| Law | **Rules 1989** under the **Environment (Protection) Act, 1986** |
| Top approving body | **GEAC**, Ministry of Environment |

[[fig]]

| Committee | Work |
|---|---|
| **RDAC** | Advice |
| **IBSC** | Institute level |
| **RCGM** | Research level, Department of Biotechnology |
| **GEAC** | **Release** |
| **SBCC, DLC** | State and district watch |

- **Refuge:** a border of non-Bt cotton (20% of the area or five rows) is sown. Bollworms that live there are not resistant, and they mate with the rare resistant ones. So resistance stays rare.
- Refuge was mostly not sown. **Pink bollworm** became resistant to both genes in India.

### Fears and answers

| Fear | What is done |
|---|---|
| Allergy or poison in food | Feeding and allergy tests before release |
| Gene goes to weeds or wild kin by pollen | Distance; male sterility; gene put in the chloroplast |
| Pests become resistant | Refuge; two genes together |
| Harm to bees and other useful insects | Field tests |
| Seed cost, few companies | Policy, public-sector seed |

- **Cartagena Protocol** on Biosafety, for GM trade between countries: adopted **2000**, in force **2003**.

### One-liners: GM crops

- Natural genetic engineer: *Agrobacterium tumefaciens*; its plasmid is **Ti**.
- 35S promoter comes from **cauliflower mosaic virus**.
- Gene gun: **Sanford**; good for **cereals**.
- *npt II* gives **kanamycin** resistance.
- Cry toxin works in the **alkaline midgut** of caterpillars.
- GEAC means Genetic Engineering **Appraisal** Committee.
- Bt cotton came to India in **2002**.
- Golden Rice is rich in **beta-carotene**.
- Barnase makes the plant **male sterile**; barstar **restores** it.

"""

CRISPR = r"""
### What genome editing is

GM technology adds a gene at an unknown place. **Genome editing (जीनोम संपादन)** changes the plant's **own** gene at a **chosen** place. It is like correcting one letter in a book instead of pasting in a new page.

All tools work in two steps. First, a guided scissor makes a **cut in both strands**. Then the cell mends the cut, and in mending it makes the change.

| Point | **ZFN** | **TALEN** | **CRISPR-Cas9** |
|---|---|---|---|
| DNA found by | Protein (zinc finger) | Protein (TALE of *Xanthomonas*) | **RNA** |
| Cuts with | *Fok*I | *Fok*I | **Cas9** |
| Cost, ease | Hard; new protein for each target | Middle | **Easy, cheap**; only the RNA is changed |
| Many genes together | Hard | Hard | **Yes** |

### CRISPR-Cas9

**CRISPR** means **clustered regularly interspaced short palindromic repeats**. It is the **memory of a bacterium**. When a virus attacks, the bacterium keeps a small piece of the virus DNA between repeats. If the virus comes again, an RNA copy of the piece leads the **Cas9** enzyme to it, and the virus is cut.

**Jennifer Doudna and Emmanuelle Charpentier** (2012) turned this into a tool for any DNA. They won the **Nobel Prize in Chemistry, 2020**.

[[fig]]

| Part | Work |
|---|---|
| **Guide RNA** (about 20 bases) | Finds the target by pairing |
| **Cas9** | Cuts both strands, 3 bases before the PAM. Its two blades are **HNH** and **RuvC** |
| **PAM** (**NGG** for *S. pyogenes*) | Short sign that **must** lie next to the target; without it Cas9 does not cut |

**Why PAM?** The bacterium has the same virus piece in its own memory. That piece has no PAM, so Cas9 does not cut its own DNA.

**How the cell mends the cut**

| Repair | Result |
|---|---|
| **NHEJ** (non-homologous end joining) | Ends are joined in haste. A few bases are lost or added, and the **gene is switched off (knock-out)** |
| **HDR** (homology-directed repair) | If we give a template, the cell copies it: an **exact change** |

### Steps in a crop

1. Choose the gene and a **20-base** target next to a PAM.
2. Make a plasmid with guide RNA and Cas9.
3. Send it in by *Agrobacterium*, gene gun, or as ready protein (RNP).
4. Grow plants by tissue culture.
5. Read the target by sequencing.
6. Self the plant and choose offspring **without the Cas9 gene**. Now no foreign DNA is left.

[[fig]]

### Newer tools

| Tool | Point |
|---|---|
| **Cas12a (Cpf1)** | PAM **TTTV**; **sticky** ends |
| **Cas13** | Cuts **RNA** |
| **dCas9** | Dead: it binds but does not cut; used to switch genes on or off |
| **Base editing** (David Liu, 2016) | Changes C to T or A to G **without a double cut** |
| **Prime editing** (2019) | Writes small changes of any kind |

### Editing and genetic modification

| Class | Meaning | Rule in India |
|---|---|---|
| **SDN-1** | Cut, mended without template | **Exempt** from Rules 7 to 11 of the 1989 Rules (order of **30 March 2022**) |
| **SDN-2** | Small change with template | **Exempt** |
| **SDN-3** | A foreign gene is put in | Treated as **GM** |

[[fig]]

| Point | **GM (transgenic)** | **Edited, SDN-1 and SDN-2** |
|---|---|---|
| Foreign gene in the end | **Yes** | **No** |
| Change | New gene, random place | Small change, exact place |
| Like natural mutation? | No | **Yes** |
| Example | Bt cotton | Kamala rice |

### Edited crops

| Crop | Gene | Trait |
|---|---|---|
| **DRR Dhan 100 (Kamala)** | *CKX2 (Gn1a)* in Samba Mahsuri | More grains, about **20 days** earlier |
| **Pusa DST Rice 1** | *DST* in MTU 1010 | **Salt and drought** |
| **Tomato (Japan, 2021)** | GABA gene | High GABA; first CRISPR food sold |
| **Wheat** | *MLO* | Powdery mildew |
| **Rice** | *SWEET* promoters | Bacterial blight |
| **Mushroom (USA, 2016)** | PPO | No browning |

- India announced the two rice varieties on **4 May 2025**; the government calls them the world's first genome-edited rice varieties.
- **Limits:** **off-target** cuts at look-alike places, patents, crops that do not grow from tissue culture, and public doubt. A careful guide and high-fidelity Cas9 cut off-target changes.

| Year | Event |
|---|---|
| **1987** | **Ishino** sees odd repeats in *E. coli* |
| **2002** | Name **CRISPR** (Jansen and Mojica) |
| **2007** | Shown to guard bacteria from **phage** |
| **2012** | **Doudna and Charpentier** cut chosen DNA |
| **2013** | Used in plants: rice, wheat, tobacco |
| **2020** | **Nobel Prize in Chemistry** |

### One-liners: genome editing

- Cas9 is an **RNA-guided** scissor; ZFN and TALEN are **protein-guided**.
- PAM of SpCas9 is **NGG**; of Cas12a **TTTV**.
- Knock-out comes through **NHEJ**; exact change through **HDR**.
- **SDN-1 and SDN-2** plants are free from the main GM rules in India since **March 2022**.
- Kamala rice has a change in the *CKX2* gene; Pusa DST Rice 1 in *DST*.
- Editing without a double cut: **base and prime editing**.

"""

GENOMIC_SELECTION = r"""
### Genomic selection

Marker-assisted selection works for a few big genes. But yield is ruled by **hundreds of small genes**, each too small to be found alone. **Meuwissen, Hayes and Goddard (2001)** gave a new idea: do not search for the genes. Take **all** markers over the **whole genome** together, and let a model find how much each one adds.

[[fig]]

**How it is done**

1. **Training population:** 300 or more lines are genotyped **and** grown in the field.
2. A model gives a small value to every marker.
3. **Breeding population:** new seedlings are only genotyped. The model adds up their marker values. The sum is the **genomic estimated breeding value (GEBV)**.
4. The best seedlings by GEBV are crossed at once, without waiting for a field trial.
5. The model is renewed with new field data every few cycles.

| Point | MAS | Genomic selection |
|---|---|---|
| Markers | A few, linked to major genes | **Thousands**, whole genome |
| Good for | Simple traits | **Yield-type traits** |
| QTL needed first | Yes | **No** |
| Small-effect genes | Lost | **Counted** |

**Prediction accuracy** is the correlation between GEBV and the true value. It rises with a bigger training set, more markers, higher heritability, and when the two populations are **closely related**.

$$R = \frac{i \times r \times \sigma_A}{L}$$

- This is the **breeder's equation**. R is gain per year, i intensity, r accuracy, σ_A additive standard deviation, and L years per cycle. Genomic selection mainly **cuts L**.

**Worked example (Gain per year):** i = 2.06, r = 0.5, σ_A = 4 and L = 2 years. Gain is 2.06 × 0.5 × 4 / 2 = 2.06 units per year. If phenotypic selection has r = 0.7 but L = 5, its gain is 2.06 × 0.7 × 4 / 5 = 1.15. So the **less exact but faster** way wins.

*Use:* it began in **dairy cattle**, where a bull had to wait years for his daughters' milk records. Now used in maize, wheat and rice.

### Speed breeding

A new variety needs 5 to 6 selfings after the cross. In the field this takes as many years. **Speed breeding** grows the generations quickly under long light.

[[fig]]

- About **22 hours of light** and 2 hours of dark, with LED lamps, at about 22 °C by day and 17 °C by night. Shown by **Watson and co-workers (2018)** at Queensland.
- Seed is cut **before it is fully ripe**, dried and sown again.
- It gives up to **6 generations a year** of spring wheat, barley and gram, against 2 to 3 in a glasshouse.
- It works directly in **long-day** crops. **Short-day** crops such as rice and soybean need another light plan.
- **SpeedBreed** units are at IRRI-South Asia Regional Centre, **Varanasi**, and other centres.

**Joining the two:** single seed descent under speed breeding, with GEBV to choose, brings a variety years earlier.

### One-liners: genomic selection

- Genomic selection: **Meuwissen, 2001**. GEBV comes from **all** markers together.
- Training set needs **phenotype and genotype**; breeding set needs genotype only.
- It mainly cuts the **time per cycle**.
- Speed breeding uses **22 hours** of light and suits **long-day** crops.

"""

OMICS = r"""
### The omics

A gene is a plan. The plan is copied (RNA), the work is done by proteins, and the result is seen in small molecules and in the plant. Each level has its own science, which looks at **all** of them together.

| Field | Studies | It tells |
|---|---|---|
| **Genomics** | All genes (DNA) | What **can** happen |
| **Transcriptomics** | All RNA | What is being **ordered** |
| **Proteomics** | All proteins | What is **working** |
| **Metabolomics** | All small molecules | What **has happened** |
| **Ionomics** | All minerals | Nutrient state |
| **Phenomics** | All traits, by cameras and sensors | The plant as seen |
| **Metagenomics** | DNA of all microbes in a sample | Soil or gut life |

- The genome is **the same** in every cell. The proteome **changes** with tissue, age and stress. So proteomics is harder, but closer to the real work.
- Word **genomics**: Thomas Roderick, 1986. Word **proteome**: **Marc Wilkins**. Word **bioinformatics**: **Paulien Hogeweg**.

| Branch of genomics | Work |
|---|---|
| **Structural** | Maps and sequences |
| **Functional** | Finds what a gene does, by switching it off or by its RNA |
| **Comparative** | Compares species; shows **synteny** (same gene order) |

### Reading DNA: sequencing

**Sanger method (1977).** DNA is copied with a few **dideoxy** bases mixed in. A dideoxy base has no 3′-OH, so the chain **stops** there. Pieces of all lengths are made, each ending in a known base. Sorting them by size reads the sequence.

| Generation | Machine | Point |
|---|---|---|
| **First** | **Sanger** | One piece at a time, very exact |
| **Second** | **Illumina** | Crores of short reads together; cheap |
| **Third** | **PacBio, Nanopore** | **Long** reads of one molecule; good for repeats |

| Plant | Size (about, Mb) | Year |
|---|---|---|
| *Haemophilus influenzae* (first free-living organism) | 1.8 | 1995 |
| *Arabidopsis* (first plant) | 125 to 135 | **2000** |
| **Rice** (first crop) | **389** | **2002 draft, 2005** |
| **Sorghum** | 730 | 2009 |
| **Maize** | 2,300 | 2009 |
| **Soybean** | 1,100 | 2010 |
| **Potato** | 844 | 2011 |
| **Arhar** (India led) | 833 | **2011** |
| **Tomato** | 900 | 2012 |
| **Gram** | 738 | **2013** |
| **Bread wheat** | **About 17,000** | **2018** |

- Wheat was late because its genome is **40 times** that of rice, with three sub-genomes and over 80% repeats.

### Studying RNA and protein

| Tool | Use |
|---|---|
| **qPCR** | Measures RNA of one gene |
| **Microarray** | Thousands of known genes on a chip |
| **RNA-seq** | All RNA, known or not |
| **2D gel** | Parts proteins by **charge**, then by **size** |
| **Mass spectrometry (MALDI-TOF)** | Names a protein by the weight of its pieces |
| **Yeast two-hybrid** | Finds which proteins join |

[[fig]]

*Use in farming:* comparing a drought-hardy and a weak rice under stress shows which genes and proteins rise only in the hardy one. These are candidates for breeding and editing.

### Bioinformatics

**Bioinformatics (जैव सूचना विज्ञान)** stores and reads biological data with computers. Without it a sequence is only a string of A, T, G and C.

{DBFIG}**Paulien Hogeweg and Ben Hesper** gave the word in **1970**. **Margaret Dayhoff** made the first protein atlas (1965).

| Database | Keeps |
|---|---|
| **GenBank** (NCBI, USA), **EMBL-ENA** (Europe), **DDBJ** (Japan) | DNA sequence; the three share data daily (**INSDC**) |
| **UniProt, Swiss-Prot, PIR** | Protein sequence |
| **PDB** | **3D structure** of protein |
| **KEGG, Gene Ontology** | Pathway, function |
| Pfam, PROSITE | Protein families |
| **Gramene, RAP-DB, TAIR, MaizeGDB** | Grasses; rice; *Arabidopsis*; maize |
| **PubMed** | Research papers |

- A **FASTA file** starts with **">"**, then the name, then the sequence on the next line.

**A simple use:** a new gene is found in bajra. BLAST shows that it matches a drought gene of rice. So its work can be guessed in minutes and tested next.

### Comparing sequences

Two sequences are written one below the other so that most letters match. This is **alignment**.

| Word | Meaning |
|---|---|
| **Identity** | Same letter at a place |
| **Similarity** | Alike amino acids also count |
| **Homology** | **Same ancestor**; yes or no, never a % |
| **Orthologue, paralogue** | Split by species; by gene copy |

$$\text{Identity (\%)} = \frac{\text{same places}}{\text{places compared}} \times 100$$

**Worked example (identity):** 36 of 40 places match: **90%**.

{ALIGN}| Way | By | Kind |
|---|---|---|
| **Needleman-Wunsch (1970)** | Exact, slow | **Global**: end to end |
| **Smith-Waterman (1981)** | Exact, slow | **Local**: best part |
| **BLAST (Altschul, 1990)** | Quick words | Local, fast |
| **FASTA (Pearson, Lipman)** | Quick words | Local |
| **Clustal, MUSCLE** | | **Many** sequences |

| BLAST | Query | Against |
|---|---|---|
| **blastn** | DNA | DNA |
| **blastp** | Protein | Protein |
| **blastx** | **DNA, translated** | Protein |
| **tblastn** | Protein | DNA, translated |

- **E-value** near **0** means the match is not by chance. Score tables: **PAM (Dayhoff), BLOSUM 62 (Henikoff)**.

{TREE}- A **phylogenetic tree** shows how species or genes are related. In a **phylogram** branch length shows the amount of change; in a **cladogram** only the order of branching matters.
- **Shape of a protein** is found by X-ray, NMR and cryo-EM. **AlphaFold** guesses it by computer; the **Nobel Prize in Chemistry 2024** went to **Baker, Hassabis and Jumper**.
- *Other uses:* marker and primer design, search for new drugs and pesticides (docking), genomic selection.
- *India:* **IASRI**, New Delhi, with the **ASHOKA** supercomputer; **Indian Biological Data Centre, Faridabad**. India took part in the genomes of **rice (chromosome 11), tomato (5) and wheat (2A)**.

### One-liners: genomics

- First plant sequenced: *Arabidopsis thaliana*. First crop: **rice**.
- Sanger sequencing uses **dideoxy** bases.
- BLAST searches for **similar sequences**. Local: **Smith-Waterman**. Global: **Needleman-Wunsch**.
- Homology is not given as a **percentage**.
- PDB stores **protein structures**; **AlphaFold** guesses them.
- MALDI-TOF is used in **proteomics**.
- 2D gel: first **charge**, then **size**.
- GenBank is kept by **NCBI**, USA.

"""

THERAPY = r"""
### Gene therapy and other uses

**Gene therapy (जीन चिकित्सा)** puts a good gene in a patient whose own gene is faulty. In the **ex vivo** way, cells are taken out, changed in the laboratory and put back. In the **in vivo** way, the gene is sent straight into the body.

[[fig:2]]

The first case (**1990**) was a four-year-old child with **ADA deficiency**. Without this enzyme white blood cells die and there is no defence against germs. White cells (T cells) were taken out, a harmless **retrovirus** carried the ADA gene into them, and they were put back. It helped, but T cells do not live for ever, so it had to be **repeated**. A lasting cure needs the gene in bone marrow cells.

| Field | Use |
|---|---|
| **Medicine** | **Human insulin** (Humulin, **1982**; first GM drug), hepatitis B vaccine |
| **Farm** | Bt cotton, Golden Rice |
| **Industry** | **Chymosin** for cheese, enzymes for washing powder |
| **Environment** | **Superbug** for oil spills: *Pseudomonas*, **Ananda Mohan Chakrabarty**; the US Supreme Court allowed the patent in **1980** |

**From idea to use.** A gene in a plant is not yet a new variety. It must be shown to be there (**PCR**), to be joined in the genome (**Southern**), to work (**Northern, Western**), to pass to the seed, to do its job in the field, and to be **safe**. Only then comes approval.

"""

FIG = "[[fig]]\n\n"
NOFIG = lambda t: t.replace(FIG, "")
fill = lambda t, **k: re.sub(r"\{([A-Z]+)\}", lambda m: k.get(m.group(1), ""), t)
LIBRARY = "| Gene library | Has |"

AFO_REPLACE = {
    "U11.T03.S01": RDNA,
    "U11.T03.S02": MARKERS_1 + BLOT + PCR + MARKERS_2,
    "U11.T03.S03": GM,
    "U11.T03.S04": CRISPR,
    "U11.T03.S06": GENOMIC_SELECTION,
    "U11.T03.S08": fill(OMICS, DBFIG=FIG, TREE=FIG),
    "U19.T01.S04": fill(NOFIG(OMICS), DBFIG="[[fig:2]]\n\n", ALIGN="[[fig:1]]\n\n"),
    # figure 4 of this lesson is a site drawing, placed by svg_map_u11_u20 after "Way 1"
    "U19.T01.S05": NOFIG(RDNA).replace(LIBRARY, "[[fig:3]]\n\n" + LIBRARY) + NOFIG(BLOT) + PCR.replace("[[fig]]", "[[fig:1]]")
                   + NOFIG(GM)
                   + NOFIG(CRISPR) + THERAPY,
}
AFO_APPEND = {}
