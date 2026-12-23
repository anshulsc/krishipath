"""AFO-book style chapters: horticulture (U15) and crop protection (U16).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts HORT181, HORT281, HORT282,
HORT381, ENTO231, ENTO232, PATH171, PATH272 (www.eagri.org) and U15*, U16* in
book_build/01_sources/text. Plant diseases are in full_diseases.py.
"""

HORT_BASE = r"""
### Horticulture: branches and first facts

The word **horticulture** comes from Latin *hortus* (garden) and *colere* (to grow).

| Branch | Studies |
|---|---|
| **Pomology** | Fruits |
| **Olericulture** | Vegetables |
| **Floriculture** | Flowers |
| **Arboriculture** | Trees |
| **Viticulture** | Grapes |
| **Silviculture** | Forest trees |
| **Spices and plantation crops** | Tea, coffee, rubber, pepper |

| Body | Place |
|---|---|
| **ICAR-IIHR** | **Bengaluru** |
| **ICAR-CISH** | **Lucknow** |
| **ICAR-CIAH** (arid) | **Bikaner** |
| **ICAR-CITH** (temperate) | **Srinagar** |
| **ICAR-CPCRI** | **Kasaragod** |
| **ICAR-CPRI** | **Shimla** |
| **ICAR-IIVR** | **Varanasi** |
| **ICAR-CTCRI** | **Thiruvananthapuram** |
| **ICAR-IISR** (spices) | **Kozhikode** |
| **ICAR-NRC Banana** | Tiruchirappalli |
| **ICAR-NRC Grapes** | Pune |
| **ICAR-CCRI** (citrus) | Nagpur |
| **ICAR-NRC Litchi** | Muzaffarpur |
| **ICAR-DOGR** (onion, garlic) | Rajgurunagar, Pune |
| **National Horticulture Board** (1984) | Gurugram |

- India is **second** in fruits and vegetables, after China. It is **first** in mango, banana, papaya and okra.

| Title | Crop |
|---|---|
| **King of fruits** | **Mango** |
| **Queen of fruits** | **Mangosteen** (pineapple in some books) |
| **King of temperate fruits** | **Apple** |
| **Apple of the tropics** | **Guava** |
| **Butter fruit** | **Avocado** |
| **King of spices** | **Black pepper** |
| **Queen of spices** | **Small cardamom** |
| **King of arid fruits** | **Ber** |
| **Tree of heaven (Kalpavriksha)** | **Coconut** |
| **Adam's fig** | **Banana** |

### Fruit types

| Type | Fruit | Part eaten |
|---|---|---|
| **Drupe** | **Mango**, peach, plum, ber | Mesocarp |
| **Berry** | **Banana, guava, papaya, grape, tomato** | Whole or pericarp |
| **Hesperidium** | **Citrus** | **Juicy hairs of the endocarp** |
| **Pome** | **Apple, pear** | **Fleshy thalamus** |
| **Pepo** | Cucurbits | Mesocarp, placenta |
| **Balausta** | **Pomegranate** | **Juicy seed coat (aril)** |
| **Nut** | Cashew, **litchi** (one-seeded nut) | Cotyledon; **aril in litchi** |
| **Sorosis** | **Jackfruit, pineapple**, mulberry | Bracts, perianth, seed |
| **Syconus** | **Fig** | Fleshy receptacle |
| **Etaerio** | Custard apple, strawberry | Pericarp; thalamus |

### Propagation

| Method | Crop |
|---|---|
| **Veneer grafting, epicotyl (stone) grafting** | **Mango** |
| **T-budding** | **Citrus, rose, ber, peach** |
| **Patch budding** | **Aonla**, walnut, rubber |
| **Air layering (gootee)** | **Litchi, guava**, pomegranate |
| **Mound (stool) layering** | **Guava, apple rootstock** |
| **Hard-wood cutting** | **Grape, pomegranate, fig** |
| **Sword sucker** | **Banana** |
| **Sucker, slip, crown** | **Pineapple** |
| **Seed** | **Papaya, coconut, areca nut** |
| **Tissue culture** | Banana, strawberry, orchid |

### One-liners: horticulture

- **Kinnow** = King × Willow Leaf mandarin; made by **H. B. Frost**, 1935, California. It came to India in **1959**.
- Fig fruit is a **syconus**. The 2016 paper took fig as **heliotropic**.
- Fruits are rich in **vitamins and minerals**.
- Mango belongs to **Anacardiaceae**; banana to **Musaceae**; apple to **Rosaceae**.
- Papaya enzyme: **papain**; pineapple enzyme: **bromelain**.
"""

FRUITS = r"""
### Exam table: fruit crops

| Fruit | Botanical name, family | 2n | Spacing (m) | Varieties |
|---|---|---|---|---|
| **Mango** | *Mangifera indica*, Anacardiaceae | 40 | 10 × 10; high density 2.5 × 2.5 | Dashehari, Langra, Alphonso, **Amrapali** (Dashehari × Neelum), **Mallika** (Neelum × Dashehari) |
| **Banana** | *Musa* spp., Musaceae | 22, **33** | 1.8 × 1.8 | Grand Naine, Dwarf Cavendish, Robusta, Poovan |
| **Citrus** | *Citrus* spp., Rutaceae | 18 | 5 × 5 to 6 × 6 | Nagpur mandarin, **Kinnow**, Mosambi |
| **Guava** | *Psidium guajava*, Myrtaceae | 22 | 6 × 6 | **Allahabad Safeda, L-49 (Sardar)**, Lalit |
| **Papaya** | *Carica papaya*, Caricaceae | 18 | 1.8 × 1.8 | **Pusa Nanha**, Pusa Delicious, CO 7, Red Lady |
| **Grape** | *Vitis vinifera*, Vitaceae | 38 | 3 × 2 | **Thompson Seedless**, Anab-e-Shahi, Perlette |
| **Apple** | *Malus × domestica*, Rosaceae | 34 | 5 × 5 | **Royal Delicious**, Ambri, Lal Ambri |
| **Litchi** | *Litchi chinensis*, Sapindaceae | 30 | 10 × 10 | **Shahi**, China, Swarna Roopa (no cracking) |
| **Pineapple** | *Ananas comosus*, Bromeliaceae | 50 | About 43,500 plants/ha | **Kew, Queen**, Mauritius |
| **Pomegranate** | *Punica granatum*, Lythraceae | 16 | 5 × 5 | **Bhagwa, Ganesh**, Mridula |
| **Aonla** | *Phyllanthus emblica*, Phyllanthaceae | 28 to 104 | 8 × 8 | **NA 7**, Chakaiya, Banarasi |
| **Ber** | *Ziziphus mauritiana*, Rhamnaceae | 48 | 8 × 8 | **Gola, Umran, Banarasi Karaka** |

### Disorders

| Fruit | Disorder | Cause and cure |
|---|---|---|
| **Mango** | **Alternate bearing** | Use Amrapali, Mallika; **paclobutrazol** |
| **Mango** | **Black tip** | **Brick-kiln gases** (SO₂); borax 0.6 to 1% |
| **Mango** | **Spongy tissue** | Heat from the soil; in **Alphonso** |
| **Mango** | **Malformation** | *Fusarium*; NAA 200 ppm in October |
| **Citrus** | **Granulation** | Hard juice sacs; 2,4-D, lime |
| **Citrus** | **Exanthema (dieback)** | **Copper** |
| **Apple** | **Bitter pit** | **Calcium** |
| **Grape** | **Hen and chicken** | **Boron** |
| **Banana** | **Kottai vazhai** (seeds in Poovan) | 2,4-D 25 ppm |
| **Litchi, pomegranate** | **Fruit cracking** | **Boron**, uneven watering |
| **Papaya** | Bumpy fruit | **Boron** |

- **Bahar treatment** (withholding water): **Ambe** flowers in Jan-Feb, **Mrig** in June-July, **Hasta** in Sep-Oct.
- Chilling need of apple: about **1,000 to 1,600 hours** below 7 °C.
"""

