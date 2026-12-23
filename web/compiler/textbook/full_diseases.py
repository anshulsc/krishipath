"""Plant disease chapters, written in full from the ICAR e-Course lectures.

Conventions of all afo_* and full_* files: each part is written once and shown in the Prelims
lesson and in the matching Mains lesson. AFO_REPLACE text takes the place of a lesson's general
prose; each [[fig]] line keeps one of that lesson's existing figures, in order. AFO_APPEND text is
added after a lesson's own text. Bold is never mixed with italics inside it.

Used by P04.T01.S11 (rice, wheat, maize, sugarcane, potato, citrus, papaya),
U16.T01.S01 (field crops) and U16.T01.S02 (fruit crops).

Sources: PATH272 lectures 1, 3, 5, 6 (rice, wheat, maize, sugarcane);
PATH371 lectures 1, 5, 6, 11 (citrus, papaya, potato); PATH171 lectures 9
(rusts and smuts), 14 (history), 15 (terms), 22 (principles), 26 (heat),
27 (fungicides); PATH172 (Anguina, Heterodera). Doses in the state guides
already used by the short version were kept.

From general knowledge, not from a lecture: the "why" lines that explain a
symptom, the look-alike tables, newer names (Acidovorax, Dickeya, Leifsonia,
Pectobacterium), and the late blight / Karnal bunt explanations of timing.
Where two sources give different figures, the text shows both.
"""

DISEASE_BASICS = r"""
### What a plant disease is

A **plant disease (पादप रोग)** is a harmful change in the normal working of a plant that goes on for some time. The plant makes less food, moves less water or grows in a wrong shape, and in the end gives less yield or poorer quality.

Two points separate a disease from an injury:

- A disease is a **continuous** irritation. A hailstone or a bite harms the plant once, so that is an **injury**.
- A disease is a **process**. It has steps, and control means breaking one of them.

The cause may be living or non-living.

| | **Biotic (infectious)** | **Abiotic (non-infectious)** |
|---|---|---|
| Cause | Fungus, bacterium, virus, viroid, phytoplasma, nematode, parasitic plant | Lack of a nutrient, too much or too little water, heat, frost, bad soil pH, polluted air |
| Spreads from plant to plant? | Yes | No |
| Pattern in the field | Starts in patches and grows | Often even over the whole field, or follows the soil |
| Example | Blast of rice | **Khaira of rice (zinc deficiency)**, tip burn |

### Words you must know first

| Term | Meaning |
|---|---|
| **Pathogen (रोगजनक)** | The living cause of a disease |
| **Host** | The plant that the pathogen lives on |
| **Parasite** | Takes food from a living host |
| **Saprophyte** | Takes food from dead matter |
| **Obligate parasite** | Lives **only on a living host**: rusts, powdery mildews, downy mildews, viruses |
| **Facultative parasite** | Lives mostly on dead matter but can attack a plant: *Macrophomina*, *Rhizoctonia* |
| **Symptom (लक्षण)** | What the **plant** shows: spot, wilt, rot, mosaic |
| **Sign (चिह्न)** | The **pathogen itself** seen on the plant: powder, ooze, sclerotia |
| **Inoculum** | The part of the pathogen that can start infection, such as spores |
| **Primary inoculum** | Starts the **first** infection of the season |
| **Secondary inoculum** | Is made on the first diseased plants and spreads the disease in the same season |
| **Alternate host** | A plant of **another family** that the pathogen needs to finish its life cycle: barberry for wheat stem rust |
| **Collateral host** | A plant of the **same family** on which the pathogen survives between crops: wild grasses for rice blast |
| **Vector** | An insect or other carrier of the pathogen |
| **Epidemic (epiphytotic)** | A disease that spreads fast over a wide area |
| **Endemic** | A disease that is present every year in one area |

**Exam trap:** Alternate host and collateral host are a favourite pair. **Alternate** means another family and needed for the life cycle. **Collateral** means the same family and used only to survive.

### The disease triangle

Disease appears only when three things meet at the same time:

1. A **susceptible host**, at a stage when it can be attacked.
2. A **virulent pathogen**, in enough number.
3. A **favourable environment**, mainly the right temperature and moisture.

Take away any one side and there is no disease. All control methods work on one of the three sides: a resistant variety changes the host, a fungicide or clean seed cuts down the pathogen, and wider spacing or drainage changes the environment. Some books add **time** as a fourth side.

### How a disease develops: the disease cycle

1. **Survival.** Between crops the pathogen lives in seed, soil, crop residue, weeds or an insect.
2. **Arrival (inoculation).** Wind, water, seed, an insect or a tool brings it to the plant.
3. **Penetration.** It enters through the skin directly, through **natural openings** such as stomata, or through **wounds**. Bacteria and viruses cannot pierce the skin, so they need an opening, a wound or a vector.
4. **Infection.** It begins to take food from the plant.
5. **Incubation period.** The time between infection and the first symptom.
6. **Multiplication.** New spores or cells form on the diseased part.
7. **Spread.** These reach new plants, and the cycle starts again.

| | **Monocyclic disease** | **Polycyclic disease** |
|---|---|---|
| Cycles in a season | One | Many |
| Name in epidemiology | Simple interest disease | Compound interest disease |
| Examples | Loose smut, soil-borne wilts | Rusts, blast, late blight |
| Best control | Cut the **first** inoculum: clean seed, seed treatment | Slow the **spread**: resistant variety, spray |

### Knowing the cause from the symptom

| Group | What you see | How it spreads | Examples |
|---|---|---|---|
| **Fungus and oomycete** | Powder, downy growth, black dots, sclerotia, pustules | Wind, water, seed, soil | Rusts, smuts, blast, late blight |
| **Bacterium** | Water-soaked lesions, **ooze**, rot with bad smell | Rain splash, wounds, planting material | Leaf blight of rice, citrus canker |
| **Virus** | Mosaic, rings, leaf curl, stunting; **no ooze, no powder** | **Insect vectors**, planting material, sometimes touch | Tungro, papaya ringspot |
| **Phytoplasma** | Yellowing, dwarfing, too many thin shoots | Leafhoppers, planting material | Grassy shoot of sugarcane, yellow dwarf of rice |
| **Viroid** | Stunting, bark scaling | Budwood, tools | Exocortis of citrus, potato spindle tuber |
| **Nematode** | Galls, knotted roots, patches of poor growth | Soil, water, galls in seed | Ear cockle and molya of wheat |

**The ooze test.** Cut the edge of a diseased leaf or stem and hold the cut end in clear water. A milky stream means a **bacterium**. A fungus or virus gives no stream.

**Koch's postulates** (Robert Koch, 1876) are the four steps that prove a germ is the cause:

1. The germ is always found with the disease.
2. It is taken out and grown in **pure culture**.
3. Put on a healthy plant, it gives the **same disease**.
4. The **same germ** is taken out again.

Obligate parasites cannot be grown on ordinary culture medium, so step 2 cannot be done for them in the usual way.

### Diseases that changed history

| Year | Event | Cause |
|---|---|---|
| **1845** | **Irish famine**: over a million deaths and mass migration | Late blight of potato, *Phytophthora infestans* |
| 1861 | **Anton de Bary** proves that this fungus causes late blight; he is the **father of modern plant pathology** | |
| 1865 | De Bary shows that wheat stem rust needs **two hosts** | *Puccinia graminis tritici* |
| 1869 | Coffee rust ruins coffee in Ceylon, and planters turn to tea | *Hemileia vastatrix* |
| **1885** | **Millardet** of France gives **Bordeaux mixture** for downy mildew of grape | |
| 1914 | India passes the Destructive Insects and Pests Act | |
| 1918 | **E. J. Butler** writes *Fungi and Disease in Plants*; he is the father of plant pathology in India | |
| **1943** | **Bengal famine**: brown spot of rice was one of the causes | *Helminthosporium oryzae* |

"""

