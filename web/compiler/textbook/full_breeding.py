"""Plant breeding written in full: U11.T01.S01-S05, U11.T02.S01-S06, S08, S09 and P04.T01.S08.

Conventions: see full_diseases.py. Sources: ICAR e-Course GBPR211 (Principles of Plant Breeding) lectures 1-29;
GPBR212 lectures 1-26 (breeding of field crops, resistance, stress, quality); tables kept from the
earlier short text (afo_u11, afo_more_5).

From general knowledge, not from a lecture: value of k (2.06 at 5%), narrow-sense heritability; Muller, Stadler,
de Vries, Auerbach; Indian mutant varieties; Blakeslee and Eigsti, Kihara; U's triangle, parents of wheat,
cotton and tobacco; Wright's formula for synthetics; vertifolia effect;
release bodies and AICRP trial names; in the crop sections (Jaya parents, HHB 67 Improved, Dhanashakti, pigeon pea
hybrids, PET-1 and BSH 1 were checked on the web, Dec 2026): indica-japonica table, Improved Pusa Basmati 1, Swarna-Sub1,
Kalyan Sona and Sonalika as selections, QPM and its prize, Virat, GCH 3, Co 0238, Kufri Chipsona, TPS seed rate, jute pod shape and varieties; most "why" sentences.
"""

HISTORY = r"""
### What plant breeding is

**Plant breeding (पादप प्रजनन)** is the art and science of changing the heredity of plants so that they serve man better. Agronomy gives the plant a better home. Breeding gives the farmer a better plant.

For most of history this was only an **art**: farmers kept seed from the best plants without knowing why it worked. It became a **science** after sex in plants was proved (1694), crossing was studied (1760s) and Mendel's laws were found again (1900).

### The story in five steps

**1. Domestication and farmer selection.** Man first chose wild plants that did not drop their seed. As early as **700 BC** Babylonians and Assyrians dusted male **date palm** flowers on female trees by hand.

**2. Discovery of sex and crossing.** **Camerarius (1694)** showed that plants have sexes. **Thomas Fairchild (1717)** crossed Carnation with Sweet William and got the first artificial hybrid, "**Fairchild's mule**"; it was sterile. **Kölreuter (1761 to 1766)** made planned crosses in **tobacco** and saw that hybrids were often stronger. **Thomas Andrew Knight** used crossing to make new **fruit** varieties.

**3. Selection becomes exact.** **Le Couteur** and **Patrick Shirreff** picked single plants in wheat and oats. **Vilmorin (1856)** said that a plant must be judged by its **progeny**, not by its looks. His **progeny test** raised sugar in **sugar beet** but did nothing in wheat. The reason came later: beet is cross-pollinated and mixed inside, wheat is already pure. **Nilsson** at **Svalöf**, Sweden, made single-plant selection a system.

**4. Genetics.** Mendel's work (1866) was found again in 1900. **Johannsen (1903)** gave the **pure-line theory**. **Shull** and **East** (1908) studied inbreeding and hybrid vigour in **maize**. **Jones (1918)** made hybrid seed cheap with the **double cross**. **Vavilov (1926)** mapped the centres of origin.

**5. Green Revolution and after.** **Norman Borlaug** put the dwarf gene of the Japanese wheat **Norin 10** into Mexican wheat. In rice the dwarf gene came from **Dee-geo-woo-gen** of Taiwan, and **IR 8** (Peta × DGWG) came in 1966. Now gene transfer, markers and genome editing are used.

### Dates to remember

| Year | Person or body | Work |
|---|---|---|
| **700 BC** | Babylonians, Assyrians | Hand pollination of **date palm** |
| **1694** | **Camerarius** | **Sex in plants** |
| **1717** | **Fairchild** | First artificial hybrid |
| **1761-66** | **Kölreuter** | First full study of hybrids, **tobacco** |
| **1856** | **Vilmorin** | **Progeny test**, sugar beet |
| **1866** | Mendel | Laws of heredity |
| **1890s** | **Nilsson**, Svalöf | Single plant selection |
| **1903** | **Johannsen** | **Pure-line theory**, French bean |
| **1905** | **Biffen** | Disease resistance follows Mendel's laws |
| **1908-09** | **Shull, East** | Inbreeding and hybrid vigour |
| **1914** | **Shull** | The word **heterosis** |
| **1918** | **D. F. Jones** | **Double cross** maize |
| **1926** | **Vavilov** | Centres of origin |
| **1928** | **Karpechenko** | *Raphanobrassica* |
| **1939** | **Goulden** | Single seed descent idea |
| **1964** | India | First sorghum hybrid, **CSH 1** (CK 60A × IS 84) |
| **1965** | India | First pearl millet hybrid, **HB 1** (D. S. Athwal), on **Tift 23A** |
| **1970** | **C. T. Patel** | World's first cotton hybrid for farmers, **H 4** |
| **1970** | **Borlaug** | Nobel **Peace** Prize |
| **1976** | **Yuan Longping**, China | Hybrid **rice** in farmers' fields |

| Indian breeder | Known for |
|---|---|
| **M. S. Swaminathan** | Green Revolution in India |
| **B. P. Pal** | Wheat (NP 809); first Director-General of ICAR |
| **T. S. Venkatraman, C. A. Barber** | **Sugarcane nobilisation**, Coimbatore |
| **Ramdhan Singh** | Wheat of Punjab, C 591 |
| **Boshi Sen** | Hill crops, Almora |
| **Pushkarnath** | Potato |
| **Harbhajan Singh** | Plant exploration; Pusa Sawani okra |

### What breeding has given, and its side effects

*Gains:* semi-dwarf wheat and rice that carry heavy fertiliser without falling; hybrids of maize, bajra, sorghum and cotton; sugarcane for north India; rust-resistant wheat.

*Undesirable effects:*

- **Genetic erosion:** old landraces vanish. When IR 20 spread, many samba rices of Tamil Nadu were lost.
- **Narrow genetic base:** when all fields carry the same gene, one new race can ruin all. **T-cytoplasm maize** was struck by leaf blight in the USA in 1970; **Tift 23A** bajra hybrids by **downy mildew**.
- **Minor pests become major**, as **tungro** did in rice.
- **Yield plateau:** gains slow down.

### One-liners: history of plant breeding

- First artificial plant hybrid: **Fairchild**, 1717.
- **Progeny test**: **Vilmorin**, in sugar beet.
- First man to use hybridisation in a planned way: **Kölreuter**.
- Father of the Green Revolution: **Borlaug**; in India: **Swaminathan**.
- Father of hybrid rice: **Yuan Longping**.
- World's first cotton hybrid for farmers: **H 4, 1970**.
- First pearl millet hybrid used **Tift 23A**.

"""

FLOWER = r"""
### From flower to seed

A breeder must first know how the crop makes its seed, because this decides which method can be used.

**1. Pollen.** In the anther each **pollen mother cell** divides by meiosis into **four** microspores. Each becomes a pollen grain with a tube nucleus and two male gametes.

**2. Embryo sac.** In the ovule one **megaspore mother cell** gives four megaspores. **Three die.** The last divides three times into **eight nuclei**: 1 egg, 2 synergids, 3 antipodals and 2 polar nuclei.

**3. Double fertilisation.** One male gamete joins the **egg** and gives the **zygote (2n)**, which becomes the embryo. The other joins the **two polar nuclei** and gives the **endosperm (3n)**, the food store. The second union is **triple fusion**.

**Key fact:** Embryo is **2n**, endosperm is **3n**, and the seed coat belongs fully to the **mother**.

### Asexual ways

| Way | Example |
|---|---|
| **Rhizome** | Ginger, turmeric |
| **Tuber** | Potato |
| **Bulb** | Onion, garlic |
| **Corm** | Gladiolus, *Colocasia* |
| **Sucker** | Banana |
| **Runner** | Strawberry |
| **Stem cutting** | Sugarcane, grape, rose |
| **Apomixis** (seed without fertilisation) | *Citrus*, Kentucky bluegrass, guinea grass |

Asexual plants are exact copies of the mother, so a good type stays good for ever.

| Kind of apomixis | Embryo from |
|---|---|
| **Parthenogenesis** | Egg without fertilisation |
| **Apogamy** | Synergid or antipodal cell |
| **Apospory** | **Body cell** of the ovule, which first makes an embryo sac |
| **Diplospory** | Unreduced megaspore mother cell |
| **Adventive embryony** | Nucellus or integument: **citrus, mango** |

- **Obligate** apomicts have only this way; **facultative** ones also reproduce by sex. Apomixis could **fix heterosis**.

### Self and cross pollination

| Group | Out-crossing | Crops |
|---|---|---|
| **Self-pollinated (स्वपरागित)** | Below **5%** | **Rice, wheat, barley, oat, gram, pea, lentil, groundnut, soybean, moong, urd, linseed, tomato** |
| **Often cross-pollinated** | **5 to 50%** (some books 5 to 30%) | Cotton, sorghum, pigeon pea, safflower, brinjal, okra, chilli, *Brassica juncea* |
| **Cross-pollinated (परपरागित)** | Above **50%** | **Maize, pearl millet, rye, sunflower, castor, lucerne**, cabbage, onion, cucumber, mango |
| **Vegetative** | | Sugarcane, potato, banana, sweet potato |

**How out-crossing is measured.** Grow a green variety mixed with a purple one, purple being dominant. Take seed only from the green plants and sow it. The share of **purple** seedlings is the share of crossing.

**What helps selfing**

| Way | Meaning | Crop |
|---|---|---|
| **Bisexual flower** | Both sexes in one flower | All selfers |
| **Homogamy** | Anther and stigma ripen together | Wheat, rice |
| **Cleistogamy** | Flower **never opens** | Some wheat, barley, oat, grasses |
| **Chasmogamy after pollination** | Flower opens only **after** pollen is shed | Wheat, barley, rice |
| **Position** | Anthers form a tube round the stigma | Tomato, brinjal |
| **Closed keel** | Petals cover both | Gram, pea, moong, soybean |

**What forces crossing.** When the two sexes ripen at different times the flower shows **dichogamy**; protandry and protogyny are its two forms.

| Way | Meaning | Crop |
|---|---|---|
| **Dioecy** | Male and female on separate plants | **Papaya, date palm, hemp, spinach, pointed gourd** |
| **Monoecy** | Separate flowers on one plant | **Maize, cucurbits, castor, coconut** |
| **Protandry** | Anthers ripen first | **Maize, sunflower, sugar beet** |
| **Protogyny** | Stigma ripens first | **Pearl millet** |
| **Heterostyly** | Pin and thrum flowers | Linseed, primrose, buckwheat |
| **Herkogamy** | A film or structure stands between | **Lucerne** |
| **Self-incompatibility** | Own live pollen fails | *Brassica*, rye, tobacco |
| **Male sterility** | No live pollen | Used for hybrids |

**Memory aid:** Prot**andr**y: **andr** is man, so the male is first. Prot**ogyn**y: **gyn** is woman, so the female is first.

| Agent | Name | Crop |
|---|---|---|
| Wind | **Anemophily** | Maize, pearl millet, rye |
| Insect | **Entomophily** | Sunflower, mustard, cucumber |
| Water | Hydrophily | *Vallisneria* |
| Bird | Ornithophily | *Bignonia* |

"""

