"""Full chapters: plant tissue culture, haploids and apomixis, somatic hybridisation.

Written as complete book chapters (idea, reason, procedure, factors, uses, limits), then one-liners.
Each part is written once and shown in every lesson that needs it. [[fig]] keeps a lesson's own figure.

Sources (book_build): ecourse_text/EC-GPBR311.txt lectures 1 to 18; 01_sources/text/P04A-021
(Annamalai GPB 316: contamination, meristem culture, freezing, NCS-TCP); banana limits: GH07-014.
From general knowledge, not in those texts: autoclave setting, filter pore size, test-tube fertilisation
year (1962), wheat x maize and Stock 6 haploids, Kao and Michayluk (PEG), Keller and Melchers (high pH).
"""

FIG = "\n[[fig]]\n"

BASICS = r"""
### What plant tissue culture means

**Plant tissue culture (पादप ऊतक संवर्धन)** is the growing of plant cells, tissues, organs, embryos or protoplasts on an artificial nutrient medium, in a glass or plastic vessel, under germ-free (**aseptic**) and controlled conditions. Because the work is done in glass, it is also called *in vitro* **culture**. Growth inside the living plant is called *in vivo*.

The piece of plant that is cut out and placed on the medium is the **explant (कर्तोतक)**. It may be a shoot tip, a node, a piece of leaf, an anther, an ovule or an embryo. When a part of the growing culture is moved to fresh medium, the step is called **subculture** or a **passage**. Subculture is needed because the tissue uses up the nutrients, the medium dries, and waste products collect around the tissue.

Three things must be right for a culture to succeed:

1. **The right explant.** Young, actively dividing tissue responds better than old, hard tissue.
2. **The right medium.** The tissue in culture cannot make its own food at first, so sugar, salts, vitamins and hormones must all be supplied.
3. **The right environment.** The vessel must be free of microbes, and light and temperature must be controlled.

### Totipotency: why one cell can become a plant

The whole subject rests on one property of plant cells. **Totipotency (पूर्णशक्तता)** is the ability of a single living plant cell to grow into a complete plant. Every living cell of the plant body carries the full set of genes. In a leaf cell most of those genes are switched off, but they are not lost. Even a mature cell can return to the dividing state, provided that it still has a **living nucleus and an intact cell membrane**. Dead cells such as xylem vessels therefore cannot do this. In most animal cells, by contrast, specialisation can't normally be reversed.

A mature cell expresses its totipotency in two steps.

**Step 1, dedifferentiation.** The mature, non-dividing cell goes back to the dividing (meristematic) state. It forms a soft, unorganised lump of cells called **callus (कैलस)**.

**Step 2, redifferentiation.** Cells of the callus become specialised again and form shoots, roots or embryos.

The word *differentiation* on its own means the normal process by which dividing cells become different types, such as xylem, phloem and epidermis.

**The proof came from carrot.** **F. C. Steward and co-workers (1958)** cut small pieces from the phloem region of a carrot root and grew them in liquid medium in slowly rotating flasks. Single cells and small clumps broke away into the liquid. Some clumps formed roots. When these were moved to a semi-solid medium they formed shoots too, and the small plants grew in soil until they flowered. Phloem from the roots of these new plants could be used to repeat the whole cycle. A mature storage-root cell had produced a complete flowering plant.

**Exam trap:** The *word* totipotency was used by **Morgan (1901)**. The *idea* of growing single plant cells was given by **Haberlandt (1902)**, who is the **father of plant tissue culture**. The *proof* came from **Steward (1958)** in carrot.

### How the subject developed

**Gottlieb Haberlandt**, a German botanist, tried in 1902 to grow single green cells taken from leaves. The cells stayed alive and became bigger, but they never divided. He failed for clear reasons: he used mature, fully specialised mesophyll and palisade cells, much of his material was from monocots, his cultures became contaminated, and plant hormones were not yet known. Even so, he correctly said that future work would find the conditions in which isolated cells divide.

For the next thirty years, workers looked for a better starting tissue and a better medium. **Hannig (1904)** grew mature embryos of radish and other crucifers. In 1922 Robbins and Kotte grew root tips for short periods. **P. R. White (1934)** then kept **tomato root tips** growing without limit by subculture in liquid medium. In **1939, White, Gautheret and Nobecourt**, working separately, showed that callus can be grown for an unlimited time.

The next advance came from growth substances. **Van Overbeek (1941)** showed that **coconut milk** helps very young *Datura* embryos to grow. **Miller, Skoog and co-workers (1955)** discovered **kinetin**, the first cytokinin. In **1957 Skoog and Miller** showed that the *ratio* of auxin to cytokinin decides whether callus forms roots or shoots. This one finding made planned regeneration possible.

After 1960 the methods used today followed quickly, as the table shows.

| Year | Scientist | Work |
|---|---|---|
| 1902 | **Haberlandt** | First attempt to grow isolated plant cells |
| 1904 | Hannig | First embryo culture |
| 1925 | Laibach | Embryo culture used to save a hybrid of flax (*Linum*) |
| 1934 | White | Tomato roots grown without limit |
| 1939 | White, Gautheret, Nobecourt | Callus grown without limit |
| 1941 | Van Overbeek | Coconut milk in the medium |
| 1946 | Ball | Whole plants from shoot tips of *Lupinus* and *Tropaeolum* |
| 1952 | **Morel and Martin** | **Virus-free dahlia** by meristem culture |
| 1954 | Muir and co-workers | First cell suspension culture |
| 1955 | Miller, Skoog and co-workers | Discovery of **kinetin** |
| 1957 | **Skoog and Miller** | Auxin and cytokinin ratio controls roots and shoots |
| 1958 | **Steward**; Reinert | Somatic embryos in carrot |
| 1960 | **Cocking** | Protoplasts set free with enzymes |
| 1960 | Morel | Virus-free orchid *Cymbidium* by meristem culture |
| 1960 | Bergmann | Plating of single cells on solid medium |
| 1962 | **Murashige and Skoog** | **MS medium** |
| 1962 | Kanta, Rangaswamy and Maheshwari | Test-tube fertilisation in opium poppy |
| 1964 | **Guha and Maheshwari** | **Haploids from anthers** of *Datura innoxia* |
| 1970 | Kasha and Kao | Haploid barley by the *bulbosum* method |
| 1971 | **Takebe** | Whole tobacco plants from protoplasts |
| 1972 | **Carlson** | First somatic hybrid, in tobacco |
| 1974 | Murashige | Stages of micropropagation |
| 1978 | **Melchers** | Pomato |
| 1981 | **Larkin and Scowcroft** | Term *somaclonal variation* |
| 1983 | Zambryski and others | Ti plasmid used to carry genes into plants |
"""