RICE = r"""
### Blast of rice (झोंका रोग)

**Cause.** Fungus *Pyricularia oryzae* (also *P. grisea*). Its sexual stage is *Magnaporthe grisea* (*M. oryzae*). The spores (conidia) are pear-shaped and usually **three-celled**.

**Symptoms.** It attacks at every stage and on every part above the ground, so it has three names:

- **Leaf blast:** small bluish-green flecks grow into **spindle or eye-shaped spots** with a **grey centre and dark brown margin**. The spots join and the leaf dries. A badly hit nursery looks **burnt**.
- **Node blast:** the node turns black and breaks, and everything above it dies.
- **Neck blast (rotten neck):** the stalk below the panicle turns brownish-black. If this happens early the grain does not fill; if late, it fills only in part. The panicle bends or breaks at the neck.

**Why neck blast is the worst.** All food for the grain passes through the neck. One spot there cuts off the whole panicle, while a leaf spot harms only one leaf. Total loss is put at **30 to 61%**, depending on the stage of attack.

**Disease cycle.** The fungus lives in infected straw and seed and on grasses such as *Panicum repens*, *Echinochloa crus-galli* and *Leersia hexandra*. Wind carries the spores to the leaf. A lesion shows about **4 days** later, and new spores are ready in as few as **6 days**. A few scattered spots therefore become an epidemic within weeks.

**Weather and conditions that help.** Cool nights of **15 to 20 °C**, humidity of **93 to 99%**, long dew, cloudy days with drizzle, and **too much nitrogen**. Nitrogen makes leaves soft and the crop dense, so leaves stay wet for longer.

**Forecasting.** Blast is expected when the minimum night temperature is **20 to 26 °C** with humidity of **90% or more for a week** at the seedling, tillering or neck-emergence stage. Japan made the first model, **BLAST**; later models are BLASTAM, PYRICULARIA, PYRIVIEW, EPIBLA and PBLAST.

**Management.**

1. Grow resistant varieties such as IR 64, IR 20, CO 47, ADT 36 and ASD 18. IR 50 and TKM 6 are highly susceptible.
2. Remove grasses from bunds and channels.
3. Give nitrogen in **split doses**, not more than needed.
4. Treat seed with tricyclazole, carbendazim, captan or thiram at 2 g/kg, or with *Pseudomonas fluorescens* at 10 g/kg.
5. Spray **tricyclazole 75 WP at 500 g/ha** at the first spots and again when the neck comes out.

### Brown spot of rice (भूरा धब्बा)

**Cause.** Fungus *Bipolaris oryzae* (older names *Helminthosporium oryzae*, *Drechslera oryzae*); sexual stage *Cochliobolus miyabeanus*. It makes a toxin called **ophiobolin**.

**Symptoms.** Small spots on the leaf and glumes grow into **oval, dark brown spots with a yellow halo**, about the size and shape of a **sesame seed**. Seedlings die and the nursery looks scorched. Dark spots on the glumes discolour the grain, which then germinates badly and weighs less.

**Disease cycle.** Infected **seed** and stubble start the disease, and the fungus stays alive in them for **2 to 3 years**. Wind spreads the spores. *Leersia* and *Echinochloa* are collateral hosts.

**What helps it.** Warmth of **25 to 30 °C** with humidity above 80%. It is known as a disease of **poor soil and hungry plants**: fields short of potash, silica or other nutrients, and crops under drought. The e-Course adds that too much nitrogen also makes it worse, so the word to remember is **unbalanced** nutrition.

**Management.** Clean seed; thiram or captan at 4 g/kg seed; **balanced manuring** and slow-release nitrogen; removal of residue; mancozeb at 2 kg/ha when spots increase, repeated after 15 days.

**Exam trap:** Blast has **spindle-shaped spots with a grey centre** and likes **cool nights and high nitrogen**. Brown spot has **oval spots with a yellow halo** and likes **poor soil**. The Bengal famine goes with **brown spot**, not blast.

### Sheath blight of rice (पर्णच्छद झुलसा)

**Cause.** Fungus *Rhizoctonia solani*; sexual stage *Thanatephorus cucumeris*. It makes no asexual spores. It lives and spreads as **sclerotia**, small hard brown balls.

**Symptoms.** Oval **greenish-grey spots on the leaf sheath near the water line**, from tillering to heading. The centre turns greyish white with a dark brown border. The spots join, climb up to the flag leaf and look like a **snake skin**. Lower grains stay poorly filled.

**Disease cycle.** Sclerotia stay alive about **20 months in dry soil** but only 5 to 8 months in wet soil. They **float**, reach the sheath at the water line and germinate there. Irrigation water moves them from field to field.

**What helps it.** Heat of **30 to 32 °C**, humidity of **96 to 97%**, **close planting** and heavy nitrogen. This is why the disease grew with dwarf, high-input varieties: a thick canopy keeps the sheath wet.

**Management.** Wider spacing; less nitrogen; deep summer ploughing; no flow of water from a diseased field to a healthy one; neem cake at 150 kg/ha or farmyard manure at 12.5 t/ha; *P. fluorescens* at 2.5 kg/ha in soil 30 days after transplanting; carbendazim at 500 g/ha. Tolerant varieties are Mansarovar, Swarnadhan and Pankaj.

### Sheath rot of rice

**Cause.** Fungus *Sarocladium oryzae*.

**Symptoms.** Only the **topmost (flag leaf) sheath**, which wraps the young panicle, is attacked. Irregular greyish-brown spots grow over it. The panicle **stays inside or comes out only half**, rots, and shows white powder inside the sheath.

**What helps it.** Close planting, high nitrogen, 25 to 30 °C, and wounds made by leaf folder, brown planthopper and mites.

**Management.** Carbendazim at 500 g/ha or mancozeb at 2 kg/ha at the **boot leaf stage** and 15 days later; gypsum at 500 kg/ha in two splits; neem seed kernel extract 5%.

**Memory aid:** Sheath **blight** begins at the **bottom**, near the water. Sheath **rot** is at the **top**, around the panicle.

### False smut of rice (मिथ्या कंडुआ)

**Cause.** Fungus *Ustilaginoidea virens*. It is not a true smut, which gives the disease its name.

**Symptoms.** A few single grains in the panicle turn into **velvety balls**, first orange-yellow and later **olive-green to black**. Only a few grains are hit, so the direct loss is small, but the grain sample is spoiled.

**Disease cycle.** Spores from sclerotia start the disease and airborne chlamydospores spread it at heading. Wild rice and grasses also carry it. **Rain and cloudy weather at flowering** help it. Hybrid rice under high nitrogen suffers more.

**Management.** Propiconazole at 500 ml/ha at the boot leaf stage and at 50% flowering; the spray must come **before** the balls are seen. Farmers once took it as a sign of a good crop, so it is called **Lakshmi disease**.

### Bakanae or foot rot of rice

**Cause.** Fungus *Fusarium moniliforme*; sexual stage *Gibberella fujikuroi*.

**Symptoms.** Diseased seedlings are pale, thin and **much taller** than the others. *Bakanae* is Japanese for "foolish seedling". In the field the tillers are tall with **roots coming from the upper nodes**. Plants die before heading or give empty grains.

**Why the plant grows tall.** The fungus makes a growth substance. **Kurosawa** in Japan studied it in **1926**, and that work led to the discovery of the plant hormone **gibberellin**.

**Management.** It is carried on the **outside of the seed**, so seed treatment works well: carbendazim, thiram or captan at 2 g/kg.

### Stem rot, udbatta and other fungal diseases of rice

**Stem rot** (*Sclerotium oryzae*). Small black lesions form on the outer sheath near the water and go inward. The stem rots and lodges, and many **shiny black sclerotia** lie inside it. The sclerotia float, and some live up to **6 years** in the field. Drain the field, burn the stubble, plough deep and use balanced fertiliser.

**Udbatta** (*Ephelis oryzae*). The whole panicle becomes one hard, straight, grey-black **stick like an incense stick (agarbatti)**, because fungal threads glue the branches together. It is carried **inside the seed**, so hot water is used. The e-Course gives 45 °C for 10 minutes; a state guide gives 50 to 54 °C for 10 minutes.

**Stackburn** (*Trichoconis padwickii*). Round spots with a dark margin and many tiny dots in a pale centre, on leaves and grain. Treat seed with thiram or captan at 2 g/kg, or hot water at 54 °C for 15 minutes.

**Bunt or kernel smut** (*Tilletia barclayana*). Black powder bursts out of a few grains at ripening. Spores live up to 3 years in stored grain.

**Narrow brown leaf spot** (*Cercospora janseana*). Short, thin brown lines on the leaf late in the season.

**Grain discolouration.** Many fungi together turn grains red, orange, pink or black in cloudy, humid weather at heading. Spray carbendazim + mancozeb (1:1) at 0.2% at the boot leaf stage and at 50% flowering, and store grain at **13.5 to 14% moisture**.

### Bacterial leaf blight of rice (जीवाणु झुलसा)

**Cause.** Bacterium *Xanthomonas oryzae* pv. *oryzae*: a Gram-negative rod with **one flagellum at the end**, forming yellow colonies.

**Symptoms.**

- **Kresek phase:** 1 to 2 weeks after transplanting, whole seedlings wilt and die. The bacteria enter through **cut leaf tips** and spread inside the plant.
- **Leaf blight phase:** water-soaked lines near the leaf edge grow into **straw-yellow stripes with a wavy margin**, from the tip downwards.
- In the early morning **milky drops** stand on young lesions and dry into a white crust. A cut leaf held in water gives a turbid stream.

**Disease cycle.** The bacteria survive in stubble and on grasses such as *Leersia*. The e-Course treats seed as a weak source, since the bacteria die quickly when seed is soaked. **Irrigation water, rain and storms** spread the disease.

**What helps it.** **Clipping the seedling tips** at transplanting, flooding, strong wind with rain, 25 to 30 °C, and **late top dressing of nitrogen**.

**Management.**

1. Resistant varieties; IR 20 and TKM 6 are the e-Course examples. **Improved Samba Mahsuri** and **Improved Pusa Basmati 1** carry *Xa* resistance genes added by marker-assisted selection.
2. Do not clip seedlings and do not flood the field.
3. Balanced nitrogen; drain the field when the disease appears.
4. Streptomycin + tetracycline mixture at 300 g with copper oxychloride at 1.25 kg/ha.

**Caution:** The use of streptomycin and tetracycline on crops is now being ended in India. The dose above is for exam study; follow the present label.

**Bacterial leaf streak** (*X. oryzae* pv. *oryzicola*) gives thin, **see-through streaks between the veins** with small yellow beads of ooze. Its margin is straight, not wavy. Control is the same.

### Tungro of rice (टुंग्रो)

**Cause.** Two viruses working together:

| | **RTBV** | **RTSV** |
|---|---|---|
| Full name | Rice tungro **bacilliform** virus | Rice tungro **spherical** virus |
| Shape | Rod-like | Round |
| Genome | **ds DNA** | **ss RNA** |
| Work | Gives the **symptoms** | **Helps transmission**; alone it shows little |

**Why both are needed.** The leafhopper can pick up the spherical virus alone. It can carry the bacilliform virus only when the spherical one is present, so RTSV is called the **helper virus**.

**Symptoms.** Stunted plants with few tillers and **yellow to orange leaves**, starting from the tip; rusty spots on older leaves; small, half-empty panicles.

**Spread.** By the **green leafhopper**, *Nephotettix virescens*, in a **semi-persistent** way. Ratoons and stubble keep the virus between crops.

**Management.** Tolerant varieties; removal of stubble and weeds; light traps to watch the hopper; control of hoppers in the **nursery** and at 15 and 30 days after transplanting; neem oil 3% or neem seed kernel extract 5%.

### Other virus and phytoplasma diseases of rice

| Disease | Cause | Vector | How it looks |
|---|---|---|---|
| **Grassy stunt** | Virus | **Brown planthopper** (*Nilaparvata lugens*), persistent | Very short plant with **too many tillers**, narrow pale leaves with rusty spots |
| **Ragged stunt** | Virus | Brown planthopper, persistent | **Torn, ragged leaf edges**, swellings on veins |
| Rice dwarf | Virus | Leafhoppers; passes through the **eggs** | Stunting, white specks in lines along the veins |
| **Yellow dwarf** | **Phytoplasma** | *Nephotettix* leafhoppers | Whitish-green soft leaves, many tillers, mostly no grain |

**Exam trap:** Tungro is carried by the **green** leafhopper; grassy stunt and ragged stunt by the **brown** planthopper. "Hopper burn" is feeding damage by the brown planthopper, not a virus.

**Exam trap:** **Khaira** of rice is **zinc deficiency**, found by **Y. L. Nene** at Pantnagar in 1966. It is not caused by a pathogen and is corrected with zinc sulphate at 25 kg/ha, or a spray of 5 kg zinc sulphate with 2.5 kg slaked lime in 1,000 litres of water per hectare.

"""