INCOMPAT = r"""
### Self-incompatibility

**Self-incompatibility (स्व-असंगतता)** means that pollen is alive and the egg is alive, but pollen cannot fertilise the **same** plant. It is known in more than 300 species. One gene **S** with many alleles decides it. When pollen and pistil carry the same S allele, the pollen is stopped.

| Point | Gametophytic | Sporophytic |
|---|---|---|
| Decided by | **Pollen's own** gene | The **plant that made** the pollen |
| Alleles act | Co-dominant | Dominant |
| Stigma | Wet | Dry, with a protein skin (pellicle) |
| Where it stops | In the **style** | On the **stigma**, by callose |
| First seen by | East and Mangelsdorf, 1925, tobacco | Hughes and Babcock, 1950, *Crepis* |
| Examples | **Tobacco**, clover, potato (2x), tomato wild kin | *Brassica*, radish, sunflower |

**Worked example (gametophytic mating):**

- S₁S₂ × S₁S₂: no seed.
- S₁S₂ × S₁S₃: half of the pollen (S₃) works.
- S₁S₂ × S₃S₄: all pollen works.

*To get selfed seed from such plants:* **bud pollination** (the stigma of a young bud has no barrier yet), salt or CO₂ treatment, old flowers, warm air. *Use:* two self-incompatible lines grown side by side give hybrid seed on **both**, as in cabbage.

"""

GENETIC_RESULT = r"""
### What selfing and crossing do to a crop

Each selfing cuts the **heterozygous** share by **half**.

| Generation of Aa | Aa (%) | Homozygous (%) |
|---|---|---|
| Start | 100 | 0 |
| 1 selfing (F₂) | 50 | 50 |
| 2 (F₃) | 25 | 75 |
| 3 (F₄) | 12.5 | 87.5 |
| 5 (F₆) | 3.1 | 96.9 |

$$\text{Fully homozygous plants} = \left[\frac{2^m - 1}{2^m}\right]^n$$

Here m is the number of selfings and n the number of gene pairs.

**Worked example (purity):** F₅ has 4 selfings. For one gene, 15 ÷ 16 = **93.8%**. For five genes, (15/16)⁵ = **72.4%**.

| Point | Self-pollinated | Cross-pollinated |
|---|---|---|
| Each plant is | **Homozygous** | Heterozygous |
| Field is | One or a few pure lines | A mixture of many types |
| Loss on selfing | **None**; bad genes were thrown out long ago | **Inbreeding depression** |
| Best product | Pure line | Hybrid, synthetic, composite |
| Isolation for seed | Few metres | Hundreds of metres |

"""

CROSSING = r"""
### Selfing and crossing by hand

**Selfing** needs only a bag put over the flower before it opens. **Crossing** needs four steps: emasculate, bag, pollinate, tag.

[[fig]]

**Step by step**

1. **Choose the parents.** The female is usually the local, well-adapted variety. The male gives what is missing. If they flower at different times, sow the late one first.
2. **Pick the right bud:** one that will open next morning. Remove open flowers and very young buds.
3. **Emasculation (वंध्याकरण):** remove the anthers **before they shed pollen**, mostly in the **evening**.
4. **Bag** with butter paper to keep out other pollen.
5. **Pollinate** next **morning**, when the stigma is sticky, with fresh pollen of the male.
6. **Bag again and tag.** Write **female × male, date of emasculation, date of pollination**.
7. **Harvest** crossed seed plant by plant and store with a label.

*Kit:* forceps, scissors, needle, brush, alcohol to clean, butter paper bags, tags.

| Method of emasculation | How | Crop |
|---|---|---|
| **Hand (forceps)** | Anthers pulled out | Cotton, wheat, tomato, pulses |
| **Clipping** | Tip of the floret is cut, anthers taken with a needle | **Rice** |
| **Hot water** | Head dipped; pollen dies, stigma lives | **Rice** 40 to 44 °C for 5 to 10 min; **sorghum** 48 °C for 10 min |
| **Suction** | Vacuum pulls anthers | Small flowers, rice |
| **Alcohol** | Short dip | Lucerne |
| **Cold** | 0 to 6 °C | Rice, wheat |
| **Detasselling** | Tassel pulled out | **Maize** |
| **Doak's method** | Petals and anthers pushed off with the thumb nail | **Cotton** |
| **Male sterility** | No work at all | Bajra, sorghum, rice |

| Crop | Flower fact |
|---|---|
| **Rice** | Opens 8 to 11 am for about 30 minutes; the tip opens first |
| **Wheat** | Cut the top third; remove the middle florets; take 3 anthers from each |
| **Maize** | Bag the tassel and the shoot. Silk stays live for about a week |
| **Sorghum** | About 6% crossing; pollen lives only 10 to 20 minutes |
| **Pearl millet** | Stigmas come out first, so a cross needs **no emasculation** if done early |
| **Cotton** | Emasculate in the evening, pollinate next morning |
| **Groundnut** | Emasculate late evening, pollinate at dawn |

**Exam trap:** Emasculation is done only to the **female** parent, and only in **bisexual** flowers. Maize is monoecious, so removing the tassel is enough.

"""

ONE_REPRO = r"""
### One-liners: reproduction

- Endosperm is **triploid (3n)**; it comes from **triple fusion**.
- Maize is **monoecious and protandrous**; bajra is **protogynous**; papaya is **dioecious**.
- Pigeon pea and cotton are **often cross-pollinated**.
- Selfing halves **heterozygosity** in each generation.
- *Brassica* has **sporophytic** self-incompatibility; tobacco has **gametophytic**.
- Embryo from a body cell of the ovule: **apospory**.
- Cotton emasculation by thumb nail: **Doak's** method.
- In a tag the **female** parent is written first.

"""

ORIGIN = r"""
### Where crops came from

Knowing the birthplace of a crop is of practical use. There the crop has lived longest with its diseases, so there we find the most **variation** and the best **resistance genes**.

**N. I. Vavilov** of Russia collected plants from many countries. In **1926** he gave **eight** main **centres of origin (उत्पत्ति केंद्र)**, with 3 sub-centres, 11 in all. His rule was simple: a crop began where its **diversity is greatest**, so the words **centre of diversity** are also used.

| Centre | Crops |
|---|---|
| **China** (largest) | **Soybean**, radish, tea, peach, litchi |
| **Hindustan (India-Burma)** | **Rice, sugarcane, mango, brinjal, cucumber, moong, pigeon pea, turmeric** |
| Indo-Malaya (sub-centre) | **Banana**, coconut, clove |
| **Central Asia** | Bread wheat, **pea, lentil, gram, linseed, onion, garlic, carrot** |
| **Asia Minor (Near East)** | **Wheat, barley, rye**, fig, apple |
| **Mediterranean** | **Durum wheat, cabbage, beet**, olive, berseem |
| **Abyssinia (Ethiopia)** | **Barley, sorghum, coffee, castor**, okra |
| **Central America (Mexico)** | **Maize, upland cotton, papaya, sweet potato, chilli, French bean** |
| **South America (Peru)** | **Potato, tomato, tobacco, groundnut, cassava, pineapple, sea-island cotton** |

[[fig]]

- **Primary centre:** where the crop began; many **dominant** genes and wild kin.
- **Secondary centre:** where new types came later; many **recessive** genes. Maize in China is an example.
- **Microcentre:** a small area with very great variation.
- **Where Vavilov was not fully right:** some crops have most variation away from their birthplace. **Harlan (1971)** therefore spoke of "**centres and non-centres**", and **Zhukovsky** of 12 **megacentres**.

### Domestication: from wild plant to crop

**Domestication (ग्राम्यन)** brings wild plants under human care. It began about 10,000 years ago in the Near East with wheat and barley.

[[fig]]

| Wild plant | Crop | Why man chose it |
|---|---|---|
| Seed **shatters** | Seed stays on the plant | It could be harvested |
| Seed is **dormant** | Sprouts at once | Even stand |
| Many small seeds | Few **big** seeds | More food, strong seedling |
| Many branches | One main stem | Easy harvest |
| Ripens over weeks | Ripens together | One harvest |
| Bitter or toxic | Sweet, safe | Taste |
| Crossing | Often selfing | Type stays true |

All these together are the **domestication syndrome**. Much of it was **not planned**: seed that stayed on the plant was simply the seed that man carried home and sowed.

### How new crops arose

**1. By gene mutation:** most crops; **maize** came from **teosinte** (*Zea mays* ssp. *parviglumis*) by a few large gene changes.

**2. By crossing of species and doubling of chromosomes:**

| Crop | Parents | Chromosomes |
|---|---|---|
| **Durum wheat** | *Triticum urartu* (AA) × *Aegilops speltoides* type (BB) | 28, AABB |
| **Bread wheat** | Durum type (AABB) × *Aegilops tauschii* (DD) | **42, AABBDD** |
| **Upland cotton** | An A-genome cotton × *Gossypium raimondii* type (DD) | **52, AADD** |
| **Tobacco** | *Nicotiana sylvestris* × *N. tomentosiformis* | 48 |

**U's triangle (1935)** shows the same in mustards:

| Diploid | | New species | From |
|---|---|---|---|
| *Brassica rapa* | AA, 20 | *B. juncea* (**Indian mustard**) | AA × BB, **AABB, 36** |
| *B. nigra* | BB, 16 | *B. napus* (**gobhi sarson**) | AA × CC, AACC, 38 |
| *B. oleracea* (cabbage) | CC, 18 | *B. carinata* (Ethiopian mustard) | BB × CC, BBCC, 34 |

**3. By selection inside one species:** cabbage, cauliflower, knol-khol, broccoli and Brussels sprouts are all *Brassica oleracea*.

| Crop | Wild ancestor or relative |
|---|---|
| **Rice** | *Oryza rufipogon, O. nivara*; African rice from *O. barthii* |
| **Sugarcane** | *Saccharum robustum, S. spontaneum* |
| **Tomato** | *Solanum pimpinellifolium* |
| **Gram** | *Cicer reticulatum* |

### Introduction to India

| Came to India | From |
|---|---|
| **Sonora 64, Lerma Rojo** (wheat) | Mexico |
| **Taichung Native 1** (rice) | **Taiwan** |
| **IR 8** (rice) | **Philippines** |
| Maize, potato, chilli, tobacco, groundnut, papaya, cashew, guava, pineapple | America, by the **Portuguese** |
| Grape, cherry | Muslim rulers |
| Tea (large scale) | East India Company |

- **Acclimatisation (दशानुकूलन)** is the slow fitting of a new crop to its new home. It works by raising the share of types that suit the place, so a **mixed, cross-pollinated** crop fits in faster than a pure line.

### One-liners: origin of crops

- Rice, sugarcane, mango and brinjal belong to the **Indian** centre.
- Maize came from **Mexico**; potato and tomato from **Peru**; soybean from **China**; coffee from **Ethiopia**.
- Primary centres are rich in **dominant** genes.
- Wild ancestor of maize: **teosinte**.
- Bread wheat is **AABBDD**, 2n = **42**.
- Indian mustard is **AABB**: *B. rapa* × *B. nigra*.

"""

HOMOLOGOUS = r"""
### Law of homologous series

**N. I. Vavilov** gave the **law of homologous series in variation** (first told in 1920, printed in English in **1922**). He compared large collections of wheat, rye, barley and other crops, and saw the same list of forms again and again.

**The law:** related species and genera show the **same series of variations**. If one species shows a form, the same form can be expected in its near relatives. The nearer the relatives, the closer the match.

| Character | Wheat | Rye | Barley | Oat |
|---|---|---|---|---|
| **Awn:** awned, awnless | Yes | Yes | Yes | Yes |
| **Grain:** hulled, naked | Yes | Yes | Yes | Yes |
| **Grain colour:** white, red, black | Yes | Yes | Yes | Yes |
| **Habit:** winter, spring | Yes | Yes | Yes | Yes |

**Why it is so.** Related plants come from one ancestor. They still carry the same genes in nearly the same order. When the same gene changes in two of them, the same new form appears.

**Compare with the periodic table.** Mendeleev left gaps for elements not yet found. Vavilov left gaps for plant forms not yet found, and told breeders to look for them.

### Use

- It tells a breeder what **missing form** to search for in gene banks, or to make by mutation. Sweet, low-alkaloid **lupin** was searched for and found by Sengbusch in this way.
- Gene maps agree with it. Grasses share gene order; this is **synteny**.
- The same kind of gene gives non-shattering, dwarf height and waxy grain in rice, sorghum and maize.

*Limit:* a form may be missing in a species because the gene itself is lost. The law gives a hint, not a promise.

### One-liners: law of homologous series

- Given by **Vavilov**; printed in **1922**.
- It is about **parallel variation** in related species.
- Its modern proof is **synteny**.

"""