PLANTATION = r"""
### Plantation crops

| Crop | Botanical name | Family | 2n | Point |
|---|---|---|---|---|
| **Coconut** | *Cocos nucifera* | **Arecaceae** | 32 | Spacing 7.5 × 7.5 m; **175 to 180** palms/ha |
| **Areca nut** | *Areca catechu* | Arecaceae | 32 | 2.7 × 2.7 m |
| **Cashew** | *Anacardium occidentale* | **Anacardiaceae** | 42 | Eaten "apple" is a swollen stalk |
| **Tea** | *Camellia sinensis* | **Theaceae** | 30 | **Two leaves and a bud**; acid soil, pH 4.5 to 5.5 |
| **Coffee** | *Coffea arabica, C. canephora* | **Rubiaceae** | **44, 22** | Needs shade |
| **Rubber** | *Hevea brasiliensis* | **Euphorbiaceae** | 36 | **Latex** by tapping; Brazil is its home |
| **Cocoa** | *Theobroma cacao* | **Malvaceae** (Sterculiaceae) | 20 | "Food of the gods" |
| **Oil palm** | *Elaeis guineensis* | Arecaceae | 32 | **Highest oil yield**, 4 to 6 t/ha; 9 m triangle, **143** palms/ha |

[[fig]]

| Coconut | Tall | Dwarf |
|---|---|---|
| Starts bearing | 6 to 8 years | **3 to 4 years** |
| Pollination | Cross | Self |
| Varieties | West Coast Tall | Chowghat Orange Dwarf |
| Hybrid | **T × D: Kera Sankara**, Chandrasankara | |

| Tea type | How it is made |
|---|---|
| **Black** | **Fully fermented** |
| **Oolong** | Half fermented |
| **Green** | **Not fermented** |

| Coffee | Arabica | Robusta |
|---|---|---|
| Height above sea | 1,000 to 1,500 m | 500 to 1,000 m |
| Caffeine | About 1% | About 2% |
| Taste | **Best** | Strong |
| Leaf rust | Weak | Stands it |

[[fig]]

| Board | Place |
|---|---|
| **Tea Board** | **Kolkata** |
| **Coffee Board** | **Bengaluru** |
| **Rubber Board** | **Kottayam** |
| **Coconut Development Board** | **Kochi** |
| **Spices Board** | **Kochi** |

[[fig]]

- Largest states: **Kerala** for rubber, **Karnataka** for coffee and areca nut, **Assam** for tea, **Maharashtra** for cashew.
- **Copra** is dried coconut kernel; it has about **65%** oil.

### One-liners: plantation crops

- Tea contains **caffeine (theine)**; it needs **acid** soil.
- First coffee in India: **Baba Budan** hills, Karnataka.
- Rubber latex has **30 to 40%** rubber.
- Tea-growing pest: **red spider mite** and tea mosquito bug.
- Coconut has **no tap root**.
"""

VEGETABLES = r"""
### Vegetable crops

| Crop | Botanical name | Family | 2n | Seed (kg/ha) | Key point |
|---|---|---|---|---|---|
| **Potato** | *Solanum tuberosum* | Solanaceae | **48** | **2,000 to 2,500** (tubers) | Tuber = stem |
| **Tomato** | *Solanum lycopersicum* | Solanaceae | 24 | 0.4 to 0.5 | **Lycopene**; vitamin C |
| **Brinjal** | *S. melongena* | Solanaceae | 24 | 0.4 to 0.5 | Fruit and shoot borer |
| **Chilli** | *Capsicum annuum* | Solanaceae | 24 | 1.0 to 1.5 | **Capsaicin**; colour capsanthin |
| **Okra** | *Abelmoschus esculentus* | Malvaceae | 130 | 8 to 20 | **Yellow vein mosaic**; iodine |
| **Onion** | *Allium cepa* | **Alliaceae** (Amaryllidaceae) | **16** | 8 to 10 | Pungent: **allyl propyl disulphide** |
| **Garlic** | *Allium sativum* | Alliaceae | 16 | 500 (cloves) | **Allicin**, diallyl disulphide |
| **Cabbage** | *B. oleracea* var. *capitata* | Brassicaceae | 18 | 0.4 to 0.6 | Eaten part: **head** |
| **Cauliflower** | var. *botrytis* | Brassicaceae | 18 | 0.4 to 0.7 | Eaten part: **curd** |
| **Knol-khol** | var. *gongylodes* | Brassicaceae | 18 | 1.0 to 1.5 | Swollen stem |
| **Radish** | *Raphanus sativus* | Brassicaceae | 18 | 10 to 12 | Isothiocyanate |
| **Carrot** | *Daucus carota* | **Apiaceae** | 18 | 5 to 6 | **Carotene** |
| **Pea** | *Pisum sativum* | Fabaceae | 14 | 60 to 100 | |
| **Cucumber** | *Cucumis sativus* | Cucurbitaceae | **14** | 2 to 3 | Cucurbitacin is bitter |
| **Muskmelon** | *C. melo* | Cucurbitaceae | 24 | 1.5 to 2 | |
| **Watermelon** | *Citrullus lanatus* | Cucurbitaceae | 22 | 3 to 4 | |
| **Pointed gourd** | *Trichosanthes dioica* | Cucurbitaceae | 22 | Vine cuttings | **Dioecious** |
| **Sweet potato** | *Ipomoea batatas* | **Convolvulaceae** | **90** | Vine cuttings | Root tuber |
| **Cassava** | *Manihot esculenta* | Euphorbiaceae | 36 | Setts | HCN |

[[fig]]

| Crop | Varieties |
|---|---|
| **Tomato** | Pusa Ruby, Pusa Early Dwarf, Arka Vikas, **Arka Rakshak** (three-disease resistant F₁) |
| **Brinjal** | Pusa Purple Long, Pusa Kranti |
| **Okra** | Pusa Sawani, **Parbhani Kranti, Arka Anamika** (yellow vein resistant) |
| **Onion** | Pusa Red, Nasik Red, **N-53** and **Agrifound Dark Red** (kharif), Bhima Super |
| **Cauliflower** | Pusa Deepali (early), Pusa Snowball 1 (late); **Pusa Beta Kesari 1** (carotene) |
| **Potato** | Kufri Jyoti, Kufri Chandramukhi, Kufri Bahar, Kufri Pukhraj; for chips **Kufri Chipsona** |
| **Pea** | Arkel, Bonneville, Pusa Pragati |
| **Bitter gourd** | Pusa Do Mausami |
| **Cabbage** | Golden Acre, Pride of India |

| Disorder | Crop | Cause |
|---|---|---|
| **Blossom-end rot** | Tomato | **Calcium** |
| **Buttoning** | Cauliflower | Old seedling, low nitrogen |
| **Browning (hollow stem)** | Cauliflower | **Boron** |
| **Whiptail** | Cauliflower | **Molybdenum** |
| **Riceyness** | Cauliflower | Heat at curd stage |
| **Black heart** | Potato | **Low oxygen** in store |
| **Greening** | Potato | Light; **solanine** |
| **Forking** | Carrot, radish | Hard soil |

- Potato **true seed (TPS)** needs only about **100 to 150 g/ha**.
- **Seed plot technique** for potato: **Pushkarnath, 1959**; seed crop is raised when **aphids** are few.

### One-liners: vegetables

- Poor man's orange: **tomato**. Poor man's meat: **soybean, pulses**.
- Red colour of tomato is **lycopene**; of chilli **capsanthin**; of carrot **carotene or anthocyanin**.
- Pungency of chilli: **capsaicin**; of onion: **allyl propyl disulphide**.
- Potato came from **Peru**.
- Curing is done in **onion, potato and sweet potato**.
"""