WHEAT = r"""
### The three rusts of wheat (गेरुई या रतुआ)

Rusts are the most important diseases of wheat in the world. All three are **obligate parasites** of the genus *Puccinia*, and all are spread by **wind**.

| | **Black or stem rust** | **Brown or leaf rust** | **Yellow or stripe rust** |
|---|---|---|---|
| Hindi | काला रतुआ | भूरा रतुआ | पीला रतुआ |
| Pathogen | *Puccinia graminis tritici* | *Puccinia triticina* (*recondita*) | *Puccinia striiformis* |
| Main place | **Stem**, sheath, also leaf | **Leaf blade** | **Leaf**, also glumes |
| Pustule | Large, long, reddish-brown; torn skin around it | Small, **round, orange**, **scattered** | Small, **yellow, in lines** like stitches |
| Later stage | Black | Black and shiny, skin not broken | Dull black lines |
| Weather | Warmest of the three | 15 to 20 °C | **Coolest**, below 10 °C at night |
| Alternate host | **Barberry** (*Berberis*) | *Thalictrum* | Not needed in India |
| Worst area in India | South and centre | All zones | **North-western plains and hills** |

**How they harm.** Each pustule bursts the skin of the leaf or stem. The plant loses water and green area, and the fungus takes sugar that should go to the grain. A heavy attack on the **flag leaf** shortens grain filling and gives small, shrivelled grain. Stem rust also weakens the stem, so the crop lodges.

### Life cycle of stem rust

*Puccinia graminis tritici* has **five kinds of spores** and needs **two hosts**. A rust with all five stages is **macrocyclic**; one that needs two hosts is **heteroecious**.

| Stage | Structure | Spore | Host | Work |
|---|---|---|---|---|
| **0** | Pycnium (spermagonium) | Pycniospore | Barberry, **upper** leaf side | Mating |
| **I** | Aecium | Aeciospore | Barberry, **lower** leaf side | Goes to wheat |
| **II** | Uredium | **Uredospore** | Wheat | **Repeats every week or so**; causes the epidemic |
| **III** | Telium | **Teliospore**, two-celled, black | Wheat | Resting stage at the end of the season |
| **IV** | Basidium | Basidiospore | Forms on soil or straw | Goes to barberry |

**What happens in India.** The barberry of our hills plays **no real part** in the cycle. Summer in the plains is too hot for uredospores, so they die there. The rusts live through summer on **self-sown wheat and summer crops in the hills**, and winds bring the uredospores to the plains in the next season. This is why rust often shows first near the hills.

**Key fact:** The complete cycle from infection to new uredospores can take only **7 days** in good weather. That is what makes rust a polycyclic, "compound interest" disease.

### Management of wheat rusts

1. **Resistant varieties** are the main method. The fungus keeps forming new **races**, so a variety can lose its resistance after some years; new varieties must keep coming, and one variety must not cover a whole region.
2. **Timely sowing**, so that the grain fills before the weather turns warm and rust builds up.
3. No excess of nitrogen, since soft growth is attacked more.
4. Watch the crop from January in the north-west for yellow rust. Yellow powder that comes off on the finger or on white clothes confirms it.
5. Spray **propiconazole 25 EC at 0.1%** (1 ml/L) at the first patches and repeat after about 15 days if needed. Older texts give zineb at 2.5 kg/ha.

**Weather for yellow rust:** night 7 to 13 °C, day 15 to 24 °C and humidity of 85 to 100%.

**Exam trap:** "Yellow leaves" are not always yellow rust. In nitrogen shortage the leaf is evenly yellow and **no powder** comes off on the finger.

### Loose smut of wheat (अनावृत कंडुआ)

**Cause.** Fungus *Ustilago tritici* (*U. nuda tritici*).

**Symptoms.** Nothing can be seen until the ear comes out. The diseased ear comes out **earlier** than healthy ones, and in place of grains and glumes it is a mass of **olive-black powder** under a thin silver-grey skin. The skin breaks, the wind blows the powder away, and only the **bare central stalk (rachis)** is left.

**Disease cycle, step by step.**

1. Spores from a smutted ear blow to healthy ears that are **in flower**.
2. They germinate on the flower, and the fungus enters the young **embryo**.
3. The grain looks fully normal and is kept as seed. The fungus **sleeps inside the embryo**.
4. When this seed is sown, the fungus grows up with the growing point of the plant.
5. It replaces the ear with spores, just when other plants are flowering.

There is one cycle in a year, so it is **monocyclic**. Rain, high humidity and mild weather at flowering help infection.

**Why ordinary seed dressing fails.** A contact fungicide such as thiram stays on the outside, while this fungus sits deep **inside** the embryo. Only something that goes in can reach it: heat or a **systemic** fungicide.

**Management.**

- **Carboxin (Vitavax)** at 2 to 2.5 g/kg seed, or tebuconazole at 1 g/kg.
- **Hot water:** soak seed in cold water at 20 to 30 °C for about 5 hours to wake the fungus, then dip in hot water at **50 to 54 °C for 10 minutes**. A small mistake kills the seed.
- **Solar heat method of Luthra:** soak seed in water for **4 hours** in the morning on a hot, clear day in May or June, then spread it in the sun for **4 hours** in the afternoon and dry it well. It works on the same idea and is safe for large lots.
- In the seed crop, cover smutted ears with a bag, cut them and bury or burn them.

### Karnal bunt of wheat (करनाल बंट)

**Cause.** Fungus *Tilletia indica* (*Neovossia indica*). It was first found at **Karnal in Haryana in 1931 by Mitra**. It is also called partial bunt.

**Symptoms.** Only **a few grains in an ear**, and usually only **part of each grain**, turn into black powder, mostly along the groove. It is hard to see in the field and is mostly found after threshing. The grain smells of **rotten fish**, because the fungus makes **trimethylamine**.

**Disease cycle.** Spores fall to the soil at harvest and live there for years. They germinate near the soil surface when the crop is at heading, and the small secondary spores reach the ear through air and rain splash. **Cloudy, humid weather with light rain at ear emergence** helps. So the disease comes from **soil and seed**, but the infection takes place at the **ear**.

**Why it matters more than its yield loss.** The yield loss is small. But flour from grain with even about 3% bunted kernels smells and tastes bad, and many countries refuse wheat with this disease. It is therefore a **quarantine** problem.

**Management.** Disease-free seed; seed dressing; rotation; no irrigation at heading when rain is expected; **propiconazole 25 EC at 0.1%** at ear emergence in the seed crop.

### Hill bunt, flag smut and the smut comparison

**Hill bunt or stinking smut** (*Tilletia caries*, *T. foetida*). The fungus enters the **young seedling**, 8 to 10 days old, from spores on the **outside** of the seed. **All** grains of the ear become dark balls full of powder with a fishy smell. It needs cool soil of 18 to 20 °C, so in India it is found only in the **northern hills**. Treat seed with carboxin or carbendazim at 2 g/kg, and sow shallow.

**Flag smut** (*Urocystis agropyri*, also *U. tritici*). Grey-black **stripes along the leaf** and sheath burst and show powder; leaves twist and hang, and the plant may give no ear. It comes from both seed and soil, and spores live over **10 years**. Treat seed with carboxin at 2 g/kg.

| | **Loose smut** | **Karnal bunt** | **Hill bunt** | **Flag smut** |
|---|---|---|---|---|
| Part hit | **Whole ear** | **Few grains, partly** | All grains | **Leaf** |
| Powder | Open, blown away | Partly covered | Covered by the grain skin | In stripes under the skin |
| Smell | None | **Fishy** | **Fishy** | None |
| Carried | **Inside seed (embryo)** | Soil and seed | Outside of seed | Seed and soil |
| Infection at | **Flower** | **Ear emergence** | Seedling | Seedling |
| Main control | Carboxin, solar heat | Propiconazole spray | Seed dressing | Seed dressing |

### Other fungal diseases of wheat

**Powdery mildew** (*Blumeria graminis tritici*, older *Erysiphe graminis*). Greyish-white **flour-like growth** on the leaf, sheath and ear; later small black dots (cleistothecia) form in it. The fungus stays on the surface and sends suckers (haustoria) into the skin cells. It likes 20 to 21 °C and a dense crop. Spray **wettable sulphur at 0.2%** or carbendazim at 500 g/ha.

**Leaf blight and spot blotch** (*Alternaria triticina*, *Bipolaris sorokiniana*). Reddish-brown oval spots with a yellow margin that join and dry the leaf. It is a disease complex of the **warm, humid eastern plains** at about 25 °C and hits late-sown wheat. Use clean seed and seed treatment, and spray mancozeb at 2 kg/ha or propiconazole.

**Foot rot** (*Pythium graminicola*). Roots turn brown and seedlings pale in wet soil. Drain the field and rotate crops.

**Head blight or scab** (*Fusarium* species). Some spikelets turn white early, with **pink growth**, after wet weather at flowering. The grain can contain a toxin (DON).

### Nematode diseases of wheat

**Ear cockle, sehun or mamni** (*Anguina tritici*). Leaves are twisted and the ear is short and stays green longer. In place of grains there are hard, dark **galls**, each holding thousands of sleeping young nematodes. They stay alive in a dry gall for up to **28 years**. Galls sown with the seed soak up water, the nematodes climb to the growing point and enter the flowers.

*Control:* put the seed in **plain water or 2% salt water**; the light galls float. Skim them off and burn them, then wash and dry the seed.

**Tundu or yellow ear rot.** The bacterium *Rathayibacter tritici* (older *Corynebacterium tritici*) works **together with the ear-cockle nematode**, which carries it to the growing point. A **bright yellow slime** covers the twisted ear. Remove the galls and tundu goes too, since the bacterium cannot enter alone.

**Molya** (cyst nematode *Heterodera avenae*). Patches of short, yellow plants with few tillers; roots are short, **bunched and bushy**, with small white cysts that later turn brown. It is found in the light soils of **Rajasthan and Haryana**. Rotate with mustard, gram, carrot or fenugreek, since it lives only on cereals, and plough deep two or three times in May and June.

"""