PGR = r"""
### What genetic resources are

**Germplasm (जननद्रव्य)** is the sum of all genes present in a crop and its relatives. It is the breeder's raw material. Breeding can only **rearrange** genes; it cannot use what has been lost.

| Kind | Meaning | Value |
|---|---|---|
| **Landrace** | Old farmers' variety; mixed, hardy | Adaptation, taste |
| **Obsolete variety** | Good once, now replaced | Proven genes |
| **Modern variety** | Grown now | High yield |
| **Breeding line** | From a breeder's work | Special traits |
| **Wild relative** | Wild cousin | **Resistance** |
| **Mutant** | From mutation | New forms |

### Gene pools

**Harlan and de Wet (1971)** grouped relatives by how easily they cross with the crop.

| Pool | Crossing | Rice | Wheat | Gram |
|---|---|---|---|---|
| **GP1** | **Easy**; fertile hybrids | *O. sativa, O. nivara, O. rufipogon* | *T. aestivum* | *C. arietinum, C. reticulatum* |
| **GP2** | Possible, partly sterile | *O. officinalis* | Durum, *Aegilops* | *C. echinospermum* |
| **GP3** | Hard; needs **embryo rescue, bridge cross or doubling** | *O. brachyantha* | Rye, barley | Others |

### Why we must conserve

**Genetic erosion (आनुवंशिक क्षरण)** is the loss of variety: new varieties push out old ones, forests are cut, towns grow. **Genetic vulnerability** is the danger of growing one type everywhere: **Irish potato famine (1845)**, **maize leaf blight (USA, 1970)**.

| Crop | Wild plant | Its gift |
|---|---|---|
| **Rice** | *Oryza nivara* | **Grassy stunt virus** resistance |
| **Rice** | *O. longistaminata* | *Xa21*, bacterial blight |
| **Rice** | *O. rufipogon* type | **WA cytoplasm** for hybrids |
| **Wheat** | Rye | Rust resistance |
| **Sugarcane** | *Saccharum spontaneum* | Vigour, red rot resistance |
| **Tomato** | *Solanum pimpinellifolium* | *Fusarium* resistance |
| **Potato** | *Solanum demissum* | **Late blight** resistance |
| **Okra** | *Abelmoschus manihot* | Yellow vein mosaic resistance |

### Conservation

| Way | Where | Good point | Weak point |
|---|---|---|---|
| **In situ** | Natural home: biosphere reserve, gene sanctuary | Evolution goes on | Fire, disease; hard to use |
| **On-farm** | Farmer's field | Landraces stay alive | Farmer needs a reason to keep them |
| **Ex situ** | Seed bank, field gene bank, tissue bank | Safe, easy to share | Evolution stops |

| Collection | Temperature | Life | For |
|---|---|---|---|
| **Base** | **−18 to −20 °C**, seed at 3 to 7% moisture | 50 to 100 years | Safety; not given out |
| **Active** | **0 to 10 °C** | 10 to 15 years | Sharing, study |
| **Working** | 5 to 10 °C | 3 to 5 years | Breeders |
| **Cryo** | **−196 °C**, liquid nitrogen | Very long | Clonal and recalcitrant crops |

- Fresh seed is grown when germination falls below **85%** of the first value.
- **Core collection:** about **10%** of the whole with most of its diversity (**Frankel, 1984**). **Mini core:** about 1%.

| Seed | Can it be dried and frozen? | Crops |
|---|---|---|
| **Orthodox** | Yes | Cereals, pulses, oilseeds |
| **Recalcitrant** | **No**, it dies | **Mango, litchi, jackfruit, coconut, rubber, tea, cocoa** |
| **Intermediate** | Partly | Coffee, papaya, some citrus |

### Steps of work

1. **Explore and collect** in centres of diversity. Take seed from many plants, at random.
2. **Quarantine:** check for pests.
3. **Give a number:** **IC** for **indigenous**, **EC** for **exotic** collection.
4. **Multiply, evaluate and describe.** *Passport data* tell place, date and collector. *Descriptors* list the traits.
5. **Store and share.**

### Plant introduction

**Introduction (पुरःस्थापन)** is taking a variety or crop to a place where it was not grown. It is the **quickest and cheapest** way to a new variety.

| Kind | Meaning | Example |
|---|---|---|
| **Primary** | Grown directly | **Sonora 64, Lerma Rojo, IR 8, TN 1**, Mashuri rice |
| **Secondary** | Selected or crossed first | **Kalyan Sona, Sonalika**; Co 1 soybean |

*Good points:* new crops (oil palm, soybean, sunflower), ready varieties, new genes.

*Dangers:* it also brought weeds (*Argemone mexicana*, *Parthenium*, *Phalaris minor*, water hyacinth, *Lantana*), diseases (**late blight** of potato, **bunchy top** of banana) and pests (**potato tuber moth**). So every seed must come through **NBPGR** with a phytosanitary certificate.

| Body | Place |
|---|---|
| **ICAR-NBPGR** (1976) | **New Delhi**; over 4.5 lakh samples in the National Gene Bank |
| **NBPGR stations** | Shimla, Jodhpur, Akola, Thrissur, Hyderabad, Shillong, Bhowali, Cuttack, Ranchi, Srinagar |
| **ICRISAT** | Hyderabad: sorghum, millets, gram, pigeon pea, groundnut |
| **Bioversity International** (was IBPGR, 1974) | **Rome** |
| **Svalbard Global Seed Vault** (2008) | **Norway** |
| **Chang La, Ladakh** | Cold vault in frozen ground (DRDO and ICAR) |

- First gene sanctuary of India: for **citrus**, in the **Garo Hills of Meghalaya**.

### Laws

| Law or treaty | Year | Point |
|---|---|---|
| **Convention on Biological Diversity** | **1992**, Rio | Each nation owns its gene wealth |
| **ITPGRFA** (FAO treaty) | **2001**; in force 2004 | Easy sharing of 64 crops |
| **PPV&FR Act** | **2001** | Rights of breeders **and farmers** |
| **Biological Diversity Act** | **2002** | National Biodiversity Authority, Chennai |
| **Nagoya Protocol** | **2010** | Sharing of benefits |

### One-liners: genetic resources

- NBPGR is at **New Delhi**; set up in **1976**.
- IC: **indigenous** collection. EC: **exotic** collection.
- Easy crossing: **GP1**. Embryo rescue: **GP3**.
- Base collection: **−20 °C**. Cryopreservation: **−196 °C**.
- Core collection holds about **10%** of samples.
- Late blight resistance of potato: *Solanum demissum*.
- Sonora 64 is a **primary** introduction.

"""

AIMS = r"""
### Aims of plant breeding

| Aim | What is changed | Example |
|---|---|---|
| **Higher yield** | Better plant type, hybrid vigour | Semi-dwarf wheat, rice; hybrid maize |
| **Better quality** | Protein, oil, taste | QPM maize, canola-type mustard |
| **Remove toxins** | HCN in sorghum; **BOAA** in *Lathyrus*; **erucic acid** in mustard; cucurbitacin in cucurbits | Low-BOAA khesari |
| **Resistance** | Pests and diseases | Rust, blast, bollworm |
| **Stress tolerance** | Drought, salt, flood, heat | Swarna-Sub1, CSR rices |
| **Early ripening** | Fits more crops in a year | 60-day moong |
| **Photo-insensitivity** | Grows in any season | Modern rice, pigeon pea |
| **Even ripening, no shattering** | One harvest | Moong, mustard |
| **Dormancy changed** | Put in, so seed does not sprout in the field | Bunch **groundnut** |
| **Machine harvest** | Tall, erect | Gram |

**Ideotype (C. M. Donald, 1968)** is the model plant thought out on paper before breeding starts. For rice it is short, stiff, many-tillered, with small **erect leaves** that let light go down.

### Why selection works: a little genetics

What we see is the **phenotype (P)**. It comes from **genotype (G)** and **environment (E)**.

$$V_P = V_G + V_E \qquad h^2 = \frac{V_G}{V_P}$$

**Heritability (वंशागतित्व), h²,** is the share of visible variation that is due to genes. In the broad sense all gene effects are counted. In the narrow sense only **additive** effects are counted, because only these pass on fully.

- *High* h²: height, days to flower, grain colour. Pick single plants in F₂.
- *Low* h²: yield. A plant may look good only because it stood on richer soil. Judge it later, in plots.

**Genetic advance (GA)** is the gain from one round of selection.

$$GA = k \times \sigma_P \times h^2$$

Here σ is the standard deviation of the trait, and k depends on how strict we are: **2.06** when the best **5%** are kept.

**Worked example (genetic advance):** Mean yield 40 q, standard deviation 4 q, h² 0.5, best 5% kept.

GA = 2.06 × 4 × 0.5 = **4.12 q**. The next generation is expected to give about 44 q.

**Two rules of selection:** variation must be **present**, and it must be **heritable**. Selection does not create variation.

### Which method for which crop

| Crop group | Methods |
|---|---|
| **Self-pollinated** | Introduction, **pure line**, mass, **pedigree, bulk, SSD, back cross**, mutation, multiline |
| **Cross-pollinated** | Mass, ear-to-row, **recurrent selection, hybrid, synthetic, composite** |
| **Vegetative** | **Clonal selection**; cross followed by clonal selection; mutation |

| Genetic make-up | Type of variety |
|---|---|
| Homozygous, all alike | **Pure line** |
| Homozygous, mixed | **Mass-selected, multiline** |
| Heterozygous, all alike | **F₁ hybrid, clone** |
| Heterozygous, mixed | **Synthetic, composite, open-pollinated** |

### From cross to farmer

1. **Create variation:** introduce, cross, mutate.
2. **Select** the best.
3. **Test:** station trial, then **AICRP** trials (IVT, AVT-1, AVT-2) for about **three years** in many places.
4. **Release and notify:** the **Central Sub-Committee on Crop Standards, Notification and Release**, or the State Seed Sub-Committee.
5. **Multiply:** breeder, foundation, certified seed.

| Gene | Use |
|---|---|
| *Rht1, Rht2* (**Norin 10**) | Dwarf **wheat** |
| *sd1* (**Dee-geo-woo-gen**) | Dwarf **rice** |
| *opaque-2, floury-2* | **High-lysine maize** |
| *cry* | Bt cotton |
| *Sub1* | Flood-tolerant rice |

"""

CLONAL = r"""
### Breeding of clonal crops

A **clone (कृंतक)** is all the plants got from **one** plant by vegetative means. Sugarcane, potato, banana, mango and ginger are clonal crops.

*Their nature:* very **heterozygous**, mostly polyploid, and they suffer badly on selfing. But every plant of a clone is **alike**, so even a hybrid stays true for ever.

- Differences inside a clone are due to environment only. Selection **inside** a clone has no effect, as in a pure line.
- Clones do not change, but they **run down** as viruses gather. Meristem culture cleans them.

**Clonal selection**

| Year | Work |
|---|---|
| 1 | Pick 100 to 200 good plants from a mixed field |
| 2 | Grow each as a clone; throw out weak ones |
| 3 | Preliminary trial with a check |
| 4 to 6 | Trials in many places |
| 7 | Multiply and release |

**Cross and then select.** Two good clones are crossed. **Every F₁ seedling is different**, because the parents are mixed. The best F₁ seedling is multiplied by cuttings, and the variety is ready with no selfing. Example: **Kufri** potatoes and **Co** canes.

**Bud mutation (sport)** has given seedless fruits and red apples.

"""