SPICES_FLOWERS = r"""
### Spices

| Spice | Botanical name | Family | Part used |
|---|---|---|---|
| **Black pepper** | *Piper nigrum* | Piperaceae | Berry; **piperine** |
| **Small cardamom** | *Elettaria cardamomum* | **Zingiberaceae** | Capsule |
| **Ginger** | *Zingiber officinale* | Zingiberaceae | **Rhizome**; gingerol |
| **Turmeric** | *Curcuma longa* | Zingiberaceae | **Rhizome**; **curcumin** 3 to 8% |
| **Clove** | *Syzygium aromaticum* | Myrtaceae | **Unopened flower bud**; eugenol |
| **Cinnamon** | *Cinnamomum verum* | Lauraceae | **Bark** |
| **Nutmeg and mace** | *Myristica fragrans* | Myristicaceae | **Seed; aril** |
| **Saffron** | *Crocus sativus* | **Iridaceae** | **Stigma**; costliest spice |
| **Vanilla** | *Vanilla planifolia* | **Orchidaceae** | Pod; vanillin; **hand pollination** |
| **Coriander** | *Coriandrum sativum* | Apiaceae | Fruit, leaf |
| **Cumin** | *Cuminum cyminum* | Apiaceae | Fruit |
| **Fenugreek** | *Trigonella foenum-graecum* | **Fabaceae** | Seed |
| **Asafoetida (hing)** | *Ferula assa-foetida* | Apiaceae | **Resin of root** |

[[fig]]

| Crop | Seed or planting material (per ha) | Varieties |
|---|---|---|
| **Ginger** | 1,500 to 2,500 kg rhizome | Suprabha, Rio de Janeiro, Maran |
| **Turmeric** | 2,000 to 2,500 kg rhizome | Suvarna, Lakadong, Prabha |
| **Black pepper** | Rooted runner cuttings | **Panniyur 1** (first hybrid), Karimunda |
| **Coriander** | 10 to 15 kg | |
| **Cumin** | 12 to 15 kg | GC 4 |

- **Saffron** grows in **Pampore, Kashmir**.
- Black pepper climbs on **standards** (support trees) such as *Erythrina*.

### Flowers

| Flower | Botanical name | Family | Raised by |
|---|---|---|---|
| **Rose** | *Rosa* spp. | Rosaceae | **T-budding** |
| **Chrysanthemum** | *Chrysanthemum morifolium* | Asteraceae | Suckers, cuttings; **short-day** |
| **Marigold** | *Tagetes erecta* (African), *T. patula* (French) | Asteraceae | Seed; **lutein** |
| **Carnation** | *Dianthus caryophyllus* | Caryophyllaceae | Cuttings |
| **Gladiolus** | *Gladiolus* hybrids | **Iridaceae** | **Corm** |
| **Tuberose** | *Polianthes tuberosa* (*Agave amica*) | **Asparagaceae** | **Bulb** |
| **Gerbera** | *Gerbera jamesonii* | Asteraceae | Tissue culture |
| **Jasmine** | *Jasminum* spp. | Oleaceae | Cuttings, layers |
| **Orchid** | *Dendrobium* and others | Orchidaceae | Tissue culture |
| **Anthurium** | *Anthurium andreanum* | **Araceae** | Tissue culture |

[[fig]]

- Vase life rises with **sugar + 8-HQC, silver thiosulphate**. Cut the stem under water.
- **Pinching** gives more branches in carnation and chrysanthemum. **Disbudding** gives one big flower.
- Rose cut stage: **tight bud**. Gladiolus: when the lowest **1 to 2 florets** show colour.

### One-liners: spices and flowers

- Clove is a dried **flower bud**; saffron is the **stigma**.
- Queen of flowers: **rose**. Queen of the East: **chrysanthemum**.
- **Attar of rose** comes from *Rosa damascena*, at **Kannauj**.
- Colour of turmeric: **curcumin**.
- Costliest spice: **saffron**.
"""

PACKAGE = r"""
### Package of practices

| Crop | Planting time | Material or spacing | N : P₂O₅ : K₂O (kg/ha) | Yield (t/ha) |
|---|---|---|---|---|
| **Potato** | Oct to Nov (plains) | 60 × 20 cm | 120 to 180 : 80 : 100 to 120 | 25 to 35 |
| **Tomato** | Jun-Jul, Oct-Nov | 60 × 45 cm | 120 : 80 : 60 | 25 to 60 |
| **Onion** (rabi) | Dec to Jan | 15 × 10 cm | 100 to 110 : 40 to 50 : 60 | 25 to 30 |
| **Cauliflower** | Season by group | 45 to 60 × 45 cm | 120 : 60 to 80 : 60 | 20 to 25 |
| **Okra** | Feb-Mar, Jun-Jul | 60 × 30 (kharif) | 100 : 50 : 50 | 10 to 15 |

[[fig]]

| Fruit | Pit (m) | Bears after | Yield |
|---|---|---|---|
| **Mango** | 1 × 1 × 1 | 4 to 5 years (graft) | 8 to 10 t/ha |
| **Banana** | 0.5 × 0.5 × 0.5 | **11 to 15 months** | 40 to 60 t/ha |
| **Papaya** | 0.5 × 0.5 × 0.5 | 9 to 10 months | 60 to 80 t/ha |
| **Guava** | 0.6 × 0.6 × 0.6 | 2 to 3 years | 20 to 25 t/ha |

| Special work | Crop |
|---|---|
| **Desuckering, propping, bunch cover** | Banana |
| **Notching, girdling** | Fig, grape |
| **Training and pruning** | Grape, apple, pomegranate |
| **Staking** | Tomato |
| **Blanching (cover the curd)** | Cauliflower |
| **Earthing up** | Potato |

[[fig]]

| System | Fruit |
|---|---|
| **Central leader** | Apple (some), pear |
| **Open centre (vase)** | **Peach** |
| **Modified leader** | **Apple, pear, plum**; best for most |
| **Bower (pandal), Y-trellis, Kniffin, head** | **Grape** |
| **Espalier, spindle bush, cordon** | High-density apple |

| System | Plants compared with square |
|---|---|
| **Square** | 100%; most used |
| **Rectangular** | Fewer or more by spacing |
| **Quincunx (diagonal)** | **About double**, with a filler tree in the middle |
| **Hexagonal** | **15% more** |
| **Triangular** | A little fewer than square |
| **Contour** | For hills |

**Worked example (Plants per ha):** Mango at 10 × 10 m gives 10,000 / 100 = 100 plants. In the hexagonal system it gives about 115.

[[fig]]

| Maturity sign | Crop |
|---|---|
| **Specific gravity 1.01 to 1.02, tapka** | Mango |
| **Angles of finger go** | Banana |
| **TSS 20° Brix or more** | Grape |
| **Neck fall (50 to 70%)** | Onion |
| **Starch-iodine test** | Apple |
| **Metal sound to dull sound, dry tendril** | Watermelon |

### One-liners: package of practices

- Hexagonal system holds **15%** more plants than the square.
- Desuckering is done in **banana**.
- Grape is trained on a **bower**.
- Potato is earthed up to stop **greening**.
"""

PROTECTED = r"""
### Protected cultivation

**Protected cultivation (संरक्षित खेती)** controls the air around the crop: light, warmth, humidity and CO₂.

| Structure | Point |
|---|---|
| **Polyhouse** | UV-stable **LDPE film of 200 micron**, lasts 3 to 5 years |
| **Glasshouse** | Glass; costly |
| **Shade net** | 35 to 75% shade |
| **Insect-proof net house** | **40 to 50 mesh** |
| **Low tunnel** | About 1 m high; early cucurbits |
| **Walk-in tunnel** | Person can walk inside |

[[fig]]

| Type of polyhouse | Cooling | Cost |
|---|---|---|
| **Naturally ventilated** | Vents | Low |
| **Fan and pad** | Cellulose pad + exhaust fan | High |

- **Greenhouse effect**: short-wave light enters; long-wave heat stays in.
- CO₂ is raised to about **1,000 ppm** for faster growth.
- Best direction: **north-south** for gutter-connected houses; east-west for a single house in the north.
- Crops: **capsicum, tomato (indeterminate), cucumber (parthenocarpic), rose, gerbera, carnation**.

### High-tech horticulture

| Technique | Point |
|---|---|
| **Drip and fertigation** | Saves water and fertiliser |
| **Mulch film** | 25 to 50 micron; silver-black film keeps **aphids** away |
| **High-density planting** | Amrapali mango at 2.5 × 2.5 m: **1,600** trees/ha |
| **Soilless culture** | Cocopeat, perlite, vermiculite |
| **Hydroponics** | NFT, deep water |
| **Vertical farm** | LED light |
| **Plug tray** | One seedling in one cell |
| **Grafted vegetables** | Tomato on wild brinjal: stands wilt |

[[fig]]

[[fig]]

- **Meadow orchard** of guava: **1 × 2 m**, 5,000 plants/ha.
- **Mission for Integrated Development of Horticulture (MIDH)** began in **2014-15**.

### One-liners: protected cultivation

- Common polyhouse cover: **200 micron UV-stabilised film**.
- Shade net is given by **shade percentage**.
- Cucumber for polyhouse is **parthenocarpic**.
- Fan-and-pad cools by **evaporation**.
"""