MEDIA = r"""
### Culture medium: what each part does

A plant in the field makes sugar by photosynthesis and gets salts from soil. A small explant in a tube can do neither well. The medium must therefore supply everything: **water, mineral salts, a carbon source, vitamins, growth regulators** and, for solid medium, **a gelling agent**. It must also have the correct pH and osmotic pressure.

**1. Mineral salts.** The major elements are **N, P, K, S, Ca and Mg**. The minor elements are **Fe, Mn, Zn, B, Cu, Mo, I and Co**.

- **Nitrogen** matters most for growth and for shoot formation. The total is usually **25 to 60 mM**, given as both **nitrate and ammonium**. Ammonium alone is unsuitable, because as the tissue absorbs it the medium becomes acidic (pH falls below 5) and nutrients become less available. Nitrate alone can work, but growth is usually better when some ammonium is present.
- **Phosphorus** is given as phosphate, which also helps to hold the pH steady. More than about 2 mM often slows growth.
- **Potassium** is best at about **20 mM**. When nitrogen is low, extra potassium helps somatic embryos to form.
- **Calcium** is best at about **3 mM**. Calcium and magnesium oppose each other: when one is raised, the need for the other rises too.
- **Iron** settles out of the medium at high pH, so it is given as **Fe-EDTA (chelated iron)**, which stays dissolved.

**2. Carbon source.** **Sucrose at 2 to 5%** is standard, and **3% (30 g per litre)** is the usual dose. It is better than glucose or fructose for most tissues, and during autoclaving some of it breaks into usable simple sugars. Sugar also controls the osmotic pressure of the medium.

**3. Vitamins.** Only **thiamine (B₁)** is needed by almost all cultures. Pyridoxine (B₆), nicotinic acid (B₃) and calcium pantothenate (B₅) are added for better growth. *Myo*-inositol and the amino acid glycine are also common.

**4. Natural extracts.** Coconut water, casein hydrolysate, yeast extract, malt extract, and tomato or orange juice may be added. **Coconut water (liquid endosperm)** supplies cytokinin and amino acids. The weakness of all these extracts is that their composition is **unknown and changes from batch to batch**, so results can't be repeated exactly. They are avoided when a fully defined medium works.

**5. Gelling agent.** **Agar**, obtained from red seaweed, is used at **0.8 to 1.0%**. Too much agar makes the medium hard and nutrients can't move to the tissue. Gelrite, agarose, alginate and gelatin are substitutes. Agar is not a food for the plant. It only supports the tissue.

**6. Activated charcoal.** About **0.5 to 2 g per litre** may be added to absorb the brown phenolic substances that some tissues release. Its drawback is that it absorbs hormones too.

**7. pH.** The pH is set between 5.0 and 6.0 **before** agar is added and before autoclaving. About **5.8** is best for most plants. Above 6.0 the gel becomes too hard, and below 5.0 the agar does not set properly.

### Growth regulators and the auxin to cytokinin ratio

**Auxins** cause cell enlargement, callus growth and rooting. **2,4-D** is the strongest for making **callus**. **NAA and IBA** are the usual choices for **rooting**. IAA is the natural auxin but it breaks down in heat and light. Auxins are first dissolved in a little **ethanol or dilute sodium hydroxide**, because they don't dissolve well in water.

**Cytokinins** cause cell division and shoot formation. **BAP, kinetin, 2-iP and zeatin** are common. They are first dissolved in a little **dilute hydrochloric acid or sodium hydroxide**.

**Gibberellin (GA₃)** is used less often. It lengthens shoots and helps embryos to grow into plantlets. **Abscisic acid (ABA)** helps somatic embryos to mature properly.

The key rule was given by **Skoog and Miller (1957)** from tobacco pith callus. What matters is the **ratio** of the two hormones, not the amount of either one alone.

| Auxin : cytokinin | What the tissue forms |
|---|---|
| **High auxin, low cytokinin** | **Roots** |
| **Low auxin, high cytokinin** | **Shoots** |
| **Both at medium, balanced level** | **Callus** |

This is why a laboratory uses different media one after the other. A callus medium has 2,4-D. A shoot medium has more BAP. A rooting medium has IBA or NAA and little or no cytokinin.

**Memory aid:** **A**uxin works **A**t the roots. **C**ytokinin works at the **C**rown (shoots).

### Named media and where each is used

| Medium | Main use | Special point |
|---|---|---|
| **MS**, Murashige and Skoog, 1962 | Most plants, monocots and dicots | **High salt**, high nitrogen; made for tobacco callus |
| **LS**, Linsmaier and Skoog, 1965 | As MS | MS salts with fewer vitamins |
| **B5**, Gamborg, 1968 | Cell suspension, protoplast | Made for **soybean** cells; low ammonium |
| **N6**, Chu, 1975 | **Anther culture of cereals**, mainly rice | Made in China |
| **Nitsch and Nitsch (NN)**, 1969 | Anther culture | Made for tobacco |
| **White's** | Root culture | **Low salt** |
| **WPM**, Lloyd and McCown, 1980 | **Woody plants** | Low salt |
| **SH**, Schenk and Hildebrandt, 1972 | Monocots and dicots, legumes | |
| **Knudson C** | **Orchid** seed | |

### Solid and liquid medium

| Point | Solid (agar) medium | Liquid medium |
|---|---|---|
| Seeing and handling the tissue | Easy | Difficult |
| Air supply | Enough without shaking | Needs **shaking** or a paper bridge |
| Contact with nutrients | Only the lower surface | The whole surface |
| Speed of growth | Slower | **Faster** |
| Harmful wastes | Collect near the tissue | Become diluted |
| Main use | Callus, shoots, rooting, storage | **Cell suspension**, large-scale culture |
| Main problem | Uneven supply of nutrients | Glassy, water-soaked shoots (**vitrification**) |

### Making one litre of MS medium

1. Take about 700 mL of distilled water. Add measured amounts of the **stock solutions** (major salts, minor salts, iron, vitamins). Dissolve each one fully before adding the next, or calcium and phosphate will form a solid that settles.
2. Add **30 g sucrose** and stir until it dissolves.
3. Add the hormones that survive heating.
4. Make the volume up to 1 litre and set the **pH to 5.8** with dilute NaOH or HCl.
5. Add **8 g agar** and heat until the liquid is clear.
6. Pour into tubes or bottles and close them.
7. **Autoclave at 121 °C and 15 lb per square inch (about 1.06 kg per cm²) for 15 to 20 minutes.**
8. Add **heat-sensitive** substances such as GA₃, ABA and zeatin through a **0.22 µm membrane filter** when the medium has cooled to about 50 °C but has not yet set.
"""

STERILE = r"""
### Sterile technique: keeping microbes out

The medium is rich in sugar and salts, so bacteria and fungi grow on it far faster than the plant tissue. They cover the explant, turn sugar into acids and alcohol, and can bring the pH down below 3. A contaminated culture is lost. Contamination comes from **four sources**: the vessels and medium, the **explant itself**, the air of the working area, and the worker's hands, breath and clothes.

Each source has its own treatment, because a method that suits glass would kill a plant.

| What is sterilised | Method | Reason |
|---|---|---|
| Medium, water, glassware | **Autoclave** (moist heat, 121 °C) | Kills even heat-resistant bacterial spores |
| Empty dry glassware, metal tools | **Hot-air oven**, 160 to 180 °C | Dry heat; no water left behind |
| Forceps, scalpel during work | Dip in **alcohol, then flame** | Quick, repeated many times |
| Heat-sensitive hormones, enzymes | **Membrane filter** | Heat would destroy them |
| Working air | **Laminar air flow** with **HEPA filter** | Blows a steady stream of germ-free air over the table |
| Hands, table | **70% ethanol** | Kills surface microbes |
| Explant | Chemical surface sterilisation | Must kill microbes without killing the tissue |

**Surface sterilisation of an explant** follows a fixed order:

1. Wash in running tap water for 20 to 30 minutes, with a few drops of detergent.
2. Dip in **70% ethanol for some seconds**. Longer exposure kills the tissue.
3. Inside the laminar flow, treat with **mercuric chloride (0.1%)** for a few minutes, or with **sodium or calcium hypochlorite (1 to 2%)** for 10 to 20 minutes.
4. Rinse **three or more times** with sterile water. Mercuric chloride is poisonous and hard to wash off, so careful rinsing matters.
5. Cut off the outer damaged part and place the explant on the medium.

If the cultures still become contaminated, the treatment was too weak. If the explants turn brown and die without microbes, it was too strong.

**Types of contamination.** Bacteria make liquid medium **cloudy** and may give a bad smell. Fungi form **cottony threads**, or balls in liquid medium. Yeasts give a milky cloudiness. Common fungi are *Penicillium*, *Fusarium*, *Cladosporium* and *Neurospora*. Some bacteria live **inside** the plant (**endogenous or systemic contamination**), so surface treatment can't reach them and they appear after several subcultures. **Viruses can't be seen at all**: the plantlet looks healthy and the disease appears later, which is why mother plants must be tested. Mites and thrips carry spores from one bottle to another. A contaminated bottle is **autoclaved before it is opened and washed**.
"""

CULTURE_TYPES = r"""
### Types of culture

Cultures are named after what is placed on the medium.

**Callus culture.** An explant is placed on solid medium with enough auxin, usually 2,4-D. Cells near the cut surface start to divide and form a mass of thin-walled parenchyma cells. The callus can be **compact** (hard) or **friable** (loose and crumbly). Friable callus is the better one for making cell suspensions. With regular subculture a callus can be kept for years. It is used to regenerate plants, to start suspensions, to isolate protoplasts, to transform cells with new genes, and as a source of somaclonal variation.

**Cell suspension culture.** A piece of friable callus is moved to **liquid medium** and kept on a **shaker at about 100 rotations per minute and 25 °C**. Shaking does two jobs: it breaks the callus into single cells and small groups, and it supplies air. **Pectinase** may be added to separate cells that stick together. Cells grow faster here than on agar. In a **batch culture** the cells grow in a fixed volume until the food is finished. In a **continuous culture** fresh medium is added and old medium removed, so growth stays steady.

**Large-scale culture in bioreactors.** Plant cells are large and their walls break easily. A bioreactor with a mechanical stirrer damages them, so an **airlift bioreactor** is used, in which rising air bubbles both stir the cells and supply oxygen. The purpose is to obtain **secondary metabolites** (useful plant chemicals) without growing the crop in a field. The red dye **shikonin** from *Lithospermum erythrorhizon* is the classic example.

**Organ culture.** A whole organ such as a root tip, shoot tip, ovary or embryo is cultured and keeps its structure.

**Protoplast culture.** Cells without walls are cultured. They are used for fusion and for gene transfer.

| Culture | Explant | Main purpose |
|---|---|---|
| **Meristem culture** | Shoot tip dome, 0.1 to 0.5 mm | **Virus-free plants** |
| **Nodal or shoot-tip culture** | Node, larger shoot tip | **Rapid cloning** |
| **Anther, microspore culture** | Anther, young pollen | **Haploids** (male origin) |
| **Ovary, ovule culture** | Unfertilised ovary or ovule | **Haploids** (female origin); early embryo rescue |
| **Embryo culture** | Young or mature embryo | **Rescue of hybrids**, breaking dormancy |
| **Endosperm culture** | Endosperm | **Triploids** (seedless) |
| **Seed culture** | Seed | **Orchids**; clean seedlings |
| **Protoplast culture** | Cell without wall | **Somatic hybrids**, cybrids |
"""