MAIZE = r"""
### Leaf blights of maize (झुलसा)

| | **Turcicum (northern) leaf blight** | **Maydis (southern) leaf blight** |
|---|---|---|
| Pathogen | *Exserohilum turcicum* (*Helminthosporium turcicum*) | *Bipolaris maydis* (*Helminthosporium maydis*) |
| Spot | **Long, cigar-shaped**, grey-green to tan, several centimetres | **Small, spindle-shaped or oval**, straw colour with brown margin |
| Weather | **Cool and humid**, 18 to 27 °C; hills and rabi crop | **Warm and humid**, 20 to 30 °C; plains in kharif |

**Symptoms.** Spots begin on the lower leaves as small yellowish dots, grow and join, and the plant looks burnt. An olive-green velvety layer of spores forms on the spot.

**Disease cycle.** The fungus lives in crop residue and seed. Wind spreads the spores, which need **free water on the leaf** to germinate. It also attacks sorghum and several grasses.

**Management.** Resistant hybrids; removal of residue; captan or thiram at 4 g/kg seed; **mancozeb at 2 to 2.5 g/L** at the first spots, repeated after 10 to 15 days.

**Key fact:** In **1970** southern leaf blight destroyed about 15% of maize in the USA. Most hybrids then had the same **Texas (T) cytoplasm** for male sterility, and **race T** of the fungus attacked exactly that. It is the standard example of the danger of **genetic uniformity**.

### Downy mildews of maize (मृदुरोमिल आसिता)

These are caused by **oomycetes**, not true fungi, and all of them are obligate parasites.

| Disease | Pathogen |
|---|---|
| Sorghum downy mildew | *Peronosclerospora sorghi* |
| Philippine downy mildew | *Peronosclerospora philippinensis* |
| Sugarcane downy mildew | *Peronosclerospora sacchari* |
| **Brown stripe downy mildew** | *Sclerophthora rayssiae* var. *zeae* |
| **Crazy top** | *Sclerophthora macrospora* |

**Symptoms.** Pale yellow or white **stripes along the leaf**; short, bushy plants; **white downy growth**, best seen on the lower side of the leaf in the early morning. In crazy top the tassel turns into a **bunch of small leaves**.

**Disease cycle.**

1. Thick-walled **oospores** wait in the soil, for up to 10 years.
2. When soil is above 20 °C, they germinate in answer to substances from maize roots and enter the seedling. The plant becomes diseased **as a whole (systemic)**.
3. **At night**, sporangia form on wet leaves. They are thin, live only a few hours and travel only a few hundred metres, but they infect many neighbours.
4. Near the end of the season new oospores form and fall with the leaves.

**What helps it.** Humidity of 90% and drizzle. **Young plants** in the first weeks are the most easily attacked.

**Management.** Deep ploughing; rotation with **pulses**; early roguing; **metalaxyl at 6 g/kg seed**; metalaxyl + mancozeb spray at 1 kg/ha on the 20th day; early sowing before the rains; resistant hybrids.

### Stalk rots of maize (तना सड़न)

| | **Charcoal rot** | **Bacterial stalk rot** |
|---|---|---|
| Cause | Fungus *Macrophomina phaseolina* | Bacterium *Dickeya zeae* (*Erwinia chrysanthemi* pv. *zeae*; *E. dissolvens* in older texts) |
| Weather | **Hot and dry** soil after flowering | **Hot and wet**, waterlogged field |
| Stalk | Pith is **shredded**, with fine **black dots** (sclerotia) like charcoal powder | Lower internodes are **soft, water-soaked** and smell of fermentation |
| Plant | Dries early and breaks near the ground | Falls over suddenly while still green |
| Spread | Soil; sclerotia live over 16 years; attacks sorghum, pulses and many other crops | Soil and wounds; stem borers help it |
| Control | **Irrigate from flowering to grain filling**; potash at 80 kg/ha; long rotation; seed treatment at 2 g/kg | **Drainage**; ridge sowing; no wounds; bleaching powder in the soil |

**Exam trap:** Charcoal rot is a disease of **drought**, bacterial stalk rot of **standing water**. Both make the plant fall, so the water condition decides the answer.

### Rust, smuts and other diseases of maize

**Common rust** (*Puccinia sorghi*). Cinnamon-brown powdery pustules on **both sides** of the leaf, turning black later. The alternate host is *Oxalis*. It likes cool, humid weather. Remove *Oxalis* and spray mancozeb at 2 kg/ha.

**Head smut** (*Sphacelotheca reiliana*). The **tassel and cob** become large black masses. It comes from the soil. Remove the plants and treat the seed.

**Common smut** (*Ustilago maydis*). Pale, shining **galls** on the cob, stem or leaf burst into black powder. In Mexico young galls are eaten as *huitlacoche*.

**Banded leaf and sheath blight** (*Rhizoctonia solani* f. sp. *sasakii*). Pale and dark **bands** cross the sheath from the ground upward. Strip the lower leaves that touch the soil, and keep the field drained.

**Brown spot** (*Physoderma maydis*). Many tiny brown spots in bands on the leaf and midrib in warm, wet weather.

**Mosaic.** Pale spots that join into stripes. The e-Course names a leafhopper, *Peregrinus maidis*, as the vector; other maize mosaics are spread by aphids.

**Corn stunt** (*Spiroplasma kunkelii*). A **wall-less bacterium** spread by the corn leafhopper; short, reddened plants with many small ears.

"""