POSTHARVEST = r"""
### Exam facts: post-harvest and value addition

| Product | Fruit part (%) | TSS (° Brix) | Acid (%) | Preservative |
|---|---|---|---|---|
| **Jam** | **45** | **68** | 0.5 to 0.6 | None needed |
| **Jelly** | **45** | **65** | 0.5 to 0.75 | None; needs **pectin** |
| **Squash** | **25** | **40** | 1.0 | SO₂ 350 ppm or benzoic acid 600 ppm |
| **Syrup** | 25 | 65 | 1.3 to 1.5 | |
| **RTS drink** | **10** | **10** | 0.3 | |
| **Nectar** | **20** | **15** | 0.3 | |
| **Cordial** | 25 | 30 | 1.5 | Clear juice |
| **Preserve (murabba)** | 55 | 68 | | |
| **Tomato ketchup** | | 25 (28 in older books) | 1.0 | Benzoate |

- Jelly fruit is rich in pectin and acid: **guava, sour apple, karonda**. Pectin is tested with **alcohol**.
- **Potassium metabisulphite (KMS)** is for light-coloured products. **Sodium benzoate** is for red and purple ones, because SO₂ **bleaches**.
- **Degreening** of citrus uses **ethylene**. **Calcium carbide** ripening is **banned**.

| Store at (°C) | Crops |
|---|---|
| **0 to 2** | Apple, grape, cabbage, carrot |
| **2 to 4** | Seed potato |
| **10 to 13** | **Mango, banana (13)**, tomato, cucumber |

- **Chilling injury** hits tropical fruit below about **10 to 13 °C**.
- **Zero-energy cool chamber** was made at **IARI** (**S. K. Roy**).
- **CA storage** cuts O₂ to 2 to 3% and holds CO₂ at 1 to 5%.
"""

LANDSCAPE = r"""
### Landscaping

**Landscaping** is planned planting to make a place look good and serve people.

| Style | Point | Example |
|---|---|---|
| **Formal** | Balanced, straight lines | **Mughal** garden (**charbagh**, running water), Italian, French |
| **Informal** | Natural | **English** (lawn), **Japanese** (hill, tea, stone lantern) |
| **Free style** | Mix of both | |

| Garden | Place |
|---|---|
| **Shalimar, Nishat** | Srinagar |
| **Pinjore (Yadavindra)** | Haryana |
| **Brindavan** | Mysuru |
| **Amrit Udyan** (was Mughal Garden) | Rashtrapati Bhavan, New Delhi |
| **Lalbagh** | Bengaluru |
| **AJC Bose Botanic Garden** | Howrah |
| **Rock Garden** | Chandigarh (**Nek Chand**) |

[[fig]]

| Element | Plants |
|---|---|
| **Lawn** | *Cynodon dactylon* (doob), *Zoysia*; raised by **dibbling** or turf |
| **Hedge** | *Duranta, Clerodendrum inerme*, henna |
| **Edging** | *Alternanthera*, *Iresine* |
| **Climber** | *Bougainvillea, Quisqualis*, *Jacquemontia* |
| **Avenue tree** | **Gulmohar, amaltas**, *Jacaranda*, *Peltophorum* |
| **Topiary** | Plants cut into shapes |
| **Annuals, winter** | Pansy, petunia, phlox, sweet pea, antirrhinum |
| **Annuals, summer** | Zinnia, portulaca, kochia |
| **Annuals, rainy** | Balsam, gomphrena, cockscomb |

- **Bonsai** is the Japanese art of a dwarf tree in a pot.
- **Terrarium** is a garden in a glass case.

[[fig]]

### Commercial flower growing

| Group | Flowers |
|---|---|
| **Cut flower** | Rose, carnation, gerbera, gladiolus, orchid, lily |
| **Loose flower** | Marigold, jasmine, chrysanthemum, crossandra |
| **Dry flower** | *Helichrysum* (strawflower), statice |
| **Oil** | Rose, jasmine, tuberose |

[[fig]]

- Tamil Nadu, Andhra Pradesh, Karnataka, Madhya Pradesh and West Bengal lead in flowers.
- **APEDA** helps flower export. ICAR-Directorate of Floricultural Research is at **Pune**.

### One-liners: landscaping

- Doob grass is *Cynodon dactylon*.
- Mughal gardens show **symmetry and water**.
- Bonsai is a **Japanese** art.
- Best way to start a doob lawn: **dibbling**.
"""

MEDICINAL = r"""
### Medicinal plants

| Plant | Botanical name | Part used | Active part |
|---|---|---|---|
| **Ashwagandha** | *Withania somnifera* | **Root** | **Withanolides** |
| **Sarpagandha** | *Rauvolfia serpentina* | **Root** | **Reserpine**: high blood pressure |
| **Isabgol** | *Plantago ovata* | **Seed husk** | Mucilage; Gujarat |
| **Senna** | *Senna alexandrina* | Leaf, pod | **Sennosides** |
| **Safed musli** | *Chlorophytum borivilianum* | Root | Saponins |
| **Opium poppy** | *Papaver somniferum* | **Latex of capsule** | **Morphine, codeine** |
| **Periwinkle** | *Catharanthus roseus* | Leaf, root | **Vincristine, vinblastine**: cancer |
| **Cinchona** | *Cinchona officinalis* | **Bark** | **Quinine**: malaria |
| *Artemisia* | *Artemisia annua* | Leaf | **Artemisinin**: malaria |
| **Yew** | *Taxus baccata, T. brevifolia* | Bark, needles | **Taxol**: cancer |
| **Aloe** | *Aloe vera* | Leaf gel | **Aloin** |
| **Kalmegh** | *Andrographis paniculata* | Whole plant | Andrographolide |
| **Stevia** | *Stevia rebaudiana* | **Leaf** | **Stevioside**: sweet, no calories |
| **Belladonna** | *Atropa belladonna* | Leaf, root | **Atropine** |
| **Liquorice (mulethi)** | *Glycyrrhiza glabra* | Root | Glycyrrhizin |
| **Guggul** | *Commiphora wightii* | Gum resin | Guggulsterone |

[[fig]]

### Aromatic plants

| Plant | Planted by | Cuts a year | Oil (%) | Main part |
|---|---|---|---|---|
| **Lemongrass** (*Cymbopogon flexuosus*) | Slips, seed | 4 to 6 | 0.3 to 0.5 | **Citral** (70 to 90%) |
| **Citronella** (*C. winterianus*) | Slips | 3 to 4 | 0.8 to 1.0 | Citronellal, geraniol; mosquito repellent |
| **Palmarosa** (*C. martinii* var. *motia*) | Seed, slips | 3 | 0.3 to 0.6 | **Geraniol (75 to 90%)** |
| **Vetiver** (*Chrysopogon zizanioides*) | Slips | Roots at 15 to 18 months | 0.5 to 1.5 | Vetiverol, khusimol |
| **Japanese mint** (*Mentha arvensis*) | Suckers, January–February | 2 | 0.5 to 0.8 | **Menthol** (70 to 80%); UP leads |
| **Geranium** (*Pelargonium graveolens*) | Cutting | 3 to 4 | 0.1 to 0.2 | Geraniol, citronellol |
| **Patchouli** (*Pogostemon cablin*) | Cutting; shade | 2 to 3 | 2.5 to 3.5 of dry leaf | Patchouli alcohol |
| **Peppermint** (*Mentha × piperita*) | Suckers | | | Menthol |
| **Sandal** (*Santalum album*) | Seed | | | Santalol, from heartwood |

[[fig]]

| Way to take out oil | Used for |
|---|---|
| **Steam distillation** | Mint, lemongrass; most used |
| **Hydro-distillation** | Rose |
| **Solvent extraction** | Jasmine |
| **Enfleurage** (cold fat) | Jasmine, tuberose |
| **Cold pressing** | Citrus peel |

[[fig]]

| Body | Place |
|---|---|
| **CSIR-CIMAP** | **Lucknow** |
| **ICAR-DMAPR** | **Boriavi, Anand, Gujarat** |
| **National Medicinal Plants Board** | New Delhi, 2000 |
| **FFDC** (oils) | Kannauj |
| **Aroma Mission (CSIR)** | 2017; lavender in Jammu: **Purple Revolution** |

- **Aroma Mission** is run by CSIR, since 2016-17.

### One-liners: medicinal and aromatic plants

- Reserpine comes from **sarpagandha**; quinine from **cinchona**.
- Menthol comes from **mint**; citral from **lemongrass**.
- India is the largest maker of **menthol mint oil** and **isabgol**.
- Cancer drug plant: **periwinkle**.
"""

