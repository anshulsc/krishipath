"""AFO-book style chapter: plant breeding and biotechnology (U11, Prelims lesson P04.T01.S08).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts GPBR112, GBPR211, GPBR212,
GPBR311 (www.eagri.org) and U11*-*.txt, P04A-021 in book_build/01_sources/text.
"""

HISTORY = r"""
### Milestones in plant breeding

| Year | Person or body | Work |
|---|---|---|
| **700 BC** | Babylonians and Assyrians | Hand pollination of **date palm** |
| **1694** | **Camerarius** | Showed **sex in plants** |
| **1717** | **Thomas Fairchild** | First artificial hybrid: Carnation × Sweet William, "**Fairchild's mule**" |
| **1761-66** | **Kölreuter** | First full study of hybrids, in **tobacco** |
| **1856** | **Vilmorin** | **Progeny test**, in sugar beet |
| **1866** | Mendel | Laws of heredity |
| **1890s** | **Svalöf**, Sweden (**Nilsson**) | Single plant selection |
| **1903** | **Johannsen** | **Pure-line theory**, in French bean (Princess) |
| **1908-09** | **Shull, East** | Inbreeding and hybrid vigour in **maize** |
| **1914** | **Shull** | Word **heterosis** |
| **1918** | **D. F. Jones** | **Double cross** maize hybrid |
| **1926** | **Vavilov** | Centres of origin |
| **1939** | **Goulden** | Single seed descent idea |
| **1950s-60s** | **Norman Borlaug** | Semi-dwarf wheat; Nobel Peace Prize **1970** |
| **1964** | India | First sorghum hybrid, **CSH 1** |
| **1965** | India | First pearl millet hybrid, **HB 1** (D. S. Athwal) |
| **1970** | India (**C. T. Patel**) | First cotton hybrid, **H 4** |

| Indian breeder | Known for |
|---|---|
| **M. S. Swaminathan** | Green Revolution in India |
| **B. P. Pal** | Wheat; first Director-General of ICAR; NP 809 |
| **T. S. Venkatraman, Barber** | **Sugarcane nobilisation**, Coimbatore |
| **Ramdhan Singh** | Wheat of Punjab, C 591 |
| **Boshi Sen** | Hill crops, Almora |
| **Pushkarnath** | Potato |
| **Harbhajan Singh** | Plant exploration; Pusa Sawani okra |

### One-liners: history of plant breeding

- First artificial plant hybrid was made by **Fairchild**.
- **Progeny test** was started by **Vilmorin**.
- Father of the Green Revolution: **Borlaug**; in India: **Swaminathan**.
- First man to use hybridisation in a planned way: **Kölreuter**.
- World's first cotton hybrid for farmers: **H 4, 1970**.
"""

REPRODUCTION = r"""
### How crops reproduce

| Group | Out-crossing | Crops |
|---|---|---|
| **Self-pollinated** | Below **5%** | **Rice, wheat, barley, oat, gram, pea, lentil, groundnut, soybean, moong, urd, linseed, tomato, potato** |
| **Often cross-pollinated** | **5 to 50%** (some books 5 to 20 or 30%) | Cotton, sorghum, pigeon pea, safflower, brinjal, okra, chilli, *Brassica juncea* |
| **Cross-pollinated** | Above **50%** | **Maize, pearl millet, rye, sunflower, castor, lucerne**, cabbage, onion, cucumber, mango |
| **Vegetative** | | Sugarcane, potato, banana, sweet potato |

| Helps selfing | Helps crossing |
|---|---|
| Both sexes in one flower | **Dioecy**: papaya, date palm, spinach |
| **Cleistogamy**: flower stays closed | **Monoecy**: maize, castor, cucumber |
| **Homogamy**: both ripen together | **Dichogamy**: they ripen at different times |
| **Chasmogamy** after pollination | **Self-incompatibility, male sterility** |

| Agent of pollination | Name | Crop |
|---|---|---|
| Wind | **Anemophily** | Maize, pearl millet, rye |
| Insect | **Entomophily** | Sunflower, mustard, cucumber |
| Water | Hydrophily | *Vallisneria* |
| Bird | Ornithophily | *Bignonia* |

- Selfing cuts **heterozygosity by half** in each generation.

$$\text{Homozygosity (\%)} = \left[\frac{2^m - 1}{2^m}\right]^n \times 100$$

- m is the number of selfing generations and n is the number of gene pairs.

**Worked example (Homozygosity):** After 3 selfings of Aa, homozygosity is (8 − 1)/8 = 87.5%.

### Asexual ways

| Way | Example |
|---|---|
| **Rhizome** | Ginger, turmeric |
| **Tuber** | Potato |
| **Bulb** | Onion, garlic |
| **Corm** | Gladiolus, *Colocasia* |
| **Sucker** | Banana |
| **Runner** | Strawberry |
| **Apomixis** | Citrus, Kentucky bluegrass, guinea grass |

### Selfing and crossing by hand

[[fig]]

**Emasculation (वंध्याकरण)** is the removal of anthers or killing of pollen before it is shed.

| Method | Crop |
|---|---|
| **Hand (forceps)** | Large flowers: cotton, wheat, tomato |
| **Suction** | Small flowers |
| **Hot water** (about 42 to 48 °C, 1 to 10 min) | **Rice, sorghum**, pearl millet |
| **Alcohol** | Lucerne |
| **Cold** | Rice, wheat |
| **Detasselling** | **Maize** |

- Emasculate in the **evening** and dust pollen the next **morning**.
- Then **bag, tag and label**: female parent is written first (A × B).

### One-liners: reproduction

- Maize is **monoecious and protandrous**.
- Papaya is **dioecious**.
- Pigeon pea and cotton are **often cross-pollinated**.
- Emasculation is done to stop **selfing**.
- Groundnut and rice are **self-pollinated**.
"""

