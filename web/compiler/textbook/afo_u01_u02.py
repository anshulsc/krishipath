"""AFO-book style chapters: environment (U01) and cropping systems with field crops (U02).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts (www.eagri.org) AGRO101, AGRO301,
AGRO302, AGRO303, ENVS302; Punjab, Tamil Nadu and Assam packages of practices and NCERT chapters in
book_build/01_sources/text.
"""
from afo_agronomy import CLIMATE, CROPPING, FARMING_SYSTEMS, ZONES

ECOLOGY = r"""
### Ecology: terms and founders

**Ecology (पारिस्थितिकी)** is the study of living things and their environment.

| Term | Given by | Year |
|---|---|---|
| **Ecology** | **Ernst Haeckel** | 1866 (many books print 1869) |
| **Ecosystem** | **A. G. Tansley** | **1935** |
| **10% law of energy** | **Lindeman** | **1942** |
| Biodiversity | Popularised by Edward Wilson | |
| Deep study of Indian grassland; father of Indian ecology | **Ramdeo Misra** | |

- **Autecology** studies one species. **Synecology** studies a community.
- **Habitat** is the address of a species. **Niche** is its role.
- **Ecotone** is the zone between two communities. More species live there; this is the **edge effect**.
- Levels go up as organism, **population, community, ecosystem, biome, biosphere**.

### Parts of an ecosystem

| Part | Role | Example |
|---|---|---|
| **Producers** (autotrophs) | Make food from sunlight | Green plants, algae |
| **Primary consumers** | Eat plants | Goat, grasshopper |
| **Secondary consumers** | Eat herbivores | Frog, small fish |
| **Decomposers** (saprophytes) | Break down dead matter | Bacteria, fungi |
| **Abiotic part** | Non-living factors | Light, water, soil, air |

### Energy and nutrients

- Energy flows **one way**. Nutrients move in a **cycle**.
- Only about **10%** of energy passes to the next trophic level.
- A **food web** is many linked food chains. It makes an ecosystem more stable.
- A **detritus food chain** starts from dead matter; a **grazing food chain** starts from green plants.

$$NPP = GPP - R$$

- GPP is gross primary productivity, R is loss by respiration, and NPP is what is left for consumers.

| Pyramid | Shape |
|---|---|
| **Energy** | **Always upright** |
| Number | Upright in grassland; inverted for one tree with many birds |
| Biomass | Upright on land; **inverted in the sea** |

**Worked example (10% law):** Plants trap 10,000 J of energy. How much reaches a secondary consumer? The herbivore gets 10%, which is 1,000 J. The secondary consumer gets 10% of that.

$$10000 \times 0.1 \times 0.1 = 100 \text{ J}$$

### Nutrient cycles

| Cycle | Type | Main store |
|---|---|---|
| **Carbon** | Gaseous | Ocean and rocks; air has CO₂ |
| **Nitrogen** | Gaseous | Atmosphere |
| **Phosphorus** | **Sedimentary** | Rocks |
| Sulphur | Mostly sedimentary | Rocks |

### Tolerance to temperature and salt

| Term | Meaning |
|---|---|
| **Eurythermal** | Tolerates a **wide** range of temperature |
| **Stenothermal** | Tolerates only a **narrow** range of temperature |
| **Euryhaline** | Tolerates a wide range of salinity |
| **Stenohaline** | Tolerates a narrow range of salinity |

**Memory aid:** **S**teno is **S**mall range. Eury is every range.

### Relations between species

| Relation | Species A | Species B | Example |
|---|---|---|---|
| **Mutualism** | + | + | *Rhizobium* and legume; mycorrhiza |
| **Commensalism** | + | 0 | Orchid on a mango branch |
| **Parasitism** | + | - | *Cuscuta* on hedge plants |
| **Predation** | + | - | Tiger and deer |
| **Competition** | - | - | Crop and weed |
| **Amensalism** | 0 | - | *Penicillium* kills bacteria |

### Ecological succession

| Type | Starts from | Pioneer |
|---|---|---|
| **Primary** | Bare rock or new sand | **Lichens** on rock |
| **Secondary** | Land that lost its plants, such as burnt forest | Fast, because soil is present |
| **Hydrarch** | Water | Phytoplankton |
| **Xerarch** | Dry land | Lichens |

- The last stable stage is the **climax community**.

### One-liners: ecology

- Ecology was named by **Haeckel**; ecosystem by **Tansley** in **1935**.
- Organisms with a narrow range of temperature tolerance are **stenothermal**.
- The pyramid of energy is **always upright**.
- The 10% law was given by **Lindeman**.
- The phosphorus cycle is **sedimentary**.
- Lichens are the pioneers on bare rock.
- *Rhizobium* and legume is **mutualism**.
- The zone between two communities is an **ecotone**.
"""