ORGANOGENESIS = r"""
### Morphogenesis: how a plant forms from cultured tissue

**Morphogenesis** is the development of form. In culture a complete plant can arise by **two routes**: **organogenesis**, in which shoots and roots form one after the other, and **somatic embryogenesis**, in which a complete embryo forms from a body cell.

### Organogenesis

**Organogenesis (अंगजनन)** is the formation of organs, mainly shoots and roots, from cultured tissue. Shoot formation is called **caulogenesis** and root formation is called **rhizogenesis**. White (1939) first saw shoots form in tobacco callus. Nobecourt (1939) first saw roots form in carrot callus.

**What happens inside the callus.** Most callus cells are large, with a big vacuole and little cytoplasm. In a few places, groups of cells start dividing quickly. These cells become small, with **dense cytoplasm, a large central nucleus** and very small vacuoles, so they look just like the cells of a normal growing tip. Such a group is called a **meristemoid** (**Torrey, 1966**). The callus stores starch before this stage and uses it up as the meristemoid forms, because building an organ needs energy. The meristemoid pushes out as a small bump and becomes either a shoot bud or a root, depending on the hormone ratio.

**Direct organogenesis** has no callus stage:

Explant → meristemoid → shoot or root

**Indirect organogenesis** passes through callus:

Explant → callus → meristemoid → shoot or root

Direct organogenesis gives more uniform plants. The callus stage in the indirect route allows changes in chromosomes and genes, so **off-type plants** are more common.

A shoot formed in this way has **no root of its own**. It must be cut and moved to a rooting medium. Organogenesis therefore needs **two different hormone signals**, one for the shoot and another for the root.
"""

SOMATIC_EMBRYO = r"""
### Somatic embryogenesis

**Somatic embryogenesis (कायिक भ्रूणजनन)** is the formation of an embryo from a **body (somatic) cell**, without the joining of male and female gametes. Such an embryo is called a **somatic embryo** or **embryoid**, and the plant grown from it is sometimes called an **embling**. It was first seen in **carrot** by **Steward (1958)** in suspension culture and by **Reinert (1959)** in callus on agar.

**The stages are the same as in a seed embryo:** globular → heart-shaped → torpedo-shaped → cotyledonary stage. In monocots the middle stages have different names, but the order of development is similar.

**The process needs two media:**

1. **Induction, with auxin.** An auxin, usually **2,4-D**, makes the cells divide and form small, dense clumps called **proembryogenic masses**. As long as auxin is present these clumps multiply but do **not** turn into embryos.
2. **Development, without auxin.** When auxin is **removed or reduced**, each clump forms embryos.

Then comes **maturation**. If the embryos germinate at once, the plantlets are weak. A period on **high sucrose, on ABA, or with slow drying** makes them store food and become strong, and many more of them grow into plants. Growth of a somatic embryo into a plantlet is called **conversion**.

**Direct embryogenesis** starts from cells of the explant that were already able to form embryos (**pre-embryogenic determined cells**, PEDC). They are found in young embryos, hypocotyl and nucellus. **Indirect embryogenesis** passes through callus, and the cells gain this ability in culture (**induced embryogenic determined cells**, IEDC). When new embryos keep forming on the surface of older somatic embryos, the process is called **secondary, repetitive or recurrent embryogenesis**. It is useful because embryos can be multiplied without a callus stage.

**Factors that decide success**

- **Genotype.** Members of the carrot family respond easily. Within one crop, varieties differ widely: of 500 rice varieties tested, only 19 gave a very good response.
- **Explant.** **Immature embryos** are the best explant for cereals and other difficult crops.
- **Nitrogen.** Some reduced nitrogen (ammonium or amino acids) is needed at induction.
- **Potassium and oxygen.** High potassium and low dissolved oxygen help in several species.
- **Age of culture.** With repeated subculture the tissue slowly **loses** its power to form shoots or embryos, because chromosome numbers change and the cells get used to the hormones. Old cultures are therefore replaced with fresh ones.

| Point | Shoot bud (organogenesis) | Somatic embryo |
|---|---|---|
| Origin | Usually **many cells** | Usually a **single cell** |
| Poles | **One** (shoot only) | **Two** (shoot and root) |
| Link with the parent tissue | Vascular strands join it to the callus | **No** vascular link |
| Separation | Must be cut off | Comes away easily |
| Rooting step | **Needed** | **Not needed** |

| Point | Zygotic embryo (in seed) | Somatic embryo |
|---|---|---|
| Starts from | Zygote, after fertilisation | Body cell |
| Genetic make-up | Mixture of both parents | **Copy of one plant** |
| Endosperm and seed coat | Present | **Absent** |
| Dormancy | Common | Usually absent |

**Exam trap:** **2,4-D starts** somatic embryogenesis, but its **removal** is what lets the embryos develop. A question that says "embryos develop on high 2,4-D" is wrong.
"""