SUGARCANE = r"""
### Red rot of sugarcane (लाल सड़न)

Red rot is called the **cancer of sugarcane**. It has thrown out one good variety after another in north India.

**Cause.** Fungus *Colletotrichum falcatum*; sexual stage *Glomerella tucumanensis* (*Physalospora tucumanensis*). Spores are **sickle-shaped**; *falcatum* means sickle-like. They form in small black bodies (acervuli) with stiff hairs.

**Symptoms.**

1. The **third or fourth leaf** from the top turns yellow and dries from the tip along the margins. Then the whole crown dries.
2. **Split the cane along its length.** The inside is **red, crossed by white patches**. This is the sure sign.
3. The cut cane smells **sour, like alcohol**, because sugar is fermenting.
4. Later the pith becomes hollow with grey-white growth, the rind shrinks, and black dots break through it.
5. Small blood-red spots, later with a straw-coloured centre, lie along the **midrib**.

**Loss.** Fewer canes, less weight and much less sucrose. The fungus turns sucrose into glucose and fructose, so the sugar in the juice does not crystallise well.

**Disease cycle.** The main source is the **infected sett**. The fungus also stays in stubble and soil. Irrigation water, rain splash and cutting tools spread it in the field. It enters through cut ends, insect holes and root buds.

**What helps it.** Growing cane after cane, **repeated ratooning**, **waterlogging** and borer wounds.

**Management.**

1. Resistant varieties. Healthy setts from a three-tier seed programme: breeder, foundation and commercial nurseries.
2. Reject any sett with red colour at the cut end.
3. Dip setts in carbendazim 0.1% for 15 minutes.
4. **Heat treatment:** aerated steam at 52 °C for 4 to 5 hours, or moist hot air at **54 °C** for 2 hours. Heat cannot fully clean setts that are deeply infected.
5. Dig out and burn diseased clumps; keep water from flowing out of the field.
6. **No ratoon** from a diseased crop. Rotate with **rice** and green manure.

**Why fungicides fail in standing cane.** The fungus lives inside a thick, waxy stalk where a spray cannot reach. That is why the whole effort goes into the sett, the variety and the rotation.

### Whip smut of sugarcane (कंडुआ)

**Cause.** Fungus *Sporisorium scitamineum* (*Ustilago scitaminea*).

**Symptoms.** The growing point becomes a long, black, dusty **whip**, from a few centimetres to over a metre, first covered by a thin white skin. Before the whip, plants look **thin and grassy** with narrow, stiff, upright leaves. Every tiller of the clump may give a whip.

**Disease cycle.** Infected setts start it. Wind blows spores from the whips onto the **buds** of standing cane, which becomes the seed of next year. Spores can live in soil for up to 10 years. **Dry weather at tillering** and continuous ratoons favour it.

**Management.** Healthy setts; hot water at **50 °C for 30 minutes** or 52 °C for 18 minutes; collect each whip **in a bag before cutting**, then boil it for an hour, so that spores do not fly; no ratoon when more than **10%** of the clumps are diseased; red gram as a companion crop; resistant varieties.

### Sett rot and wilt of sugarcane

**Sett rot or pineapple disease** (*Ceratocystis paradoxa*). It attacks the **planted sett** within 2 to 3 weeks, through the cut ends. The inside turns red, then brownish-black and hollow, and smells of **ripe pineapple**. Buds do not sprout and gaps are left in the field. Heavy, wet soil at 25 to 30 °C and long rain after planting help it. Dip setts in carbendazim 0.05% for 15 minutes, plant setts with 3 or 4 buds, and drain the field.

**Wilt** (*Cephalosporium sacchari*, *Fusarium sacchari*). Canes of 4 to 5 months dry in groups. The midribs turn yellow while the blade is still green. The cut cane is **dirty red to purple, without white patches**, and hollow in a **boat or spindle shape** between nodes. The cane is light. **Dry soil**, high day temperature of 30 to 35 °C, alkaline soil and too much nitrogen favour it. Use healthy setts, irrigate on time, avoid ratoons, and dip setts in carbendazim 0.05%, or in boron or manganese at 40 ppm for 10 minutes.

**Exam trap:** Red rot and wilt both redden the cane. White cross patches with a sour smell mean **red rot**. No white patches and a hollow, light cane mean **wilt**. Red rot likes **waterlogging**; wilt likes **drought**.

### Grassy shoot and ratoon stunting

**Grassy shoot disease (GSD).** Cause: a **phytoplasma** in the phloem. About two months after planting the clump gives a crowd of **thin, pale to white, grass-like tillers**. Millable canes hardly form. It travels in setts and by sap-sucking insects: the e-Course names aphids, and other texts name leafhoppers.

**Ratoon stunting disease (RSD).** Cause: a bacterium of the xylem, *Leifsonia xyli* subsp. *xyli* (*Clavibacter xyli*). There is **no clear outer sign**, only short, thin canes and a ratoon that gets poorer each year. Inside a slit mature cane, **orange-red dots** lie at the nodes. The **cutting knife** spreads it from cane to cane.

**Control of both.** Heat treatment of setts, since neither can be cured in the field:

| Method | Temperature and time given in the sources |
|---|---|
| Hot water | 50 °C for 2 hours, or 52 °C for 1 hour |
| Hot air | 54 °C for 8 hours |
| **Moist hot air** | **54 °C for 2 to 4 hours** |

Then plant the treated setts in a clean seed nursery, dig out diseased clumps, and dip knives in a disinfectant.

### Bacterial, viral and minor diseases of sugarcane

| Disease | Cause | How to know it |
|---|---|---|
| **Red stripe and top rot** | Bacterium *Acidovorax avenae* (*Pseudomonas rubrilineans*) | Thin **red stripes** along young leaves; the top rots and smells foul |
| **Gummosis** | Bacterium *Xanthomonas axonopodis* pv. *vasculorum* | **Yellow gum** comes out of the cut cane |
| **Leaf scald** | Bacterium *Xanthomonas albilineans* | White **pencil lines** down the whole leaf, then it dries as if burnt; side buds sprout |
| **Mosaic** | Virus; aphids and setts | Pale and green patches on young leaves |
| **Rust** | *Puccinia melanocephala*, *P. kuehnii* | Long yellow to brown pustules on the leaf |
| **Pokkah boeng** | *Fusarium* species | Young top leaves are pale at the base, twisted and short |
| Eye spot | *Helminthosporium sacchari* | Eye-shaped spots |
| White leaf | Phytoplasma | Pure white leaves |

"""