MUTATION = r"""
### Mutation breeding

**Mutation (उत्परिवर्तन)** is a sudden heritable change. **Hugo de Vries (1901)** gave the word from evening primrose. **H. J. Muller (1927)** made mutations with **X-rays** in the fruit fly, and **L. J. Stadler (1928)** in barley and maize. **Auerbach** found the effect of chemicals (mustard gas).

*Nature of mutations:* rare (about one in a million for a gene), mostly **recessive**, mostly **harmful**, random, and able to happen again. Only about **0.1%** are useful.

| Mutagen | Kind | Point |
|---|---|---|
| **Gamma rays** (cobalt-60), X-rays | Ionising | **Most used**; go deep |
| **Fast neutrons** | Ionising, dense | Strong; chromosome breaks |
| **Ultraviolet** | Not ionising | Weak; only for **pollen**; joins thymine pairs |
| **EMS**, ethylene imine | Alkylating chemical | Most used chemical |
| **Sodium azide**, nitrous acid | Chemical | Point changes |
| 5-bromouracil | Base analogue | Takes the place of thymine |
| Acridine dyes | Slip between bases | Frame shift |

**Procedure in a seed crop**

1. Choose the **best variety**, which has one fault. Mutation mends; it does not build.
2. Find the dose. It is near **LD₅₀**, the dose that kills half the seedlings.
3. Treat dry seed. Soak first if a chemical is used, and wash well after.
4. **M₁:** grow the treated seed. Plants are **chimeras**, part changed and part normal. Only **dominant** changes show. Harvest each plant.
5. **M₂:** grow a **very large** population. **Recessive mutants show now**, so selection starts here.
6. **M₃ to M₅:** check that they breed true; preliminary trials.
7. **M₆ to M₉:** many-place trials and release.

*Merits:* mends one fault without disturbing the rest; the only easy way in **clonal crops** that make no seed. *Limits:* few useful changes, very large M₂, side effects that need back crossing.

| Indian mutant | Crop | Change |
|---|---|---|
| **Sharbati Sonora** | Wheat | Red grain of Sonora 64 turned **amber**; gamma rays |
| **NP 836** | Wheat | Awnless NP 799 became awned |
| **Jagannath** | Rice | Dwarf from tall T 141 |
| **Aruna** | Castor | 270 days cut to about 120 |
| **MCU 7** | Cotton | Early |
| **TG series** (BARC, Trombay) | Groundnut | Big seed |

"""

PLOIDY = r"""
### Ploidy breeding

| Word | Meaning | Formula |
|---|---|---|
| **Haploid** | Gamete number | n |
| **Euploid** | Whole sets | 2x, 3x, 4x |
| **Autopolyploid** | Same set repeated | AAAA |
| **Allopolyploid** | Sets of different species | AABB |
| **Aneuploid** | One or a few more or less | |
| *Nullisomic* | A pair missing | 2n − 2 |
| *Monosomic* | One missing | 2n − 1 |
| *Trisomic* | One extra | 2n + 1 |
| *Tetrasomic* | A pair extra | 2n + 2 |

**Colchicine** comes from the autumn crocus (*Colchicum autumnale*). **Blakeslee and Eigsti (1937)** showed its use. It **stops the spindle**. Chromosomes divide but the cell does not, so their number doubles. It is put on growing tips or seedlings at 0.01 to 0.5%.

| Autopolyploid | Use |
|---|---|
| **Seedless watermelon** | **3x**, from 4x female × 2x male (**Kihara**). Triploids cannot make normal gametes, so no seed. Diploid plants are grown beside it to give pollen |
| **Banana** | Natural 3x |
| **Sugar beet** | 3x is best for sugar |
| **Tea TV 29** | 3x, more leaf |
| **Pusa Giant Berseem** | **4x**; India's first; 20 to 30% more fodder |

*Why it helps leaf crops but not grain crops:* bigger cells give bigger leaves, but gametes are uneven, so **seed set is poor**. Success is best in crops with **few chromosomes**, **cross-pollinated**, and grown for **vegetative** parts.

| Allopolyploid | Parents |
|---|---|
| **Triticale** | Wheat × rye; the first **man-made cereal** |
| *Raphanobrassica* | Radish × cabbage; root of cabbage and leaf of radish, so a failure |
| Bread wheat, cotton, tobacco, mustard | Made by nature |

**Aneuploids** tell which chromosome carries a gene. E. R. Sears made the full set in wheat.

"""

ONE_AIMS = r"""
### One-liners: principles of breeding

- Dwarf gene of wheat: **Norin 10** (Japan). Dwarf gene of rice: **Dee-geo-woo-gen** (Taiwan).
- **Ideotype**: C. M. **Donald, 1968**.
- Selection can use only the variation **already there**.
- Genetic advance: **k × σ × h²**; k is **2.06** at 5%.
- A clone is **heterozygous but uniform**.
- Mutants are selected first in **M₂**; the dose is near **LD₅₀**.
- X-ray mutations: **Muller, 1927**.
- Colchicine stops the **spindle**.
- Seedless watermelon is **triploid**: 4x × 2x.
- First man-made cereal: **triticale**.

"""

PURELINE = r"""
### Pure-line theory

A **pure line (शुद्ध वंशक्रम)** is the progeny of **one self-fertilised homozygous plant**. **Wilhelm Johannsen (1903)**, a Dane, gave the theory from **French bean** (*Phaseolus vulgaris*), variety **Princess**.

**His experiment**

1. He bought market seed. It had big and small seeds.
2. He grew each seed alone. Big seeds gave big-seeded plants, and small seeds gave small. So the lot was a **mixture of 19 pure lines**.
3. Inside **one** line (line 13, mean 450 mg) he again picked big and small seeds, from 200 to 500 mg. All gave progeny of nearly the same mean, 458 to 475 mg.
4. In another line he selected for **six generations** in both directions. There was no change.

**What he concluded**

- Variation **between** pure lines is due to **genes**. Selection works.
- Variation **inside** a pure line is due to the **environment**. Selection is **useless**.

A pure line does not stay pure for ever. Seed mixing, chance crossing and mutation spoil it. This is why breeder seed is renewed.

### Pure-line selection

One best plant is picked from an old mixed variety, and its progeny becomes the new variety.

[[fig]]

| Year | Step |
|---|---|
| **1** | Pick 200 to 3,000 single plants from a landrace; thresh each apart |
| **2** | Grow each in its own row; throw out poor and mixed rows |
| **3** | Repeat; preliminary trial with a **check** (the best variety now grown) |
| **4 to 7** | Trials at many places |
| **8** | Farm trials; name, multiply and release |

*Merits:* gives the **best** line that the old variety holds; very even; easy to certify. *Limits:* narrow adaptation; it cannot go beyond what is in the mixture; one disease can take the whole field.

### Mass selection in self-pollinated crops

Many plants that **look alike** (200 to 2,000) are picked and their seed is **mixed**. No progeny is tested. The product is a mixture of similar pure lines.

{MASSFIG}| Point | Pure line | Mass selection |
|---|---|---|
| Start | One plant | Many plants |
| Progeny test | **Yes** | No |
| Plants picked must look alike? | No | **Yes** |
| Uniformity | **Highest** | Less |
| Adaptation | Narrow | **Wide**, stable |
| Yield | Best line of the old variety | A little below the best line |
| Time | 8 to 10 years | 6 to 8 years |
| Use | New varieties | Cleaning an old variety |

| Crop | Varieties by pure-line selection |
|---|---|
| **Wheat** | NP 4, NP 6, Pb 8A |
| **Rice** | Mtu 1, Co 9, Co 32 |
| **Moong** | T 1 |
| **Urd** | T 9 |

### One-liners: pure line

- Pure-line theory: **Johannsen, 1903**, French bean **Princess**.
- Selection within a pure line is **useless**; its variation is **environmental**.
- Pure line is the **most uniform** variety.
- Mass selection has **no progeny test** but wider **adaptation**.

"""

PEDIGREE = r"""
### Hybridisation: why we cross

Selection can only pick from what is there. **Crossing (संकरण)** brings genes of two parents together, and new mixes come out from F₂ onwards.

- **Combination breeding:** put together known good points, such as yield of one and rust resistance of the other.
- **Transgressive breeding:** get plants **better than both parents**. It happens when each parent has different plus genes. Choose parents that are good **and unrelated**.

| Cross | Parents |
|---|---|
| **Single** | A × B |
| **Three-way** | (A × B) × C |
| **Double** | (A × B) × (C × D) |
| **Convergent, complex** | Many parents |

### Pedigree method

Single plants are selected from **F₂** onwards, and the **record of parents** of every plant is kept. It is the most used method in **self-pollinated** crops.

[[fig]]

| Generation | Plants grown | Work |
|---|---|---|
| **F₁** | 15 to 30, spaced wide | Remove false plants; harvest |
| **F₂** | **2,000 to 10,000** | Largest variation. Pick 100 to 500 for height, earliness, disease |
| **F₃** | Each plant a row of 20 to 30 | Best plants in best rows |
| **F₄, F₅** | Rows | Choose best **families**, then best plants |
| **F₆** | Rows | Rows look even; harvest in bulk |
| **F₇** | Plots | Preliminary yield trial, quality tests |
| **F₈ to F₁₀** | Plots | Trials in many places with checks |
| **F₁₁, F₁₂** | | Seed increase and **release** (about 12 to 14 years) |

**Why yield is not judged in F₂.** Yield has low heritability, one plant is a poor sample, and half of the genes are still mixed. Height and disease are clear at once.

**Reading a pedigree number.** In **IR 2153-26-3-5**, IR is the place, 2153 the cross, 26 the F₂ plant, 3 the F₃ plant and 5 the F₄ plant.

| Gene pairs | Kinds of F₂ genotypes (3ⁿ) | Phenotypes (2ⁿ) | Smallest full F₂ (4ⁿ) |
|---|---|---|---|
| 1 | 3 | 2 | 4 |
| 2 | 9 | 4 | 16 |
| 3 | 27 | 8 | 64 |
| 5 | 243 | 32 | **1,024** |

| Good | Weak |
|---|---|
| Family history is known | Much record work |
| Weak families go early | Few crosses can be handled |
| Uses the breeder's skill | Success depends on that skill |
| Faster than bulk | Nature has no chance to select |

- *Varieties:* wheat **NP 52, C 591, HD 2329, WL 711**; rice **Jaya (TN 1 × T 141), Padma**.
- **Shuttle breeding:** grow alternate generations at two places to save a year and get two tests. **Borlaug** did this in Mexico, and it also made his wheats **photo-insensitive**.

### Bulk method

F₂ to about F₆ are sown and harvested **all together**, without choosing. **Nilsson-Ehle (1908)** used it first. When plants have become pure, single plants are picked and tested.

- Weak types die out by **natural selection**, if winters, drought or disease are allowed to act. Kept for 20 to 30 years, this is **evolutionary breeding (Suneson)**.
- *Merits:* simple, cheap, many crosses at once. *Limits:* slow, and nature may keep tall, small-seeded types that the farmer does not want.
- **Mass-pedigree method (Harrington):** grow in bulk until a disease year comes, then select plants.

### Single seed descent (SSD)

**One seed from each F₂ plant** goes forward to F₃, one from each F₃ to F₄, and so on to F₆. Selection starts only then. The idea is of **Goulden (1939)**; **Brim (1966)** made it popular in soybean.

- Every F₂ plant is still represented at the end, and nothing is lost by chance of vigour.
- Little space is needed, so **2 to 3 generations a year** can be grown in a glasshouse. This makes it the **fastest** without tissue culture.

| Point | Pedigree | Bulk | SSD |
|---|---|---|---|
| Selection starts | **F₂** | F₆ to F₈ | F₅ or F₆ |
| Records | **Full** | None | None |
| Natural selection | No | **Yes** | No |
| Land and labour | High | Low | **Least** |
| Seed taken | Best plants | All | **One per plant** |
| Time | 12 to 14 years | Over 15 years | **Shortest** |

"""

