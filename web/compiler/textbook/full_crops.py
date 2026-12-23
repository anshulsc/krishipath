"""Crop diversity and zones written in full: P04.T01.S07 and U02.T01.S01.

Conventions: see full_diseases.py. Sources: ICAR e-Course AGRO101 lectures 7 (zones) and 8 (classes of crops);
names, 2n numbers and homes kept from the earlier short text (the old afo_agronomy, afo_more_2).

From general knowledge, not from a lecture: the "why" sentences, FAO's way of counting the growing period, C3/C4
table, root depths, moisture limits for hay and silage, fruit types, vegetable and fruit groups by part eaten,
main crops of each zone, wheat ancestry line.
"""

CLASSES = r"""
### What a crop is

A **crop (फसल)** is a plant grown and harvested for use or sale. India grows hundreds of them. Nobody can learn each one alone, so crops are put in **groups**. Plants of one group need nearly the same care. If you know the group, you know half of the crop.

The same crop can stand in many groups. Groundnut is an annual, a legume, an oilseed, a kharif crop and a cover crop, all together.

### By length of life

| Group | Life | Examples |
|---|---|---|
| **Annual (एकवर्षीय)** | One season or year | Wheat, rice, maize, mustard |
| **Biennial (द्विवर्षीय)** | Two seasons: leaves and a fat root first, flowers next | **Sugar beet**, beetroot, carrot, cabbage, onion |
| **Perennial (बहुवर्षीय)** | Three years or more | Napier grass, lucerne, coconut, mango |

**Why does a biennial wait?** It stores food in the root in the first season and needs **cold** before it can flower. So we harvest root in the plains in one season, but seed is made in the cool hills.

### By season

| Season | Sown | Harvested | Weather it wants | Crops |
|---|---|---|---|---|
| **Kharif (खरीफ)** | June to July | September to October | Warm, wet; **short days** to flower | Rice, maize, sorghum, bajra, cotton, groundnut, soybean, arhar |
| **Rabi (रबी)** | October to November | March to April | Cool, dry; **long days** to flower | Wheat, barley, gram, mustard, lentil, pea, potato, berseem |
| **Zaid (जायद)** | February to April | May to June | Warm, dry | Moong, watermelon, cucumber, fodder cowpea |

- This grouping is not fixed for ever. Maize is grown in kharif, rabi and spring. Rice is grown in summer as **boro**.

### By climate and day length

| Climate | Crops |
|---|---|
| **Tropical** | Coconut, sugarcane |
| **Sub-tropical** | Rice, cotton |
| **Temperate** | Wheat, barley |

| Day length | Meaning | Crops |
|---|---|---|
| **Short-day** | Flowers when days are **shorter** than a limit | Rice, sorghum, soybean, jute |
| **Long-day** | Flowers when days are **longer** than a limit | Wheat, barley, oat, mustard |
| **Day-neutral** | Day length does not matter | Cotton, sunflower, tomato |

### By way of making food

| Group | First product | Crops | Point |
|---|---|---|---|
| **C₃** | 3-carbon acid (PGA) | Rice, wheat, pulses, oilseeds, cotton | Lose some food in photorespiration |
| **C₄** | 4-carbon acid | **Maize, sorghum, bajra, sugarcane** | Best in heat and bright light; use **less water** per kg |
| **CAM** | Acid at night | **Pineapple**, agave | Open pores at **night**, so save most water |

### By root depth

| Group | Crops | Use |
|---|---|---|
| **Shallow** (below 60 cm) | Rice, onion, potato | Light water, many times |
| **Medium** (60 to 120 cm) | Wheat, groundnut, gram | |
| **Deep** (above 120 cm) | Cotton, arhar, lucerne, sugarcane | Heavy water, few times; can bear drought |

**Why it matters:** a shallow crop and a deep crop grown together take water from different layers. So arhar with sorghum works well.

"""