RESOURCES = r"""
### Kinds of natural resources

| Type | Meaning | Example |
|---|---|---|
| **Renewable** | Comes back in a short time | Sun, wind, water, forest |
| **Non-renewable** | Cannot be made again in human time | Coal, petroleum, minerals |
| **Biotic** | From living things | Forest, livestock |
| **Abiotic** | Non-living | Land, water, air |

- **Sustainable development** meets the needs of the present without harming the ability of future generations to meet theirs. The definition is from the **Brundtland Report, 1987**, *Our Common Future*.

### India's resources in figures

| Item | Value |
|---|---|
| Geographical area | **328.7 million ha** |
| Net sown area | About **140 million ha** |
| Share of world land | About 2.4% |
| Share of world fresh water | About 4% |
| Water used by agriculture | About **80%** |
| National Forest Policy target for forest cover | **33%**, one-third of the land |

### Biodiversity

**Biodiversity (जैव विविधता)** has three levels: **genetic, species and ecosystem**.

| Term | Meaning |
|---|---|
| **Alpha diversity** | Within one community |
| **Beta diversity** | Between two communities |
| **Gamma diversity** | Over a large region |

- A **biodiversity hotspot** needs at least **1,500 endemic plant species** and must have lost **70%** or more of its habitat. **Norman Myers** gave the idea.
- The world has **36** hotspots. **Four** touch India: **Himalaya, Indo-Burma, Western Ghats with Sri Lanka, and Sundaland (Nicobar)**.
- The **Evil Quartet** of biodiversity loss: habitat loss, over-exploitation, alien species and co-extinction.

| Conservation | Meaning | Example |
|---|---|---|
| **In situ** | In the natural home | National park, wildlife sanctuary, biosphere reserve, sacred grove |
| **Ex situ** | Outside the natural home | Zoo, botanical garden, **seed bank, gene bank**, cryopreservation |

- Cryopreservation keeps material in liquid nitrogen at **-196 °C**.

### Laws and days

| Law or treaty | Year |
|---|---|
| Wild Life (Protection) Act | **1972** |
| Water (Prevention and Control of Pollution) Act | **1974** |
| Forest (Conservation) Act | **1980** |
| Air (Prevention and Control of Pollution) Act | **1981** |
| **Environment (Protection) Act** | **1986** |
| Convention on Biological Diversity | **1992** |
| **Biological Diversity Act** | **2002** |
| National Green Tribunal Act | **2010** |

| Day | Date |
|---|---|
| World Wetlands Day | 2 February |
| World Water Day | **22 March** |
| Earth Day | 22 April |
| International Day for Biological Diversity | 22 May |
| **World Environment Day** | **5 June** |
| Ozone Day | 16 September |
| **World Soil Day** | **5 December** |

### One-liners: natural resources

- Agriculture uses about **80%** of India's fresh water.
- Four biodiversity hotspots touch India.
- A gene bank is **ex situ** conservation; a national park is **in situ**.
- Environment (Protection) Act: **1986**; Biological Diversity Act: **2002**.
- World Soil Day: **5 December**; World Environment Day: **5 June**.
- National Biodiversity Authority: **Chennai**.
"""

CROP_ENVIRONMENT = r"""
### Factors that decide where a crop grows

[[fig]]

| Factor | Parts |
|---|---|
| **Climatic** | Rain, temperature, light, humidity, wind, CO₂ |
| **Edaphic** | Soil texture, pH, moisture, air, organic matter |
| **Biotic** | Weeds, insects, diseases, bees, earthworms |
| **Physiographic** | Height, slope, direction of slope |
| **Socio-economic** | Land holding, labour, money, market, food habits, policy |

### Cardinal temperatures

**Cardinal temperatures** are the minimum, optimum and maximum temperatures for growth.

| Crop | Minimum (°C) | Optimum (°C) | Maximum (°C) |
|---|---|---|---|
| **Wheat, barley** | 0 to 5 | 25 to 31 | 31 to 37 |
| **Maize, sorghum** | 15 to 18 | 31 to 37 | 44 to 50 |

- Rate of growth roughly **doubles** for each **10 °C** rise within the normal range. This is the **van't Hoff rule** (Q₁₀ = 2).
- Growth of cool-season crops nearly stops below about **5 °C**; of warm-season crops below about **10 °C**.

### Injury from heat and cold

| Injury | Cause |
|---|---|
| **Chilling injury** | Cold above freezing point |
| **Freezing injury** | Ice forms in and between cells |
| **Suffocation** | Snow or ice cover stops oxygen |
| **Heaving** | Freezing soil lifts plants out |
| **Stem girdle (sun scald)** | Hot soil surface burns the stem |

### Light

| Group | Needs |
|---|---|
| **Heliophytes** | Full light: maize, sorghum, sugarcane |
| **Sciophytes** | Shade: betel vine, turmeric, black pepper, coffee |

### Climate and crops

| Climate need | Crop |
|---|---|
| Hot and wet | Rice, jute, rubber, coconut |
| Hot and dry | Pearl millet, sesame, castor |
| Cool and dry | Wheat, barley, gram, mustard |
| Cool and wet hills | Tea, cardamom, large cardamom |

### Society and crops

- Small holdings favour food crops; large farms favour cash crops.
- An assured price makes farmers choose rice and wheat.
- Perishable crops grow near cities and roads.

### One-liners: crop environment

- Soil factors are called **edaphic** factors.
- Lifting of plants by freezing soil is **heaving**.
- Q₁₀ is about **2** for growth.
- Shade-loving plants are **sciophytes**.
"""