NUTRITION = r"""
### Fruits and vegetables in the diet

| Nutrient | Rich source |
|---|---|
| **Vitamin A** (beta-carotene) | **Mango, papaya**, carrot, spinach |
| **Vitamin B₁** | Cashew, walnut |
| **Vitamin B₂** | Bael, papaya |
| **Vitamin C** | **Barbados cherry** (highest), **aonla (about 600 mg/100 g)**, guava (about 200 to 300), citrus |
| **Calcium** | Litchi, karonda, dried fig; amaranth, **curry leaf** |
| **Iron** | Date, **karonda**; amaranth, bathua, drumstick leaf |
| **Potassium** | **Banana**, potato, sweet potato |
| **Carbohydrate** | Raisin, date, banana |
| **Protein** | Cashew, almond; pea, cowpea |
| **Fat** | Walnut, almond, **avocado** |
| **Fibre** | Fig, guava |
| **Lycopene** | Tomato, watermelon |
| **Iodine** | **Okra**, asparagus |
| **Phosphorus** | Cashew, almond, garlic |

- **ICMR-NIN (2024)** advises about **400 g of vegetables and 100 g of fruit** a day for a 2,000 kcal diet. **WHO** says at least **400 g** of both together.
- Fruits and vegetables are called **protective foods**.
- Losses: vitamin C is lost by **heat, air and cutting**. Wash first, then cut.

| Antinutrient | Found in |
|---|---|
| **Oxalate** | Spinach, amaranth |
| **Goitrogen** | Cabbage group |
| **Solanine** | Green potato |
| **HCN** | Cassava |
| **Cucurbitacin** | Bitter cucurbits |

### One-liners: nutrition

- Richest in vitamin C: **Barbados cherry**, then **aonla**.
- Richest fruit in vitamin A: **mango**.
- Avocado is rich in **fat**.
- Energy-rich fruit: **banana**.
"""

PROTECTION_BASE = r"""
### Entomology and plant pathology at a glance

| Fact | Answer |
|---|---|
| Father of entomology | **William Kirby** |
| Father of modern plant pathology | **Anton de Bary**; he worked on potato late blight |
| Father of Indian plant pathology | **E. J. Butler**; book *Fungi and Disease in Plants*, 1918 |
| Largest order of insects | **Coleoptera** (beetles) |
| Insects have | **3 pairs of legs**, 3 body parts, 2 pairs of wings mostly |
| Study of mites | **Acarology** |

| Order | Members | Mouth part |
|---|---|---|
| **Coleoptera** | Beetles, weevils | Chewing |
| **Lepidoptera** | Moths, butterflies | **Siphoning**; caterpillar chews |
| **Hemiptera** | Aphids, jassids, whitefly, bugs | **Piercing and sucking** |
| **Diptera** | Flies, gall midge | **Sponging**; one pair of wings |
| **Hymenoptera** | Bees, wasps, ants | Chewing and lapping |
| **Orthoptera** | Grasshopper, locust, cricket | Chewing |
| **Thysanoptera** | Thrips | **Rasping and sucking** |
| **Isoptera** | Termites | Chewing |

| Metamorphosis | Example |
|---|---|
| **None (Ametabola)** | Silverfish |
| **Incomplete (Hemimetabola)**: egg, nymph, adult | Grasshopper, bugs |
| **Complete (Holometabola)**: egg, larva, pupa, adult | Beetle, moth, fly, bee |

| Colour | Class | Oral LD₅₀ (mg/kg) | Word |
|---|---|---|---|
| **Red** | Extremely toxic | **1 to 50** | **POISON**, skull |
| **Yellow** | Highly toxic | 51 to 500 | **POISON** |
| **Blue** | Moderately toxic | 501 to 5,000 | **DANGER** |
| **Green** | Slightly toxic | **More than 5,000** | **CAUTION** |

### One-liners: crop protection

- LD₅₀ is the dose that kills **half** the test animals; a **low** value means **high** poison.
- Whitefly spreads **leaf curl and yellow mosaic**; aphid spreads **potato leaf roll**.
- The term biological control was given by **Harry Scott Smith** in **1919**.
- Economic threshold level (ETL) is **below** the economic injury level (EIL).
"""

FIELD_INSECTS = r"""
### Insect pests of field crops and vegetables

| Crop | Pest | Scientific name | Damage |
|---|---|---|---|
| **Rice** | **Yellow stem borer** | *Scirpophaga incertulas* | **Dead heart, white ear** |
| **Rice** | **Brown planthopper** | *Nilaparvata lugens* | **Hopper burn**; grassy stunt virus |
| **Rice** | **Gall midge** | *Orseolia oryzae* | **Silver shoot (onion leaf)** |
| **Rice** | **Green leafhopper** | *Nephotettix virescens* | Spreads **tungro** |
| **Rice** | **Gundhi bug** | *Leptocorisa acuta* | Milky grain sucked, chaffy |
| **Rice** | **Leaf folder** | *Cnaphalocrocis medinalis* | White streaks |
| **Wheat** | **Termite** | *Odontotermes obesus* | Plants dry |
| **Maize** | **Stem borer** | *Chilo partellus* | Dead heart, pin holes |
| **Maize** | **Fall armyworm** (India, **2018**) | *Spodoptera frugiperda* | Whorl eaten; **inverted Y** on the head |
| **Sorghum** | **Shoot fly** | *Atherigona soccata* | Dead heart; sow early, high seed rate |
| **Sugarcane** | **Early shoot borer** | *Chilo infuscatellus* | Dead heart, bad smell |
| **Sugarcane** | **Top borer** | *Scirpophaga excerptalis* | **Bunchy top** |
| **Sugarcane** | **Pyrilla** | *Pyrilla perpusilla* | Sooty mould |
| **Cotton** | **American bollworm** | *Helicoverpa armigera* | Bolls bored |
| **Cotton** | **Pink bollworm** | *Pectinophora gossypiella* | **Rosette flower**, double seed |
| **Cotton** | **Spotted bollworm** | *Earias vittella, E. insulana* | Shoot and boll |
| **Cotton** | **Whitefly** | *Bemisia tabaci* | Spreads **leaf curl virus** |
| **Cotton** | **Red cotton bug** | *Dysdercus koenigii* | Lint stained |
| **Gram** | **Pod borer** | *Helicoverpa armigera* | Pods bored; ETL **1 to 2 larvae/m row** |
| **Pigeon pea** | **Pod fly** | *Melanagromyza obtusa* | Seed eaten |
| **Mustard** | **Aphid** | *Lipaphis erysimi* | Sap sucked; honeydew |
| **Mustard** | **Sawfly** | *Athalia lugens proxima* | Larvae eat the leaves |
| **Groundnut** | **White grub** | *Holotrichia consanguinea* | Roots eaten |
| **Brinjal** | **Shoot and fruit borer** | *Leucinodes orbonalis* | Drooping shoot, bored fruit |
| **Potato** | **Tuber moth** | *Phthorimaea operculella* | Tubers in store |
| **Cabbage** | **Diamondback moth** | *Plutella xylostella* | Holes; **mustard is the trap crop** |
| **Cucurbits** | **Fruit fly** | *Bactrocera cucurbitae* | Maggots in fruit; cue lure |
| **Okra** | **Jassid** | *Amrasca biguttula biguttula* | Hopper burn |
| **Many crops** | **Tobacco caterpillar** | *Spodoptera litura* | Leaves turned to a net |

- **Desert locust** (*Schistocerca gregaria*) came to India in large swarms in **2019-20**.

### One-liners: insects of field crops

- Dead heart and white ear are signs of the **rice stem borer**.
- Silver shoot is from **gall midge**.
- Trap crop for diamondback moth: **mustard**. Trap crop for *Helicoverpa* in cotton: **marigold**.
- Hopper burn is from the **brown planthopper**.
- Fall armyworm was first found in India in **Karnataka, 2018**.
"""