ECONOMIC = r"""
### By use: cereals and millets

**Cereals (अनाज)** are grasses grown for starchy grain. The name comes from **Ceres**, the Roman goddess of grain. The grain has **60 to 70% starch** and about 7 to 12% protein. They give most of the staple food of the world.

- **Main cereals:** rice, wheat, maize, barley, oat.
- **Millets (मोटे अनाज)** are small-grained cereals of **dry and poor land**. They live on little water, ripen quickly, and have more iron, calcium and fibre than rice.

| Major millet | Botanical name | Point |
|---|---|---|
| **Sorghum (ज्वार)** | *Sorghum bicolor* | "Camel of crops": sleeps in drought |
| **Bajra (बाजरा)** | *Pennisetum glaucum* | Driest and sandiest land; rich in **iron** |
| **Ragi (रागी)** | *Eleusine coracana* | Richest in **calcium** |

| Small millet | Botanical name |
|---|---|
| **Foxtail (कंगनी)** | *Setaria italica* |
| **Little (कुटकी)** | *Panicum sumatrense* |
| **Kodo (कोदो)** | *Paspalum scrobiculatum* |
| **Barnyard (सांवा)** | *Echinochloa frumentacea* |
| **Proso (चीना)** | *Panicum miliaceum*; quickest, 60 to 90 days |

- **2023** was the **International Year of Millets**. India calls them **Shree Anna**.
- **Pseudo-cereals** give grain but are **not grasses**: buckwheat, grain amaranth, quinoa.

### By use: pulses

**Pulses (दलहन)** are legumes whose dry seed is eaten. They have **20 to 25% protein**, two to three times that of cereals. *Rhizobium* in their root nodules fixes nitrogen from the air. So they need little nitrogen and leave some for the next crop.

| Pulse | Botanical name | Season |
|---|---|---|
| **Gram (चना)** | *Cicer arietinum* | Rabi |
| **Arhar (अरहर)** | *Cajanus cajan* | Kharif |
| **Moong (मूंग)** | *Vigna radiata* | Kharif, zaid |
| **Urd (उड़द)** | *Vigna mungo* | Kharif |
| **Lentil (मसूर)** | *Lens culinaris* | Rabi |
| **Pea (मटर)** | *Pisum sativum* | Rabi |
| **Cowpea (लोबिया)** | *Vigna unguiculata* | Kharif, zaid |
| **Horse gram (कुल्थी)** | *Macrotyloma uniflorum* | Late kharif |
| **Lathyrus (खेसारी)** | *Lathyrus sativus* | Rabi; has the poison **ODAP (BOAA)** |
| **Moth bean (मोठ)** | *Vigna aconitifolia* | Kharif; **most drought hardy** |

- Cereal protein is short of **lysine**; pulse protein is short of **methionine**. So dal with rice makes a full protein.
- The dry stalk is **haulm**, a good cattle feed.

**Exam trap:** **Soybean and groundnut** are legumes but are counted as **oilseeds** in India, not pulses.

### By use: oilseeds

| Oilseed | Oil (%) | Use |
|---|---|---|
| **Groundnut (मूंगफली)** | **45 to 50** | Cooking, vanaspati, soap; cake for cattle |
| **Sesame (तिल)** | **46 to 52** | Cooking; "queen of oilseeds" |
| **Mustard (सरसों)** | 37 to 42 | Cooking |
| **Sunflower (सूरजमुखी)** | 40 to 45 | Good for heart: unsaturated |
| **Safflower (कुसुम)** | 28 to 32 | Most **linoleic acid** |
| **Soybean (सोयाबीन)** | **18 to 20**; **protein 40** | Oil and protein |
| **Niger (रामतिल)** | 38 to 43 | Cooking in tribal areas; paint, soap |
| **Castor (अरंडी)** | 45 to 50 | **Not eaten**: engine oil, medicine |
| **Linseed (अलसी)** | 35 to 45 | Paint, varnish: it **dries** |

- **Nine oilseeds** are grown in India. Seven are edible. **Castor and linseed** are the two **non-edible** ones.

### By use: other groups

| Group | Crops | Part used |
|---|---|---|
| **Sugar** | **Sugarcane; sugar beet** | Stem; root |
| **Fibre: seed** | **Cotton** | Hair on the seed coat |
| **Fibre: stem (bast)** | **Jute, mesta, sunhemp, flax, ramie** | Bark, taken by **retting** |
| **Fibre: leaf** | **Sisal (agave)**, pineapple, Manila hemp | Leaf |
| **Fibre: fruit** | **Coconut (coir)** | Husk |
| **Tuber and root** | Potato, sweet potato, tapioca, yam | Tuber or root |
| **Spice and condiment** | Turmeric, ginger, chilli, coriander, cumin, black pepper | Many |
| **Drug, narcotic** | **Tobacco**, poppy, isabgol, mint | Leaf, latex, husk |
| **Beverage** | Tea, coffee, cocoa | Leaf, seed, seed |

- By-products of sugarcane: **molasses** for alcohol, **bagasse** for paper and fuel, **press mud** for soil.

### By special purpose

| Crop | Job | Example |
|---|---|---|
| **Cover crop** | Covers soil and stops erosion | Cowpea, groundnut |
| **Green manure** | Ploughed in while green | **Dhaincha, sunhemp** |
| **Catch crop** | Fills a short gap, or takes the place of a failed crop | Moong, toria |
| **Smother crop** | Shades out weeds | Cowpea, mustard |
| **Nurse crop** | Shelters a young crop | Oats with lucerne |
| **Trap crop** | Draws pests away | Marigold round tomato |
| **Cash crop** | Grown for sale | Cotton, sugarcane, tobacco |
| **Silage crop** | Kept green without air | **Maize** |

"""