POLLUTION = r"""
### Kinds of pollution

**Pollution (प्रदूषण)** is harmful change in air, water or soil.

| Pollutant | Source | Harm |
|---|---|---|
| **Sulphur dioxide (SO₂)** | Coal burning | Acid rain, leaf yellowing; **lichens** die first |
| **Nitrogen oxides (NOₓ)** | Vehicles | Acid rain, smog |
| **Carbon monoxide (CO)** | Incomplete burning | Joins haemoglobin about 200 times faster than oxygen |
| **Ozone near the ground** | Sunlight on NOₓ and hydrocarbons | Leaf flecks, lower yield |
| **PAN** (peroxyacetyl nitrate) | Photochemical smog | Silvering of the lower leaf surface |
| **Fluoride** | Brick kilns, aluminium and phosphate plants | Tip burn; fluorosis in cattle |
| **Particulate matter PM2.5, PM10** | Residue burning, dust | Lung disease |
| **CFC** | Old refrigerators | Thins the **ozone layer** |

- **Acid rain** has a pH below **5.6**.
- **Lichens** are indicators of SO₂ pollution.
- The **Montreal Protocol, 1987**, protects the ozone layer. Ozone is measured in **Dobson units**.
- The **Bhopal** gas tragedy of **1984** released **methyl isocyanate (MIC)** from a pesticide plant.

### Diseases from pollutants

| Disease | Pollutant |
|---|---|
| **Minamata** | **Mercury** |
| **Itai-itai** | **Cadmium** |
| **Blue baby (methaemoglobinaemia)** | **Nitrate** in drinking water |
| **Fluorosis** | Fluoride |
| **Black foot disease** | **Arsenic** |
| Plumbism | Lead |

- The WHO limit for nitrate in drinking water is **50 mg/L**; the Indian standard is **45 mg/L**.

### Water pollution

| Term | Meaning |
|---|---|
| **BOD** | Oxygen that microbes need to break down organic matter in water |
| **COD** | Oxygen needed to oxidise it chemically; COD is higher than BOD |
| **Eutrophication** | Too much **N and P** in water, then algae, then loss of oxygen |
| **Biomagnification** | Poison increases up the food chain, as with **DDT** |

- **High BOD means dirty water.** Clean water has BOD below 5 mg/L.

**Exam trap:** Eutrophication is caused by **nutrients**. Biomagnification is caused by poisons that do not break down, such as DDT and mercury.

### Farm causes and control

| Cause | Control |
|---|---|
| Too much nitrogen | Split doses, neem-coated urea |
| Pesticide residue | IPM, waiting period before harvest |
| **Residue burning** | Happy Seeder, baling, decomposer |
| Sewage and heavy metals | Treat first; do not grow leafy vegetables |

- Plants that clean soil are used in **phytoremediation**: *Brassica juncea* and *Pteris vittata* (arsenic fern).

### One-liners: pollution

- Minamata is due to **mercury**; itai-itai is due to **cadmium**.
- Blue baby disease is due to **nitrate**.
- Lichens indicate **SO₂** pollution.
- High BOD shows **organic pollution**.
- Acid rain has a pH below **5.6**.
- Bhopal gas: **methyl isocyanate**, 1984.
"""

REMOTE_SENSING = r"""
### Exam facts: remote sensing, GIS and GPS

| Term | Meaning |
|---|---|
| **Remote sensing** | Information about an object without touching it |
| **GIS** | Stores, analyses and maps data tied to a place |
| **GPS / GNSS** | Gives position from satellites; needs at least **4** satellites for a full fix |
| **NDVI** | Index of green cover |

$$NDVI = \frac{NIR - Red}{NIR + Red}$$

- NDVI runs from **-1 to +1**. A healthy crop reflects much **near infrared** and absorbs **red** light.

| Sensor | Energy | Use |
|---|---|---|
| **Passive** | Uses sunlight | Works in daytime and clear sky |
| **Active** (radar, LiDAR) | Sends its own signal | Works at night; radar sees through cloud |

- **NavIC** is India's own navigation system.
- **NRSC** (National Remote Sensing Centre) is at **Hyderabad**.
- **FASAL** is India's programme for crop forecasts using space, weather and land data.
"""