ORIGIN = r"""
### Centres of origin

**N. I. Vavilov** of Russia gave **eight** main centres of origin in **1926** (with 3 sub-centres; 11 in all). A **centre of diversity** has the most forms of a crop.

| Centre | Crops |
|---|---|
| **China** (largest) | **Soybean**, radish, tea, peach, litchi |
| **Hindustan (India-Burma)** | **Rice, sugarcane, mango, brinjal, cucumber, moong, pigeon pea, turmeric** |
| Indo-Malaya (sub-centre) | **Banana**, coconut, clove |
| **Central Asia** | Wheat, **pea, lentil, gram, linseed, onion, garlic, carrot** |
| **Asia Minor (Near East)** | **Wheat, barley, rye**, fig, apple |
| **Mediterranean** | **Durum wheat, cabbage, beet**, olive, berseem |
| **Abyssinia (Ethiopia)** | **Barley, sorghum, coffee, castor**, okra |
| **Central America (Mexico)** | **Maize, upland cotton, papaya, sweet potato, chilli, French bean** |
| **South America (Peru)** | **Potato, tomato, tobacco, groundnut, cassava, pineapple, sea-island cotton** |

[[fig]]

| Crop | Wild relative or ancestor |
|---|---|
| **Rice** | *Oryza rufipogon, O. nivara* |
| **Wheat** | *Triticum urartu*, *Ae. speltoides* type, *Ae. tauschii* |
| **Maize** | **Teosinte** (*Zea mays* ssp. *parviglumis*) |
| **Sugarcane** | *Saccharum robustum, S. spontaneum* |
| **Tomato** | *Solanum pimpinellifolium* |

- **Primary centre**: where the crop began. **Secondary centre**: where new types came later, as maize in China.
- **Harlan (1971)** spoke of "centres and non-centres". **Zhukovsky** spoke of **megacentres**.

[[fig]]

### Domestication

- Changes under domestication: **no shattering**, no dormancy, bigger seed, less branching, even ripening.
- Together these are called the **domestication syndrome**.
- **Domestication** brings wild plants under human care. **Introduction** takes a crop to a new place. **Acclimatisation** is its slow fitting to the new place.

| Introduced to India | From |
|---|---|
| **Sonora 64, Lerma Rojo** (wheat) | Mexico |
| **Taichung Native 1** (rice) | **Taiwan** |
| **IR 8** (rice) | **Philippines** |
| Maize, potato, tomato, chilli, tobacco | America, by the **Portuguese** |

### One-liners: origin of crops

- Rice, sugarcane, mango and brinjal belong to the **Indian** centre.
- Maize came from **Mexico**; potato from **Peru**.
- Soybean came from **China**.
- Coffee came from **Ethiopia**.
- Wild ancestor of maize: **teosinte**.
"""

HOMOLOGOUS = r"""
### Law of homologous series

**N. I. Vavilov** gave the **law of homologous series in variation** (printed in **1922**).

- Related species and genera show the **same series of variations**.
- If one species shows a form, look for the same form in its near relatives.
- The nearer the relatives, the closer the match.

| Character | Seen in wheat | Also seen in rye, barley, oat |
|---|---|---|
| **Awn** | Awned, awnless | Yes |
| **Grain** | Hulled, naked | Yes |
| **Grain colour** | White, red, black | Yes |
| **Habit** | Winter, spring | Yes |

### Use

- It tells a breeder what **missing form** to search for in gene banks or make by mutation.
- Modern gene maps agree with it. Grasses share gene order; this is **synteny**.
- Same mutations in *Sh1*, dwarfing and waxy genes are found in rice, sorghum and maize.

### One-liners: law of homologous series

- Given by **Vavilov**.
- It is about **parallel variation** in related species.
- Its modern name is close to **synteny** and comparative genomics.
"""