MICRO = r"""
### Micropropagation

**Micropropagation (सूक्ष्म प्रवर्धन)** is the rapid multiplication of genetically identical plants through tissue culture. All plants raised from one mother plant without sexual reproduction form a **clone**. In the field, a banana plant gives only a few suckers in a year. In culture, one shoot tip can give thousands of plants in the same time, in any season. Orchids were the first plants multiplied commercially in this way. In India, **banana, sugarcane, potato, strawberry, cardamom, vanilla, teak, bamboo and ornamentals** are the main examples.

### Three ways to multiply shoots

**1. Axillary branching (bud multiplication).** Every node has a bud in the leaf axil. In the plant this bud stays asleep because auxin from the growing tip holds it back (**apical dominance**). In culture, **cytokinin** breaks this control. The bud grows into a shoot, the buds on that shoot grow too, and the explant becomes a bunch of shoots. The bunch is divided and the process is repeated. No new bud has to be created, so the plants are **the most true to type**. This is the **preferred commercial method**.

**2. Adventitious buds.** Buds form where they normally don't occur, for example on a piece of leaf, stem or bulb scale. Multiplication is faster than by axillary branching, but the risk of change is higher. This method should not be used for **chimeras** (plants whose layers differ genetically, such as many variegated plants), because the layers separate and the leaf pattern is lost.

**3. Through callus or somatic embryos.** This route gives the **largest number** of plants and suits bioreactors, but callus is genetically unstable, so more off-types appear.

### The five stages

**Stage 0: preparing the mother plant.** A healthy, high-yielding, true-to-type plant is chosen and **tested for viruses**. It is grown in a clean glasshouse for some weeks and watered at the base, not from above, so that the leaves stay dry and carry fewer microbes.

**Stage I: starting the culture.** The explant is surface-sterilised and placed on medium. For fast cloning, a shoot tip or node is used. For virus-free plants, a very small meristem is needed. The main danger here is contamination. The second is **browning**.

**Stage II: multiplication.** Shoots are multiplied on a medium with **more cytokinin than auxin**. Every **3 to 6 weeks** the bunch is divided and moved to fresh medium, and the number increases **3 to 10 times** in each cycle. The number of cycles is limited, because off-types increase with every passage. For certified **banana** the limit is **8 passages**.

**Stage III: rooting.** Shoots about **2 cm** long are separated and placed on a medium with **IBA or NAA**, less salt (often half-strength MS) and no cytokinin. In some crops, shoots are rooted directly in the potting mix to save cost. Somatic embryos skip this stage because they already have a root end.

**Stage IV: hardening (acclimatisation, कठोरीकरण).** The plantlet moves from the bottle to soil. This stage decides profit or loss, and it is explained below.

**Growth-room conditions:** temperature about **25 °C** (20 to 30 °C), light **1000 to 5000 lux** for **16 hours** a day, then 8 hours of darkness.

**Worked example (number of plants):** One banana shoot tip gives 4 shoots in every cycle. After 8 cycles the number is $4^8 = 65{,}536$ shoots. If 80% survive rooting and hardening, the plants ready for sale are $65{,}536 \times 0.80 \approx 52{,}429$.

### Hardening: why plantlets die and how to save them

A plantlet in a bottle lives an easy life. The air inside is almost **100% humid**, sugar comes from the medium, and light is weak. As a result:

- the leaf has almost **no wax (cuticle)** on its surface,
- the **stomata don't close properly**,
- the roots have few root hairs and weak links with the stem,
- the leaves do little photosynthesis, because the plant is living on supplied sugar (**heterotrophic**).

If such a plant is put straight into a field it loses water faster than it can absorb it, and it wilts within hours. Hardening gives it time to form new, normal leaves and roots.

1. Take the plantlet out and **wash off all agar** gently with lukewarm water. Sugar left on the roots invites fungi.
2. Dip the roots in a mild fungicide.
3. Plant in small pots or trays of a sterile, loose mixture such as **cocopeat, peat, perlite, vermiculite or sand**.
4. **Primary hardening:** keep in a mist chamber or polyhouse at **90 to 100% humidity** and low light for the first **10 to 15 days**.
5. Lower the humidity and raise the light slowly over **2 to 4 weeks**.
6. **Secondary hardening:** move to a shade-net house in larger bags with soil and compost for some weeks, then plant in the field.

### Problems and their control

**Browning of the medium.** The cut surface of woody plants, banana and sugarcane releases **phenols**. These oxidise, turn brown and poison the tissue. Control: use young tissue, add **antioxidants** (ascorbic acid or citric acid at about 150 mg per litre), add **activated charcoal or PVP** to absorb phenols, keep cultures in the **dark** for the first days, and move the explant to fresh medium every few days.

**Vitrification (hyperhydricity).** Shoots look **glassy, swollen, water-soaked and brittle**. The causes are very high humidity in the vessel, liquid medium, too much cytokinin and too much ammonium. Control: improve air exchange, use more agar, and reduce cytokinin and ammonium.

**Off-types.** Plants differ from the mother plant (**somaclonal variation**). Control: use axillary branching, avoid callus, limit the number of passages, and test samples with DNA markers.

**Shoot-tip death, unwanted callus and poor rooting** are corrected by changing calcium, hormone and salt levels.

### Advantages and limits

**Advantages.** A very large number of plants comes from one small piece in little space. The work goes on throughout the year. The plants are uniform and true to type, and they can be made virus-free. Plants that don't set seed, or that multiply slowly, can be increased. In plants with separate male and female individuals, the wanted sex can be multiplied (**female papaya, male asparagus**). Planting material is easy to exchange between countries because it carries no soil or pests.

**Limits.** The laboratory, power and trained workers are costly. A hidden virus or an off-type is multiplied thousands of times too. Many woody plants respond poorly, and plants are lost during hardening. A uniform clone is also at equal risk everywhere if a new disease arrives.

### Quality control in India: NCS-TCP

Because a farmer can't see a virus or an off-type in a small plant, India has the **National Certification System for Tissue Culture Raised Plants (NCS-TCP)**, run by the **Department of Biotechnology (DBT)**, which is the certification agency.

- A tissue culture company with a capacity of at least **0.5 million (5 lakh) plants a year** can be **recognised for 2 years** after inspection.
- **Accredited Test Laboratories** test samples for **viruses** and for **genetic uniformity**, then issue the certificate and label.
- **Referral laboratories** settle disputes. IARI, New Delhi, does so for viruses.
- For **banana**, at least **0.1%** of the plantlets (minimum 10) are tested. They must be free of **banana bunchy top, cucumber mosaic, banana bract mosaic and banana streak** viruses.
"""

MERISTEM = r"""
### Meristem culture and virus-free plants

Crops grown from cuttings, tubers, setts or suckers pass viruses on to every new crop. There is no chemical that cures a virus-infected plant in the field, so yield falls year after year. This is called **degeneration** or "running out", as in seed potato. Meristem culture is the answer. **Morel and Martin (1952)** first used it to recover healthy **dahlia** from an infected plant.

**Why the growing tip is almost free of virus**

- Viruses move long distances in the **phloem**, and the dome of the shoot tip has **no vascular tissue** yet.
- Through plasmodesmata they move only slowly from cell to cell, while the tip keeps growing away from them.
- Cells of the tip divide very fast, and the virus can't multiply at the same speed.
- The high level of auxin in the tip may also check the virus.

So the amount of virus **falls towards the tip**. The smaller the piece, the more likely it is to be virus-free.

**The size problem.** The true dome is only about **0.1 mm wide and 0.25 to 0.3 mm long**. A piece this small has little stored food and often dies. A larger piece survives better but may carry virus. The compromise is a tip of **0.2 to 0.5 mm with one or two leaf primordia**.

**Exam trap:** Success in removing virus is **inversely** related to meristem size, but survival is **directly** related to it.

**Procedure**

1. Test the mother plant and record which viruses it has.
2. Give **heat treatment (thermotherapy)**: keep the plant at **35 to 40 °C** for days or weeks. The plant grows on, but the virus multiplies less, so a larger tip can then be used.
3. Surface-sterilise the bud. Under a stereo microscope remove the outer leaves and cut out the tip.
4. Culture it on MS medium with low hormones. Avoid callus.
5. Grow the plantlet and **test it again for viruses, more than once** (indexing), with ELISA, PCR or indicator plants.
6. Multiply only the plants that pass. Keep them in an insect-proof net house, because a clean plant is **not resistant** and can be infected again by aphids and other vectors.

**Other aids.** **Chemotherapy:** an antiviral chemical such as **ribavirin (virazole)** is added to the medium. **Cold treatment:** plants are held near 5 °C before the tip is taken. **Shoot-tip grafting (micrografting):** a tiny tip is grafted on a young seedling rootstock in a tube. It is the standard method in **citrus**, whose meristems root poorly in culture.

**Uses.** Clean planting material of **potato, sugarcane, banana, sweet potato, cassava, strawberry, carnation, dahlia and orchids**; safe exchange of germplasm between countries; and material for long-term storage.

**Exam trap:** "Tissue-cultured" doesn't mean "virus-free". A plant raised from a node of an infected mother carries the virus. Only a meristem-derived plant that has **passed a virus test** can be called virus-free, or more correctly *virus-tested*.
"""