BACKCROSS = r"""
### Back cross method

A good variety has **one fault**, such as rust. We want to mend it and change nothing else. The F₁ is crossed again and again to the good variety. **Harlan and Pope (1922)** brought the method into plant breeding.

- **Recurrent parent (A):** the good variety, used every time.
- **Donor parent (B):** gives the one gene, used once.

$$\text{Share of A after } n \text{ back crosses} = 1 - \left(\frac{1}{2}\right)^{n+1}$$

| Back cross | Share of A |
|---|---|
| F₁ | 50% |
| **BC₁** | **75%** |
| BC₂ | 87.5% |
| BC₃ | 93.75% |
| BC₅ | 98.4% |
| **BC₆** | **99.2%** |

**If the gene is dominant (R)**

1. Cross A (rr) × B (RR). The F₁ is Rr.
2. Cross F₁ to A. Progeny are half Rr (resistant) and half rr. Infect them, and keep the resistant ones.
3. Cross these to A again. Repeat for **6 to 7** back crosses.
4. **Self** once. Pick plants that breed true for **RR**.
5. Short trial and release.

**If the gene is recessive (r)**

The gene is hidden in each back-cross plant (Rr), so resistance cannot be seen. After each back cross, **self once** to bring out rr plants, and use those for the next. This takes about **twice the time**. Marker-assisted selection removes this trouble, because the hidden gene can be seen in the DNA.

*Needs:* a very good recurrent parent, a donor with a strong gene, and **high heritability** of the trait.

*Merits:* result is known beforehand; few plants (20 to 100) and few trials; can be done in any season; takes genes from wild kin. *Limits:* the new variety is no better than the old one in other points; bad genes tied closely to the wanted one may come along (**linkage drag**).

| Compare | **Pedigree** | **Back cross** |
|---|---|---|
| Aim | **New mix** of two parents | **Repair one fault** |
| F₁ is | Selfed | Crossed to the recurrent parent |
| New variety | Unlike both parents | Like the old variety |
| F₂ size | Thousands | Small |
| Trials | Many | Few |

*Also used for:* moving **male-sterile cytoplasm**, and making **isogenic lines**, which differ in one gene only.

### Multiline variety

A **multiline** is a mixture of pure lines that look the same but carry **different resistance genes**. Each line is made by a separate back-cross programme on the same variety. **Jensen (1952)** proposed it in **oat**; **Borlaug (1954)** used it for wheat rust.

*How it guards:* a new race can attack only one line in eight. The spores that fall on the other lines are wasted, so disease moves slowly.

*Indian examples:* on **Kalyan Sona**: **KSML 3** (8 lines), **MLKS 11** (8 lines), **KML 7406** (9 lines). *Limit:* lines must be changed as races change.

"""

ONE_PED = r"""
### One-liners: pedigree and other methods

- Single plant selection begins in **F₂**, the largest population.
- Complete F₂ for n genes needs **4ⁿ** plants.
- SSD advances **one seed** from each plant: **Goulden, Brim**.
- Bulk method: **Nilsson-Ehle**; natural selection acts.
- One simple gene into a good variety: **back cross**.
- After six back crosses: about **99%** of the recurrent parent.
- A **recessive** gene needs a selfing after each back cross.
- Multiline guards against **rust**; KSML 3 is on **Kalyan Sona**.

"""

SELECTION = r"""
### Improving a cross-pollinated crop

In maize or bajra every plant is a different hybrid. If we select one plant and self it, vigour falls. So the breeder improves the **whole population** by raising the share of **good genes**, keeping many plants to avoid inbreeding.

### Mass selection

Good plants are picked by their **looks (phenotype)**, their seed is mixed and sown again. It is the **oldest** method.

- It works for traits with **high heritability**: height, earliness, grain colour, oil.
- It fails for yield. Three faults explain why:

| Fault | Cure |
|---|---|
| The male parent is **not known** | **Detassel** poor plants, or mix pollen of selected plants (**panmixis**) |
| A plant may be good only because of **better soil** | **Grid (stratified) selection**, Gardner, 1961 |
| No progeny test | **Ear-to-row** |

**Grid selection.** The field is cut into small plots of 40 to 50 plants, and an **equal number** of best plants is taken from each. A plant is compared only with neighbours on the same soil.

[[fig]]

### Ear-to-row selection

**C. G. Hopkins** began it in 1896 at Illinois, for **oil and protein** in maize.

1. Pick 50 to 100 good plants and harvest each ear apart.
2. Sow one row from each ear. Keep part of the seed.
3. Find the best rows. Pick the best plants in them and repeat.

It is a **half-sib** test: the mother is known, the father is not. In the **remnant seed** form, the saved seed of the best ears is sown, so poor rows do not give pollen. **Lonnquist (1964)** made the **modified ear-to-row** method, with rows tested at many places.

### Recurrent selection

**Recurrent selection (आवर्ती वरण)** means: select, **intercross the selected ones**, and select again, cycle after cycle. Pedigree breeding fixes genes quickly and stops. Recurrent selection keeps mixing, so good genes from many plants gather. **Hayes and Garber (1919)** and **East and Jones (1920)** gave the idea. **Hull (1945)** named it.

**Simple recurrent selection, step by step**

1. **Year 1:** pick good plants and **self** them.
2. **Year 2:** sow the selfed seed in rows and **cross all rows** with each other.
3. Mix equal seed of all crosses. This is the new population.
4. Repeat.

[[fig]]

**When a tester is used,** each selected plant is selfed and also crossed to a **tester**. The crosses are tried in plots, and the selfed seed of the best ones is intercrossed.

| Type | Tester | Improves | By |
|---|---|---|---|
| **Simple** | None | Traits of high heritability | |
| **For GCA** | **Broad base** (open-pollinated variety) | **Additive** effects | **Jenkins, 1940** |
| **For SCA** | **Narrow base** (inbred) | **Dominance, overdominance** | **Hull, 1945** |
| **Reciprocal (RRS)** | Two populations, each tests the other | **Both GCA and SCA** | **Comstock, Robinson and Harvey, 1949** |

[[fig]]

**Memory aid:** **G**CA with a **G**eneral (broad) tester. **S**CA with a **S**ingle inbred.

"""

SYNTHETIC = r"""
### Synthetic and composite varieties

Hybrid seed must be bought each year. For small farmers and for fodder crops, a variety that can be **re-sown** is better.

| Point | Synthetic | Composite |
|---|---|---|
| Made from | Usually 4 to 6 **inbreds or clones** | Good lines, varieties, F₂s of any kind |
| Tested for **GCA**? | **Yes** | **No** |
| Made by | Crossing in **all combinations** | Mixing seed and open pollination |
| Yield foretold? | Yes | No |
| Can be made again exactly? | Yes | No |
| Kept by | Open pollination in isolation | Same |
| Seed bought again after | 3 to 4 years | 3 to 4 years |

- *Compared with a hybrid:* cheaper seed, wider adaptation, a little lower yield, since only **GCA** is used.
- **Hayes and Garber (1919)** gave the idea of synthetics. They are common in lucerne, grasses and maize.
- **Maize composites of India (1967):** **Vijay, Kisan, Amber, Jawahar, Sona, Vikram**. Bajra: WC-C75 (composite), ICMS 7703 (synthetic).

**Yield falls after the first year**, because relatives begin to mate. **Wright's formula** gives the fall:

$$Syn_2 = Syn_1 - \frac{Syn_1 - Syn_0}{n}$$

**Worked example (synthetic):** Parents (Syn₀) give 30 q, Syn₁ gives 60 q, and n is 5 lines. Syn₂ = 60 − 30/5 = **54 q**. With only 2 lines it would fall to 45 q, so at least 4 to 6 lines are used.

"""

ONE_SEL = r"""
### One-liners: selection in cross-pollinated crops

- Oldest breeding method: **mass selection**.
- Grid selection: **Gardner**. Ear-to-row: **Hopkins**.
- RRS improves **both** GCA and SCA: **Comstock, Robinson and Harvey**.
- Broad tester measures **GCA**; inbred tester **SCA**.
- Synthetic: lines **tested** for GCA. Composite: **not tested**.
- Vijay and Kisan are maize **composites**.

"""

COMBINING = r"""
### Combining ability

A high-yielding inbred does not always give a good hybrid. A line must be judged by its **crosses**. **Combining ability (संयोजन क्षमता)** is the power of a line to pass good performance to its crosses. **Sprague and Tatum (1942)** gave the terms from maize.

| Point | GCA | SCA |
|---|---|---|
| Full form | **General** combining ability | **Specific** combining ability |
| Meaning | **Average** of a line in all its crosses | How far one cross **differs** from what its parents promise |
| Belongs to | A **line** | A **cross** |
| Gene action | **Additive** | **Dominance and epistasis** |
| Can it be fixed? | **Yes** | No |
| Test | **Top cross**, polycross | **Single cross**, diallel |
| Use | Choose parents; make synthetics | Choose hybrids |

*A simple picture:* GCA is a cricketer's average over the season. SCA is the extra run-making when two batsmen understand each other.

$$X_{ij} = \mu + g_i + g_j + s_{ij}$$

**Worked example (GCA and SCA):** Mean of all crosses is **40 q/ha**.

| Line | Mean of its crosses | GCA effect |
|---|---|---|
| **A** | 42 | **+2** |
| **B** | 41 | **+1** |
| **C** | 37 | **−3** |

- Expected yield of A × B is 40 + 2 + 1 = **43**. The real yield is **47**. So SCA is 47 − 43 = **+4**.

| Finding | Means | Next step |
|---|---|---|
| **High GCA in both parents** | Additive genes | Pedigree selection, synthetic variety |
| **High SCA in one cross** | Dominance, epistasis | **Release as a hybrid** |
| **High × low GCA with high SCA** | Mixed | Good chance of transgressive plants |

$$\frac{V_{GCA}}{V_{SCA}} > 1 \Rightarrow \text{additive action leads, so select}$$

### Tests and mating designs

**Top cross** (Davis, 1927; Jenkins and Brunson, 1932): all inbreds are crossed to **one open-pollinated variety**. It removes poor lines cheaply. *Example of need:* 100 inbreds would make 4,950 single crosses, but only 100 top crosses.

**Diallel:** all crosses among n parents. **Griffing (1956)** gave four methods.

| Method | Has | Number of entries | For 6 parents |
|---|---|---|---|
| **1** | Parents, F₁, reciprocals | **n²** | 36 |
| **2** | Parents, F₁ | **n(n + 1)/2** | **21** |
| **3** | F₁, reciprocals | n(n − 1) | 30 |
| **4** | F₁ only | **n(n − 1)/2** | **15** |

- **Model I:** fixed parents. **Model II:** parents are a random sample.
- **Hayman and Jinks (1954)** gave the **Vr–Wr graph**, which shows the degree of dominance.

**Line × tester (Kempthorne, 1957):** many females with a few males. 10 lines × 3 testers = **30 crosses**.

| Other design | By | Use |
|---|---|---|
| **Poly cross** | Tysdal, 1942 | Random crossing in isolation; GCA in **grasses, lucerne** |
| **North Carolina I, II, III** | **Comstock and Robinson, 1948, 1952** | Additive and dominance variance |
| **Triple test cross** | Kearsey and Jinks, 1968 | Finds epistasis |
| **Partial diallel** | Kempthorne and Curnow, 1961 | Many parents |

| Number of crosses among n lines | Formula | For n = 10 |
|---|---|---|
| **Single crosses** | n(n − 1)/2 | **45** |
| Single crosses with reciprocals | n(n − 1) | 90 |
| **Three-way crosses** | n(n − 1)(n − 2)/2 | 360 |
| **Double crosses** | n(n − 1)(n − 2)(n − 3)/8 | **630** |

### Use in maize breeding

1. Make inbreds by selfing 5 to 7 times.
2. **Top cross** to drop lines with poor GCA.
3. **Single crosses** among the best to find SCA.
4. Foretell the best double cross, try it, and produce its seed.

**Foretelling a double cross (Jenkins).** The yield of (A × B) × (C × D) is the mean of the **four single crosses that are not its parents**: A × C, A × D, B × C and B × D.

**Worked example (double cross):** A × C 60, A × D 64, B × C 58, B × D 66. Expected yield is 248 ÷ 4 = **62 q/ha**.

### One-liners: combining ability

- GCA and SCA: **Sprague and Tatum, 1942**.
- GCA shows **additive** action; SCA shows **non-additive** action.
- Ten inbreds give **45** single crosses.
- Diallel with parents and F₁ has **n(n + 1)/2** entries.
- Line × tester: **Kempthorne, 1957**.
- Broad-base tester measures **GCA**.
- Yield of a double cross comes from the **four non-parental** single crosses.

"""