PGR = r"""
### Plant genetic resources

**Germplasm (जननद्रव्य)** is all the genes present in a crop and its relatives.

| Kind | Meaning |
|---|---|
| **Landrace** | Old farmers' variety; mixed, hardy |
| **Obsolete variety** | Good once, now replaced |
| **Modern variety** | Grown now |
| **Breeding line** | From a breeder's work |
| **Wild relative** | Source of resistance |
| **Mutant** | From mutation |

| Gene pool (Harlan and de Wet, 1971) | Crossing with the crop |
|---|---|
| **GP1** | **Easy**; fertile hybrids |
| **GP2** | Possible with some trouble |
| **GP3** | Hard; needs **embryo rescue** or special methods |

### Conservation

| Way | Where | Example |
|---|---|---|
| **In situ** | Natural home | Biosphere reserve, gene sanctuary |
| **On-farm** | Farmer's field | Landraces |
| **Ex situ** | Away from home | Seed bank, field gene bank |

| Collection | Temperature | Life | For |
|---|---|---|---|
| **Base** | **−18 to −20 °C**, seed at 5 to 7% moisture | 50 to 100 years | Safety; not given out |
| **Active** | **0 to 10 °C** | 10 to 15 years | Sharing, study |
| **Working** | 5 to 10 °C | 3 to 5 years | Breeders |
| **Cryo** | **−196 °C**, liquid nitrogen | Very long | Clonal and recalcitrant crops |

- **Core collection** is about **10%** of the whole with most of its diversity (**Frankel, 1984**). **Mini core** is about 1%.
- **Orthodox** seed can be dried and frozen. **Recalcitrant** seed dies on drying: mango, litchi, coconut, rubber, cocoa.

| Body | Place |
|---|---|
| **ICAR-NBPGR** (1976) | **New Delhi**; the national gene bank has over 4.5 lakh accessions |
| **Bioversity International** (was IBPGR, 1974) | **Rome** |
| **Svalbard Global Seed Vault** (2008) | **Norway** |
| **NBPGR regional stations** | Akola, Shimla, Jodhpur, Thrissur, Bhowali, Shillong, Cuttack, Hyderabad, Ranchi, Srinagar |

- First gene sanctuary of India was for **citrus**, in the **Garo Hills of Meghalaya**.
- **IC** number: indigenous collection. **EC** number: exotic collection.
- **Genetic erosion** is the loss of variety. **Genetic vulnerability** is the risk of growing one type: Irish potato famine (1845), maize blight (1970).

### Laws

| Law or treaty | Year |
|---|---|
| **Convention on Biological Diversity** | **1992**, Rio |
| **ITPGRFA** (FAO treaty) | **2001**; in force 2004 |
| **PPV&FR Act** | **2001** |
| **Biological Diversity Act** | **2002** |
| **Nagoya Protocol** | **2010** |

### One-liners: genetic resources

- NBPGR is at **New Delhi**.
- Largest gene pool class for easy crossing: **GP1**.
- Base collection is kept at **-20 °C**.
- Cryopreservation is at **-196 °C**.
- Core collection holds about **10%** of accessions.
"""

BREEDING_BASE = r"""
### Plant breeding: aims and methods

**Plant breeding (पादप प्रजनन)** is the art and science of changing the heredity of plants for human use.

| Aim | Example |
|---|---|
| **Higher yield** | Semi-dwarf wheat and rice |
| **Better quality** | QPM maize, canola mustard |
| **Resistance** | Rust, blast, bollworm |
| **Early ripening** | 60-day moong |
| **Wide adaptation** | Photo-insensitive rice |
| **Machine harvest** | Tall gram |

| Pollination | Methods |
|---|---|
| **Self-pollinated** | Introduction, **pure line**, mass, **pedigree, bulk, SSD, back cross**, mutation |
| **Cross-pollinated** | Mass, ear-to-row, **recurrent selection, hybrid, synthetic, composite** |
| **Vegetative** | **Clonal selection**, hybrid followed by clonal selection |

| Genetic make-up | Type of variety |
|---|---|
| Homozygous, homogeneous | **Pure line** |
| Homozygous, mixed | **Mass-selected, multiline** |
| Heterozygous, homogeneous | **F₁ hybrid, clone** |
| Heterozygous, mixed | **Synthetic, composite, open-pollinated** |

### Steps

- Make variation, select, test, multiply, release.
- Testing in India: station trial, then **AICRP** trials (IVT, AVT-1, AVT-2) for **three years**.
- Release is through the **Central Sub-Committee on Crop Standards, Notification and Release** or the State Seed Sub-Committee.

| Gene or term | Crop |
|---|---|
| *Rht1, Rht2* (**Norin 10**) | Dwarf **wheat** |
| *sd1* (**Dee-geo-woo-gen**) | Dwarf **rice** |
| *opaque-2, floury-2* | **High-lysine maize** |
| *Bt (cry)* | Bollworm-resistant cotton |

### One-liners: principles of breeding

- Dwarf gene of wheat came from **Norin 10** (Japan).
- Dwarf gene of rice came from **Dee-geo-woo-gen**.
- A clone is **heterozygous but uniform**.
- Selection can use only the variation **already there**.
- **Ideotype** (C. M. **Donald, 1968**) is the model plant for a place.
"""

PURELINE = r"""
### Pure-line selection

A **pure line (शुद्ध वंशक्रम)** is the progeny of **one self-fertilised homozygous plant**. **Johannsen (1903)** gave the theory from **French bean**.

- Variation inside a pure line is due to the **environment** only.
- So **selection inside a pure line has no effect**.

[[fig]]

| Year | Step |
|---|---|
| **1** | Pick 200 to 3,000 single plants |
| **2** | Grow each in its own row; reject poor rows |
| **3** | Preliminary yield trial with a check |
| **4 to 7** | Yield trials at many places |
| **8** | Name, multiply and release |

| Point | Pure line | Mass selection |
|---|---|---|
| Start | One plant | Many plants |
| Progeny test | **Yes** | No |
| Uniformity | **Highest** | Less |
| Adaptation | Narrow | **Wide** |
| Time | 9 to 10 years | 7 to 8 years |

| Crop | Varieties by pure-line selection |
|---|---|
| **Wheat** | NP 4, NP 6, Pb 8A |
| **Rice** | Mtu 1 |
| **Moong** | T 1 |
| **Urd** | T 9 |

- **Back cross method** moves one gene into a good variety. The good one is the **recurrent** parent; the other is the **donor**.

$$\text{Recurrent parent genome after } n \text{ back crosses} = 1 - \left(\frac{1}{2}\right)^{n+1}$$

**Worked example (Back cross):** After 5 back crosses, 1 − (1/2)⁶ = 98.4% of the genes come from the recurrent parent.

### One-liners: pure line

- Pure-line theory: **Johannsen, 1903**.
- Selection within a pure line is **useless**.
- Pure line is the **most uniform** variety.
- Six back crosses bring back about **99%** of the recurrent parent.
"""