POTATO = r"""
### Late blight of potato (पछेती झुलसा)

**Cause.** *Phytophthora infestans*, an **oomycete** (water mould), not a true fungus. Its name means "plant destroyer". Its threads have no cross walls (coenocytic) and its wall has cellulose, so fungicides that act only on true fungi, such as carbendazim, do not work on it.

**Symptoms.**

- **Leaf:** water-soaked pale green patches at the tip and edges turn purple-brown and then **black**. In humid weather a **white cottony ring** grows on the **lower side**, around the edge of the patch.
- **Stem:** brown-black patches at the nodes; the stem breaks there.
- **Tuber:** purplish-brown sunken areas; when cut, **rusty brown rot** goes from the skin toward the centre.
- A whole field can turn black and smell bad within a week.

**Disease cycle.**

1. The fungus sleeps in **infected seed tubers** in the cold store.
2. A few tubers give diseased shoots.
3. **Sporangia** form on them at night and are carried by wind and rain.
4. In **cool water** a sporangium bursts into 6 to 12 swimming **zoospores**; in warmer water it germinates directly.
5. Rain washes spores into the soil, where they infect tubers near the surface.

**Weather.** Temperature of **10 to 25 °C** with nights about 10 °C, humidity above **90%**, clouds and light rain for a few days. These are the older **Dutch rules** for forecasting:

- night temperature below the dew point for 4 hours or more;
- minimum temperature of 10 °C or above;
- clouds on the next day;
- rain of at least **0.1 mm** in the next 24 hours.

**JHULSACAST** is the Indian computer model for western Uttar Pradesh. *P. infestans* has two mating types, **A1 and A2**; both are needed to form the long-lived oospores.

**Management.**

1. Healthy seed tubers; throw away and bury rotten ones.
2. Resistant varieties, such as Kufri Jyoti in its early years, Kufri Badshah, Kufri Girdhari and Kufri Himalini. The e-Course lists Kufri Naveen, Kufri Jeevan, Kufri Alankar, Kufri Khasi Garo and Kufri Moti.
3. **High ridges** (10 to 15 cm of soil cover), so that spores do not reach the tubers.
4. **Before** the disease: **mancozeb** 0.2% as a protective spray when the canopy closes or the weather warns.
5. **After** it appears: a systemic mixture such as **metalaxyl + mancozeb** or cymoxanil + mancozeb. Change the group between sprays, since resistance to metalaxyl is common.
6. Stop irrigation in bad weather. **Cut or kill the haulm** when most of the leaves are lost, and harvest 10 to 15 days later when the skin is firm.

### Early blight of potato (अगेती झुलसा)

**Cause.** Fungus *Alternaria solani*. Its spores are club-shaped with a **long beak**, and have cross walls in both directions.

**Symptoms.** Small, dry, brown, **angular spots with rings inside each other**, like a **target board**, on the **older, lower leaves** first.

**What helps it.** Dry, warm weather of 25 to 30 °C with rain now and then, and **weak, underfed** plants. The fungus lives in crop residue for more than 17 months.

**Management.** Remove residue; feed the crop well, mainly nitrogen; mancozeb 0.2 to 0.25% repeated every 10 to 15 days. Kufri Sindhuri has fair resistance.

| | **Early blight** | **Late blight** |
|---|---|---|
| Pathogen | *Alternaria solani*, true fungus | *Phytophthora infestans*, oomycete |
| Weather | Warm, drier | **Cool, wet** |
| First on | Old lower leaves | Any leaf, often tip and margin |
| Spot | Brown, **target rings**, dry | Black, water-soaked, **white growth below** |
| Speed | Slow | **Very fast** |

**Exam trap:** "Early" and "late" do not tell the season for certain. Decide by the **rings** and by the **white growth**.

### Bacterial wilt or brown rot of potato (जीवाणु म्लानि)

**Cause.** Bacterium *Ralstonia solanacearum* (older *Pseudomonas solanacearum*).

**Symptoms.** The plant **wilts suddenly while still green**. The water vessels are brown. In a cut tuber a **brown ring** shows, and **milky drops** come out of the ring and the eyes; soil sticks to them.

**Why it wilts.** The bacteria multiply inside the xylem and fill it with slime. Water cannot rise, so the leaves droop even in moist soil.

**Disease cycle.** It lives in soil, water, weeds and in tubers that **look healthy**; such hidden (latent) infection carries it to new areas. It enters through root wounds. Temperature of 25 to 35 °C and pH of 6.2 to 6.6 favour it.

**Management.** Disease-free seed from a clean area; **do not cut seed tubers**, because the knife spreads it; 2 to 3 years' rotation with cereals, onion or garlic; **no tomato, brinjal, chilli or tobacco** in the rotation; bleaching powder at 12 kg/ha in the furrow with the fertiliser; little hoeing, so that roots are not cut.

### Tuber diseases of potato

**Common scab** (*Streptomyces scabies*). An **actinomycete**, a thread-like bacterium. The tuber has rough, **corky, raised or pitted spots**. Yield hardly falls but the price does. It is worse in **dry, alkaline** soil and is checked at pH **5.2** and below.

- Keep the soil **moist for the first weeks of tuber formation**.
- Avoid lime and alkaline fertilisers such as calcium ammonium nitrate; use ammonium sulphate and green manure.
- Dip seed tubers in 3% boric acid for 30 minutes. Rotate for several years.

**Black scurf and stem canker** (*Rhizoctonia solani*). **Black crusts** on the tuber look like dried soil but **do not wash off**; they are sclerotia. Sprouts may be killed before they come out. It likes cool, moist soil of about 23 °C. Dip tubers in **3% boric acid**, and plant shallow in warm soil.

**Soft rot and black leg** (*Pectobacterium*, older *Erwinia carotovora*). In the field, the stem base turns **black and slimy**. In the store, the tuber turns to a wet, **foul-smelling** paste. The bacteria make enzymes that dissolve the **pectin** between cells. They enter through wounds and lenticels. Harvest without bruises, dry the tubers, and keep the store cool and airy.

**Wart** (*Synchytrium endobioticum*). **Cauliflower-like growths** on the eyes, green above ground and white below. In India it is found only in the **Darjeeling hills**, and **domestic quarantine** stops seed potato from leaving that area. Resting spores live in the soil for decades, so immune varieties are the only way.

**Sclerotium wilt** (*Sclerotium rolfsii*). White threads and small round brown sclerotia, like mustard seeds, at the stem base in warm soil of 30 to 35 °C.

**Potato cyst nematode, golden nematode** (*Globodera rostochiensis*). Patches of poor plants in the **Nilgiri hills**; tiny golden-yellow cysts on the roots. The eggs hatch in answer to potato root juice. It is also under quarantine; use long rotation and resistant Kufri Swarna.

**Not diseases.** **Hollow heart** comes from very fast growth, and **black heart** from lack of oxygen in a hot, closed store. **Greening** of tubers is caused by light and brings the bitter poison **solanine**.

### Virus diseases of potato and "running out" of seed

A potato is planted from tubers, so a virus in the plant passes into every tuber. Each year more tubers carry viruses, and the yield falls. This is called **degeneration** or running out of seed stock.

| Virus | Spread by | Symptom |
|---|---|---|
| **Leaf roll virus (PLRV)** | Aphid *Myzus persicae*, **persistent** | Lower leaves **roll up**, become leathery and rustle |
| **Virus Y (PVY)** | Aphids, **non-persistent** | Severe mosaic, black lines on veins, leaf drop |
| **Virus X (PVX)** | **Contact**: hands, tools, rubbing leaves | Mild mosaic, often hidden |
| **Virus A (PVA)** | Aphids, non-persistent | Very mild mosaic |
| **Rugose mosaic** | **X + Y** together | Severe wrinkling and dwarfing |
| **Crinkle** | **X + A** together | Crinkled leaves |
| Apical leaf curl | **Whitefly** | Curled, yellow top leaves in early crops |
| Stem necrosis | **Thrips** | Dead brown streaks on the stem |
| Spindle tuber (**viroid**) | Contact, true seed | Long, pointed tubers |

**Management.** Certified seed; the **seed plot technique**, in which the seed crop is grown when aphids are few and its haulms are cut before the aphids build up; roguing; meristem culture to get virus-free plants; aphid control.

**Memory aid:** virus **X** needs contact, virus **Y** flies with aphids, and **X + Y = rugose**.

"""

CITRUS = r"""
### Citrus canker (कैंकर)

**Cause.** Bacterium *Xanthomonas citri* subsp. *citri* (older *X. campestris* or *X. axonopodis* pv. *citri*), a Gram-negative rod with one flagellum at the end.

**Which citrus?** **Acid lime (kagzi nimbu), lemon and grapefruit** suffer most. Sweet orange and mandarin are attacked less.

**Symptoms.** Small, watery, see-through dots become **rough, raised, corky, brown spots** on **both sides** of the leaf, with a **yellow halo**. The leaf keeps its shape. Similar spots without a clear halo form on twigs and fruit. Twigs dry back. The juice is not harmed, but the fruit loses its market.

**Disease cycle.** The bacteria live in old spots on leaves and twigs, for about **6 months** in leaves. **Rain with wind** throws them on young shoots. They enter through stomata and wounds. The **leaf miner** makes long tunnels in young leaves, and canker follows them. Free water for only **20 minutes** at 20 to 30 °C is enough for infection.

**Management.**

1. Disease-free nursery plants.
2. **Prune** and burn diseased twigs **before the monsoon**, and protect the cuts with copper.
3. Spray copper oxychloride 0.2 to 0.3%, with streptomycin 500 to 1,000 ppm in the older schedules, at each new flush.
4. **Control the leaf miner** on young shoots.
5. Windbreaks around the orchard.

**Scab** (*Elsinoe fawcettii*) is often mixed up with canker:

| | **Canker** | **Scab** |
|---|---|---|
| Cause | **Bacterium** | **Fungus** |
| Spot | On **both** sides, round, with yellow halo | Wart on **one** side, a dip on the other |
| Leaf shape | Not changed | **Twisted and wrinkled** |
| Common on | Acid lime | Lemon, sour orange, some mandarins |
| Spray | Copper + antibiotic | Carbendazim 0.1%, copper |

### Gummosis and foot rot of citrus (गमोसिस)

**Cause.** *Phytophthora parasitica*, *P. palmivora* and *P. citrophthora*, soil-living water moulds.

**Symptoms.** The bark near the bud union or the ground becomes water-soaked, cracks and lets out **amber gum**. The rot goes around the trunk (girdling), leaves turn yellow, the tree flowers heavily once and dies before the fruit ripens.

**Why heavy flowering before death?** When the bark is cut off all round, sugar cannot go down to the roots. It stays in the top and pushes flowering, while the roots starve.

**What helps it.** Water standing against the trunk, flood irrigation, heavy soil, a deep-planted bud union and wounds from tools.

**Management.**

1. A drained site; **ring (double ring) irrigation**, so that water does not touch the trunk.
2. **High budding**, 30 to 45 cm above the soil, on a resistant rootstock such as sour orange, trifoliate orange or Rangpur lime.
3. Scrape off the diseased bark, clean with potassium permanganate 1%, and apply **Bordeaux paste**.
4. Paint the lower 1 m of the trunk with Bordeaux paste every year before the rains.
5. Drench and spray metalaxyl + mancozeb at 2.75 g/L or fosetyl-Al at 2.5 g/L.

### Tristeza or quick decline of citrus

**Cause.** **Citrus tristeza virus (CTV)**, a very long, thread-like virus of about 2,000 nm. *Tristeza* is Portuguese for sadness.

**Spread.** Infected **budwood**, and **aphids**, best of all the brown citrus aphid *Toxoptera citricida*.

**Symptoms.** They depend on the **scion and rootstock together**:

- Sweet orange or mandarin on **sour orange** stock: leaves turn dull and fall, roots decay, twigs die back and the tree collapses, often with the fruit still hanging. Fine **pits** show on the inner face of the bark at the union.
- **Acid lime** on any stock: **clear flecks in the veins** of young leaves, pits in the wood of the stem, small fruit.

**Why the tree dies suddenly.** The virus kills the food tubes (phloem) of the susceptible stock just below the bud union. The roots get no food, and the top dries within weeks in hot weather.

| Rootstock | Reaction to tristeza |
|---|---|
| **Sour orange**, grapefruit | **Susceptible** |
| **Rough lemon (Jatti Khatti)**, Rangpur lime, trifoliate orange, citrange | Tolerant |

**Management.** Tolerant rootstock; virus-free budwood from indexed mother trees; aphid control in the nursery; for acid lime, seedlings **pre-immunised with a mild strain** of the virus (cross protection). Acid lime is the **indicator plant** for this virus.

### Greening of citrus (Huanglongbing)

**Cause.** *Candidatus* Liberibacter asiaticus, a bacterium that lives only in the **phloem** and cannot be grown easily in culture.

**Spread.** The **citrus psylla**, *Diaphorina citri*, and infected budwood.

**Symptoms.**

- Leaves are **blotchy yellow, not the same on both halves**, and look like zinc deficiency. In zinc deficiency the pattern is **equal** on both halves.
- One branch turns yellow first; then twigs die back.
- Fruits are small and **lopsided**; the side away from the sun **stays green**, which gives the name. The juice is sour and bitter, and the seeds are dark and shrivelled.

**Management.** No cure. Healthy budwood, heat treatment or shoot-tip grafting to clean mother plants, psylla control at each new flush, and removal of diseased trees. Older texts give tetracycline at 500 ppm, but the effect does not last.

### Other diseases of citrus and citrus decline

**Exocortis or scaly butt.** A **viroid**: naked RNA with no protein coat. The bark of **Rangpur lime, trifoliate orange and citrange** stocks cracks and scales, and the tree stays small. It goes by budwood and **knives**, not by insects or seed. Dip knives in disinfectant between trees.

**Ring spot.** A virus carried in budwood; yellow rings on older leaves.

**Dieback, anthracnose** (*Colletotrichum gloeosporioides*). Twigs dry from the tip with small black dots; weak trees suffer. Prune and spray copper.

**Sooty mould** (*Capnodium citri*). A black film that grows on the sweet **honeydew** of whitefly and psylla. It does not enter the leaf. Control the insect and spray starch solution; the dry film then peels off.

**Citrus nematode** (*Tylenchulus semipenetrans*). The female keeps her head in the root with soil stuck to her body. It causes **slow decline**.

**Citrus decline** is not one disease. It is the slow failure of an orchard from many causes together: poor drainage or hard pan, lack of zinc and other nutrients, *Phytophthora*, tristeza, greening, nematodes and a wrong rootstock.

"""