NAMES = r"""
### By botany

**Carl Linnaeus** gave each plant a name of two words: **genus** and **species**. *Triticum aestivum* is the same all over the world, though wheat has many local names.

| Level | Wheat | Lucerne |
|---|---|---|
| **Class** | Monocot: one seed leaf | Dicot: two seed leaves |
| **Family** | **Poaceae (Gramineae)** | **Fabaceae (Leguminosae)** |
| **Genus** | *Triticum* | *Medicago* |
| **Species** | *aestivum* | *sativa* |

[[fig]]

| Crop | Botanical name | Family | 2n | Home |
|---|---|---|---|---|
| **Rice (धान)** | *Oryza sativa* | Poaceae | **24** | South-east Asia, India |
| **Wheat (गेहूँ)** | *Triticum aestivum* | Poaceae | **42** | South-west Asia |
| Durum wheat | *T. durum* | Poaceae | **28** | Ethiopia, Mediterranean |
| **Maize (मक्का)** | *Zea mays* | Poaceae | **20** | **Mexico** |
| **Barley (जौ)** | *Hordeum vulgare* | Poaceae | **14** | Near East |
| **Sorghum (ज्वार)** | *Sorghum bicolor* | Poaceae | 20 | Africa |
| **Pearl millet (बाजरा)** | *Pennisetum glaucum* | Poaceae | **14** | West Africa |
| **Finger millet (रागी)** | *Eleusine coracana* | Poaceae | 36 | Africa, India |
| **Gram** | *Cicer arietinum* | Fabaceae | **16** | South-west Asia |
| **Arhar** | *Cajanus cajan* | Fabaceae | 22 | India |
| **Lentil** | *Lens culinaris* | Fabaceae | 14 | Near East |
| **Groundnut** | *Arachis hypogaea* | Fabaceae | 40 | Brazil |
| **Soybean** | *Glycine max* | Fabaceae | 40 | China |
| **Indian mustard** | *Brassica juncea* | Brassicaceae (Cruciferae) | 36 | India, China |
| **Sunflower** | *Helianthus annuus* | Asteraceae (Compositae) | 34 | North America |
| **Safflower** | *Carthamus tinctorius* | Asteraceae | 24 | South-west Asia |
| **Sesame** | *Sesamum indicum* | Pedaliaceae | 26 | Africa, India |
| **Castor** | *Ricinus communis* | Euphorbiaceae | 20 | Ethiopia |
| **Linseed** | *Linum usitatissimum* | Linaceae | 30 | South-west Asia |
| **Niger** | *Guizotia abyssinica* | Asteraceae | 30 | Ethiopia |
| **Cotton (American)** | *Gossypium hirsutum* | Malvaceae | 52 | Mexico |
| **Jute** | *Corchorus* spp. | Malvaceae (Tiliaceae) | 14 | India, Africa |
| **Sugarcane** | *Saccharum officinarum* | Poaceae | 80 | New Guinea |
| **Potato** | *Solanum tuberosum* | Solanaceae | 48 | Peru |
| **Tobacco** | *Nicotiana tabacum* | Solanaceae | 48 | Central America |
| **Berseem** | *Trifolium alexandrinum* | Fabaceae | 16 | Egypt |
| **Lucerne** | *Medicago sativa* | Fabaceae | 32 | South-west Asia |

### Flower heads and fruits

| Flower head | Crop |
|---|---|
| **Spike (ear)** | Wheat, barley, bajra |
| **Panicle** | Rice, oat, sorghum |
| **Cob (female), tassel (male)** | Maize |
| **Head (capitulum)** | Sunflower, safflower |
| **Raceme** | Mustard, pulses |
| **Spadix** | Banana |

| Fruit | What it is | Crops |
|---|---|---|
| **Caryopsis** | Fruit wall is **joined** to the seed coat | Wheat, rice, maize |
| **Pod (legume)** | Opens on two sides | Pulses |
| **Siliqua** | Long pod with a wall inside | Mustard |
| **Capsule** | Dry box with many seeds | Cotton, sesame, linseed, jute |
| **Achene (cypsela)** | One seed, free from the wall | Sunflower, safflower |
| **Lomentum** | Pod that is pinched between seeds | Groundnut (books differ) |

### Where crops came from

**N. I. Vavilov (1926)** of Russia collected crops from all over the world. He saw that each crop has the **most variety in one area**, and said it was born there. He named eight **centres of origin**.

| Centre | Crops |
|---|---|
| **China** | Soybean, tea, peach |
| **Hindustan (India)** | Rice, arhar, moong, brinjal, cucumber, mango, sugarcane (in part) |
| **Central Asia** | Pea, onion, garlic, carrot |
| **Near East** | Wheat, barley, lentil |
| **Mediterranean** | Cabbage, sugar beet, olive |
| **Abyssinia (Ethiopia)** | Coffee, castor, durum wheat |
| **Mexico, Central America** | **Maize**, American cotton, chilli |
| **South America** | Potato, tomato, groundnut, rubber |

- **Primary centre:** the birthplace, with most variety and more **dominant** genes. **Secondary centre:** where the crop changed later; more **recessive** genes.
- *Why it matters:* resistance genes are still found in wild plants of these places.
- *Newcomers to India:* potato, maize, tomato, chilli, groundnut and tobacco came in the 16th and 17th centuries, mostly with the **Portuguese**.

"""