PEDIGREE = r"""
### Pedigree method

Plants are selected one by one from **F₂** onwards, and the record of parents is kept. It is the most used method in **self-pollinated** crops.

[[fig]]

| Generation | Plants grown | Work |
|---|---|---|
| **F₁** | 15 to 30 | Check that they are true hybrids; space widely |
| **F₂** | **2,000 to 10,000** | Pick 100 to 500 best plants |
| **F₃** | Each plant a row of 20 to 30 | Best plants in best rows |
| **F₄, F₅** | Rows | Choose the best **families** |
| **F₆** | Rows | Bulk alike rows |
| **F₇** | | Preliminary yield trial |
| **F₈ to F₁₀** | | Replicated trials in many places (AICRP) |
| **F₁₁, F₁₂** | | Seed increase and **release** (about 12 to 14 years) |

| Point | Pedigree | Bulk | Single seed descent (SSD) |
|---|---|---|---|
| Given by | Used from **1927** (Love) | **Nilsson-Ehle, 1908** | **Goulden, 1939**; **Brim, 1966** |
| Selection starts | **F₂** | F₆ to F₈ | F₅ or F₆ |
| Records | **Full** | None | None |
| Natural selection | No | **Yes** | No |
| Land and labour | High | Low | **Least** |
| Seed taken | Best plants | All in bulk | **One seed per plant** |
| Time | 12 to 14 years | Over 15 years | **Shortest** |

- **Transgressive segregation**: some F₂ plants are better than both parents. The pedigree method uses it.
- **Evolutionary breeding (Suneson)** is a long bulk under natural selection.
- **Multiline variety** is a mix of near-isogenic lines, each with a different resistance gene. **Jensen (1952)** proposed it in **oat**; **Borlaug** used it in wheat. Indian examples: **Kalyan Sona** multilines **KSML 3, MLKS 11**.

### One-liners: pedigree method

- Single plant selection begins in **F₂**.
- SSD advances **one seed** from each plant.
- Best method for one simple gene is the **back cross**.
- Bulk method was first used by **Nilsson-Ehle**.
- Multiline guards against **rust**.
"""

SELECTION = r"""
### Mass selection

Good plants are picked by their **looks (phenotype)**, their seed is mixed and sown together. It is the oldest method.

- It has no progeny test and no control over pollen.
- It works for traits with **high heritability**.

[[fig]]

| Improved form | Point |
|---|---|
| **Ear-to-row** | **Hopkins, 1896-1908**, maize oil and protein |
| **Grid (stratified) selection** | **Gardner, 1961**; field is cut into small plots |
| **Modified ear-to-row** | **Lonnquist, 1964** |

### Recurrent selection

Good plants are selected, crossed with each other and selected again, cycle after cycle. It raises the share of **good genes**. **Hayes and Garber (1919)** and **East and Jones (1920)** gave the idea. **Hull (1945)** named it.

[[fig]]

| Type | Tester | Improves | By |
|---|---|---|---|
| **Simple** | None | Traits of high heritability | |
| **For GCA** | **Broad base** | **Additive** effects | **Jenkins, 1940** |
| **For SCA** | **Narrow base** (inbred) | **Dominance, overdominance** | **Hull, 1945** |
| **Reciprocal (RRS)** | Each population tests the other | **Both GCA and SCA** | **Comstock, Robinson and Harvey, 1949** |

[[fig]]

**Memory aid:** **G**CA with a **G**eneral (broad) tester. **S**CA with a **S**ingle inbred.

### One-liners: selection

- Oldest breeding method: **mass selection**.
- Ear-to-row method: **Hopkins**.
- RRS improves **both** GCA and SCA.
- Selection does not **create** variation.
"""

COMBINING = r"""
### Combining ability

**Combining ability (संयोजन क्षमता)** is the power of a line to pass good performance to its crosses. **Sprague and Tatum (1942)** gave the terms from maize.

| Point | GCA | SCA |
|---|---|---|
| Full form | **General** combining ability | **Specific** combining ability |
| Meaning | **Average** of a line in all crosses | How one cross **differs** from what is expected |
| Gene action | **Additive** | **Dominance and epistasis** |
| Can it be fixed? | **Yes** | No |
| Test | **Top cross**, polycross | **Single cross**, diallel |
| Use | Choose parents; synthetic varieties | Choose hybrids |

$$X_{ij} = \mu + g_i + g_j + s_{ij}$$

**Worked example (GCA and SCA):** The mean of all crosses is 50 q/ha. GCA of A is +4 and GCA of B is +2. The cross A × B gives 60. Expected yield is 50 + 4 + 2 = 56. So SCA is 60 − 56 = **+4**.

| Mating design | Point | By |
|---|---|---|
| **Diallel** | All crosses among n parents | **Griffing, 1956**; **Hayman and Jinks** |
| **Line × tester** | Many lines with a few testers | **Kempthorne, 1957** |
| **Top cross** | Line × open-pollinated variety | **Davis, 1927** |
| **Polycross** | Random crossing in isolation | **Tysdal**, lucerne |
| **North Carolina I, II, III** | Estimates additive and dominance variance | **Comstock and Robinson, 1948** |

| Number of crosses among n parents | Formula | For n = 10 |
|---|---|---|
| **Single crosses** | n(n − 1)/2 | **45** |
| Single crosses with reciprocals | n(n − 1) | 90 |
| **Three-way crosses** | n(n − 1)(n − 2)/2 | 360 |
| **Double crosses** | n(n − 1)(n − 2)(n − 3)/8 | **630** |

- High GCA : SCA ratio means **additive** genes lead, so select. A low ratio means make hybrids.

### One-liners: combining ability

- GCA shows **additive** gene action.
- SCA shows **non-additive** gene action.
- GCA and SCA were given by **Sprague and Tatum**.
- Ten inbreds give **45** single crosses.
"""