HAPLOID = r"""
### Haploids: what they are and why breeders want them

A **haploid (अगुणित)** is a plant (sporophyte) that has the **gamete number** of chromosomes, *n*, in place of 2*n*. If the parent species is diploid, the haploid has only one set and is also called a **monoploid**. If the parent is a polyploid such as wheat, its haploid has more than one set and is called a **polyhaploid**. Haploids are weak and **sterile**, because the chromosomes have no partners to pair with in meiosis.

Their value appears when the chromosomes are **doubled**. Every gene then has an exact copy of itself, so the plant is **100% homozygous at every locus**. This plant is a **doubled haploid (DH)**.

A breeder needs pure lines. By selfing, heterozygosity is only halved in each generation, so **6 to 8 generations** are needed to come close to purity. A doubled haploid reaches complete purity in **one step**.

**Worked example (selfing compared with DH):** After $n$ generations of selfing, the heterozygosity left at a locus is $(1/2)^n$. After 6 selfings it is $(1/2)^6 = 1/64 \approx 1.6\%$. In a doubled haploid it is 0% at once.

There is a second gain. In a diploid, a recessive gene is hidden by the dominant one. In a haploid there is only one copy, so **every gene shows itself**, and recessive mutants are found at once. Selection is also more efficient. For one gene pair, an F₂ has the desired *aa* plant in **1 out of 4**. Among doubled haploids from the same F₁ it is **1 out of 2**.

### Anther culture (androgenesis)

**Sipra Guha and S. C. Maheshwari** of the University of Delhi were growing anthers of *Datura innoxia* in **1964** to study meiosis. They saw small embryos coming out of the anthers. These had formed from **pollen grains** and grew into haploid plants. The development of a plant from the male gametophyte is **androgenesis (पुंजनन)**. It was a landmark discovery made in India.

**Procedure**

1. Grow healthy donor plants and use the **first flush** of flower buds. Old plants respond less.
2. Pick buds at the right stage. For most plants the best stage is when the pollen has **one nucleus**, close to the **first pollen mitosis**. The stage is checked by staining one anther with **acetocarmine**.
3. Give a **cold shock** (for example some days at 4 to 10 °C). Stress turns the pollen away from its normal path, which is to form a pollen tube.
4. Surface-sterilise the bud and take out the anthers without injury. Remove the **filament**, because cut or damaged anther tissue forms **diploid callus** that spoils the result.
5. Place the anthers flat on the medium. **N6** suits cereals and **Nitsch** suits tobacco.
6. In 3 to 8 weeks, embryos or callus burst out of the anther.
7. Move them to a regeneration medium, then root the plantlets.
8. **Check the chromosome number** in root tips or by flow cytometry, because some plants come from the diploid anther wall.
9. **Double the chromosomes with colchicine**, which stops spindle formation. The chromosomes divide but the cell does not. It is applied as a root dip, a bud treatment or in lanolin paste.

**Two ways in which the pollen develops.** In tobacco and *Datura* it forms an **embryo directly**. In rice, wheat and most cereals it first forms **callus**, and plants arise from the callus. Within the pollen grain, the plant may come from the vegetative cell (tobacco), from the generative cell (*Hyoscyamus niger*), or from both.

**Microspore (isolated pollen) culture.** The pollen is taken out of the anther and cultured alone. No anther wall is present, so there is no diploid callus, and thousands of plants can come from a few buds. It is widely used in **rapeseed and barley**.

**Limits of androgenesis**

- Only about **5 to 8%** of the pollen grains in a responding anther develop.
- Many embryos are abnormal and don't germinate.
- **Albino plants** (white, without chlorophyll) are common in **cereals**. They can't live on their own.
- The response depends strongly on the variety. *Japonica* rice responds much better than *indica* rice.

### Ovary and ovule culture (gynogenesis)

When a haploid develops from the **unfertilised egg or another cell of the embryo sac**, the process is **gynogenesis (जायांगजनन)**. **San Noeum (1976)** first reported it in **barley**. Unpollinated ovaries or ovules are cultured near the mature embryo-sac stage. In rice, haploids come mainly from the synergids. In most other species they come from the egg.

The success rate is low: about **1 to 5%** of ovaries respond and each gives only one or two plants. It is chosen where anther culture fails, as in **sugar beet and onion**, and in **male-sterile lines**, which have no useful pollen. It also gives **fewer albino plants**.

### The *bulbosum* method and other ways

**Kasha and Kao (1970)** crossed cultivated barley (*Hordeum vulgare*) with the wild species *Hordeum bulbosum*. Fertilisation is normal. In the next few days, however, the **chromosomes of** *H. bulbosum* **are lost** from the cells of the young embryo, so only the barley set is left. The endosperm also breaks down, so the small haploid embryo must be **rescued by embryo culture** and then doubled. This method is based on **chromosome elimination after a wide cross**. The same principle works when **wheat is pollinated with maize**: the maize chromosomes disappear and a haploid wheat embryo is left.

| Method | Origin of haploid | Best-known crop |
|---|---|---|
| **Anther culture** | Pollen | Rice, tobacco, *Datura* |
| **Isolated microspore culture** | Pollen | Rapeseed, barley |
| **Ovary or ovule culture** | Egg or synergid | Sugar beet, onion |
| *Bulbosum* **method** | Loss of *H. bulbosum* chromosomes | **Barley** |
| **Wheat × maize** | Loss of maize chromosomes | **Wheat** |
| **Haploid inducer line (Stock 6 and its descendants)** | Seed haploids after pollination | **Maize** |

### Uses of haploids

1. **Homozygous lines in one generation**, which saves several years in releasing a variety.
2. **Inbred parents** for hybrids in cross-pollinated crops such as maize.
3. **Finding recessive mutants**, because nothing hides them. Treating single-celled microspores gives complete mutants, not chimeras.
4. **Fixing a new gene** after transformation, by doubling the haploid.
5. **Gene mapping**, because a DH population is permanent and can be grown again and again.
6. **All-male asparagus.** Male plants (XY) give the better crop. Anther culture of XY plants followed by doubling gives **super-males (YY)**. When these are crossed with females (XX), **all** the progeny are male.
7. **Gametoclonal variation:** useful differences seen among plants raised from gametes.
"""

EMBRYO = r"""
### Embryo culture and embryo rescue

In **embryo culture (भ्रूण संवर्धन)** the embryo is taken out of the seed or ovule and grown on a medium.

**Why hybrid embryos die.** In a cross between distant species, fertilisation often takes place normally and an embryo forms. But the **endosperm**, which should feed it, breaks down. The embryo starves inside a shrivelled seed. If it is taken out in time and fed from a medium, it lives. This is **embryo rescue**. **Laibach (1925)** proved it by crossing two species of flax, *Linum perenne* and *L. austriacum*. The hybrid seeds were shrivelled and could not germinate, but the embryos cut from them grew into plants on moist paper with sugar.

**Stage of the embryo decides the medium**

- A **young embryo** (globular to early heart stage) depends fully on outside food. This is the **heterotrophic phase**. It needs a rich medium with high sucrose (8 to 12%), amino acids or casein hydrolysate, vitamins, and often **coconut milk**.
- An **older embryo** (late heart stage onwards) can make most substances itself. This is the **autotrophic phase**. A simple medium with salts and 2 to 3% sucrose is enough.

**Auxin is usually left out** of embryo culture medium because it causes callus and abnormal growth. The **suspensor**, the thin stalk at the root end of a very young embryo, should be kept, because it feeds the embryo and raises survival.

An embryo lies inside sterile tissue, so it doesn't need chemical treatment. The **whole ovule or ovary is surface-sterilised**, and the embryo is dissected out under a microscope. If the embryo is too small to cut out, the **whole ovule** is cultured (**ovule culture**). If it is too weak even for that, it can be placed inside the healthy endosperm of another seed. This is the **nurse endosperm (embryo implantation)** technique. In a barley × rye cross it raised survival from about 1% to 30 to 40%.

**Uses**

1. **Hybrids of distant species and genera**, such as wheat × rye, barley × rye and tomato × wild tomato. Disease resistance has been moved from wild plants in this way.
2. **Haploid barley** by the *bulbosum* method.
3. **Breaking seed dormancy.** Inhibitors in the seed coat or endosperm are left behind. Iris is an example.
4. **Shortening the breeding cycle.** Rose normally takes about a year from seed to flower. Seedlings from cultured embryos flower in **2 to 3 months**.
5. **Seeds that can't germinate alone**, such as **orchids**, which have no endosperm, and the soft-fleshed **Makapuno coconut**.

### Test-tube fertilisation

Sometimes the barrier is earlier: pollen does not germinate on the stigma, or the pollen tube stops in the style. Then pollen is brought into direct contact with the ovules on a medium. **Kanta, Rangaswamy and P. Maheshwari** of Delhi did this in **opium poppy in 1962**.

| Type | What is done |
|---|---|
| **Stigma pollination** *in vitro* | Whole pistil is cultured and pollen is put on its stigma |
| **Placental pollination** | Ovules still attached to the placenta are pollinated; the most successful type |
| **Ovule pollination** | A single ovule is pollinated; difficult |

It helps to overcome self-incompatibility (*Petunia*) and cross-incompatibility (*Nicotiana*).

### Endosperm culture

In flowering plants, one male gamete joins the egg and the second joins two polar nuclei. The endosperm is therefore **triploid** (3*n*). Plants grown from it are triploid too. Triploids can't form normal gametes, so their fruits are **seedless**. They also grow more strongly.

Normally a triploid is made by crossing a tetraploid with a diploid, which takes several years. Endosperm culture can do it in **one step**. **Lampe and Mills (1933)** began the work with maize, and La Rue (1947) obtained long-lasting cultures. Young endosperm grows on its own. **Mature endosperm needs the embryo beside it at first**, because the germinating embryo releases a gibberellin-like "embryo factor". Endosperm of **cellular** type responds better than nuclear type. Possible uses are in apple, banana, citrus, grape, mulberry, papaya and watermelon.
"""