ORCHARD_INSECTS = r"""
### Insect pests of fruits and plantation crops

| Crop | Pest | Scientific name | Damage and control |
|---|---|---|---|
| **Mango** | **Hopper** | *Idioscopus clypealis, Amritodus atkinsoni* | Flowers dry; **sooty mould** |
| **Mango** | **Mealybug** | *Drosicha mangiferae* | **Sticky band** on trunk in December |
| **Mango** | **Fruit fly** | *Bactrocera dorsalis* | **Methyl eugenol** trap |
| **Mango** | **Stone weevil** | *Sternochetus mangiferae* | Adult in the stone; export ban |
| **Mango** | **Stem borer** | *Batocera rufomaculata* | Bores the trunk |
| **Citrus** | **Lemon butterfly** | *Papilio demoleus* | Young leaves eaten |
| **Citrus** | **Leaf miner** | *Phyllocnistis citrella* | Silver mines; opens way for **canker** |
| **Citrus** | **Psylla** | *Diaphorina citri* | Spreads **greening** |
| **Citrus** | **Cottony cushion scale** | *Icerya purchasi* | **Vedalia beetle** controls it |
| **Citrus** | **Fruit-sucking moth** | *Eudocima* spp. | Night; adult harms |
| **Banana** | **Rhizome weevil** | *Cosmopolites sordidus* | Bores the corm |
| **Banana** | **Aphid** | *Pentalonia nigronervosa* | Spreads **bunchy top** |
| **Apple** | **San José scale** | *Quadraspidiotus perniciosus* | Dormant oil spray |
| **Apple** | **Woolly aphid** | *Eriosoma lanigerum* | *Aphelinus mali*; rootstock M 779 |
| **Apple** | **Codling moth** | *Cydia pomonella* | Ladakh |
| **Pomegranate** | **Fruit borer (anar butterfly)** | *Deudorix isocrates* | Bag the fruit |
| **Guava** | **Fruit fly** | *Bactrocera* spp. | Rainy-season fruit |
| **Ber** | **Fruit fly** | *Carpomya vesuviana* | |
| **Grape** | **Flea beetle, thrips** | *Scelodonta strigicollis* | |
| **Coconut** | **Rhinoceros beetle** | *Oryctes rhinoceros* | **V-shaped cuts** in leaf; baculovirus |
| **Coconut** | **Red palm weevil** | *Rhynchophorus ferrugineus* | Kills the palm; ferrugineol trap |
| **Coconut** | **Black-headed caterpillar** | *Opisina arenosella* | *Goniozus nephantidis* |
| **Coconut** | **Eriophyid mite** | *Aceria guerreronis* | Warty nuts |
| **Coffee** | **Berry borer** | *Hypothenemus hampei* | Hole at the tip |
| **Coffee** | **White stem borer** | *Xylotrechus quadripes* | Arabica |
| **Tea** | **Mosquito bug** | *Helopeltis theivora* | Brown spots |
| **Cashew** | **Tea mosquito bug** | *Helopeltis antonii* | Shoots dry |

### One-liners: insects of fruit crops

- Methyl eugenol draws **male fruit flies**.
- Vedalia beetle is *Rodolia cardinalis*; it controls **cottony cushion scale**.
- V-shaped cuts on coconut leaves show **rhinoceros beetle**.
- Citrus greening is spread by **psylla**.
- Mango mealybug is stopped by a **sticky band**.
"""

PEST_CLASSES = r"""
### Classes of pests

A **pest (नाशीजीव)** is any living thing that harms people, their crops or goods: insects, mites, fungi, bacteria, viruses, nematodes, weeds, rats and birds.

| Class | Meaning | Example |
|---|---|---|
| **Regular** | Comes each year | Rice stem borer |
| **Occasional** | Now and then | Rice caseworm |
| **Seasonal** | One season | Mango hopper |
| **Persistent** | All year | Scale, mealybug |
| **Sporadic** | A few places, some years | Rice ear-cutting caterpillar |
| **Key pest** | Always above EIL unless controlled | Cotton bollworm |
| **Epidemic** | Sudden, severe | Brown planthopper |
| **Endemic** | Regular in one area | Rice gall midge in Madurai |

### Classes of plant disease

| Basis | Groups |
|---|---|
| **Cause** | **Biotic**: fungus, bacterium, virus, viroid, phytoplasma, nematode; **abiotic**: nutrient, heat, gas |
| **Spread in area** | **Sporadic, endemic, epidemic, pandemic** |
| **Way of spread** | **Soil-, seed- and air-borne** |
| **Life cycle** | **Monocyclic** (simple interest), **polycyclic** (compound interest) |

[[fig]]

| Food habit of the germ | Example |
|---|---|
| **Obligate parasite (biotroph)** | **Rust, powdery mildew, downy mildew, virus** |
| **Facultative parasite** | *Rhizoctonia, Pythium* |
| **Facultative saprophyte** | *Phytophthora infestans*, smut |

### Ways of control

| Way | Example |
|---|---|
| **Cultural** | Deep summer ploughing, rotation, clean seed, early sowing |
| **Mechanical** | Hand picking, light trap, bags |
| **Physical** | Hot water (52 to 54 °C, 10 min, for wheat loose smut), **solarisation** |
| **Biological** | *Trichogramma*, *Trichoderma* |
| **Chemical** | Insecticide, fungicide |
| **Legal** | **Quarantine**, DIP Act 1914 |
| **Genetic** | Resistant variety, **sterile insect technique (Knipling)** |

| Level | Meaning |
|---|---|
| **EIL** | Lowest number of pests that causes economic loss |
| **ETL** | Number at which to **start control**, so that EIL is not reached |

- EIL and ETL were given by **Stern and others, 1959**.

$$EIL = \frac{C}{V \times I \times D \times K}$$

- C is the control cost, V the crop price, I the injury per pest, D the loss per injury and K the share of pests killed.

### One-liners: pest classes

- Pest is **any** harmful organism, not only insects.
- Wheat rust is a **compound-interest** disease.
- ETL is always **lower** than EIL.
- Sterile male technique: **Knipling**, on the **screw-worm**.
"""

IPM = r"""
### Exam facts: IPM

- **IPM** means Integrated Pest Management. **Stern and others (1959)** spoke of integrated control. **Geier and Clark (1961)** used "pest management".
- India took IPM as its main plan of plant protection in **1985**.
- **ICAR-National Research Centre for IPM (NCIPM)** started in **1988**; it is at **New Delhi**.

| Pheromone or lure | Pest |
|---|---|
| **Helilure** | *Helicoverpa armigera* |
| **Spodolure** | *Spodoptera litura* |
| **Gossyplure** | **Pink bollworm** |
| **Methyl eugenol** | *Bactrocera dorsalis* |
| **Cue lure** | *Bactrocera cucurbitae* |
| **Leucinlure** | Brinjal shoot and fruit borer |

- Traps: **5/ha** to watch and **15 to 20/ha** to mass-trap.
- Yellow sticky traps catch **whitefly and aphids**; blue ones catch **thrips**.
- **Bird perches**: 50/ha in gram.

| Pest | ETL |
|---|---|
| **Rice stem borer** | 5% dead heart or 1 egg mass/m² |
| **Brown planthopper** | 5 to 10 per hill |
| **Cotton bollworm** | 1 larva per plant or 5% damaged bolls |
| **Cotton whitefly** | 5 to 10 per leaf |
| **Cotton jassid** | 2 per leaf |
"""