HETEROSIS = r"""
### Exam facts: heterosis

$$\text{Mid-parent heterosis} = \frac{F_1 - MP}{MP} \times 100$$

$$\text{Heterobeltiosis} = \frac{F_1 - BP}{BP} \times 100 \qquad \text{Standard heterosis} = \frac{F_1 - SV}{SV} \times 100$$

| Theory | By |
|---|---|
| **Dominance** | **Davenport 1908, Bruce 1910, Keeble and Pellew 1910** |
| **Overdominance** | **Shull and East, 1908** |

| Cross | Formula |
|---|---|
| **Single cross** | A × B |
| **Three-way cross** | (A × B) × C |
| **Double cross** | (A × B) × (C × D) |
| **Double top cross** | (A × B) × open-pollinated variety |

| Hybrid | Crop and fact |
|---|---|
| **CSH 1** (1964) | Sorghum |
| **HB 1** (1965) | Pearl millet |
| **H 4** (1970) | Cotton, intra-*hirsutum*; **Varalaxmi** (1972) is *hirsutum × barbadense* |
| **ICPH 8** (1991) | Pigeon pea, genetic male sterility |
| **APHR 1, APHR 2** (1994) | First rice hybrids of India |
| **Pusa RH 10** (2001) | First **superfine aromatic** rice hybrid |

- **Synthetic variety**: inbreds of tested **GCA** are mixed in all combinations and kept open-pollinated.
- **Composite variety**: good types are mixed **without** a GCA test. Maize composites of 1967: **Vijay, Kisan, Amber, Jawahar, Sona, Vikram**.
- Farmers must buy **hybrid** seed each year, because F₂ yields less.
"""

RESISTANCE = r"""
### Resistance to disease

| Point | Vertical | Horizontal |
|---|---|---|
| Other name | **Race-specific, oligogenic** | **Race-non-specific, polygenic, field** resistance |
| Genes | One or a few | Many |
| Effect | Full, easily seen | Partial |
| Life | **Breaks down** soon | **Lasting** |
| Breeding | Pedigree, back cross | Recurrent selection |

- **Van der Plank (1963)** gave these terms.
- **Gene-for-gene** idea: **H. H. Flor (1942, 1956)**, in **flax rust**.
- **Biffen (1905)** first showed that disease resistance follows Mendel's laws, in **wheat yellow rust**.
- **Boom and bust**: a new resistant variety spreads, then a new race breaks it.

[[fig]]

| Way of defence | Meaning |
|---|---|
| **Escape** | Early crop avoids the disease |
| **Tolerance** | Plant is attacked but yields well |
| **Hypersensitivity** | Cells around the germ die fast |
| **Immunity** | No attack at all |

### Resistance to insects

**Painter (1951)** gave three ways:

| Mechanism | Meaning | Example |
|---|---|---|
| **Non-preference (antixenosis)** | Insect does not like the plant | Hairy cotton leaf and jassid |
| **Antibiosis** | Plant harms the insect | **DIMBOA** in maize and borer; gossypol |
| **Tolerance** | Plant recovers | |

[[fig]]

| Resistant source or variety | Against |
|---|---|
| *Xa21* from *Oryza longistaminata* | Bacterial blight of rice |
| *Sr2, Sr31, Lr24* | Wheat rusts |
| **Pusa Sawani** okra (when released) | Yellow vein mosaic virus |
| *Oryza nivara* | **Grassy stunt virus** of rice |
| **Bt cotton** | Bollworms |

- **Gene pyramiding** puts several resistance genes in one variety. **Improved Pusa Basmati 1** has *xa13* and *Xa21*.

### One-liners: resistance

- Vertical and horizontal resistance: **Van der Plank**.
- Gene-for-gene hypothesis: **Flor**.
- Antixenosis, antibiosis and tolerance: **Painter**.
- Lasting resistance is **horizontal**.
- *Xa21* guards rice against **bacterial blight**.
"""

WIDE = r"""
### Wide (distant) hybridisation

**Interspecific** cross: two species of one genus. **Intergeneric** cross: two genera.

[[fig]]

| Barrier | Cure |
|---|---|
| **Pollen does not grow on the style** | Cut the style, use bud pollination, GA₃ |
| **Embryo dies (endosperm fails)** | **Embryo culture (rescue)** |
| **F₁ is sterile** | **Double the chromosomes with colchicine** |
| Ploidy differs | Bring to the same level; use a **bridge** species |

| Result | Parents |
|---|---|
| **Triticale** | **Wheat × rye** (**Rimpau, 1890**) |
| *Raphanobrassica* | Radish × cabbage (**Karpechenko, 1928**) |
| **Nobilised sugarcane** | *Saccharum officinarum* × *S. spontaneum* |
| **Hybrid cotton Varalaxmi** | *G. hirsutum* × *G. barbadense* |
| **Pusa Giant Napier** | Pearl millet × **Napier grass** |
| **NERICA rice** | *Oryza sativa* × *O. glaberrima* |
| **Parbhani Kranti** okra | *A. esculentus* × *A. manihot* |

- First sugarcane hybrid of India: **Co 205**, *S. officinarum* (Vellai) × *S. spontaneum*, released in **1918**.
- **Alien addition line** has one extra foreign chromosome. **Alien substitution line** has one swapped.
- Wheat 1B/1R lines carry a **rye** arm with *Sr31, Lr26, Yr9*.

### One-liners: wide crosses

- Hybrids of distant crosses are saved by **embryo culture**.
- Fertility of the F₁ is restored by **colchicine**.
- Triticale is an **intergeneric** hybrid.
- Napier × bajra hybrid is a **triploid** and must be planted by cuttings.
"""