VARIETIES = r"""
### Green Revolution

| Fact | Answer |
|---|---|
| Father of the Green Revolution in the world | **Norman E. Borlaug** (Nobel Peace Prize, 1970) |
| Father of the Green Revolution in India | **M. S. Swaminathan** |
| First **World Food Prize**, 1987 | **M. S. Swaminathan** |
| Term "Green Revolution" coined by | **William Gaud**, 1968 |
| Dwarfing gene of wheat | *Rht* from **Norin 10** |
| Dwarfing gene of rice | *sd1* from **Dee-geo-woo-gen** |

| Variety | Point |
|---|---|
| **Lerma Rojo, Sonora 64** | Mexican dwarf wheats brought to India in the 1960s |
| **Sharbati Sonora** | From Sonora 64 by **gamma rays** |
| **Kalyan Sona, Sonalika** | Indian selections from Mexican material |
| **Taichung Native 1 (TN1)** | First dwarf rice grown in India |
| **IR 8** | "Miracle rice", IRRI, 1966 |
| **Jaya** | First dwarf rice bred in India, 1968 |

[[fig]]

### First hybrids

| Crop | First hybrid | Year |
|---|---|---|
| **Cotton** | **H-4**, by C. T. Patel, Gujarat | **1970** |
| **Pearl millet** | HB-1 | 1965 |
| **Sorghum** | CSH-1 | 1964 |
| **Castor** | GCH-3 | 1968 |
| **Pigeon pea** | ICPH 8 | 1991 |

### Colour revolutions

| Revolution | Product |
|---|---|
| **Green** | Food grain |
| **White** | Milk |
| **Blue** | Fish |
| **Yellow** | Oilseeds |
| **Golden** | Fruits, honey |
| **Silver** | Eggs |
| **Pink** | Prawn, onion |
| **Red** | Meat, tomato |
| **Round** | Potato |
| **Grey** | Fertiliser |

[[fig]]

### Why short-duration varieties matter

- They free the land early, so a second or third crop fits in.
- A **60 to 65-day** moong fits between wheat harvest and rice planting.
- Short pigeon pea made the **pigeon pea-wheat** rotation possible.

### One-liners: varieties

- The first World Food Prize went to **M. S. Swaminathan** in **1987**.
- Sharbati Sonora came from Sonora 64 by **gamma irradiation**.
- The wheat dwarfing gene came from **Norin 10**; the rice dwarfing gene from **Dee-geo-woo-gen**.
- The world's first cotton hybrid was **H-4**, 1970.
- IR 8 is called **miracle rice**.
"""

ORGANIC = r"""
### Organic farming

**Organic farming (जैविक खेती)** grows crops without synthetic fertilisers, pesticides, growth regulators or genetically modified seed. It uses crop rotation, manures, legumes and biological pest control.

| Fact | Answer |
|---|---|
| Father of modern organic farming | **Sir Albert Howard** (*An Agricultural Testament*, 1940) |
| Bio-dynamic farming | **Rudolf Steiner**, 1924 |
| Natural farming ("do nothing") | **Masanobu Fukuoka** (*The One-Straw Revolution*) |
| Zero-budget natural farming in India | **Subhash Palekar** |
| First fully organic state of India | **Sikkim**, declared in January **2016** |
| National programme | **NPOP**, run through **APEDA**, since 2001 |
| Farmer-group certification | **PGS-India** |
| Organic logo of India | **India Organic** |

- Conversion takes **2 years** for annual crops and **3 years** for perennial crops under NPOP.

### Allowed and not allowed

| Allowed | Not allowed |
|---|---|
| FYM, compost, vermicompost, green manure | **Chemical fertilisers** |
| Neem oil, *Trichoderma*, NPV, pheromone traps | Synthetic pesticides |
| Rock phosphate, gypsum, lime | Growth regulators |
| Biofertilisers | GM seed |

### Preparations

| Preparation | What goes in | Use |
|---|---|---|
| **Panchagavya** | Dung, urine, milk, curd, ghee (with jaggery, banana, coconut water) | **3% spray** |
| **Jeevamrit** | 10 kg dung, 5 to 10 L urine, 2 kg jaggery, 2 kg pulse flour, a handful of soil, 200 L water | One acre, every 15 days |
| **Beejamrit** | Dung, urine, lime, soil | Seed |
| **Dashparni ark, neemastra** | Ten leaves; neem | Pests |
| **Vermiwash** | Liquid drained from a worm bed | Spray |

| Compost method | Place or person | Point |
|---|---|---|
| **Indore method** | **Howard and Wad**, 1931 | **Aerobic**, heap or pit, turned |
| **Bangalore method** | **C. N. Acharya**, 1939 | **Anaerobic** after the first days, no turning |
| **NADEP** | N. D. Pandharipande, Maharashtra | Brick tank with holes |
| **Coimbatore method** | | Pit, starts without air |

- Vermicompost worm: *Eisenia fetida*.

### One-liners: organic farming

- Organic farming does not include **chemical fertiliser**.
- Father of organic farming: **Albert Howard**.
- First organic state: **Sikkim**.
- Indore method is **aerobic**; Bangalore method is **anaerobic**.
- Common compost worm: *Eisenia fetida*.
- NPOP is run through **APEDA**.
"""