STORAGE_PESTS = r"""
### Pests of stored grain

| Pest | Scientific name | Feeds as | Mark | Stage that harms |
|---|---|---|---|---|
| **Rice weevil** | *Sitophilus oryzae* | Primary, internal | **Snout**; four pale spots | Grub and adult |
| **Lesser grain borer** | *Rhyzopertha dominica* | Primary, internal | Head bent under a hood; **much flour** | Both |
| **Khapra beetle** | *Trogoderma granarium* | Primary, external | Hairy grub, cast skins; eats the germ; **world quarantine pest** | **Grub only** |
| **Angoumois grain moth** | *Sitotroga cerealella* | Internal | Clean round hole; starts **in the field** | Caterpillar |
| **Pulse beetle** | *Callosobruchus chinensis* | Internal | **White eggs on the seed**; starts in the field | Grub |
| **Rust-red flour beetle** | *Tribolium castaneum* | **Secondary** | Flour; bad smell | Both |
| **Rice moth** | *Corcyra cephalonica* | External | Webs; used to rear *Trichogramma* | Caterpillar |
| **Indian meal moth** | *Plodia interpunctella* | External | Webs; two-coloured wings | Caterpillar |
| **Saw-toothed beetle** | *Oryzaephilus surinamensis* | Secondary | Broken grain | Both |
| **Cigarette beetle** | *Lasioderma serricorne* | | Tobacco, spices | Grub |

[[fig]]

- **Primary** pests attack whole grain. **Secondary** pests need broken grain.

| Method | Detail |
|---|---|
| **Dry the grain** | Below **10 to 12%** moisture (pulses and oilseeds lower) |
| **Clean the store** | Malathion 50 EC, 1 : 100, on walls |
| **Safe store** | **Pusa bin**, metal bin, CAP, silo, hermetic bag |
| **Fumigation** | **Aluminium phosphide**: 3 tablets (3 g each) per tonne; 7 days closed |
| **Others** | Neem leaf, oil 5 to 7 ml/kg for pulses, sun heat |

- Aluminium phosphide gives **phosphine (PH₃)**. It is a deadly gas, so only trained operators may use it.
- **Methyl bromide** harms the **ozone** layer and is now only for quarantine use.

| Rat | Point |
|---|---|
| **House rat** (*Rattus rattus*), **bandicoot** | Most loss |
| **Zinc phosphide 2%** | Quick poison; feed plain bait first (**pre-baiting**) |
| **Bromadiolone 0.005%** | Slow; stops clotting; no bait shyness |

### One-liners: storage pests

- Khapra beetle: only the **grub** does harm.
- Snout is found in the **rice weevil**.
- Eggs stuck on pulses show *Callosobruchus*.
- Safe moisture for cereals is about **12%**.
- Phosphine comes from **aluminium phosphide**.
"""

BIOCONTROL = r"""
### Biological control

**Biological control (जैविक नियंत्रण)** uses living enemies against pests. **H. S. Smith (1919)** gave the term.

- First great success: **Vedalia beetle** (*Rodolia cardinalis*) from Australia against **cottony cushion scale** in California, **1888**.
- ICAR-National Bureau of Agricultural Insect Resources (NBAIR) is at **Bengaluru**.

| Group | Agent | Against |
|---|---|---|
| **Egg parasitoid** | *Trichogramma chilonis, T. japonicum* | Borers, bollworm; **1.0 to 1.5 lakh/ha** |
| **Larval parasitoid** | *Bracon*, *Cotesia, Goniozus* | Caterpillars |
| **Predator** | *Chrysoperla*, ladybird, spider, *Cryptolaemus montrouzieri* | Aphids; **mealybug** |
| **Bacterium** | *Bacillus thuringiensis* | Caterpillars |
| **Fungus** | *Beauveria bassiana, Metarhizium anisopliae, Lecanicillium lecanii* | Borers; white grub; sucking pests |
| **Virus** | **NPV**: 250 LE/ha | *Helicoverpa, Spodoptera* |
| **Nematode** | *Steinernema, Heterorhabditis* | Soil insects |
| **Fish** | *Gambusia* | Mosquito larva |

[[fig]]

| Point | Parasitoid | Predator |
|---|---|---|
| Size against host | Smaller or equal | **Bigger** |
| Number of hosts eaten | **One** | **Many** |
| Kills | Slowly | At once |

| Disease agent | Works against |
|---|---|
| *Trichoderma harzianum, T. viride* | Root rot, wilt; **4 g/kg seed** |
| *Pseudomonas fluorescens* | Wilt, blast, blight |
| *Agrobacterium radiobacter* **K-84** | **Crown gall** |
| *Bacillus subtilis* | Soil fungi |
| *Ampelomyces quisqualis* | Powdery mildew |

[[fig]]

| Way it works | Meaning |
|---|---|
| **Antibiosis** | Poison: gliotoxin, viridin, agrocin 84 |
| **Mycoparasitism** | Coils round and eats the fungus |
| **Competition** | Takes food and place; siderophore |
| **Induced resistance** | Wakes the plant's own defence |

| Pest | Enemy | Place, year |
|---|---|---|
| **Cottony cushion scale** | *Rodolia cardinalis* | California, **1888**; India (Nilgiris), 1929 |
| **Prickly pear** | *Dactylopius ceylonicus* cochineal | **India, 1795**; first weed case |
| **San Jose scale** | *Encarsia perniciosi* | Kashmir, Himachal |
| **Woolly aphid of apple** | *Aphelinus mali* | Himachal, 1930s |
| **Papaya mealybug** | *Acerophagus papayae* | Tamil Nadu, **2010** |
| **Cassava mealybug** | *Anagyrus lopezi* | 2021–22 |
| **Water hyacinth** | *Neochetina* weevils | Karnataka, 1983 |
| *Salvinia* | *Cyrtobagous salviniae* | Kerala, 1983 |
| *Parthenium* | *Zygogramma bicolorata* | Bengaluru, 1984 |
| *Lantana* | *Teleonemia scrupulosa* | |

### One-liners: biological control

- *Trichogramma* attacks **eggs**.
- K-84 strain controls **crown gall**.
- *Cryptolaemus* is the **mealybug destroyer**.
- Mexican beetle of *Parthenium*: *Zygogramma*.
- Three ways: **import, augment, conserve**.
"""

EPIDEMIOLOGY = r"""
### Epidemiology

**Epidemiology** studies how disease grows in a plant population over time and space. **Van der Plank (1963)** is its father: *Plant Diseases: Epidemics and Control*.

- **Disease triangle**: **host, pathogen, environment**. The disease tetrahedron adds **time** or people.

| Type | Equation | Example |
|---|---|---|
| **Monocyclic (simple interest)** | $x_t = x_0(1 + rt)$; one cycle | Wheat loose smut, *Fusarium* wilt |
| **Polycyclic (compound interest)** | $x_t = x_0 e^{rt}$; many cycles | **Rusts, late blight, rice blast** |

[[fig]]

- **r** is the apparent infection rate. **AUDPC** is the area under the disease progress curve; a small value means slow disease.

**Worked example (AUDPC):** Severity is 10% on day 0, 30% on day 10 and 50% on day 20.

$$\frac{10 + 30}{2} \times 10 + \frac{30 + 50}{2} \times 10 = 600 \text{ percent-days}$$

### Forecasting

| System | Disease |
|---|---|
| **BLITECAST, Dutch rules, JHULSACAST** | **Potato late blight** |
| **TOM-CAST, FAST** | Tomato early blight |
| **EPIMAY** | Southern corn leaf blight |
| **Blast models** | Rice blast |

| Great epidemic | Year |
|---|---|
| **Irish famine**, potato late blight | **1845** |
| **Coffee rust**, Sri Lanka | **1867-70** |
| **Bengal famine**, rice **brown spot** | **1943** |
| **Southern corn leaf blight**, USA | **1970** |
| Wheat rust, Madhya Pradesh | 1946-47 |

- Pests are forecast by **light traps, pheromone traps, rainfall and temperature**.
- **Puccinia path** in India: stem rust spores come from the **Nilgiri and Palani hills**; stripe rust starts in the **north-west hills** (**K. C. Mehta**).

### One-liners: epidemiology

- Father of epidemiology: **Van der Plank**.
- Disease triangle: **host, pathogen, environment**.
- Bengal famine came from *Helminthosporium oryzae*.
- JHULSACAST forecasts **late blight of potato**.
"""