RDNA = r"""
### Recombinant DNA technology

Joining DNA from two sources and putting it in a host. **Paul Berg** made the first recombinant DNA in **1972**. **Cohen and Boyer** cloned it in **1973**.

[[fig]]

| Tool | Work |
|---|---|
| **Restriction enzyme** | **Molecular scissors**; cuts at a **palindrome** |
| **Ligase** | **Molecular glue** |
| **Vector** | Carries the gene |
| **Reverse transcriptase** | Makes **cDNA** from mRNA |
| *Taq* **polymerase** | PCR; from *Thermus aquaticus* |
| **Alkaline phosphatase** | Stops the vector from closing |

- First restriction enzyme for cutting at a fixed place: **HindII**, 1970. **EcoRI** comes from *E. coli* and cuts at **GAATTC**.
- *Escherichia coli* is the most used host.

| Vector | Insert size (kb) |
|---|---|
| **Plasmid** (pBR322, pUC) | Up to about **10** |
| **Phage λ** | About 20 |
| **Cosmid** | About **45** |
| **BAC** | 100 to 300 |
| **YAC** | Up to **1,000** or more |

| Gene library | Has |
|---|---|
| **Genomic library** | **All** DNA pieces of an organism |
| **cDNA library** | Only **expressed** genes, no introns |

### Ways to move a gene into a plant

[[fig]]

| Method | Point |
|---|---|
| *Agrobacterium tumefaciens* | **Ti plasmid, T-DNA**; natural genetic engineer; best in **dicots** |
| *A. rhizogenes* | Ri plasmid; hairy root |
| **Gene gun (biolistics)** | **Sanford, 1987**; gold or tungsten particles; good for **cereals** |
| **Electroporation, PEG** | Protoplasts |
| **Microinjection** | Single cells |
| **Floral dip** | *Arabidopsis* |

| Blot | Finds |
|---|---|
| **Southern** | **DNA** |
| **Northern** | **RNA** |
| **Western** | **Protein** |

**Memory aid:** **SNoW DRoP**: Southern-DNA, Northern-RNA, Western-Protein.

### One-liners: recombinant DNA

- Restriction enzymes are **molecular scissors**.
- Natural genetic engineer: *Agrobacterium tumefaciens*.
- PCR was made by **Kary Mullis** in **1983**.
- The set of all DNA clones of an organism is a **gene library**.
- 35S promoter comes from **cauliflower mosaic virus**.
"""

MARKERS = r"""
### Markers

| Type | Based on | Weak point |
|---|---|---|
| **Morphological** | Colour, shape | Few; changed by environment |
| **Biochemical (isozyme)** | Enzymes | Few |
| **Molecular (DNA)** | Differences in DNA | Cost |

[[fig]]

| Marker | Uses PCR | Inheritance | Point |
|---|---|---|---|
| **RFLP** | **No** (hybridisation) | **Codominant** | **Botstein, 1980**; first DNA marker |
| **RAPD** | Yes | **Dominant** | **Williams, 1990**; random 10-base primers; poor repeatability |
| **AFLP** | Yes | **Dominant** | **Vos, 1995**; restriction + PCR |
| **SSR (microsatellite)** | Yes | **Codominant** | Repeats of 1 to 6 bases; marker of choice for fingerprinting |
| **ISSR** | Yes | Dominant | |
| **CAPS, SCAR** | Yes | CAPS codominant | |
| **SNP** | Chip or sequencing | **Codominant** | **Most abundant**; one-base change |

**Exam trap:** Codominant markers (RFLP, SSR, SNP) tell a **heterozygote** from a homozygote. Dominant ones (RAPD, AFLP) do not.

[[fig]]

### Uses

| Use | Detail |
|---|---|
| **Marker-assisted selection (MAS)** | Pick plants by the linked marker |
| **Marker-assisted back cross** | Foreground, recombinant and background selection |
| **QTL mapping** | Finds genes for yield-type traits; **LOD 3** or more |
| **Fingerprinting** | Identity, purity, hybrid test |
| **Gene pyramiding** | Many genes in one line |

| Mapping population | Type |
|---|---|
| **F₂, back cross** | Quick, not permanent |
| **RIL, DH, NIL** | **Permanent** (immortal) |

[[fig]]

| Variety by MAS | Gene |
|---|---|
| **Improved Pusa Basmati 1** | *xa13, Xa21*: bacterial blight |
| **Improved Samba Mahsuri** | *xa5, xa13, Xa21* |
| **Swarna-Sub1** | *Sub1*: **submergence** tolerance, from FR 13A |
| **HHB 67 Improved** | **Downy mildew** of pearl millet; first MAS variety of India (2005) |
| **Vivek QPM 9** | *opaque-2* maize |

### One-liners: molecular markers

- First DNA marker: **RFLP**.
- Most abundant marker: **SNP**.
- SSR is **codominant** and PCR-based.
- RAPD is **dominant**.
- *Sub1* gives rice **flood** tolerance.
"""