INBREEDING = r"""
### Inbreeding depression

**Inbreeding (अंतःप्रजनन)** is mating between relatives; **selfing** is its strongest form. When a cross-pollinated crop is selfed, plants become weak, short and poor in seed. This loss is **inbreeding depression**.

**Why it happens.** Harmful **recessive** genes hide behind good dominant genes. Selfing brings them together (aa), and they show: white seedlings, dwarfs, sterile plants.

| Depression | Crops |
|---|---|
| **High** | **Lucerne, carrot** |
| **Moderate** | **Maize**, sorghum, bajra |
| **Low** | Cucurbits, onion, sunflower |
| **None** | Rice, wheat and other selfers |

Yield of maize falls fast for some generations and then stays steady. This low, steady, uniform line is an **inbred**. **Charles Darwin (1876)** saw the loss first; **East (1908)** and **Shull (1909)** explained it.

"""

HETEROSIS = r"""
### Heterosis

**Heterosis (संकर ओज)** is the superiority of the F₁ over its parents. **G. H. Shull** gave the word in **1914**. It is the other side of inbreeding depression: what selfing takes away, crossing gives back.

$$\text{Mid-parent heterosis} = \frac{F_1 - MP}{MP} \times 100$$

$$\text{Heterobeltiosis} = \frac{F_1 - BP}{BP} \times 100 \qquad \text{Standard heterosis} = \frac{F_1 - \text{check}}{\text{check}} \times 100$$

MP is the mean of the parents, BP the better parent, and the check is the best variety now grown.

**Worked example (heterosis):** Parents give 40 and 50 q, F₁ gives 63 q, check gives 56 q.

- Mid-parent: MP is 45, so (63 − 45) ÷ 45 = **40%**.
- Heterobeltiosis: (63 − 50) ÷ 50 = **26%**.
- Standard: (63 − 56) ÷ 56 = **12.5%**.

The word heterobeltiosis is by **Fonseca and Patterson (1968)**.

**Key fact:** Only **standard (economic) heterosis** matters to a farmer. A hybrid that beats its weak parents but not the best variety is of no use.

- *Negative* heterosis is wanted for days to ripen and plant height.
- **Luxuriance** is big growth with poor seed, as in wide crosses. It helps fodder, not grain.

**Why F₂ seed should not be sown.** Half of the heterosis is lost in F₂.

**Worked example (F₂ loss):** With MP 45 and F₁ 63, the F₂ gives about 63 − (63 − 45)/2 = **54 q**. The field is also uneven.

### Why heterosis happens

**1. Dominance theory (Davenport 1908; Bruce 1910; Keeble and Pellew 1910).** Each parent has some good dominant genes and some bad recessives. In the F₁ the good genes of one **cover** the bad genes of the other: AAbb × aaBB gives AaBb, with A and B both working.

[[fig]]

*Objections:* then an inbred with all good genes (AABB) should be as good as the hybrid, but none is found; and F₂ should be lopsided, but it is even. *Answer by **Jones (1917)**:* so many genes are involved, and good and bad ones are **linked** on the same chromosome (**repulsion phase**), that a perfect inbred is almost never found.

**2. Overdominance theory (Shull and East, 1908).** The mixed state **Aa is itself better** than AA and aa, because two different alleles make two different products. **Hull (1945)** gave the word overdominance. *Example:* people with one sickle-cell gene resist malaria.

[[fig]]

**3. Epistasis:** good interaction between different genes.

| Point | Dominance | Overdominance |
|---|---|---|
| Best genotype | AA equal to Aa | **Aa** |
| Can heterosis be fixed in a pure line? | In theory **yes** | **No** |
| Accepted? | **Most evidence** supports it | A few genes only |

"""

STERILITY = r"""
### Male sterility: hybrids without hand work

In cotton or tomato one hand cross gives a fruit with **many** seeds, so hand work pays. In bajra or rice one floret gives **one** seed, so hand work is impossible. **Male sterility (नर बंध्यता)** solves this: the plant has no live pollen, but its eggs are good.

| Type | Genes in | How sterile seed is kept | Use |
|---|---|---|---|
| **Genetic (GMS)** | Nucleus, *ms ms* | *ms ms* × *Ms ms* gives **half** sterile; fertile plants are pulled out at flowering | **Pigeon pea, castor**, safflower |
| **Cytoplasmic (CMS)** | Mitochondria (S) | × normal line; **all** offspring sterile | Where seed is not the crop: **onion bulb, flowers** |
| **Cytoplasmic-genetic (CGMS)** | Both | **A × B** | **Bajra, sorghum, rice, maize, sunflower** |
| **Environment-sensitive (TGMS, PGMS)** | Nucleus | Selfed where it is **cool** or days are short, and fertile | **Two-line** rice hybrids |
| **Barnase-barstar** | Added gene | Herbicide kills fertile plants | Mustard, *B. napus* |

**The three-line system (CGMS)**

| Line | Cytoplasm and gene | Pollen | Work |
|---|---|---|---|
| **A** | S, *rf rf* | Sterile | Female of the hybrid |
| **B** | N, *rf rf* | Fertile | **Maintainer**: same as A in everything else |
| **R** | *Rf Rf* | Fertile | **Restorer**: male of the hybrid |

- **A × B = A.** Cytoplasm comes only from the mother, so seed of A is again sterile.
- **A × R = hybrid.** The *Rf* gene restores pollen, so the farmer's crop sets grain.

| CMS source | Crop |
|---|---|
| **WA (wild abortive)** | Rice |
| **Texas (T)** | Maize; struck by leaf blight in **1970** |
| **Tift 23A** | **Bajra** |
| **Milo (A₁)** | **Sorghum** (Kafir nucleus) |
| **PET-1** | Sunflower |
| *G. harknessii* | Cotton |

*Troubles:* good restorers are hard to find; heat may bring back pollen; one cytoplasm everywhere is a danger.

### Kinds of hybrids and their seed

| Hybrid | Cross | Uniform? | Seed cost |
|---|---|---|---|
| **Single** | A × B | **Most**; highest yield | High, as the mother is a weak inbred |
| **Three-way** | (A × B) × C | Middle | Middle |
| **Double** | (A × B) × (C × D) | Less | **Low**, as the mother is a strong F₁ |
| **Top cross** | Inbred × open-pollinated variety | Less | Low |
| **Double top cross** | (A × B) × open-pollinated variety, as **Ganga Safed 2** | Less | Low |

[[fig]]

| Way to make seed | Crop |
|---|---|
| **Hand emasculation** | Cotton, tomato, brinjal, okra |
| **Detasselling** | Maize |
| **GMS** | Pigeon pea, castor |
| **CGMS** | Bajra, sorghum, rice, sunflower |
| **Self-incompatibility** | Cabbage, cauliflower |
| **Female (gynoecious) line** | Cucumber |

| First hybrid of India | Crop and fact |
|---|---|
| **Ganga 1, Deccan** (1961) | Maize |
| **CSH 1** (1964) | Sorghum |
| **HB 1** (1965) | Pearl millet |
| **H 4** (1970) | Cotton, first in the world; **Varalaxmi** (1972) is *hirsutum* × *barbadense* |
| **ICPH 8** (1991) | Pigeon pea, GMS |
| **APHR 1, APHR 2, CORH 1** (1994) | Rice |
| **Pusa RH 10** (2001) | First **superfine aromatic** rice hybrid |

"""

ONE_HET = r"""
### One-liners: heterosis

- Word heterosis: **Shull, 1914**.
- F₁ over the better parent: **heterobeltiosis**. Over the check: **standard heterosis**.
- Dominance theory: **Davenport**. Overdominance: **Shull and East**.
- Highest inbreeding depression: **lucerne, carrot**.
- F₂ loses **half** of the heterosis.
- A × B keeps **A**; A × R gives the **hybrid**.
- CMS genes lie in the **mitochondria**.
- CMS of bajra: **Tift 23A**; sorghum: **Milo**; rice: **WA**.
- Pigeon pea ICPH 8 used **genetic** male sterility.
- Double cross: **D. F. Jones, 1918**.

"""

RESISTANCE = r"""
### Why breed for resistance

A resistant variety is the cheapest plant protection. It costs the farmer nothing extra, works in every field on the same day, and harms no bee or fish. Its weak point is that pests **change**.

**Biffen (1905)** first showed that disease resistance follows Mendel's laws, in **wheat yellow rust**.

| Reaction | Meaning |
|---|---|
| **Immunity** | No attack at all |
| **Resistance** | Germ enters but grows slowly |
| **Tolerance** | Attack is full, but yield loss is small |
| **Escape** | Early crop is gone before the disease comes; not true resistance |
| **Susceptibility** | Full attack and loss |

### Resistance to disease

**How a plant defends itself**

- **Mechanical:** closed flowers of some wheats keep out **loose smut**; thick cuticle.
- **Hypersensitivity:** cells round the germ **die at once** and starve it. **Phytoalexins**, plant-made poisons, help. This is best against rusts and viruses, which need living cells.
- **Chemical:** toxic matter, or lack of food the germ needs.

**Vertical and horizontal resistance (Van der Plank, 1963)**

| Point | Vertical | Horizontal |
|---|---|---|
| Other name | **Race-specific, oligogenic** | **Race-non-specific, polygenic, field** resistance |
| Genes | One or a few, large effect | Many, small effect |
| Effect | Full, easily seen | Partial; **slows the spread** |
| Life | **Breaks down** when a new race comes | **Lasting** |
| Breeding | Pedigree, **back cross** | **Recurrent selection** |
| Good for | Annual crops | Perennial crops too |

- **Boom and bust:** a new resistant variety spreads widely, a new race appears, and the variety falls.
- **Vertifolia effect:** while breeding for vertical genes, horizontal resistance is lost unseen.

**Gene-for-gene idea.** **H. H. Flor** worked on **flax rust** (1942, 1956). For each resistance gene in the host there is a matching gene in the germ.

| | Germ has avirulence gene (Avr) | Germ has virulence (avr) |
|---|---|---|
| **Host has R** | **Resistant** | Susceptible |
| **Host has r** | Susceptible | Susceptible |

If a host has R₁R₂R₃R₄, the germ must have all four virulence genes to win. This is why **gene pyramiding** (several genes in one variety) lasts longer. **Improved Pusa Basmati 1** has *xa13* and *Xa21*.

[[fig]]

**Testing for resistance**

| Disease spreads by | Test |
|---|---|
| **Soil** (wilt, root rot) | **Sick plot**: diseased plants are ploughed in every year |
| **Air** (rust, blight) | **Infector rows** of a weak variety sown 15 days earlier; spore spray |
| **Seed** (smut, bunt) | Seed soaked in spores under vacuum |
| **Insects** (viruses) | **Leaf stapling**: a diseased leaf with mites or insects is stapled to the test plant, as in sterility mosaic of pigeon pea |

"""