PROTOPLAST = r"""
### Protoplast: a cell without its wall

A **protoplast (जीवद्रव्यक)** is a living plant cell whose **cell wall has been removed**, so that only the plasma membrane surrounds it. It is round, because no wall gives it a shape. Two walled cells can never fuse, but two naked cells can. A protoplast can also take in DNA, organelles, viruses and bacteria. These two abilities are the reason for its importance.

### Isolation of protoplasts

**Mechanical method.** **Klercker (1892)** first did this. Cells are placed in strong sugar solution, so that water leaves and the protoplast shrinks away from the wall (**plasmolysis**). The tissue is then cut with a sharp blade, and some protoplasts come out where only the wall was cut. The yield is very low, and it works only with large vacuolated cells such as onion bulb scales.

**Enzymatic method.** **E. C. Cocking (1960)** treated **tomato root tips** with a cellulase from the fungus *Myrothecium verrucaria* and obtained large numbers of protoplasts. This method is used today. The wall has three main parts, and each needs its own enzyme.

| Part of the wall | Enzyme | Usual product and fungus |
|---|---|---|
| Middle lamella (**pectin**) | **Pectinase (macerozyme)** | Macerozyme R-10, *Rhizopus* |
| **Cellulose** | **Cellulase** | Onozuka R-10, *Trichoderma viride* |
| **Hemicellulose** | **Hemicellulase** | *Aspergillus niger* |

In the **one-step (direct) method**, both enzymes are used together overnight. In the **two-step (sequential) method**, macerozyme first separates the cells and cellulase then removes the walls. **Takebe (1968)** used commercial enzymes in this order on tobacco leaves.

**Procedure with leaves**

1. Take young, fully open leaves and surface-sterilise them.
2. **Peel off the lower epidermis**, so that the enzyme can enter.
3. Float the peeled pieces on the enzyme solution at **25 to 30 °C** and pH about 5.5. The enzymes work faster at 40 to 50 °C, but that heat kills the cells.
4. The solution must contain an **osmoticum: mannitol or sorbitol, about 13%** (roughly 0.45 to 0.8 M). Without a wall, a protoplast in plain water would absorb water and **burst**.
5. Filter to remove leaf remains, then spin slowly (about 100 *g*). The protoplasts settle as a pellet. In **sucrose** solution they **float**, which separates them cleanly from debris.
6. Wash two or three times.

**Testing whether they are alive.** **Fluorescein diacetate (FDA)** is the most common test: living protoplasts glow **green** under ultraviolet light. **Evans blue** is kept out by living cells and stains dead ones. Movement of cytoplasm (**cyclosis**) is another sign of life.

**Leaf mesophyll** is the favourite source because it gives many uniform cells without killing the plant. In cereals, leaf protoplasts rarely divide, so **embryogenic suspension cells** are used.

### Culture and regeneration

Protoplasts are cultured in thin liquid layers, in small drops, or in agarose. The osmoticum is **lowered slowly** as the new wall forms. A new wall starts within hours and is complete in 2 to 4 days, when the round cell becomes oval. Then the cell divides, forms a small callus in 2 to 4 weeks, and regenerates shoots by the usual hormone treatment. **Takebe (1971)** first raised whole plants from protoplasts, in **tobacco**. If there are too few protoplasts they don't divide, so a **feeder layer or nurse culture** of other cells is placed near them to supply growth factors.

### Somatic hybridisation: joining two plants without sex

**Somatic hybridisation (कायिक संकरण)** is the production of a hybrid by **fusing protoplasts of body cells**, not gametes. It has four steps: isolation, fusion, selection of hybrid cells, and regeneration of plants. In formulas the sign **(+)** is used, as in potato (+) tomato, to show that the hybrid is somatic. The sign × is for a sexual cross.

**How fusion is brought about.** Protoplast surfaces carry a negative charge, so they push each other away. A treatment is needed to bring them together.

- **Sodium nitrate.** The earliest agent, used by Carlson. Few fusions occur.
- **High pH and high calcium.** pH **10.5** with calcium ions at **37 °C** for about 30 minutes (Keller and Melchers, 1973). It is effective in tobacco but toxic to some species.
- **Polyethylene glycol (PEG).** Used at **15 to 45%** for 15 to 30 minutes, then washed away slowly (Kao and Michayluk, 1974). PEG forms bridges between two membranes. It works with **all species**, even between plant and animal cells, and is the **most widely used** chemical.
- **Electrofusion.** A weak alternating current lines the protoplasts up like a **chain of pearls**. A short, strong pulse then opens tiny holes in the touching membranes and they join. It is quick, clean and easy to control, but the equipment is costly.

**The three phases of fusion** are **agglutination** (protoplasts stick together), **membrane fusion** at small points, and **rounding off** into one large round cell.

**What is present after fusion.** The mixture contains unfused protoplasts of both parents, **homokaryons** (two of the same kind) and **heterokaryons** (one of each kind). Only the heterokaryon is useful, and it is often only **0.5 to 10%** of the total. When its two nuclei join, it becomes a true hybrid cell.

**Selecting the hybrid cells**

1. **By sight.** A green leaf protoplast fused with a colourless one from culture is half green. Fluorescent dyes can also be used.
2. **By complementation.** Each parent has a different weakness, and only the hybrid has both strengths. For example, one parent grows on the medium but is killed by the drug actinomycin D. The other survives the drug but does not grow on the medium. Only the hybrid forms colonies.
3. **By growing everything**, then checking plants for form, chromosome number, enzymes and DNA markers.

### Symmetric hybrids, asymmetric hybrids and cybrids

| Product | Nucleus | Cytoplasm | Use |
|---|---|---|---|
| **Symmetric hybrid** | Full sets of **both** parents | Both | New amphidiploids |
| **Asymmetric hybrid** | Full set of one, only **some** chromosomes of the other | Both | Moving a few genes from a wild plant |
| **Cybrid** | Of **one** parent only | Of **both**, or of the other | **Transfer of male sterility** |

In a sexual cross, chloroplasts and mitochondria come mostly from the **mother** alone. In fusion, cytoplasm from **both** parents mixes. **Mitochondrial DNA** often recombines. **Chloroplasts** usually sort out, so that finally one type remains.

**How a cybrid is made.** The nucleus of the **donor** is destroyed with **X-rays or gamma rays**. The mitochondria of the **recipient** are blocked with **iodoacetamide**. After fusion, only a cell with the recipient's nucleus and the donor's cytoplasm can grow. In this way **cytoplasmic male sterility (CMS)** is moved into a good variety in **one step**, without the 6 to 7 backcrosses needed otherwise, and the variety's own nuclear genes remain unchanged. In *Brassica*, CMS from radish cytoplasm and resistance to the weedkiller **atrazine**, a chloroplast trait, have been combined.

### Examples and achievements

| Hybrid | Parents | Note |
|---|---|---|
| **First somatic hybrid, 1972** | *Nicotiana glauca* (+) *N. langsdorffii* | **Carlson**; tobacco species |
| **Pomato, 1978** | Potato (+) tomato | **Melchers**; first between two crop genera |
| **Arabidobrassica** | *Arabidopsis thaliana* (+) *Brassica campestris* | Gleba and Hoffmann; between two tribes |
| *Datura* hybrids | *D. innoxia* (+) *D. discolor* | 20 to 25% more **scopolamine** |
| **Resynthesised rapeseed** | *Brassica oleracea* (+) *B. campestris* | Schenck, 1982 |
| Potato (+) *Solanum brevidens* | Cultivated and wild potato | Resistance to **leaf roll virus and soft rot** |
| *N. tabacum* (+) *N. nesophila* | Tobacco and wild species | Disease resistance |

The **pomato** is famous but not useful to a farmer. It gave neither good potatoes nor good tomatoes, and it was sterile. It proved that the method works between genera.

**Uses:** crossing plants that can't be crossed sexually; joining sterile or vegetatively grown plants; moving disease resistance and CMS; and combining new nuclei with new cytoplasm.

**Limits:** many crops can't yet be regenerated from protoplasts. Hybrids of distant plants are often **sterile, abnormal, or lose chromosomes**. All genes of the wild parent come together, good and bad. The method also needs great skill, and gene transfer is now often simpler.
"""