HORTI = r"""
### Horticultural crops

**Horticulture (उद्यानिकी)** is the growing of fruit, vegetables, flowers, spices and plantation crops. They need more labour, water and money than field crops, and give more income from the same land.

| Branch | Studies |
|---|---|
| **Pomology** | Fruit |
| **Olericulture** | Vegetables |
| **Floriculture** | Flowers |
| **Viticulture** | Grapes |
| **Plantation crops** | Tea, coffee, rubber, coconut, arecanut, cashew |

| Crop | Botanical name | Family | 2n |
|---|---|---|---|
| **Mango** | *Mangifera indica* | Anacardiaceae | 40 |
| **Banana** | *Musa* spp. | Musaceae | 33 (triploid) |
| **Citrus** | *Citrus* spp. | Rutaceae | 18 |
| **Guava** | *Psidium guajava* | Myrtaceae | 22 |
| **Apple** | *Malus × domestica* | Rosaceae | 34 |
| **Tomato** | *Solanum lycopersicum* | Solanaceae | 24 |
| **Brinjal** | *Solanum melongena* | Solanaceae | 24 |
| **Onion** | *Allium cepa* | Amaryllidaceae (Alliaceae) | 16 |
| **Cabbage** | *Brassica oleracea* var. *capitata* | Brassicaceae | 18 |

| Vegetable group | Part eaten | Crops |
|---|---|---|
| **Fruit** | Fruit | Tomato, brinjal, okra, gourds |
| **Root** | Root | Carrot, radish, turnip |
| **Bulb** | Leaf bases | Onion, garlic |
| **Tuber** | Swollen stem | Potato |
| **Leaf** | Leaf | Spinach, cabbage |
| **Curd or flower** | Young flower mass | Cauliflower |

| Fruit group by ripening | Crops |
|---|---|
| **Climacteric**: ripen **after** picking | **Mango, banana, papaya, guava, apple, tomato** |
| **Non-climacteric**: must ripen **on the plant** | **Citrus, grape, litchi, pineapple, pomegranate** |

### Forage crops

**Forage (चारा)** is any plant fed to animals. **Cereal** fodder gives **energy**; **legume** fodder gives **protein and calcium**. So the two are best mixed.

| Fodder | Botanical name | Point |
|---|---|---|
| **Berseem (बरसीम)** | *Trifolium alexandrinum* | **King of fodder**; rabi; 5 to 6 cuts; can cause **bloat** |
| **Lucerne (रिजका)** | *Medicago sativa* | **Queen of fodder**; perennial; deep root |
| **Napier-bajra hybrid** | *Pennisetum* cross | Most green fodder per hectare |
| **Fodder maize, sorghum** | | Kharif; good for silage |
| **Oat (जई)** | *Avena sativa* | Best cereal fodder of rabi |

| Way to store | How | Moisture |
|---|---|---|
| **Hay (सूखा चारा)** | Dried in the air | **15% or less** |
| **Silage (साइलेज)** | Packed green in a pit **without air**; bacteria make lactic acid, which keeps it | 65 to 70% |

- **Maize** is the best silage crop because it has much sugar and little protein.

| Danger | Where | Care |
|---|---|---|
| **HCN (prussic acid)** | **Young or dry-stressed sorghum** | Cut after 50 days, or after rain |
| **Oxalate** | **Paddy straw**, Napier | Feed with mineral mixture |
| **Nitrate** | Oat and bajra with much urea | Do not cut soon after top dressing |

### One-liners: crop diversity

- 2n: rice **24**, wheat **42**, maize **20**, barley **14**, bajra **14**, gram **16**, groundnut **40**.
- Pulses belong to **Leguminosae**; mustard to **Cruciferae**; sunflower to **Compositae**; cotton to **Malvaceae**.
- Maize came from **Mexico**; sorghum and finger millet from **Africa**; potato from **Peru**.
- Centres of origin: **N. I. Vavilov**.
- Wheat is a **long-day** plant; rice is a **short-day** plant.
- C₄ crops: **maize, sorghum, bajra, sugarcane**.
- Fruit of wheat and rice is a **caryopsis**; of mustard a **siliqua**.
- Richest millet in calcium: **ragi**.
- Non-edible oilseeds: **castor and linseed**.
- Berseem is the **king** and lucerne the **queen** of fodder crops. Best for silage: **maize**.
- Dhaincha (*Sesbania aculeata*) and sunhemp (*Crotalaria juncea*) are **green manure** crops.
- International Year of Millets: **2023**.

"""