PRECISION = r"""
### Precision farming

**Precision farming (सूक्ष्म कृषि)** gives the right input, in the right amount, at the right place and time.

| Part | Work |
|---|---|
| **GNSS** | **GPS (USA)**, GLONASS (Russia), Galileo (Europe), BeiDou (China), **NavIC (India, 7 satellites)** |
| **DGPS, RTK** | Correct the error to 1 m, and to 2 cm |
| **GIS** | Stores and joins map layers |
| **Remote sensing** | Reads light sent back by crops |
| **Yield monitor** | On the combine; makes a yield map |
| **Variable rate** | Changes the dose while moving |
| **Drone** | Survey and spray; one acre in about **7 to 10 minutes** with 10 L of water |
| **Grid soil sampling** | Maps soil fertility |

[[fig]]

| Nitrogen tool | Point |
|---|---|
| **Leaf colour chart (LCC)** | Cheap colour strips; critical value for most rice is about 3 to 4 |
| **SPAD meter** | Measures leaf greenness (chlorophyll) |
| **GreenSeeker** | Optical sensor that reads **NDVI** |

- **Laser land leveller** saves about 20 to 25% irrigation water.
- **Site-specific nutrient management (SSNM)** gives nutrients by crop need and soil supply.
- **Nano urea** was developed by **IFFCO**. It is a liquid sold in 500 ml bottles; the first version had 4% nitrogen.

[[fig]]

### Steps

1. **Measure** the variation in the field.
2. **Map** it.
3. **Decide** the dose for each zone.
4. **Apply** with a variable-rate machine.
5. **Check** the result with a yield map.

[[fig]]

### One-liners: precision farming

- The leaf colour chart is used for **nitrogen** in rice.
- SPAD meter reads **chlorophyll**.
- GreenSeeker reads **NDVI**.
- Precision farming is also called **site-specific** farming.
"""

PULSES = r"""
### Pulse facts

| Crop | Seed rate (kg/ha) | Spacing (cm) | Protein (%) | Point |
|---|---|---|---|---|
| **Chickpea (gram)** | Desi 75 to 100; kabuli 100 to 125 | 30 × 10 | About 21 | Sour leaf: **malic and oxalic acid** |
| **Pigeon pea (arhar)** | 12 to 15 | 60 × 20 | About 22 | Often cross-pollinated; deep tap root |
| **Green gram (moong)** | 15 to 20 | 30 × 10 | About 24 | Summer catch crop, 60 to 65 days |
| **Black gram (urd)** | 15 to 20 | 30 × 10 | About 24 | Rich in phosphoric acid |
| **Lentil (masur)** | 30 to 40 | 22.5 to 25 | About 25 | Needs cool weather |
| **Field pea** | 75 to 100 | 30 × 10 | About 22 | Leaflets change into tendrils |
| **Cowpea** | 20 to 25 | 45 × 15 | About 23 | Grain, vegetable, fodder and cover crop |
| **Lathyrus (khesari)** | | | About 28 | **ODAP (BOAA)** causes **lathyrism** |

- Pulses need little nitrogen: **15 to 20 kg N/ha** as a starter, with 40 to 60 kg P₂O₅.
- **Rhizobium** culture is mixed with seed: 200 g for about 10 to 12 kg of seed.
- **Nipping** in chickpea removes the top bud at **30 to 40 days**. It gives more branches.
- Critical stages for water: **branching or pre-flowering and pod filling**.

| *Rhizobium* species | Legume group |
|---|---|
| *R. leguminosarum* bv. *viciae* | Pea, lentil |
| *R. leguminosarum* bv. *trifolii* | Berseem |
| *R. leguminosarum* bv. *phaseoli* | Rajmash |
| *Sinorhizobium (R.) meliloti* | Lucerne |
| *Bradyrhizobium japonicum* | Soybean |
| *Bradyrhizobium* sp. | Cowpea, groundnut |

[[fig]]

| Group | Germination | Example |
|---|---|---|
| **Hypogeal** | Seed leaves stay below soil | Gram, pea, lentil, pigeon pea |
| **Epigeal** | Seed leaves come above soil | Green gram, black gram, cowpea, soybean |

[[fig]]

### One-liners: pulses

- India is the **largest producer and consumer** of pulses.
- **Chickpea** has the largest share of India's pulse output; **Madhya Pradesh** is a leading pulse state.
- The sour taste of gram leaf is due to **malic acid**.
- Lathyrism is caused by **khesari dal**.
- ICAR-Indian Institute of Pulses Research: **Kanpur**.
- The International Year of Pulses was **2016**. World Pulses Day is **10 February**.
"""