SOMACLONAL = r"""
### Somaclonal variation

Plants raised by tissue culture should be exact copies, but often they are not. The genetic variation seen among plants regenerated from cell and tissue culture is **somaclonal variation (सोमाक्लोनी विविधता)**. The term was given by **Larkin and Scowcroft (1981)**. Plants raised from callus are also called **calliclones**, those from protoplasts **protoclones**, and variation from gamete cells is **gametoclonal variation**.

It has two faces. In **micropropagation** it is a **fault**, because the buyer wants identical plants. In **plant breeding** it is a **resource**, because new types appear quickly without mutagens.

**Two kinds of change**

- **Genetic (heritable):** the DNA or chromosomes change, and the character passes to the seed progeny. Only this kind is useful in breeding.
- **Epigenetic (not heritable):** only the working of genes changes, often through **DNA methylation**. The character disappears later or in the seed progeny. An example is **habituation**, in which a callus learns to grow without added hormone.

**Causes**

1. **Change in chromosome number:** polyploidy and aneuploidy, because cell division in callus is irregular. This is the most common cause.
2. **Change in chromosome structure:** deletion, duplication, inversion and translocation.
3. **Gene (point) mutation.**
4. **Movement of transposons (jumping genes)**, which become active under the stress of culture.
5. **Change in mitochondrial DNA**, as in T-cytoplasm maize.
6. **Differences already present in the explant**, for example polyploid cells or a chimera.

It increases with **longer culture, more subcultures, a callus stage, and high 2,4-D or kinetin**. It is lowest when plants come from meristems and axillary buds.

### How useful somaclones are selected

**Screening.** Many plants are regenerated and observed in the field. This is the **only** way for yield and other characters that can't be tested in a dish. The regenerated plants are called **R₀** (also SC₁), their selfed progeny **R₁**, and the next generation **R₂**. Most recessive changes show in R₁ and are confirmed in R₂.

**Cell selection.** A selection agent is added to the medium, and only changed cells survive. Millions of cells can be tested in a few dishes, which would need many hectares of plants.

| Character wanted | Selection agent in the medium |
|---|---|
| Disease resistance | **Pathogen toxin or culture filtrate** |
| Herbicide resistance | Herbicide |
| **Salt tolerance** | **Sodium chloride** |
| **Drought tolerance** | **PEG or mannitol** |
| Aluminium tolerance | Aluminium salt |
| Frost tolerance | Hydroxyproline |

Cells that survive but are not truly resistant are called **escapes**. This is why resistance must be tested again in whole plants and in their seed progeny.

### Varieties and examples

| Variety | Crop | Gain |
|---|---|---|
| **Ono** | **Sugarcane**, from Pindar | Resistant to **Fiji disease** |
| **Scarlet** | Sweet potato | Darker, stable skin colour |
| **Velvet Rose** | Geranium | Double chromosome number |
| **Sigma** | Lucerne (alfalfa) | Bred from selected somaclones |
| **Bio-13** | **Citronella**, CIMAP, Lucknow | **37% more oil**, 39% more citronellol |
| **Pusa Jai Kisan** | **Indian mustard**, from Varuna | **Bold seed**, higher yield |

The value of the method was first shown in **sugarcane** (resistance to eye spot, Fiji disease and downy mildew) and in **potato** (resistance to late and early blight in the variety Russet Burbank).

**Advantages:** variation is more frequent than in mutation breeding, some new genes appear that are not in any collection, and a variety may be released about **two years earlier** than by mutation breeding. **Limits:** it can't be directed, many changes are harmful or unstable, and it works only in crops that regenerate from culture.
"""

STORAGE = r"""
### Synthetic (artificial) seed

A **synthetic seed (कृत्रिम बीज)** is a somatic embryo, or a shoot bud, **enclosed in a protective gel** so that it can be stored, handled and sown like a seed. A somatic embryo has no seed coat and no endosperm. The gel takes the place of both. Nutrients, hormones, fungicide and even *Rhizobium* can be mixed into the gel to form an **artificial endosperm**.

**How a hydrated seed is made**

1. Produce mature somatic embryos of uniform size.
2. Mix them in **sodium alginate solution (about 3%)**, a gum from brown seaweed.
3. Let single drops, each with one embryo, fall into **calcium chloride solution (75 mM)**.
4. Calcium takes the place of sodium, and the drop hardens into a round bead of **calcium alginate** in 20 to 30 minutes.
5. Wash and sow, or store at **4 °C**.

| Type | Made by | Character |
|---|---|---|
| **Hydrated** | **Redenbaugh (1986)**, lucerne, celery, cauliflower; calcium alginate | Moist, sticky, dries quickly; short storage |
| **Desiccated** | **Kim and Janick (1989)**, carrot; coated with **polyoxyethylene** and dried | Can be stored longer; embryos must tolerate drying |

**Alginate** is preferred because it is cheap, not toxic, sets quickly and makes a strong bead.

**Uses:** cheap mass planting of clones, hybrids and sterile plants; plants with no seed or very small seed, such as **orchids, banana and seedless watermelon**; and disease-free exchange between countries. **Limits:** embryos don't mature at the same time, fewer grow into plants than from true seed, and the beads don't store for long.

**Exam trap:** A *synthetic seed* is an encapsulated embryo. A *synthetic variety* is made by crossing several inbred lines in all combinations. The two are unrelated.

### Storage of germplasm in vitro

Seed banks can't hold everything. **Potato, banana, sugarcane and cassava** are kept as living plants because they don't breed true from seed. **Recalcitrant seeds** such as **mango, jackfruit, cocoa, coconut, rubber and tea** die if they are dried or chilled. For these, cultures are stored.

**1. Slow growth storage.** Plantlets are kept alive at **4 to 15 °C** (depending on the crop), in low light, or on medium with mannitol or a growth retardant. They need subculture only once in 6 to 24 months. This suits storage for a few years.

**2. Cryopreservation (निम्नताप परिरक्षण).** Tissue is stored in **liquid nitrogen at −196 °C**. At this temperature all chemical activity stops, so the tissue doesn't age and its genes don't change. Storage is, in principle, without limit.

The danger is **ice**. Large ice crystals tear the membranes. It is avoided in this way:

1. Choose small, dense cells with little water: **shoot tips, embryos, embryogenic cells**.
2. Add a **cryoprotectant** such as **DMSO, glycerol, sucrose, proline or mannitol**. It lowers the freezing point and draws water out of the cells.
3. **Freeze slowly** (about 1 °C a minute) down to about −40 °C so that water leaves the cells, or freeze **very fast** after strong drying, so that water turns into glass without crystals (**vitrification**).
4. Store in liquid nitrogen.
5. **Thaw quickly in water at 37 to 40 °C**, so that ice has no time to form again.
6. Wash, test for life and regrow.

**Exam trap:** *Vitrification* has two meanings. In storage it is **useful**: water becomes glass, not ice. In micropropagation it is a **disorder**: shoots become glassy and water-soaked.

### Useful chemicals from cell culture

Plants make **secondary metabolites**, which are not needed for basic growth but serve as medicines, dyes, flavours and scents. Extraction from field plants depends on season and land. Cells in a bioreactor can produce them all year. Yield is raised by choosing high-producing cell lines, by a **two-stage culture** (first a growth medium, then a production medium), and by **elicitors**, which are small amounts of fungal extract that trigger the plant's defence chemistry. **Hairy root culture**, made with *Agrobacterium rhizogenes*, grows fast without hormones and is genetically stable. Converting a cheap chemical into a costly one with cultured cells is called **biotransformation**.

| Product | Plant | Use |
|---|---|---|
| **Shikonin** | *Lithospermum erythrorhizon* | Red dye, medicine; the first major commercial success |
| **Taxol (paclitaxel)** | *Taxus* (yew) | Cancer medicine |
| **Ajmalicine, vincristine, vinblastine** | *Catharanthus roseus* (periwinkle) | Blood pressure and cancer |
| **Diosgenin** | *Dioscorea* | Steroid medicines |
| **Berberine** | *Coptis japonica* | Antibacterial |
"""

TC_LINES = r"""
### One-liners: plant tissue culture

- **Haberlandt** is the father of plant tissue culture; the basis is **totipotency**.
- Part of the plant placed in culture: **explant**. Unorganised mass of cells: **callus**.
- Return of a mature cell to the dividing state: **dedifferentiation**.
- Most used medium: **MS (1962)**. Cereal anther medium: **N6**. Woody plants: **WPM**.
- pH of the medium: about **5.8**. Usual sugar: **sucrose, 3%**. Gelling agent: **agar, 0.8 to 1.0%**.
- Iron is given as **Fe-EDTA**. The vitamin needed by almost all cultures is **thiamine**.
- High auxin gives **roots**; high cytokinin gives **shoots**; a balance gives **callus**.
- Best auxin for callus: **2,4-D**. For rooting: **IBA, NAA**.
- Natural source of cytokinin: **coconut water**.
- Autoclave: **121 °C, 15 lb per square inch, 15 to 20 minutes**.
- Heat-sensitive hormones are sterilised by **membrane filter**.
- Germ-free air is supplied by the **laminar air flow** cabinet with a **HEPA** filter.
- Group of dividing cells that forms an organ in callus: **meristemoid**.
- A somatic embryo is **bipolar**; an organogenic shoot is **unipolar**.
- Most true-to-type method of micropropagation: **axillary branching**.
- Stage IV of micropropagation is **hardening**.
- Glassy, water-soaked shoots: **vitrification (hyperhydricity)**.
- Browning is caused by **phenols** and reduced by **activated charcoal, PVP, ascorbic acid**.
- Banana passages for certified plants: not more than **8**.
- Certification agency for tissue-cultured plants (NCS-TCP): **DBT**.
- Virus-free plants come from **meristem culture**; first in **dahlia, 1952, Morel and Martin**.
- Virus-free citrus: **shoot-tip grafting**.
- Haploids from anthers: **Guha and Maheshwari, 1964,** *Datura innoxia*.
- Chemical that doubles chromosomes: **colchicine**.
- Hybrid embryos are saved by **embryo rescue**; first shown by **Laibach** in *Linum*.
- Endosperm culture gives **triploid**, seedless plants.
- Enzymes for protoplasts: **cellulase and pectinase (macerozyme)**. Osmoticum: **mannitol, sorbitol**.
- Most used chemical for fusion: **PEG**.
- First somatic hybrid: **Carlson, 1972**, tobacco. Pomato: **Melchers, 1978**.
- Nucleus of one parent with cytoplasm of both: **cybrid**.
- Term somaclonal variation: **Larkin and Scowcroft, 1981**.
- Somaclonal varieties of India: **Bio-13** (citronella), **Pusa Jai Kisan** (mustard).
- Synthetic seed is coated with **calcium alginate**.
- Cryopreservation is done in **liquid nitrogen at −196 °C**.
- Bioreactor suited to plant cells: **airlift**.
"""