GM = r"""
### Transgenic crops

A **transgenic (GM) plant** has a gene put in by genetic engineering.

[[fig]]

| Trait | Gene | Crop |
|---|---|---|
| **Insect resistance** | *cry1Ac, cry2Ab* from *Bacillus thuringiensis* | Cotton, maize, brinjal |
| **Herbicide tolerance** | *EPSPS* (**CP4**, glyphosate); *bar* (glufosinate) | Soybean, maize |
| **Vitamin A** | *psy* and *crtI* | **Golden Rice** |
| **Slow ripening** | Antisense **polygalacturonase** | **Flavr Savr** tomato, **1994** |
| **Virus resistance** | Coat protein | **Papaya** (ringspot virus), Hawaii |
| **Hybrid seed** | *barnase, barstar* | Mustard **DMH 11** |
| **Drought** | *cspB* | Maize |

- First transgenic plant: **tobacco, 1983**. First GM food sold: **Flavr Savr tomato, 1994**.
- Golden Rice was made by **Ingo Potrykus and Peter Beyer**.
- *cry* toxin works in the **alkaline midgut** of caterpillars.

[[fig]]

### GM crops in India

| Fact | Answer |
|---|---|
| Only GM crop grown by farmers | **Bt cotton**, approved in **2002** |
| **Bollgard I** | *cry1Ac* (event **MON 531**) |
| **Bollgard II** (2006) | *cry1Ac + cry2Ab* (MON 15985) |
| **Bt brinjal** | Event EE-1; on hold since **February 2010** |
| **GM mustard DMH 11** | **Deepak Pental**, Delhi University; GEAC release for environment in **October 2022**; case in the Supreme Court |
| Law | **Rules 1989** under the **Environment (Protection) Act, 1986** |
| Top approving body | **GEAC**, Ministry of Environment |

| Committee | Work |
|---|---|
| **RDAC** | Advice |
| **IBSC** | Institute level |
| **RCGM** | Research level, Department of Biotechnology |
| **GEAC** | **Release** |
| **SBCC, DLC** | State and district watch |

- **Refuge**: a border of non-Bt plants is sown so that resistant insects stay rare.
- **Cartagena Protocol** on Biosafety: adopted **2000**, in force **2003**.

### One-liners: GM crops

- Bt means *Bacillus thuringiensis*.
- GEAC now means Genetic Engineering **Appraisal** Committee.
- Bt cotton came to India in **2002**.
- Golden Rice is rich in **beta-carotene**.
- Barnase makes the plant **male sterile**; barstar **restores** it.
"""

CRISPR = r"""
### Genome editing

| Tool | Cuts with | Guided by |
|---|---|---|
| **ZFN** | *Fok*I | Protein (zinc finger) |
| **TALEN** | *Fok*I | Protein (TALE of *Xanthomonas*) |
| **CRISPR-Cas9** | **Cas9** | **RNA** |

- **CRISPR** means **clustered regularly interspaced short palindromic repeats**. It is a bacterial defence against viruses.
- **Jennifer Doudna and Emmanuelle Charpentier** won the **Nobel Prize in Chemistry, 2020**.

[[fig]]

| Part | Work |
|---|---|
| **Guide RNA** (about 20 bases) | Finds the target |
| **Cas9** | Cuts both strands |
| **PAM** (**NGG** for *S. pyogenes*) | Must lie next to the target |

| Repair | Result |
|---|---|
| **NHEJ** | Small loss or gain; **gene is switched off** |
| **HDR** | **Exact change** with a template |

[[fig]]

| Class | Meaning | Rule in India |
|---|---|---|
| **SDN-1** | Cut, repaired without template | **Exempt** from Rules 7 to 11 (March **2022**) |
| **SDN-2** | Small change with template | **Exempt** |
| **SDN-3** | A foreign gene is put in | Treated as **GM** |

| Crop | Gene | Trait |
|---|---|---|
| **DRR Dhan 100 (Kamala)** | *CKX2 (Gn1a)* in Samba Mahsuri | More grains, about **20 days** earlier |
| **Pusa DST Rice 1** | *DST* in MTU 1010 | **Salt and drought** |
| **Tomato (Japan, 2021)** | GABA gene | High GABA |
| **Wheat** | *MLO* | Powdery mildew |
| **Rice** | *SWEET* promoters | Bacterial blight |
| **Mushroom (USA, 2016)** | PPO | No browning |

[[fig]]

- **Base editing** changes one base without a double cut. **Prime editing** can write small changes.
- The first CRISPR food sold was a high-**GABA** tomato in Japan (2021).

### One-liners: genome editing

- Cas9 is an **RNA-guided** scissor.
- PAM of SpCas9 is **NGG**.
- Knock-out comes through **NHEJ**.
- India released its first genome-edited rice varieties in **May 2025**; the government calls them the world's first.
"""