ZONES = r"""
### Why India is divided into zones

Rain in India goes from about 10 cm a year in Jaisalmer to over 1,000 cm in Meghalaya. Heat and soil change just as much. One advice cannot suit all. So land with nearly the same climate and soil is put in one **zone**, and each zone gets its own crops, varieties and dates.

- **Agro-climatic zone (कृषि-जलवायु क्षेत्र):** land with nearly the same **climate** and growing period, fit for a certain range of crops (FAO, 1983).
- **Agro-ecological region:** climate **plus soil and land form**. So it is a finer idea.

[[fig]]

| Made by | Based on | Number |
|---|---|---|
| **Planning Commission**, 1989 | Rain, heat, land form, cropping, water | **15** |
| **ICAR, under NARP** | Each state cut into parts by rain and crops | **127** (newer lists: 131) |
| **NBSS&LUP, Nagpur** | Growing period, climate, soil | **20 regions** |
| NBSS&LUP | Finer | **60 sub-regions** |

- *Older numbers:* some books, and the picture above, still give **8** agro-ecological regions of ICAR and **21** zones of NBSS&LUP. The map used now has **20** regions.

**Exam trap:** 15 is **Planning Commission**; 127 is **NARP**; 20 is **NBSS&LUP**. Match the number with its maker.

### Length of growing period

**Length of growing period (LGP, फसल वृद्धि अवधि)** is the number of days in a year when there is enough **water in the soil** and enough **warmth** for a crop. By the FAO rule it begins when rain is more than **half** of the water that air can take (0.5 PET). It ends when the water stored in the soil is used up.

| LGP (days) | Land | Fit for |
|---|---|---|
| **Below 90** | **Arid** | Bajra, moth bean, grass; one short crop |
| **90 to 150** | **Semi-arid** | Sorghum, cotton, groundnut; intercrops |
| **150 to 210** | **Sub-humid** | Rice, maize; two crops in places |
| **Above 210** | **Humid** | Rice, tea, jute, plantation; two or three crops |

**Why not simply use rainfall?** **Ratnagiri** gets over 2,000 mm of rain and **Nagpur** about 1,100 mm. Yet both have about the same LGP (180 to 210 days). In Ratnagiri much of the rain runs away; in Nagpur the black soil holds it. The crop feels the **days of moisture**, not the total rain.

### The 15 agro-climatic zones

| No. | Zone | Where | Land and problem | Main crops |
|---|---|---|---|---|
| 1 | **Western Himalayan** | J&K, Ladakh, Himachal, Uttarakhand | Steep; thin soil; erosion | Rice, maize, wheat, apple |
| 2 | **Eastern Himalayan** | North-east, Sikkim, Darjeeling | Much rain, forest; **shifting cultivation** | Rice, tea |
| 3 | **Lower Gangetic Plains** | West Bengal | Alluvial; floods | Rice, jute, potato |
| 4 | **Middle Gangetic Plains** | Bihar, eastern UP | Good rain; about 39% irrigated | Rice, wheat, maize |
| 5 | **Upper Gangetic Plains** | Western and central UP | Canals and tube wells | Wheat, sugarcane, rice |
| 6 | **Trans-Gangetic Plains** | **Punjab, Haryana**, Delhi, Sri Ganganagar | **Most irrigated**; water table falling | Wheat, rice, cotton |
| 7 | **Eastern Plateau and Hills** | Chhattisgarh, Jharkhand, Odisha | Shallow soil, slopes | Rice, millets |
| 8 | **Central Plateau and Hills** | MP, Bundelkhand, east Rajasthan | One-third cannot be farmed; 75% rainfed | Wheat, gram, soybean |
| 9 | **Western Plateau and Hills** | Maharashtra, Malwa | About 904 mm rain; 12% irrigated | Cotton, sorghum, sugarcane |
| 10 | **Southern Plateau and Hills** | Telangana, Karnataka, inner Tamil Nadu | Semi-arid; **81% dry farming** | Millets, groundnut |
| 11 | **East Coast Plains and Hills** | Coastal Odisha, Andhra, Tamil Nadu | Alluvium, sand; cyclones | Rice, groundnut |
| 12 | **West Coast Plains and Ghats** | Kerala, Goa, Konkan | Heavy rain; laterite | Rice, coconut, spices, rubber |
| 13 | **Gujarat Plains and Hills** | Gujarat | Dry; wells; 32% irrigated | Groundnut, cotton |
| 14 | **Western Dry** | West **Rajasthan** | Hot sand, brackish water, famine | Bajra, moth bean, guar |
| 15 | **Islands** | Andaman and Nicobar, Lakshadweep | About 3,000 mm in 8 to 9 months | Coconut, rice |

**Memory aid:** Go **down the map**: 2 Himalayan, 4 Gangetic, 4 plateau, 2 coasts, then Gujarat, desert and islands. That makes 15.

### The 20 agro-ecological regions

| Land type | Regions | LGP (days) |
|---|---|---|
| **Arid** | 1 cold Ladakh; 2 west Rajasthan and Kachchh; 3 dry Deccan | Below 90 |
| **Semi-arid** | 4 northern plain; 5 Malwa and Kathiawar; 6 Deccan; 7 Telangana; 8 Tamil Nadu uplands | 90 to 150 |
| **Sub-humid** | 9 to 12 plains, central and eastern plateau; 13 eastern plain; 14 Western Himalaya | 150 to 210 |
| **Humid** | 15 Bengal and Assam plain; 16 Eastern Himalaya; 17 north-eastern hills | Above 210 |
| **Coast** | 18 east coast; 19 Western Ghats | 90 to above 210 |
| **Island** | 20 Andaman, Lakshadweep | Above 210 |

### From zone to cropping pattern

A **cropping pattern (फसल प्रतिरूप)** is the share of land under each crop in an area at one time. What decides it?

| Factor | How it works | Example |
|---|---|---|
| **Rain and heat** | Set the growing period | Bajra in Rajasthan, rice in Bengal |
| **Soil** | Holds water or not | Cotton on **black** soil, groundnut on **red**, tea on **acid** hill soil |
| **Irrigation** | Frees the farmer from rain | Rice in Punjab |
| **Price and MSP** | Farmer grows what is bought | Wheat and rice in Haryana |
| **Market, factory** | Heavy or quick-rotting crops stay near | Sugarcane near mills, vegetables near cities |
| **Labour, farm size** | Small farms grow food first | |

**Worked example (choosing):** A place has 750 mm rain, black soil and an LGP of 150 days. A single 110-day crop would waste 40 days. So grow **sorghum with arhar**: sorghum is cut at 110 days, and arhar uses the water left below.

**A warning from zone 6.** Rice with wheat in Punjab gives high yield, but rice drinks more water than rain brings. The water table falls every year. A crop can be fit for the **market** and still not be fit for the **zone**. So maize, pulses and cotton are advised there in place of some rice.

### The same zone can have many seasons

Tamil Nadu has **7 zones** of its own. Rice there is sown in several seasons with local names, such as **Kuruvai** (June to July), **Samba** (August) and **Navarai** (December to January). So a calendar made for north India cannot be copied there.

[[fig]]

### One-liners: zones

- Agro-climatic zones of the Planning Commission: **15**. NARP zones: **127**. Agro-ecological regions: **20**.
- NBSS&LUP is at **Nagpur**.
- Punjab and Haryana lie in the **Trans-Gangetic Plains**, the most irrigated zone.
- Lowest rainfall: **Western Dry** zone. Shifting cultivation: **Eastern Himalayan** zone.
- Arid land has a growing period **below 90 days**.
- LGP begins when rain is more than **0.5 PET**.
- Cotton suits **black** soil; groundnut suits **red** soil.

"""

AFO_REPLACE = {
    "P04.T01.S07": CLASSES + ECONOMIC + NAMES + HORTI,
    "U02.T01.S01": ZONES,
}
AFO_APPEND = {}