INSECTRES = r"""
### Resistance to insects

**R. H. Painter (1951)** gave three ways:

| Mechanism | Meaning | Example |
|---|---|---|
| **Non-preference (antixenosis)** | Insect does not like to land, feed or lay eggs | **Hairy** cotton leaf and jassid; red cotton and bollworm |
| **Antibiosis** | Plant **harms** the insect: slow growth, few eggs, death | **DIMBOA** in maize and borer; **gossypol** in cotton; silica in sorghum against shoot fly |
| **Tolerance** | Plant is eaten but recovers | Many tillers |

*Escape* is added by some books: early sorghum misses shoot fly, and early cotton misses pink bollworm.

**Exam trap:** In antixenosis the insect **avoids** the plant. In antibiosis the insect **eats and suffers**. In tolerance the insect is **not affected**.

[[fig]]

| Resistant source or variety | Against |
|---|---|
| **TKM 6** rice | Stem borer; parent of IR 20 |
| *Oryza officinalis* | Brown plant hopper |
| *Oryza nivara* | **Grassy stunt virus** of rice |
| *Xa21* from *Oryza longistaminata* | Bacterial blight of rice |
| *Sr2, Sr31, Lr24* | Wheat rusts |
| **Pusa Sawani** okra (when released) | Yellow vein mosaic virus |
| *Gossypium anomalum* | Jassid of cotton |
| **Bt cotton** | Bollworms |

- **Methods used:** introduction, selection from landraces, pedigree, **back cross** for major genes, mutation, wide crosses, gene transfer.

### Resistance to drought, salt and cold

| Way to face drought | Meaning | Example |
|---|---|---|
| **Escape** | Ripens before water ends | Early bajra, moong |
| **Avoidance** | Keeps water inside: deep roots, wax, rolled leaves, closed stomata | Sorghum |
| **Tolerance** | Lives with little water; **proline** builds up | Some millets |

- **Salt:** Pokkali, Dasal and SR 26 B rice; CSR varieties from CSSRI, Karnal. Seedlings are tested in salty water.
- **Flood:** gene *Sub1* from rice FR 13A.
- **Cold:** japonica rice.
- *Why this breeding is slow:* the traits are controlled by many genes, stress differs each year, and high yield and hardiness often do not go together. **Select under stress and also under good conditions.**

### Breeding for quality

| Crop | Target |
|---|---|
| **Rice** | Long slender grain, **amylose 20 to 25%** (soft, not sticky), aroma, whole grains after milling |
| **Wheat** | Protein and gluten strength for bread |
| **Maize** | *opaque-2* for **lysine and tryptophan** |
| **Mustard** | **Double low (00):** erucic acid below 2%, low glucosinolate |
| **Cotton** | Long, fine, strong fibre |
| **Pulses** | More protein and **methionine** |

### One-liners: resistance

- Vertical and horizontal resistance: **Van der Plank, 1963**.
- Gene-for-gene hypothesis: **Flor**, flax rust.
- Antixenosis, antibiosis and tolerance: **Painter, 1951**.
- Lasting resistance is **horizontal**.
- Wilt is tested in a **sick plot**.
- *Xa21* guards rice against **bacterial blight**.
- DIMBOA in maize: **antibiosis** against stem borer.
- Drought sign in leaves: **proline**.

"""

WIDE = r"""
### Wide (distant) hybridisation

**Wide hybridisation (दूरस्थ संकरण)** is crossing between plants that do not normally cross. **Interspecific:** two species of one genus. **Intergeneric:** two genera.

**Why do it?** The crop has no gene for some disease, but a wild cousin has. Or a new crop is wanted.

### Barriers and how to cross them

| Stage | Barrier | Cure |
|---|---|---|
| **Before fertilisation** | Pollen does not sprout, or the tube is too short | Use the short-styled plant as female; cut the style; **bud pollination**; GA₃; mixed pollen |
| **After fertilisation** | **Endosperm fails, so the embryo starves** | **Embryo rescue**: grow the young embryo on a medium |
| **In the F₁** | Plant is weak or **sterile**, as chromosomes have no partners | **Double the chromosomes with colchicine** |
| **In later generations** | F₂ breaks down | Back cross to the crop |
| **Different ploidy** | No seed | Bring both to one level |
| **Too distant** | No cross at all | **Bridge** species; protoplast fusion; gene transfer |

[[fig]]

**Why the F₁ is sterile and doubling cures it.** Radish has 9 chromosomes in a gamete and cabbage has 9. In the F₁ these 18 do not match, so they cannot pair, and gametes are uneven. After doubling, every chromosome has an exact partner. Pairing is normal and seed is set.

**Bridge cross.** Species C does not cross with crop A, but both cross with B. So C is first crossed with B, and the product with A. In tobacco, mosaic resistance was moved with a man-made bridge, *Nicotiana digluta*.

### What it has given

| Result | Parents |
|---|---|
| **Triticale** | **Wheat × rye** (fertile form: **Rimpau, 1890**) |
| *Raphanobrassica* | Radish × cabbage (**Karpechenko, 1928**) |
| **Nobilised sugarcane** | *Saccharum officinarum* × *S. spontaneum* |
| **Hybrid cotton Varalaxmi** | *G. hirsutum* × *G. barbadense* |
| **Pusa Giant Napier** | Pearl millet × **Napier grass** |
| **NERICA rice** | *Oryza sativa* × *O. glaberrima* |
| **Parbhani Kranti** okra | *A. esculentus* × *A. manihot* |
| Co 31 rice | GEB 24 × *O. perennis* |

**Nobilisation of sugarcane.** The noble cane *S. officinarum* is thick and sweet but weak in north India. Wild kans, *S. spontaneum*, is thin but hardy. **Barber and Venkatraman** at **Coimbatore** crossed them and back crossed to the noble cane, so sweetness came back and hardiness stayed. The first hybrid was **Co 205** (Vellai × *S. spontaneum*), given out in **1918**.

### Lines with foreign chromosomes

| Line | Meaning |
|---|---|
| **Alien addition** | One **extra** foreign pair |
| **Alien substitution** | One foreign pair **in place of** its own |
| **Translocation** | Only a **piece** of a foreign chromosome; the most useful |

- Wheat **1B/1R** lines carry a **rye** arm with *Sr31, Lr26, Yr9*. *Limit:* unwanted genes come along (**linkage drag**).

### One-liners: wide crosses

- First wide cross: **Fairchild, 1717**, in *Dianthus*.
- Embryos of distant crosses are saved by **embryo culture**.
- Fertility of the F₁ is restored by **colchicine**.
- Triticale and *Raphanobrassica* are **intergeneric**.
- Napier × bajra hybrid is a **triploid** and is planted by cuttings.
- First sugarcane hybrid of India: **Co 205**.
- Rust genes of the 1B/1R wheats come from **rye**.

"""

CEREALS = r"""
### Breeding of cereals and millets

The methods above are the same for all crops. What differs is the **flower**, the **wild cousins** and the **chief enemy** of each crop. These decide what a breeder can do.

**Rice (धान), 2n = 24, AA.** Two species are grown: *Oryza sativa* of Asia and *O. glaberrima* of West Africa.

| Type | Plant | Cooked rice |
|---|---|---|
| **Indica** | Tall, lodges, long grain, short-day | Dry, flaky; more amylose |
| **Japonica** | Short, stiff, round grain, answers to nitrogen | Sticky; less amylose |
| **Javanica** | Tall, stiff, few tillers, bold grain | Middle |

- *Old problem:* tall indica fell down when fertiliser was given. The first try was **indica × japonica** crosses at Cuttack in the 1950s. Many F₁s were sterile, but **ADT 27** and **Mahsuri** came from it.
- *Answer:* the dwarf gene *sd1* of **Dee-geo-woo-gen**. **TN 1** from Taiwan, **IR 8** (1966) from the Philippines, and then India's own **Jaya** (TN 1 × T 141) and **Padma** changed rice farming.
- *Aims now:* resistance to **blast, bacterial blight, BPH and gall midge**; fine grain; flood and salt tolerance; hybrids on **WA** cytoplasm.
- **Improved Pusa Basmati 1** carries blight genes *xa13* and *Xa21*, put in with markers. **Swarna-Sub1** (2009) lives under water for about two weeks.

**Wheat (गेहूँ), x = 7.** Three levels of chromosomes are found.

| Level | Genome | Species |
|---|---|---|
| **Diploid, 14** | AA | *T. monococcum* (einkorn) |
| **Tetraploid, 28** | AABB | *T. dicoccum* (emmer, *khapli*), *T. durum* (macaroni) |
| **Hexaploid, 42** | AABBDD | *T. aestivum* (bread), *T. compactum* (club), *T. spelta*, *T. sphaerococcum* (Indian dwarf) |

- *Before 1963:* pure lines **NP 4, NP 6, NP 12** and crosses such as **NP 809** and **C 591**. Fine grain, but tall.
- *1963:* on the call of **M. S. Swaminathan**, **Borlaug** visited India. **Sonora 63, Sonora 64, Lerma Rojo 64A** and **Mayo 64** came from Mexico. They were **red**-grained. Selection from Mexican crosses gave amber-grained **Kalyan Sona** and **Sonalika**. **Sharbati Sonora** was made with gamma rays.
- *Aims now:* **rusts** (race changes keep the breeder running), late-sown heat, *chapati* and bread quality. Hard wheat with much **gluten** suits bread; soft wheat suits biscuits; **durum** suits pasta (*suji*).

**Maize (मक्का), 2n = 20.** Its tassel and cob stand apart, so it is the easiest crop in which to make hybrids. It came from **teosinte**.

- *Methods:* mass selection till 1945, then **double cross** hybrids (1961: Ganga 1, Ganga 101, Ranjit, Deccan), **composites** (1967), and now **single cross** hybrids. India detassels the female instead of using male sterility.
- A cross of an Indian line with a foreign line gives more heterosis than Indian × Indian, because the parents are more different.
- *Quality:* the main protein, **zein**, is poor in **lysine and tryptophan**. *opaque-2* doubles both, but gives soft, chalky grain. With **modifier genes** the grain became hard again: this is **quality protein maize (QPM)**. S. K. Vasal and Evangelina Villegas got the World Food Prize (2000) for it.
- *Special types:* **sweet corn** (*sugary, shrunken*), **popcorn**, **baby corn** (cob picked 1 to 3 days after silk), **waxy** corn (all amylopectin).

**Sorghum (ज्वार), 2n = 20.** Harlan and de Wet (1972) made **five basic races** by the glume and grain: **bicolor, guinea, caudatum, kafir, durra**.

- *Conversion programme:* tall, late, short-day tropical types were back crossed to dwarf, early, day-neutral ones. This opened the world collection to breeders.
- *Pests:* **shoot fly**, stem borer, midge. Resistance comes from leaf hairs (non-preference), silica (antibiosis) and side tillers (recovery).
- *Quality:* low **HCN** in fodder; tan plants free of grain mould; **sweet sorghum** with about 18% sugar in juice for ethanol.
- Hybrids: **CSH 1** (1964), **CSH 5** (2077A × CS 3541), CSH 9.

**Pearl millet (बाजरा), 2n = 14.** It is **protogynous**, so hybrids were first made just by growing two lines side by side.

- **Tift 23A**, made by **Burton** at Tifton, Georgia, gave **HB 1 to HB 5**. Yields rose, then **downy mildew** wiped them out in the 1970s. New sterile lines (5071A, 81A, 732A) saved the crop.
- **HHB 67 Improved** (2005) was the first Indian variety made with **marker-assisted selection**; it resists downy mildew and ripens in about 65 days.
- *Biofortified:* **Dhanashakti** (2014), rich in iron.

"""