PAPAYA = r"""
### Collar rot, foot rot and stem rot of papaya (तना सड़न)

**Cause.** *Pythium aphanidermatum* and other *Pythium* species, also *Phytophthora palmivora*. *Rhizoctonia solani* gives a similar rot in dry, hot weather.

**Symptoms.** A **water-soaked patch on the stem at ground level** grows round the stem, turns brown-black and rots into a honeycomb of fibres. Top leaves turn yellow and droop, and the tree **falls over**. Trees of 2 to 3 years are often hit.

**What helps it.** Rain, water standing round the stem, heavy soil and wounds.

**Management.**

1. **Good drainage**, and planting on raised beds.
2. **Ring irrigation**, so that water does not touch the stem.
3. Seed treatment with thiram or captan at 4 g/kg.
4. Scrape the rotten part and apply Bordeaux paste; **drench the base** with copper oxychloride at 2.5 to 3 g/L, Bordeaux mixture 1% or metalaxyl 0.1%.
5. Pull out dead trees and do not replant in the same pit.

**Key fact:** This is the most serious **fungal** disease of papaya. The most serious **virus** disease is ringspot.

**Damping off** in the nursery has the same causes. Seedlings rot at the soil line and fall over. Use a raised, sun-heated (solarised) bed, treated seed, thin sowing and light watering.

### Papaya ringspot (वलय चित्ती)

**Cause.** **Papaya ringspot virus (PRSV)**, a long, bendable virus of the potyvirus group. The type that infects papaya (type P) also infects **cucurbits**.

**Symptoms.**

- Vein clearing, then yellow-green **mosaic** with dark green blisters.
- Leaf blades shrink to threads: **shoestring** leaves.
- **Oily streaks** on the stem and leaf stalk.
- Rings inside rings on the fruit, which give the name.
- Plants attacked early give no fruit.

**Spread.** **Aphids** (*Aphis gossypii*, *A. craccivora*, *Myzus persicae*) in a **non-persistent** way: a few seconds of feeding are enough. It is **not** carried by seed.

**Why insecticide alone fails.** The aphid passes the virus in seconds, before the insecticide kills it. So the plan is to keep aphids off the plant.

**Management.** Seedlings raised under **insect-proof net**; planting when aphids are few; two or more border rows of **maize or sorghum**, where an aphid cleans its beak; no cucurbits nearby; diseased plants pulled out at once.

**Key fact:** In Hawaii papaya was saved by **genetically modified** varieties, **Rainbow and SunUp**, which carry the coat protein gene of the virus.

### Leaf curl and other diseases of papaya

**Leaf curl.** Papaya leaf curl virus, spread by the **whitefly** (*Bemisia tabaci*). Leaves curl **downward and inward** like an upside-down cup, veins thicken, and the leaf is leathery and brittle. No flowers or fruit form. Pull out the plants, control whitefly, and keep **tomato and tobacco** away.

**Anthracnose** (*Colletotrichum gloeosporioides*). Round, **sunken spots with salmon-pink spores** on ripening fruit. The fungus enters green fruit in the field and waits until it ripens. Spray carbendazim 0.1% or mancozeb 0.2%, pick without bruises, and dip fruit in hot water at about 48 to 49 °C for 20 minutes.

**Powdery mildew** (*Oidium caricae*). White powder on leaves and fruit; favoured by 24 to 26 °C and 80 to 85% humidity. Spray **wettable sulphur 0.25%**.

| | **Ringspot** | **Leaf curl** |
|---|---|---|
| Vector | **Aphid** | **Whitefly** |
| Leaf | Mosaic, shoestring | Curled down, thick veins |
| Fruit | Rings | No fruit |

"""