QUARANTINE = r"""
### Plant quarantine

**Quarantine** comes from Latin *quarantum*, forty: ships waited 40 days. It keeps foreign pests out by law.

| Law or order | Year |
|---|---|
| First quarantine law in the world: Rouen, France (barberry) | **1660** |
| **Destructive Insects and Pests (DIP) Act** | **1914** |
| **Plants, Fruits and Seeds Order** | 1989 |
| **Plant Quarantine (Regulation of Import into India) Order** | **2003** |

| Body | Work |
|---|---|
| **DPPQ&S**, **Faridabad** (1946) | Runs plant quarantine |
| **ICAR-NBPGR** | Quarantine of **germplasm** for research |
| **Forest Research Institute** | Forest plants |
| **IPPC** (FAO, **1951-52**), Rome | World rules |

| Paper | Meaning |
|---|---|
| **Phytosanitary certificate** | Given by the **exporting** country: free from pests |
| **Import permit** | Given by the **importing** country |
| **Pest risk analysis (PRA)** | Study before import |

| Pest or disease | Year in India | From |
|---|---|---|
| **Coffee rust** | 1879 | Sri Lanka |
| **San Jose scale** | About 1900–1911 | China, Japan |
| **Late blight of potato** | 1883 | Europe |
| **Banana bunchy top** | 1940 | Sri Lanka |
| **Potato wart** | 1953 | Netherlands |
| **Golden nematode of potato** | 1961 | Britain |
| **Subabul psyllid** | 1988 | |
| **Coffee berry borer** | 1990 | Sri Lanka |
| **Serpentine leaf miner** | 1991 | America |
| **Spiralling whitefly** | 1993–94 | |
| **Coconut mite** | 1997–98 | |
| **Papaya mealybug** | 2008 | |
| **Tomato pin worm** (*Tuta absoluta*) | **2014** | |
| **Rugose spiralling whitefly** | 2016 | |
| **Fall armyworm** | **2018** | America, by way of Africa |
| **Cassava mealybug** | 2020 | |
| *Parthenium*, *Phalaris minor* | 1950s | America, with wheat |

| Domestic quarantine in India is against |
|---|
| Potato wart, banana bunchy top and mosaic, San José scale, codling moth, coffee berry borer, golden nematode, fluted scale, apple scab |

### One-liners: quarantine

- DIP Act: **1914**.
- Plant Quarantine Order: **2003**.
- Phytosanitary certificate comes from the **exporting** country.
- Head office of DPPQ&S: **Faridabad**.
- Potato wart is kept to **Darjeeling hills**.
"""

PESTICIDES = r"""
### Pesticide forms

| Form | Letters | Point |
|---|---|---|
| **Dust** | D or DP | Used dry |
| **Granule** | G or GR | Soil, whorl |
| **Wettable powder** | WP | Mixed with water; keep stirring |
| **Emulsifiable concentrate** | EC | **Milky** with water |
| **Soluble liquid** | SL | Clear |
| **Suspension concentrate** | SC | Fine solid in liquid |
| **Water-dispersible granule** | WG, WDG | Less dust |
| **Seed treatment** | DS, WS, FS | |
| **Fumigant** | | Gas |

[[fig]]

$$\text{Product (kg or L/ha)} = \frac{\text{dose of active ingredient (kg/ha)} \times 100}{\text{strength (\%)}}$$

$$V_1 C_1 = V_2 C_2$$

**Worked example (Spray):** You need 500 L of 0.05% spray from a 35 EC product.

$$\frac{0.05 \times 500}{35} = 0.714 \text{ L}$$

### Groups of insecticides

| Group | Example | Kills by |
|---|---|---|
| **Organochlorine** | **DDT**, BHC, endosulfan | Nerve: sodium channel (DDT), GABA (cyclodiene) |
| **Organophosphate** | Malathion, chlorpyrifos, monocrotophos, dimethoate | Blocks **acetylcholinesterase** |
| **Carbamate** | **Carbofuran**, carbaryl | Blocks acetylcholinesterase (can recover) |
| **Synthetic pyrethroid** | Cypermethrin, deltamethrin | **Sodium channel** |
| **Neonicotinoid** | **Imidacloprid**, thiamethoxam | **Acetylcholine receptor** |
| **Diamide** | **Chlorantraniliprole**, flubendiamide | **Ryanodine receptor** (muscle) |
| **Spinosyn** | Spinosad | Acetylcholine receptor |
| **Insect growth regulator** | Diflubenzuron, buprofezin | Stops **chitin** |
| **Phenylpyrazole** | Fipronil | **GABA** channel |
| **Plant product** | **Azadirachtin** (neem), nicotine, **pyrethrum** (*Chrysanthemum cinerariaefolium*), rotenone | Many |

[[fig]]

- **DDT** was made by **Zeidler (1874)**; its killing power was found by **Paul Müller (1939)**, Nobel Prize **1948**.
- **Rachel Carson** wrote *Silent Spring* in **1962**.

### Fungicides

| Group | Example |
|---|---|
| **Copper** | **Bordeaux mixture**: copper sulphate, lime, water; 1% = **1 : 1 : 100** |
| **Sulphur** | Wettable sulphur: powdery mildew |
| **Dithiocarbamate** | **Mancozeb**, zineb, thiram |
| **Benzimidazole (systemic)** | **Carbendazim** (Bavistin), benomyl |
| **Triazole (systemic)** | Propiconazole, hexaconazole: rust |
| **Acylalanine (systemic)** | **Metalaxyl** (Ridomil): downy mildew, late blight |
| **Oxathiin (systemic)** | **Carboxin** (Vitavax): **loose smut**; first systemic, 1966 |
| **Strobilurin** | Azoxystrobin |
| **Rice blast** | **Tricyclazole** |
| **Antibiotic** | Streptocycline: bacteria |

- **P. M. A. Millardet** made Bordeaux mixture in **1885** in France, against **grape downy mildew**.
- **Waiting period** is the gap between the last spray and harvest. **MRL** is the maximum residue limit.
- Organophosphate poison antidote: **atropine** (with pralidoxime), given by a doctor.

### One-liners: pesticides

- DDT is an **organochlorine**.
- Bordeaux mixture: **Millardet, 1885**.
- First systemic fungicide group: **oxathiins**.
- Neem's active part: **azadirachtin**.
- EC products turn **milky** in water.
- CIB&RC registers pesticides in India.
"""

AFO_REPLACE = {
    "U15.T00.S01": HORT_BASE,
    "U15.T01.S02": PLANTATION,
    "U15.T01.S03": VEGETABLES,
    "U15.T01.S04": SPICES_FLOWERS,
    "U15.T01.S05": PACKAGE,
    "U15.T02.S01": PROTECTED,
    "U15.T02.S03": LANDSCAPE,
    "U15.T02.S04": MEDICINAL,
    "U15.T02.S05": NUTRITION,
    "U16.T00.S01": PROTECTION_BASE,
    "U16.T01.S03": PEST_CLASSES,
    "U16.T02.S02": STORAGE_PESTS,
    "U16.T02.S03": BIOCONTROL,
    "U16.T03.S01": EPIDEMIOLOGY,
    "U16.T03.S02": QUARANTINE,
    "U16.T03.S03": PESTICIDES,
}
AFO_APPEND = {
    "U15.T01.S01": FRUITS,
    "U15.T02.S02": POSTHARVEST,
    "U16.T01.S01": FIELD_INSECTS,
    "U16.T01.S02": ORCHARD_INSECTS,
    "U16.T02.S01": IPM,
}