OILSEEDS = r"""
### Oilseed facts

| Crop | Seed rate (kg/ha) | Spacing (cm) | Oil (%) | Point |
|---|---|---|---|---|
| **Groundnut** | Kernels: bunch 100 to 120; spreading 80 to 100 | 30 × 10; 45 × 10 to 15 | 45 to 50 | **Peg** carries the pod into soil |
| **Mustard (raya)** | 4 to 6 | 30 to 45 × 10 to 15 | 35 to 42 | Pungent due to **allyl isothiocyanate** |
| **Soybean** | 65 to 75 | 45 × 5 | About 20 | About **40% protein** |
| **Sunflower** | 5 to 8 | 60 × 30 | 36 to 45 | Day-neutral; needs bees |
| **Sesame** | 4 to 5 | 30 × 15 | About 50 | **Queen of oilseeds** |
| **Safflower** | 7 to 20 | 45 × 20 | 28 to 32 | Deep root; **linoleic acid** is good for heart patients |
| **Castor** | 10 to 15 | 90 × 60 | 45 to 50 | **Ricinoleic acid**; **ricin** in the cake is a poison |
| **Linseed** | 20 to 30 | 20 to 30 | 36 to 42 | Drying oil; **linolenic acid**; fibre is flax |
| **Niger** | | | 35 to 40 | Tribal hill crop |

### Special points

- **Pegging** is the most critical stage of groundnut. Give **gypsum** at flowering and pegging for calcium and sulphur.
- Groundnut is an **unpredictable legume**.
- **Aflatoxin** in groundnut comes from *Aspergillus flavus*.
- **Canola** means below **2% erucic acid** in oil and below **30 micromoles** of glucosinolate per gram of meal.
- Oilseeds need **sulphur**, because it raises oil content.

[[fig]]

| Brassica | Name | Chromosomes (2n) |
|---|---|---|
| *B. rapa (campestris)* | Toria, yellow and brown sarson | 20 |
| *B. nigra* | Black mustard | 16 |
| *B. oleracea* | Cabbage group | 18 |
| *B. juncea* | **Indian mustard (raya)** | **36** |
| *B. napus* | Gobhi sarson, canola | 38 |
| *B. carinata* | Ethiopian mustard | 34 |

- Their link is called the **Triangle of U** (Nagaharu U, 1935).

[[fig]]

### One-liners: oilseeds

- Sesame is the **queen of oilseeds**; oil is about 50%.
- Mustard pungency: **allyl isothiocyanate**.
- Castor oil has **ricinoleic acid**.
- Safflower is rich in **linoleic acid**; linseed in **linolenic acid**.
- The Yellow Revolution is about **oilseeds**. The Technology Mission on Oilseeds began in **1986**.
- Rapeseed-mustard research: ICAR institute at **Bharatpur**, Rajasthan. Groundnut: **Junagadh**. Soybean: **Indore**.
"""

FIBRE_CROPS = r"""
### Cotton

| Species | Type | Chromosomes (2n) |
|---|---|---|
| *Gossypium hirsutum* | American or upland; most of India's area | **52** |
| *G. barbadense* | Egyptian or Sea Island; longest fibre | **52** |
| *G. arboreum* | Desi | **26** |
| *G. herbaceum* | Desi | **26** |

- India grows **all four** cultivated species.
- Cotton is called **white gold**. The black soil that suits it is called **regur**.
- Cotton needs at least **180 to 200 frost-free days**.
- **Monopodial** branches are vegetative. **Sympodial** branches bear fruit.
- **Kapas** is seed cotton; **lint** is the fibre after ginning; **fuzz** is the short hair left on the seed.
- **Gossypol** in the seed is toxic to simple-stomached animals.

$$\text{Ginning percentage} = \frac{\text{weight of lint}}{\text{weight of seed cotton}} \times 100$$

| Staple length | Group |
|---|---|
| 20 mm and below | Short |
| 20.5 to 24.5 mm | Medium |
| 25 to 27 mm | Medium long |
| 27.5 to 32 mm | Long |
| 32.5 mm and above | Extra long |

- **Bt cotton** was approved in India in **2002**. The gene is *cry1Ac* from *Bacillus thuringiensis*; Bollgard II adds *cry2Ab*.
- **Topping** at 80 to 90 days stops upward growth.

[[fig]]

### Jute and mesta

| Point | *Corchorus capsularis* | *C. olitorius* |
|---|---|---|
| Name | White jute | **Tossa** jute |
| Pod | Round | Long, cylindrical |
| Water logging | Stands it in later stages | Does not stand it |
| Leaf taste | Bitter | Sweet |
| Seed rate (kg/ha) | 10 | 5 to 7 |

- Jute is called the **golden fibre**. It is a **bast (stem) fibre**.
- **Retting** loosens the fibre by microbes in slow, clean water at about **34 °C**; it takes 10 to 20 days.
- Harvest at the **small-pod stage**, about 120 days.
- **West Bengal** grows most of India's jute.

[[fig]]

| Fibre | Plant part |
|---|---|
| Cotton | Seed hair |
| Jute, sunhemp, mesta, flax, ramie | Stem (bast) |
| Sisal | Leaf |
| Coir | Fruit husk |

[[fig]]

### One-liners: fibre crops

- American cotton has **52** chromosomes; desi cotton has **26**.
- Bt gene comes from *Bacillus thuringiensis*.
- Central Institute for Cotton Research: **Nagpur**. Jute institute (CRIJAF): **Barrackpore**.
- Fruiting branch of cotton: **sympodial**.
- Jute fibre is freed by **retting**.
"""