CONTROL = r"""
### Principles of disease management

Whetzel (1929) gave four principles: **exclusion, eradication, protection and immunisation**. **Avoidance** and **therapy** were added later, which makes six.

| Principle | The idea | Example |
|---|---|---|
| **Avoidance (बचाव)** | Grow the crop where or when the pathogen is weak | Early potato escapes late blight; seed potato at places and times with few aphids |
| **Exclusion (बहिष्करण)** | Do not let the pathogen in | **Quarantine**, certified seed |
| **Eradication (उन्मूलन)** | Remove or reduce the pathogen already present | Roguing, rotation, removal of barberry, sterilising soil |
| **Protection (सुरक्षा)** | Put a barrier on the plant before the pathogen comes | Protective spray, seed dressing |
| **Resistance** | Make the plant able to defend itself | Resistant variety |
| **Therapy (उपचार)** | Cure a plant already infected | Heat treatment, systemic fungicide, tree surgery |

The first five **prevent**. Only therapy **cures**. In field crops prevention is the rule, since a farmer treats the whole field and not one plant.

### Cultural and physical methods

**Cultural methods** cost little and reach the source of the disease:

- **Clean seed and setts** stop seed-borne diseases.
- **Crop rotation** starves pathogens that need one host. It fails against those that live long as sclerotia or have many hosts.
- **Deep summer ploughing** buries residue and dries out sclerotia and nematodes in the sun.
- **Roguing** removes the first diseased plants, mainly for viruses and smuts.
- **Water:** drain against *Pythium*, *Phytophthora* and bacterial rots; irrigate against charcoal rot and scab.
- **Nutrition:** too much nitrogen favours blast, blight and rust. Potash hardens the plant.

**Heat treatment.** The aim is to kill the pathogen at a temperature the seed or sett can still bear.

| Method | Use |
|---|---|
| **Hot water** | Loose smut of wheat, 50 to 54 °C for 10 minutes after soaking; sugarcane setts, 50 °C for 2 hours |
| **Hot air, moist hot air, aerated steam** | Sugarcane setts: grassy shoot, ratoon stunting, red rot, mosaic |
| **Solar heat (Luthra)** | Loose smut of wheat |
| **Soil solarisation** | Wet the nursery bed and cover it with **thin, clear polythene for 4 to 6 weeks** in summer; kills *Pythium*, *Fusarium*, *Rhizoctonia* and nematodes |

**Why the sheet must be clear.** Clear polythene lets sunlight through and holds the heat in the soil. A black sheet gets hot itself but heats the soil less.

### Resistant varieties

A resistant variety is the cheapest and safest control, because the farmer pays only for the seed.

| | **Vertical resistance** | **Horizontal resistance** |
|---|---|---|
| Works against | **Some races** of the pathogen | **All races**, to some degree |
| Genes | One or a few **major** genes | **Many minor** genes |
| Effect in the field | Full protection, then a sudden breakdown when a new race comes | Slows the disease; stays for many years |
| Other names | Specific, seedling resistance | General, field, slow-rusting resistance |

**Van der Plank** (1963) gave this division. **Flor** (1942), from work on flax rust, gave the **gene-for-gene** idea: for each resistance gene in the host there is a matching gene in the pathogen. **Biffen** (1904) first showed that resistance is inherited by Mendel's laws.

A **multiline** (Borlaug, 1953) is a mixture of lines that look alike but carry different resistance genes, so no single race can destroy the whole field.

### Fungicides: how they are classed

A **fungicide (कवकनाशी)** kills fungi. A **fungistat** only stops growth for a time. An **antisporulant** stops spores from forming.

| By action | Meaning | Examples |
|---|---|---|
| **Protectant (contact)** | Works only on the surface and only **before** infection | Mancozeb, zineb, sulphur, copper |
| **Therapeutant (systemic)** | Goes inside the plant and cures infection | Carboxin, carbendazim, metalaxyl |
| **Eradicant** | Kills the fungus at the place of infection | Lime sulphur, dodine |

| | **Contact fungicide** | **Systemic fungicide** |
|---|---|---|
| Moves in the plant? | No | Yes, mostly **upwards** |
| New leaves protected? | No, spray again | Partly |
| Rain | Washes it off | Less effect after it has entered |
| Acts on | **Many** sites in the fungus | Usually **one** site |
| Risk of resistance | Low | **High** |

This is why the two are often sold **as a mixture**: the systemic part cures, and the contact part guards against resistant strains.

### Copper fungicides and Bordeaux mixture

**Bordeaux mixture** was the first widely used fungicide. **Millardet** in France saw that vines near a road, splashed with copper sulphate and lime to keep thieves away, had no downy mildew. The dates given are 1882 for his observation and **1885** for the mixture.

**How to make 100 litres of 1% mixture.**

1. Dissolve **1 kg copper sulphate** in 50 litres of water in a plastic, wooden or earthen vessel. It eats metal.
2. Mix **1 kg lime** in another 50 litres.
3. Pour the **copper sulphate into the lime**, slowly, and keep stirring. Or pour both together into a third vessel. The other way round gives a poor mixture.
4. **Test it.** Dip a clean, polished knife for a few minutes. A **reddish copper layer** means free copper is present and will burn the leaves. Add more lime until the knife stays clean. Litmus or pH paper should show neutral or slightly alkaline.
5. Use it **the same day**. A little jaggery helps it keep for a day.

$$ CuSO_4 + Ca(OH)_2 \rightarrow Cu(OH)_2 + CaSO_4 $$

The active part is **copper hydroxide**.

| Preparation | Recipe | Use |
|---|---|---|
| **Bordeaux mixture 1%** | 1 kg copper sulphate + 1 kg lime + **100 L** water | Sprays: downy mildew, blights, citrus canker |
| **Bordeaux paste** | 1 kg + 1 kg + **10 L** water | Wounds and pruning cuts; gummosis |
| **Burgundy mixture** (Mason, 1887) | 1 kg copper sulphate + 1 kg **sodium carbonate** + 100 L water | Where good lime is not available |
| **Cheshunt compound** (Bewley, 1921) | Copper sulphate **2** : ammonium carbonate **11** | Soil drench for damping off, 3 g/L |
| **Chaubattia paste** (Singh, 1942) | 800 g copper carbonate + 800 g **red lead** + 1 L linseed oil | Pruning cuts of apple, pear and peach |
| Copper oxychloride (Blitox) | Ready-made, 2.5 to 3 g/L | Leaf spots, blights, canker |

**Worked example (Bordeaux mixture for a tank):** A farmer needs 1% Bordeaux mixture for a 15-litre sprayer.

1. A 1% mixture has 1 kg of each in 100 L, which is 10 g per litre.
2. For 15 L: 15 × 10 = **150 g copper sulphate** and **150 g lime**.
3. Dissolve each in 7.5 L of water, then pour the copper solution into the lime.

### Sulphur and organic fungicides

**Sulphur** is the oldest fungicide and the standard one for **powdery mildews**. It also gives off a vapour, so it acts at a short distance, and it kills mites. Do not spray it in great heat, above about 35 °C, since it burns leaves; do not mix it with oil.

**Dithiocarbamates** are organic sulphur fungicides, all of them contact:

- **Zineb** (Dithane Z-78): zinc.
- **Maneb** (Dithane M-22): manganese.
- **Mancozeb** (Dithane M-45, Indofil M-45): manganese **and** zinc; the most used of all.
- **Thiram**: seed treatment. **Ziram** and **ferbam**: fruits and vegetables.

**Mercury** compounds such as Agrosan GN and Ceresan were once common seed dressers. They are very poisonous and have been withdrawn.

### Which fungicide for which disease

| Fungicide | Group | Main use |
|---|---|---|
| **Captan** | Contact | Seed treatment, damping off |
| **Carboxin (Vitavax)** | Systemic, oxathiin; the first systemic group, 1966 | **Loose smut** and other smuts; seed treatment |
| **Oxycarboxin (Plantvax)** | Systemic, oxathiin | **Rusts** |
| **Carbendazim (Bavistin)** | Systemic, benzimidazole | Many true fungi; **not** oomycetes or bacteria |
| **Tricyclazole** | Systemic | **Rice blast** |
| **Edifenphos (Hinosan)** | Organophosphorus | Rice blast |
| **Metalaxyl (Ridomil)** | Systemic, acylalanine | **Downy mildews**, *Phytophthora*, *Pythium* |
| **Fosetyl-Al (Aliette)** | Systemic, moves **both ways** | *Phytophthora* of citrus |
| **Propiconazole (Tilt), tebuconazole** | Systemic, triazole | Rusts, false smut, Karnal bunt |
| **Tridemorph (Calixin)** | Systemic, morpholine | Powdery mildew, sigatoka |
| **Dinocap (Karathane)** | Contact | Powdery mildew; also mites |
| **PCNB (Brassicol)** | Soil | *Rhizoctonia*, *Sclerotium* |
| **Streptomycin (Streptocycline)** | Antibiotic | **Bacterial** diseases |

**Memory aid:** **carboxin** for smuts, **oxycarboxin** for rusts, **tricyclazole** for blast, **metalaxyl** for downy mildew, **sulphur** for powdery mildew.

**Caution:** Doses here come from the lectures and state guides named in the sources and are for exam study. Some old products are now restricted or banned. In the field, use only a product registered for that crop, as its label says.

"""

ONE_LINERS_FIELD = r"""
### One-liners: field crop diseases

- Father of modern plant pathology: **Anton de Bary**. Father of plant pathology in India: **E. J. Butler**.
- Irish famine, 1845: **late blight**. Bengal famine, 1943: **brown spot of rice**.
- Spindle-shaped spot with a grey centre: **rice blast**. Sesame-like oval spot: **brown spot**.
- Kresek is a phase of **bacterial leaf blight** of rice.
- Incense-stick panicle: **udbatta**. Velvety green balls: **false smut**.
- "Foolish seedling" of rice: **bakanae**, *Gibberella fujikuroi*, the source of **gibberellin**.
- Tungro vector: **green leafhopper**. Grassy stunt vector: **brown planthopper**.
- Khaira of rice: **zinc deficiency**.
- Alternate host of wheat stem rust: **barberry**; of maize rust: *Oxalis*.
- Yellow pustules in lines: **stripe rust**. Orange, scattered: **leaf rust**.
- Loose smut of wheat is **internally seed-borne**; the solar heat method is by **Luthra**.
- Fishy smell in wheat grain: **trimethylamine**; Karnal bunt and hill bunt.
- Tundu needs both a **nematode** and a **bacterium**.
- Cigar-shaped lesion in maize: **northern leaf blight** (*turcicum*). Crazy top: **downy mildew group**.
- Charcoal rot is favoured by **drought**; bacterial stalk rot by **waterlogging**.
- Cancer of sugarcane: **red rot**; red pith with white cross patches.
- Pineapple smell from a sett: *Ceratocystis paradoxa*.
- Grassy shoot: **phytoplasma**. Ratoon stunting: **bacterium of the xylem**.
- Target-board spot of potato: **early blight**. White growth under a black patch: **late blight**.
- Potato wart in India: **Darjeeling**. Golden nematode: **Nilgiris**.
- Rugose mosaic = **PVX + PVY**. Crinkle = **PVX + PVA**.
- Bordeaux mixture: **Millardet, 1885**; copper sulphate goes **into** lime.

"""

ONE_LINERS_FRUIT = r"""
### One-liners: citrus and papaya diseases

- Citrus canker: **bacterium**; worst on **acid lime**; the **leaf miner** helps it.
- Canker spots are on both sides of the leaf; scab makes a wart on one side.
- Citrus greening: **bacterium** of the phloem; vector **citrus psylla**.
- Tristeza: **virus**; vector **brown citrus aphid**; susceptible stock **sour orange**.
- Indicator plant for tristeza: **acid lime**.
- Exocortis: **viroid**; spread by budwood and knives.
- Gummosis: *Phytophthora*; Bordeaux paste, high budding, ring irrigation.
- Papaya foot rot: *Pythium aphanidermatum*; a problem of standing water.
- Papaya ringspot: vector **aphid**, not seed-borne. Papaya leaf curl: vector **whitefly**.
- GM papaya against ringspot: **Rainbow** and **SunUp**.

"""

FIELD = RICE + WHEAT + MAIZE + SUGARCANE + POTATO
ORCHARD = CITRUS + PAPAYA

AFO_REPLACE = {
    "P04.T01.S11": DISEASE_BASICS + FIELD.replace("### Stalk rots of maize", "[[fig]]\n\n### Stalk rots of maize") + ORCHARD + CONTROL
    + ONE_LINERS_FIELD + ONE_LINERS_FRUIT,
}
AFO_APPEND = {
    "U16.T01.S01": DISEASE_BASICS + FIELD + CONTROL + ONE_LINERS_FIELD,
    "U16.T01.S02": ORCHARD + ONE_LINERS_FRUIT,
}