GENOMIC_SELECTION = r"""
### Genomic selection

**Meuwissen, Hayes and Goddard (2001)** proposed selection with markers spread over the **whole genome**.

[[fig]]

| Term | Meaning |
|---|---|
| **Training population** | Has both marker and field data; builds the model |
| **Breeding population** | Has marker data only |
| **GEBV** | Genomic estimated breeding value |
| **Prediction accuracy** | Correlation between GEBV and true value |

| Point | MAS | Genomic selection |
|---|---|---|
| Markers | A few, linked to major genes | **Thousands**, whole genome |
| Good for | Simple traits | **Yield-type traits** |
| QTL needed first | Yes | **No** |

$$R = \frac{i \times r \times \sigma_A}{L}$$

- This is the **breeder's equation**: i is intensity, r is accuracy, σ_A is additive standard deviation and L is years per cycle. Genomic selection mainly **cuts L**.

**Worked example (Gain per year):** i = 2.06, r = 0.5, σ_A = 4 and L = 2 years. Gain is 2.06 × 0.5 × 4 / 2 = 2.06 units per year.

### Speed breeding

[[fig]]

- Long days of about **22 hours of light** and 2 hours of dark. It was shown by **Watson and co-workers (2018)** at Queensland.
- It gives up to **6 generations a year** of spring wheat, barley and gram, against 2 to 3 in a glasshouse.
- **SpeedBreed** units are at IRRI-South Asia Regional Centre, **Varanasi**, and other centres.

### One-liners: genomic selection

- GEBV comes from **all** markers together.
- Training set needs **phenotype and genotype**.
- Speed breeding uses **22 hours** of light.
"""

OMICS = r"""
### The omics

| Field | Studies |
|---|---|
| **Genomics** | All genes (DNA) |
| **Transcriptomics** | All RNA |
| **Proteomics** | All proteins |
| **Metabolomics** | All small molecules |
| **Ionomics** | All minerals |
| **Phenomics** | All traits, by sensors |
| **Metagenomics** | DNA of all microbes in a sample |

[[fig]]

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

### Sequencing and protein tools

[[fig]]

| Tool | Use |
|---|---|
| **Sanger** | Chain ending with dideoxy bases, 1977 |
| **Illumina** | Short reads, very many |
| **PacBio, Nanopore** | Long reads |
| **Microarray, RNA-seq, qPCR** | Gene expression |
| **2D gel, mass spectrometry (MALDI-TOF)** | Proteins |
| **Yeast two-hybrid** | Protein links |

### Bioinformatics

[[fig]]

| Database or tool | For |
|---|---|
| **GenBank** (NCBI, USA), **EMBL-EBI** (Europe), **DDBJ** (Japan) | DNA sequence |
| **UniProt, Swiss-Prot** | Protein sequence |
| **PDB** | **3D structure** of protein |
| **BLAST** | Finds similar sequences |
| **ClustalW** | Lines up many sequences |
| **Gramene, RAP-DB** | Grasses; rice |

- **Structural genomics** maps and sequences. **Functional genomics** finds what a gene does. **Comparative genomics** compares species.
- Word **proteome**: **Marc Wilkins**. Word **bioinformatics**: **Paulien Hogeweg**.

### One-liners: genomics

- First plant sequenced: *Arabidopsis thaliana*.
- First crop sequenced: **rice**.
- BLAST searches for **similar sequences**.
- PDB stores **protein structures**.
- MALDI-TOF is used in **proteomics**.
"""

OVERVIEW = r"""
### Plant breeding at a glance

| Question | Answer |
|---|---|
| Removal of anthers | **Emasculation** |
| Cross that finds GCA | **Top cross** |
| Selection starts in F₂ | **Pedigree** method |
| One gene is moved | **Back cross** |
| Best line without trials of selfing | **Doubled haploid** |
| Uniform and homozygous | **Pure line** |
| Uniform but heterozygous | **F₁ hybrid, clone** |
| Loss of vigour on selfing | **Inbreeding depression** |

| Crop group | Rule |
|---|---|
| **Self-pollinated** | Little inbreeding depression; homozygous |
| **Cross-pollinated** | **High** inbreeding depression; heterozygous (maize, lucerne) |
| **Cucurbits, onion, sunflower** | Cross-pollinated with **little** depression |

| CMS line | Role |
|---|---|
| **A** | Male sterile |
| **B** | Maintainer |
| **R** | Restorer |

- **A × B = A** (more seed of A). **A × R = hybrid**.

| Marker | Dominant or codominant |
|---|---|
| **RFLP, SSR, SNP** | **Codominant** |
| **RAPD, AFLP, ISSR** | **Dominant** |

### One-liners: breeding overview

- Self-pollinated crops: **rice, wheat, gram, groundnut, soybean**.
- Cross-pollinated crops: **maize, bajra, sunflower, castor**.
- Hybrid vigour is highest in **F₁**.
- Restriction enzymes **cut** DNA; ligase **joins** it.
- Embryo culture saves **interspecific hybrids**.
"""

AFO_REPLACE = {
    "U11.T00.S01": OVERVIEW,
    "U11.T01.S01": HISTORY,
    "U11.T01.S02": REPRODUCTION,
    "U11.T01.S03": ORIGIN,
    "U11.T01.S04": HOMOLOGOUS,
    "U11.T01.S05": PGR,
    "U11.T02.S01": BREEDING_BASE,
    "U11.T02.S02": PURELINE,
    "U11.T02.S03": PEDIGREE,
    "U11.T02.S04": SELECTION,
    "U11.T02.S05": COMBINING,
    "U11.T02.S08": RESISTANCE,
    "U11.T02.S09": WIDE,
    "U11.T03.S01": RDNA,
    "U11.T03.S02": MARKERS,
    "U11.T03.S03": GM,
    "U11.T03.S04": CRISPR,
    "U11.T03.S06": GENOMIC_SELECTION,
    "U11.T03.S08": OMICS,
    "P04.T01.S08": BREEDING_BASE + REPRODUCTION + PURELINE + PEDIGREE + COMBINING + HETEROSIS,
}
AFO_APPEND = {"U11.T02.S06": HETEROSIS}