SUGAR_CROPS = r"""
### Sugarcane

| Species | Point |
|---|---|
| *Saccharum officinarum* | **Noble cane**; thick, high sugar |
| *S. spontaneum* | Wild; gives hardiness and disease resistance |
| *S. barberi* | Indian cane |
| *S. sinense* | Chinese cane |

- **Nobilisation** is crossing wild cane back to noble cane. **C. A. Barber** and **T. S. Venkataraman** did it at **Coimbatore**; the first variety was **Co 205**.

| Planting time | Name | Duration |
|---|---|---|
| January to March | **Suru (eksali)**, spring | 12 months |
| October | Pre-seasonal, autumn | 13 to 15 months |
| July to August | **Adsali** | **16 to 18 months** |

| Item | Value |
|---|---|
| Setts | About 40,000 to 50,000 three-bud setts per ha |
| Row spacing | 75 to 90 cm in the north |
| Part used for seed | **Top one-third** of the cane |
| Critical stage for water | **Formative (tillering)** stage |
| Nutrients | About 150:60:60 kg N, P₂O₅, K₂O per ha in north India |
| Flowering | Called **arrowing**; lowers sugar |

[[fig]]

- Harvest when the **Brix reading is 18 or more** and the top-to-bottom Brix ratio is near **1:1**.
- **Gur** recovery is about 10 to 12%; sugar recovery is about 10%.
- **Trash mulching** saves water and controls shoot borer and weeds.
- **Earthing up and tying (propping)** stop lodging.

| By-product | Use |
|---|---|
| **Bagasse** | Fuel, paper |
| **Molasses** | Alcohol, ethanol |
| **Pressmud** | Manure |

### Sugar beet

- *Beta vulgaris*; a **biennial** root crop with **15 to 18%** sugar.
- The first year gives the root; the second year gives seed after cold (**vernalisation**).
- Duration is only 5 to 6 months and it stands salt well.

[[fig]]

### One-liners: sugar crops

- Noble cane is *Saccharum officinarum*.
- Adsali cane stays **16 to 18 months**.
- Use the **top third** of cane for planting.
- Flowering of cane is called **arrowing**.
- Sugarcane Breeding Institute: **Coimbatore**. Indian Institute of Sugarcane Research: **Lucknow**.
- **Uttar Pradesh** has the largest sugarcane area.
"""

COMMERCIAL_CROPS = r"""
### Tobacco

| Fact | Answer |
|---|---|
| Botanical name | *Nicotiana tabacum*; *N. rustica* is for hookah and chewing |
| Alkaloid | **Nicotine**, made in the **roots** and stored in leaves |
| Seed | Very small; about 11,000 to 12,000 seeds per gram |
| **Topping** | Removal of the flower head; leaves become bigger and richer in nicotine |
| **Desuckering** | Removal of side shoots |
| **Priming** | Leaf-by-leaf harvest from the bottom |
| Quality enemy | **Chloride**: leaves burn badly, so give potassium **sulphate**, not chloride |
| Research | ICAR institute at **Rajahmundry**, Andhra Pradesh |

| Curing | Tobacco |
|---|---|
| **Flue curing** | Virginia cigarette (FCV) |
| **Air curing** | Burley |
| **Sun curing** | Bidi, natu |
| **Fire (smoke) curing** | Chewing |

[[fig]]

### Potato

| Fact | Answer |
|---|---|
| Botanical name | *Solanum tuberosum*, 2n = **48** |
| Edible part | Stem tuber |
| Tuber formation | Best near **20 °C**; stops near 30 °C |
| Seed rate | 25 to 30 quintals per ha of 30 to 50 g tubers |
| Spacing | 60 × 20 cm |
| Critical stage | **Stolon and tuber formation** |
| **Greening** | Sunlight forms **solanine**; cover by earthing up |
| Break dormancy | Thiourea 1% plus gibberellic acid 1 ppm |
| Storage | 2 to 4 °C for seed |
| Chips need | Low reducing sugar, high dry matter; Kufri Chipsona |
| Research | CPRI, **Shimla** |

### One-liners: commercial crops

- Nicotine is formed in the **roots**.
- FCV tobacco is **flue-cured**.
- Topping in tobacco removes the **flower head**.
- Potato is a **stem** tuber; sweet potato is a **root** tuber.
- Green potato has **solanine**.
"""