PULSECROPS = r"""
### Breeding of pulses

**Why do pulses yield so little?** Protein costs the plant more sugar than starch does. Nodules take sugar too. They are sown on poor, dry land, grow without end (**indeterminate**), drop their flowers, and have been selected to **survive**, not to yield. So the breeder wants a short, **determinate** plant with even ripening and a high **harvest index**.

*Food value:* pulses are rich in **lysine** but poor in **methionine and cystine**. Cereals are the reverse. *Dal-chawal* together is a full protein.

| Crop | 2n | Facts for the breeder |
|---|---|---|
| **Gram (चना)** | 16 | **Desi** (small, brown) and **kabuli** (large, cream). Aims: *Fusarium* wilt and *Ascochyta* blight resistance, tall plants for the combine |
| **Pigeon pea (अरहर)** | 22 | **Often cross-pollinated** (about 20%), with useful variation in every field. Enemies: **sterility mosaic, wilt, pod borer** |
| **Green gram (मूँग)** | 22 | **Yellow mosaic virus**; even ripening; 60-day types such as **Virat (IPM 205-7)** and SML 668 |
| **Black gram (उड़द)** | 22 | **T 9** is the oldest known variety; mosaic resistance |
| **Lentil (मसूर)** | 14 | Rust; small and bold types |
| **Cowpea (लोबिया)** | 22 | Three groups: grain (*catjang*), grain (*unguiculata*), **yard-long bean** (*sesquipedalis*) |
| **Soybean (सोयाबीन)** | 40 | Oil 20%, protein 40%; the two are **negatively linked**. Aims: no shattering, mosaic resistance |

**Hybrid pigeon pea** is a gift of India to the world.

1. **ICPH 8** (1991) used **genetic** male sterility. Half of the female row had to be pulled out by hand, so seed was dear.
2. **GTH 1** (2004, Gujarat) was the first with **cytoplasmic** sterility. Its A₂ cytoplasm came from the wild *Cajanus scarabaeoides*. Now no plant need be pulled out.
3. **ICPH 2671** used the steadier **A₄** cytoplasm of *Cajanus cajanifolius* and was the first to reach farmers on a large scale.

### Breeding of oilseeds

**Oil and protein fight for the same sugar.** When one rises, the other falls. **Thin seed coat** raises the oil share, and **yellow-seeded** mustard has more oil than brown.

**Groundnut (मूँगफली), 2n = 40, AABB.** It flowers above the ground and sets pods below it.

| Type | Habit | Seed dormancy |
|---|---|---|
| *fastigiata* (Spanish, Valencia) | **Bunch**, erect, early | **None**: sprouts in the field if rain comes |
| *hypogaea* (Virginia) | Spreading or semi-spreading, late | **Present** |

- *Aims:* bunch types with 2 to 3 weeks' **dormancy**; rust, **tikka** and bud necrosis resistance; shelling above 75%; oil above 50%.
- One plant gives only about 5 to 10 times its seed, so a new variety spreads slowly.
- **TG** varieties (**BARC, Trombay**) are mutants.

**Rapeseed and mustard (राई-सरसों).** *Toria* and brown *sarson* are **self-incompatible**; yellow *sarson* and *rai* (*B. juncea*) are self-fertile.

- *Quality:* ordinary oil has 40 to 50% **erucic acid**, bad for the heart. The cake has **glucosinolates**, bad for the thyroid of cattle. **Canola** or **double zero (00)** types have less than **2%** erucic acid and less than **30 µmol** glucosinolate per gram of cake.
- *Enemies:* **aphid**, *Alternaria* blight, white rust. No strong gene is known against the aphid.

**Sunflower (सूरजमुखी), 2n = 34.** Protandrous and self-incompatible, so bees are a must.

- **V. S. Pustovoit** of Russia raised oil from about 30% to 50% by the **head-to-row and remnant seed** method: heads are analysed, progenies tested, and saved seed of only the best heads is sown together.
- **PET-1** cytoplasm (Leclercq, 1969) from *H. petiolaris* made hybrids possible. **BSH 1** (1980) was India's first. **Morden** is the old dwarf variety, from Canada.

| Crop | 2n | Facts for the breeder |
|---|---|---|
| **Sesame (तिल)** | 26 | Capsule **bursts**; phyllody; petals joined to anthers, so pulling the corolla emasculates it |
| **Castor (अरंडी)** | 20 | Only one species. **Pistillate** (all-female) lines give hybrids such as **GCH 3**. **Aruna** is an early mutant |
| **Safflower (कुसुम)** | 24 | **Spines** hinder harvest; oil has about 72% **linoleic acid** |
| **Linseed (अलसी)** | 30 | Oil types branch; flax (fibre) types do not. Rust: Flor's gene-for-gene work |

"""

CASHCROPS = r"""
### Breeding of cotton, jute, sugarcane and potato

**Cotton (कपास).** Four species are grown.

| Group | Species | 2n | Lint |
|---|---|---|---|
| **Old World (desi)** | *Gossypium arboreum*, *G. herbaceum* | **26** | Short, coarse; hardy |
| **New World** | *G. hirsutum* (American, upland) | **52** | Medium to long; over 90% of India's area |
| | *G. barbadense* (Egyptian, Sea Island) | **52** | **Longest**, finest |

- India is the only country that grows **all four**.
- **H 4** (1970, **C. T. Patel**, Surat) is Gujarat 67 × American Nectariless. **Varalaxmi** (1972, **B. H. Katarki**, Dharwad) is *hirsutum* × *barbadense*, as is **DCH 32 (Jayalaxmi)**.
- *Seed:* by **Doak's method**, emasculation 3 to 6 pm, pollination next morning, one male flower for 5 to 10 females. Work ends after about nine weeks and later buds are removed.
- *Quality:* staple length, strength, fineness (**micronaire**), ginning %.

**Jute (जूट), 2n = 14.**

| Point | *Corchorus capsularis* | *Corchorus olitorius* |
|---|---|---|
| Name | **White** jute | **Tossa** jute |
| Pod | Round | Long |
| Stands water? | **Yes**, when grown up | No |
| Fibre | Coarser | **Finer, stronger, more yield** |
| Fault | Lower yield | **Flowers too early** if sown in March |

- The two species **do not cross**; embryo and endosperm do not grow in step.
- **JRO 524 (Navin)** and JRO 632 are *olitorius*; **JRC 212** and JRC 321 are *capsularis*.

**Sugarcane (गन्ना).** A very high polyploid; no plant breeds true, but setts keep any good seedling for ever.

| Species | 2n | Nature |
|---|---|---|
| *Saccharum officinarum* | **80** | **Noble** cane: thick, sweet, weak against disease |
| *S. barberi* | 82 to 124 | Old Indian cane: thin, hardy |
| *S. sinense* | About 118 | Chinese cane |
| *S. spontaneum* | 40 to 128 | Wild **kans**: vigour, resistance |
| *S. robustum* | 60 to 194 | Wild; likely parent of noble cane |

- Cane flowers well only in the south. So crosses are made at the **Sugarcane Breeding Institute, Coimbatore**, and the fluff (seed) is sent to other states for selection.
- *Aims:* sugar in juice, **red rot** resistance, good **ratoons**, early ripening. **Co 0238 (Karan 4)** covered most of Uttar Pradesh, until red rot broke it.

**Potato (आलू), 2n = 48,** an autotetraploid; its home is the Andes.

- In the plains the crop does not flower well. Crosses are made in the hills (**Kufri**, Himachal) by **CPRI, Shimla**, so varieties bear the name **Kufri**.
- **Late blight** genes come from the Mexican wild *Solanum demissum*.
- **True potato seed (TPS)** is the botanical seed. It is light to carry (about 100 g for a hectare) and free of most viruses.
- *Processing types* (**Kufri Chipsona**) have high dry matter and low sugar, so chips stay pale.

### One-liners: breeding of major crops

- First dwarf rices bred in India: **Jaya** and **Padma**. Dwarf gene of rice: *sd1*, **Dee-geo-woo-gen**.
- Bread wheat: **AABBDD**; durum: **AABB**.
- High-lysine gene of maize: *opaque-2*; hard-grained form is **QPM**.
- Basic races of sorghum: **five** (Harlan and de Wet).
- Indian bajra variety made with markers first: **HHB 67 Improved**.
- Double zero mustard: low **erucic acid** and low **glucosinolate**.
- High-oil sunflower: **Pustovoit**.
- Bunch groundnut has **no dormancy**.
- Cotton species with 26 chromosomes: *arboreum* and *herbaceum*.
- Tossa jute: *C. olitorius*. White jute: *C. capsularis*.
- Noble cane: *S. officinarum*, 2n = **80**.
- Late blight resistance of potato: *Solanum demissum*.

"""

FIG = "[[fig]]\n\n"
NOFIG = lambda t: t.replace(FIG, "")
PURE = PURELINE.replace("{MASSFIG}", "")
PURE_P = NOFIG(PURELINE).replace("{MASSFIG}", FIG)
REPRO = FLOWER + INCOMPAT + GENETIC_RESULT + CROSSING

AFO_REPLACE = {
    "U11.T01.S01": HISTORY,
    "U11.T01.S02": REPRO + ONE_REPRO,
    "U11.T01.S03": ORIGIN,
    "U11.T01.S04": HOMOLOGOUS,
    "U11.T01.S05": PGR,
    "U11.T02.S01": AIMS + CLONAL + MUTATION + PLOIDY + ONE_AIMS + CEREALS + PULSECROPS + CASHCROPS,
    "U11.T02.S02": PURE,
    "U11.T02.S03": PEDIGREE + BACKCROSS + ONE_PED,
    "U11.T02.S04": SELECTION + SYNTHETIC + ONE_SEL,
    "U11.T02.S05": COMBINING,
    "U11.T02.S06": INBREEDING + HETEROSIS + STERILITY + ONE_HET,
    "U11.T02.S08": RESISTANCE + INSECTRES,
    "U11.T02.S09": WIDE,
    # the Prelims lesson has one figure: mass selection in a self-pollinated crop
    "P04.T01.S08": NOFIG(AIMS + REPRO + ONE_REPRO) + PURE_P + NOFIG(
        PEDIGREE + BACKCROSS + ONE_PED + SELECTION + SYNTHETIC + ONE_SEL + COMBINING + INBREEDING + HETEROSIS + STERILITY + ONE_HET
        + CLONAL + MUTATION + PLOIDY + ONE_AIMS + CEREALS + PULSECROPS + CASHCROPS),
}
AFO_APPEND = {}