SOMATIC_LINES = r"""
### One-liners: somatic hybridisation

- A protoplast is a plant cell without its **wall**.
- Protoplasts by enzymes: **Cocking, 1960**. By cutting: **Klercker, 1892**.
- Cellulase comes from *Trichoderma viride*; macerozyme from *Rhizopus*.
- Mannitol or sorbitol keeps protoplasts from **bursting**.
- Living protoplasts glow green with **fluorescein diacetate (FDA)**.
- Whole plants from protoplasts: **Takebe, 1971**, tobacco.
- Most used chemical fusogen: **PEG**. Older treatment: **pH 10.5 with calcium**.
- In electrofusion, protoplasts line up like a **pearl chain**.
- Fused cell with nuclei of two different parents: **heterokaryon**.
- First somatic hybrid: *Nicotiana glauca* (+) *N. langsdorffii*, **Carlson, 1972**.
- Pomato is potato (+) tomato, **Melchers, 1978**.
- Cybrids are used to transfer **cytoplasmic male sterility**.
- Donor nucleus is destroyed by **gamma or X-rays**; recipient mitochondria by **iodoacetamide**.
"""

APOMIXIS_1 = r"""
### Apomixis: seed without fertilisation

**Apomixis (असंगजनन)** is the formation of an embryo and seed **without meiosis and fertilisation**. The term was introduced by **Winkler (1908)**. Normal sexual reproduction, with meiosis and fertilisation, is called **amphimixis**. An apomictic seed looks like any other seed, but the plant grown from it is an **exact copy of its mother**. It is cloning through seed.

If a plant reproduces **only** by apomixis it is an **obligate** apomict. If it makes both sexual and apomictic seeds it is a **facultative** apomict. Many grasses are facultative.

### Types of apomixis

To follow the types, recall the normal path. A cell of the ovule (the **megaspore mother cell**) undergoes meiosis and forms a haploid embryo sac. The egg inside it is fertilised and becomes the embryo. Apomixis leaves this path at different points.

**1. Recurrent apomixis.** The embryo sac is **diploid** (2*n*), because meiosis did not take place. The embryo is diploid too, so the process can repeat in every generation. There are two forms:

- **Diplospory:** the embryo sac forms from the **megaspore mother cell itself**, which skips meiosis. Example: dandelion (*Taraxacum*).
- **Apospory:** the embryo sac forms from an ordinary **body cell of the nucellus**. Examples: *Panicum maximum* (guinea grass), *Poa*, *Cenchrus ciliaris*, *Hieracium*.

**2. Adventive (nucellar) embryony.** No embryo sac is involved. The embryo grows **directly from a body cell** of the nucellus or integument, beside the normal sexual embryo. Examples: **citrus, mango** and jamun. One seed may then hold several embryos (**polyembryony**). The nucellar seedlings are true to type, uniform and usually virus-free, so they serve as **uniform rootstocks in citrus**. The one weaker sexual seedling is removed.

**3. Non-recurrent apomixis.** The embryo sac is formed by normal meiosis and is **haploid**. The egg or another cell then grows without fertilisation, so the plant is **haploid and sterile**, and the process can't repeat.

- **Haploid parthenogenesis:** the embryo comes from the **egg**.
- **Haploid apogamy:** the embryo comes from a **synergid or antipodal cell**.
- **Androgenesis:** the embryo comes from the male nucleus.

**4. Vegetative apomixis (vivipary).** Bulbils or small plants form in place of flowers, as in some species of *Allium*, *Agave* and *Poa*.

**Pseudogamy.** In many apomicts pollination is still needed. The pollen does not fertilise the egg, but it fertilises the polar nuclei, so that **endosperm** can form to feed the embryo.
"""

APOMIXIS_2 = r"""
### Why breeders want apomixis in crops

Hybrid seed can be used only once. In the F₂ the genes separate, plants become uneven and yield falls, so the farmer must buy new seed every year. If a hybrid could be made apomictic, every seed would carry the same genes as the hybrid plant. **Hybrid vigour would be fixed permanently.** The farmer could save seed, and hybrids would be possible in crops where hybrid seed is now too costly.

**Advantages:** fixes heterosis; no need to maintain and isolate parental lines; makes quick, uniform varieties; multiplies virus-free clones through seed; gives uniform rootstocks. **Problems:** apomixis is rare in major food crops. It is found in wild relatives such as *Tripsacum* (of maize) and *Pennisetum squamulatum* (of bajra), and moving it by crossing is difficult. Facultative apomicts give some sexual seed, which breaks uniformity. If one clone covers a large area, disease risk is high.

**Detecting apomixis.** Apomixis is suspected when the progeny of a cross look exactly like the mother, when the F₂ of a cross does not segregate, or when a plant with abnormal chromosome number sets good seed. It is confirmed by study of the ovule under a microscope and by flow cytometry of seed.

**Engineered apomixis.** Three steps must be changed together:

1. **Skip meiosis.** Mutations in three meiosis genes turn meiosis into a mitosis-like division. This is called **MiMe** (mitosis in place of meiosis).
2. **Start an embryo without fertilisation.** The gene **BABY BOOM (BBM1)** is switched on in the egg cell.
3. **Form endosperm**, which still needs pollination of the central cell.

Work on **hybrid rice** has shown that such plants can produce **clonal seed** that keeps the hybrid's genes over generations. It is still at the research stage and no commercial variety exists.

### One-liners: haploids and apomixis

- A haploid has the **gamete number** (*n*) of chromosomes and is **sterile**.
- First haploids from anthers: **Guha and Maheshwari, 1964**, *Datura innoxia*, University of Delhi.
- Best stage of pollen for anther culture: **uninucleate**, near the first mitosis.
- Haploids are doubled with **colchicine**; doubled haploids are **100% homozygous**.
- Common fault of cereal anther culture: **albino plants**.
- *Bulbosum* method: **barley, Kasha and Kao, 1970**; based on **chromosome elimination**.
- Haploid wheat is made by crossing wheat with **maize**.
- Haploids from the female side: **gynogenesis**; first in barley, **San Noeum, 1976**.
- Super-male asparagus is **YY**.
- Term apomixis: **Winkler, 1908**.
- Embryo sac from a nucellus cell: **apospory**. From the mother cell without meiosis: **diplospory**.
- Nucellar embryony is seen in **citrus and mango**.
- Embryo from an unfertilised egg: **parthenogenesis**. From a synergid or antipodal: **apogamy**.
- Apomixis can **fix heterosis**.
"""

TISSUE_CORE = CULTURE_TYPES + ORGANOGENESIS
TISSUE_REST = MICRO + MERISTEM + HAPLOID + EMBRYO + PROTOPLAST + SOMACLONAL + STORAGE

AFO_REPLACE = {
    "U11.T03.S07": BASICS + FIG + MEDIA + STERILE + TISSUE_CORE + SOMATIC_EMBRYO + FIG + TISSUE_REST + TC_LINES,
    "U11.T02.S07": FIG + PROTOPLAST + SOMATIC_LINES,
    "U11.T03.S05": HAPLOID + FIG + APOMIXIS_1 + FIG + APOMIXIS_2.replace("\n### One-liners", FIG + "\n### One-liners"),
}
AFO_APPEND = {}