FODDER_CROPS = r"""
### Fodder facts

| Crop | Seed rate (kg/ha) | First cut | Point |
|---|---|---|---|
| **Berseem** | 25 to 30 | 45 to 60 days, then every 25 to 30 days | **King of fodders**; 5 to 6 cuts |
| **Lucerne** | 15 to 20 in rows; 20 to 25 broadcast | 65 to 75 days, then every 25 to 30 days | **Queen of forages**; perennial, deep root |
| **Oat** | 75 to 100 | 60 days | Rabi cereal fodder; good for silage and hay |
| **Maize** | 40 to 60 | 60 to 70 days | **Best for silage** |
| **Sorghum (chari)** | 30 to 40 | At 50% flowering | **HCN** when young |
| **Cowpea** | 35 to 40 | 50 to 60 days | Mix with maize or sorghum |
| **Guar** | 35 to 40 | 60 to 75 days | Dry areas; gum in seed |
| **Hybrid Napier (NB)** | 30,000 to 40,000 cuttings | 60 to 75 days, then every 45 days | Pearl millet × Napier; **sterile triploid**, planted by slips |

[[fig]]

### Poisons in fodder

| Poison | Crop |
|---|---|
| **HCN (dhurrin)** | Young or drought-hit **sorghum** |
| **Oxalate** | Hybrid Napier, bajra, **paddy straw** |
| **Nitrate** | Heavily fertilised oat, maize |
| **Mimosine** | **Subabul** |
| **Saponin (bloat)** | Berseem, **lucerne** |

- In the 2016 paper the richest source of oxalate among berseem, wheat straw, paddy straw and mustard cake was **paddy straw**.

### Silage and hay

| Point | Silage | Hay |
|---|---|---|
| Method | Green fodder fermented **without air** | Fodder **dried** in the sun |
| Dry matter | 30 to 35% when filled | Moisture 15% or less when stored |
| Acid | **Lactic acid**; pH about **3.8 to 4.2** | None |
| Best crop | **Maize**, sorghum, oat | Berseem, lucerne, oat |
| Best stage | Milk to dough stage of maize | Early flowering |

- **Haylage** is half-dried silage with 40 to 60% dry matter.

[[fig]]

[[fig]]

### One-liners: fodder

- Best crop for silage: **maize**, because it is rich in sugar.
- Berseem needs *Rhizobium trifolii*.
- Mimosine is found in **subabul**.
- Indian Grassland and Fodder Research Institute: **Jhansi**.
- Silage is made **without air**; hay is **dried**.
"""

CROPPING_ONE_LINERS = r"""
### One-liners: cropping systems

- Relay crop is sown **before** the first crop is harvested.
- LER above 1 means intercropping is **better**.
- Multi-storey cropping is common in **coconut** gardens.
- Cropping intensity above 100% means more than one crop a year.
- Rice-wheat is the largest cropping system of India, on about **10 million ha**.
- ICAR-Indian Institute of Farming Systems Research: **Modipuram, Meerut**.
"""

AFO_REPLACE = {
    "U01.T01.S01": ECOLOGY,
    "U01.T01.S02": RESOURCES,
    "U01.T01.S03": CROP_ENVIRONMENT,
    "U01.T02.S01": POLLUTION,
    "U01.T02.S03": CLIMATE,
    "U02.T01.S02": VARIETIES,
    "U02.T01.S03": CROPPING + CROPPING_ONE_LINERS,
    "U02.T01.S04": FARMING_SYSTEMS,
    "U02.T01.S05": ORGANIC,
    "U02.T01.S06": PRECISION,
    "U02.T02.S02": PULSES,
    "U02.T02.S03": OILSEEDS,
    "U02.T02.S04": FIBRE_CROPS,
    "U02.T02.S05": SUGAR_CROPS,
    "U02.T02.S06": COMMERCIAL_CROPS,
    "U02.T02.S07": FODDER_CROPS,
}
AFO_APPEND = {
    "U01.T03.S01": REMOTE_SENSING,
    "U02.T01.S01": ZONES,
}
