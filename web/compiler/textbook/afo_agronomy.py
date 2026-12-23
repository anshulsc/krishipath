"""AFO-book style chapters: agronomy, weather, dryland, cropping and farming systems, weeds.

Same conventions as full_diseases.py. Main sources: the ICAR e-Course for B.Sc. Agriculture prepared by
TNAU (www.eagri.org): AGRO101, AGRO102, AGRO103, AGRO301-304, FRST201, SSAC121; plus the texts in
book_build/01_sources/text. Numbers were checked against those texts.
"""

AGRONOMY = r"""
### Agronomy and agro-ecosystem

**Agronomy (सस्य विज्ञान)** comes from the Greek words *agros* (field) and *nomos* (to manage). It is the science of crop production and soil management. **Pietro de Crescenzi** of Italy wrote the early farm book *Ruralia commoda* (printed 1471). **Jethro Tull** is called the father of tillage.

| Point | Agro-ecosystem | Natural ecosystem |
|---|---|---|
| Species diversity | Low, often one crop | High |
| Energy | Sun plus fuel, fertiliser and labour | Sun only |
| Nutrient cycle | Open, lost with the harvest | Mostly closed |
| Stability | Low, needs human control | High |
| Net productivity | High | Medium |

An agro-ecosystem is judged by **productivity, stability, sustainability and equitability**.

### Tillage

**Tillage (भू-परिष्करण)** is the mechanical manipulation of soil to give good conditions for germination and crop growth. **Tilth** is the physical condition of the soil that results from tillage.

| Type | What is done | Example |
|---|---|---|
| Primary tillage | Opens the compact soil after harvest | Country plough, mould board plough, disc plough |
| Secondary tillage | Breaks clods and levels the surface | Harrow, cultivator, planker |
| Wet tillage (**puddling**) | Ploughing in standing water | Transplanted rice |
| Subsoiling | Breaks the hard pan without turning the soil | Chisel plough |
| Minimum tillage | Only the operations needed for a good seedbed | |
| **Zero tillage** | Seed is placed in undisturbed soil | Wheat after rice |
| Stubble mulch tillage | Crop residue stays on the surface | Dry and windy areas |

- Depth of ploughing is **12 to 20 cm** for most field crops.
- It is 10 to 20 cm for shallow-rooted crops and **15 to 30 cm** for deep-rooted crops.
- Puddling makes a hard layer below the surface. It cuts deep percolation loss but destroys soil structure.
- **Blind tillage** is tillage after sowing but before the crop emerges.

**Exam trap:** Puddling helps rice but harms the wheat that follows, because the soil structure is broken.

### Seed rate and plant population

$$\text{Plant population per ha} = \frac{10000}{\text{row spacing (m)} \times \text{plant spacing (m)}}$$

$$\text{Seed rate (kg/ha)} = \frac{\text{plants per ha} \times \text{seeds per hill} \times \text{test weight (g)} \times 100}{1000 \times 1000 \times \text{germination (\%)}}$$

**Worked example (Plant population):** Maize is sown at 60 cm × 20 cm. Convert to metres: 0.60 and 0.20. Divide 10000 by 0.60 × 0.20.

$$\frac{10000}{0.60 \times 0.20} = 83333 \text{ plants per ha}$$

- **Test weight** is the weight of **1000 seeds** in grams.
- Sow at a depth of about **3 to 4 times** the seed diameter; most field crops are sown **3 to 5 cm** deep.

| Sowing method | How it is done | Example |
|---|---|---|
| Broadcasting | Seed is scattered by hand | Small seeds, green manure |
| Dibbling | Seed is put in holes at fixed spacing | Cotton, maize |
| Kera | Seed is dropped by hand in the plough furrow | Dryland crops |
| Pora | Seed is dropped through a tube behind the plough | Dryland wheat |
| Drilling | Seed drill places seed at even depth and spacing | Wheat |
| Transplanting | Nursery seedlings are shifted to the field | Rice, tobacco, tomato |

| Planting pattern | Point |
|---|---|
| Square | Equal row and plant spacing |
| Rectangular | Wide rows, close plants; the usual pattern for field crops |
| Triangular | Suits wide-spaced crops such as coconut and mango |
| Paired row | Two rows are brought close and the free space takes an intercrop |

### Laws used in crop production

| Law | Given by | Idea |
|---|---|---|
| **Law of the minimum** | Justus von **Liebig** | The scarcest nutrient decides the yield |
| **Law of limiting factors** | **Blackman**, 1905 | The slowest factor decides the rate |
| **Law of diminishing returns** | **Mitscherlich**, 1909 | Each extra dose adds less yield than the last |

### One-liners: agronomy

- *Agros* means field and *nomos* means to manage.
- *Ruralia commoda*: **Pietro de Crescenzi**; father of tillage: **Jethro Tull**.
- Tilth is the result; tillage is the operation.
- Puddling is **wet tillage**, done for transplanted rice.
- Test weight is the weight of **1000 seeds**.
- At 60 cm × 20 cm spacing, one hectare holds **83,333** plants.
- LER of 1.3 means **30%** more land would be needed under sole crops.
- In relay cropping the second crop is sown **before harvest** of the first.
- Subabul (*Leucaena leucocephala*) is the common **alley-cropping** tree.
- Liebig: law of the minimum; Blackman: limiting factors; Mitscherlich: diminishing returns.
"""

CROPPING = r"""
### Cropping system terms

| Term | Meaning | Example |
|---|---|---|
| **Monoculture** | Same crop on the same land every year | Rice after rice |
| **Mixed cropping** | Two or more crops without a row pattern | Wheat + gram |
| **Intercropping** | Two or more crops in a definite row pattern | Sorghum + pigeon pea |
| **Relay cropping** | Next crop is sown before the first is harvested | Rice, then pulse |
| **Ratooning** | New crop from the stubble | Sugarcane, sorghum |
| **Alley cropping** | Crops between hedgerows of trees | Maize between subabul |
| **Multi-storey cropping** | Plants of different heights together | Coconut + pepper + cocoa + pineapple |
| **Catch crop** | Short crop that fills a gap | Green gram |
| **Trap crop** | Draws a pest away from the main crop | |

$$\text{Cropping intensity (\%)} = \frac{\text{gross cropped area}}{\text{net sown area}} \times 100$$

$$LER = \frac{\text{intercrop yield of A}}{\text{sole yield of A}} + \frac{\text{intercrop yield of B}}{\text{sole yield of B}}$$

- An **LER above 1** means intercropping is better than sole cropping.
- **Additive series** keeps the full population of the base crop and adds the intercrop. **Replacement series** replaces some base-crop rows.

**Worked example (Land equivalent ratio):** Sorghum gives 2.0 t/ha as an intercrop and 2.5 t/ha alone. Pigeon pea gives 0.6 t/ha as an intercrop and 1.2 t/ha alone.

$$LER = \frac{2.0}{2.5} + \frac{0.6}{1.2} = 0.8 + 0.5 = 1.3$$
"""

ZONES = r"""
### Agro-climatic and agro-ecological zones

| Made by | Number |
|---|---|
| **Planning Commission** (agro-climatic zones) | **15** |
| **ICAR, under NARP** (sub-zones) | **127** |
| **NBSS&LUP, Nagpur** (agro-ecological regions) | **20** |
| NBSS&LUP (agro-ecological sub-regions) | **60** |

| No. | Zone | States | Main crops |
|---|---|---|---|
| 1 | Western Himalayan | J&K, Ladakh, Himachal, Uttarakhand | Rice, maize, wheat, apple |
| 2 | Eastern Himalayan | North-east, Sikkim, Darjeeling | Rice, tea; shifting cultivation |
| 3 | Lower Gangetic Plains | West Bengal | Rice, jute |
| 4 | Middle Gangetic Plains | Bihar, eastern UP | Rice, wheat, maize |
| 5 | Upper Gangetic Plains | Western and central UP | Wheat, sugarcane, rice |
| 6 | **Trans-Gangetic Plains** | **Punjab, Haryana**, Delhi | Wheat, rice, cotton |
| 7 | Eastern Plateau and Hills | Chhattisgarh, Jharkhand, Odisha | Rice, millets |
| 8 | Central Plateau and Hills | MP, Bundelkhand, east Rajasthan | Wheat, gram, soybean |
| 9 | Western Plateau and Hills | Maharashtra, Malwa | Cotton, sorghum, sugarcane |
| 10 | Southern Plateau and Hills | Telangana, Karnataka, west Tamil Nadu | Millets, groundnut |
| 11 | East Coast Plains and Hills | Coastal Odisha, Andhra, Tamil Nadu | Rice, groundnut |
| 12 | West Coast Plains and Ghats | Kerala, Goa, Konkan | Rice, coconut, spices, rubber |
| 13 | Gujarat Plains and Hills | Gujarat | Groundnut, cotton |
| 14 | **Western Dry** | West **Rajasthan** | Pearl millet, moth bean, guar |
| 15 | Islands | Andaman and Nicobar, Lakshadweep | Coconut, rice |

- Highest net irrigated share and cropping intensity among the big zones: **Trans-Gangetic Plains**.
- Lowest rainfall: **Western Dry** zone.
"""

AGROMET = r"""
### Weather, climate and the atmosphere

**Weather (मौसम)** is the state of the atmosphere at a given place and time. **Climate (जलवायु)** is its long-term average; climatic normals use **30 years** of data.

| Gas in dry air | Share by volume |
|---|---|
| Nitrogen | **78.08%** |
| Oxygen | **20.95%** |
| Argon | 0.93% |
| Carbon dioxide | about 0.03 to 0.04% |

| Layer | Height | Point |
|---|---|---|
| **Troposphere** | Up to about 8 km at poles and 16 km at equator | All weather happens here; temperature falls with height |
| **Stratosphere** | Up to about 50 km | Holds the **ozone** layer; temperature rises with height |
| Mesosphere | About 50 to 80 km | Coldest layer |
| Thermosphere (ionosphere) | Above 80 km | Reflects radio waves |

- Temperature falls by **6.5 °C per km** in the troposphere. This is the **normal lapse rate**.
- A rise of temperature with height is called a **temperature inversion**.

[[fig]]

### Weather instruments

| Instrument | Measures |
|---|---|
| **Pyranometer** | Total solar radiation |
| **Campbell-Stokes recorder** | Hours of bright sunshine |
| Lux meter | Light intensity |
| **Anemometer** | Wind speed |
| **Wind vane** | Wind direction |
| **Barometer**, barograph | Atmospheric pressure |
| **Psychrometer**, hygrometer | Relative humidity |
| **Rain gauge** | Rainfall |
| Thermograph | Continuous record of temperature |
| **USWB class A pan** | Evaporation |
| **Lysimeter** | Evapotranspiration |

- The **Stevenson screen** shelters the maximum, minimum, dry-bulb and wet-bulb thermometers.
- The maximum thermometer uses **mercury**; the minimum thermometer uses **alcohol**.

### Lines on weather maps

| Line | Joins places of equal |
|---|---|
| **Isobar** | Atmospheric pressure |
| **Isotherm** | Temperature |
| **Isohyet** | Rainfall |
| Isohaline | Salinity |

### Radiation

- The **solar constant** is about **2 cal/cm²/min** (1.92 to 2.02), or about 1360 W/m². It is the energy received at the top of the atmosphere.
- **Photosynthetically active radiation (PAR)** is **400 to 700 nm** (0.4 to 0.7 µm).
- **Albedo** is the share of radiation that a surface reflects.
- The sun sends **short-wave** radiation; the earth sends back **long-wave** radiation.
- **Red** light (about 660 nm) starts germination in light-sensitive seeds. **Far-red** light (about 730 nm) reverses it.

### Clouds and rain

| Family | Height | Clouds |
|---|---|---|
| High | 5 to 13 km | Cirrus, cirrocumulus, cirrostratus |
| Middle | 2 to 7 km | Altocumulus, altostratus |
| Low | 0 to 2 km | Stratus, stratocumulus, nimbostratus |
| Vertical | 0 to 13 km | Cumulus, **cumulonimbus** (thunder cloud) |

- The WMO system has **10** cloud types. It grew from the work of **Luke Howard**, 1803.
- Rain drops are larger than **0.5 mm**; **drizzle** drops are smaller.
- Hail pieces are about 5 to 50 mm across.

| Type of rain | Cause |
|---|---|
| Convectional | Hot air rises and cools |
| **Orographic** | Moist wind climbs a mountain |
| Cyclonic (frontal) | Warm and cold air masses meet |

| Artificial rain | Cloud | Material |
|---|---|---|
| Cold-cloud seeding | Below 0 °C | **Silver iodide**, dry ice (solid CO₂) |
| Warm-cloud seeding | Above 0 °C | **Common salt**, water drops |

- **Vincent Schaefer** showed that dry ice can start precipitation from a cold cloud.

### Monsoon in India

| Season | Months |
|---|---|
| **South-west monsoon** | June to September; gives most of India's rain |
| **North-east monsoon** | October to December; main rain of Tamil Nadu |
| Winter | January and February |
| Summer (pre-monsoon) | March to May |

- **Coriolis force** turns wind to the **right** in the Northern Hemisphere and to the left in the Southern.
- A **rainy day** in India has at least **2.5 mm** of rain.

### Weather forecast

| Range | Period | Use |
|---|---|---|
| Nowcast | 0 to 2 hours | Storm warning |
| Short range | Up to **72 hours** | Spraying, irrigation |
| **Medium range** | 3 to **10 days** | Sowing, harvest, agro-advisory |
| Long range | More than 10 days to a season | Monsoon forecast, planning |

- **Crop weather calendars** show the normal weather and the warnings needed at each crop stage.

### Drought

| Kind | Meaning |
|---|---|
| **Meteorological** | Rainfall is well below normal; below **75%** of normal |
| **Hydrological** | Rivers, tanks and groundwater fall low |
| **Agricultural** | Soil moisture is too low for the crop |

### Growing degree days

$$GDD = \sum \left( \frac{T_{max} + T_{min}}{2} - T_{base} \right)$$

- Base temperature is about **10 °C** for warm-season crops such as maize.

**Worked example (Growing degree days):** The day's maximum is 34 °C and minimum is 20 °C. The base temperature is 10 °C.

$$GDD = \frac{34 + 20}{2} - 10 = 17$$

**Exam trap:** An **isohyet** joins equal rainfall, but an **isobar** joins equal pressure.

### One-liners: agro-meteorology

- Climatic normals are based on **30 years**.
- Weather happens in the **troposphere**; ozone lies in the **stratosphere**.
- Normal lapse rate: **6.5 °C per km**.
- Sunshine hours are measured by the **Campbell-Stokes** recorder.
- Wind speed: anemometer; wind direction: wind vane.
- Evapotranspiration is measured by a **lysimeter**.
- PAR is **400 to 700 nm**.
- Cold clouds are seeded with **silver iodide**; warm clouds with **common salt**.
- Tamil Nadu gets its main rain from the **north-east monsoon**.
- Medium-range forecast covers **3 to 10 days**.
- A rainy day has **2.5 mm** or more of rain.
"""

DRYLAND = r"""
### Dry farming, dryland farming and rainfed farming

| Point | Dry farming | Dryland farming | Rainfed farming |
|---|---|---|---|
| Annual rainfall | Below **750 mm** | Above **750 mm**, up to 1150 mm | Above **1150 mm** |
| Growing season | Less than 75 days | 75 to 120 days | More than 120 days |
| Region | Arid | Semi-arid | Humid and sub-humid |
| Crop failure | Common | Less common | Rare |
| Main need | Save soil water | Save soil water | Drain extra water |

- About **70%** of India's cultivated area was rainfed in the classic count: 101 of 143 million ha. It gave about **42%** of the food grain.
- The All India Coordinated Research Project for Dryland Agriculture began in **1970**.
- **CRIDA**, the Central Research Institute for Dryland Agriculture, is at **Hyderabad**.
- **CAZRI**, the Central Arid Zone Research Institute, is at **Jodhpur**.

**Exam trap:** Books differ. Some use only 750 mm to separate dryland from rainfed farming. The three-part table above is the one most often asked.

### Problems of dryland

- Rain is low, uncertain and badly spread, so **moisture** is the main limit.
- Soils are shallow, eroded and short of organic matter and nitrogen.
- Farmers have little money for inputs.

### Saving soil moisture

| Practice | What it does |
|---|---|
| **Summer (off-season) ploughing** | Lets rain enter; kills weeds and pests |
| **Contour bunding** | Checks run-off on gentle slopes in drier areas |
| **Graded bunding** | Drains extra water safely in wetter areas |
| **Ridges and furrows, tied ridges** | Hold rain where it falls |
| **Broad bed and furrow** | Drains and stores water in **black soils**; developed at ICRISAT |
| **Mulching** | Cuts evaporation and weeds |
| **Farm pond** | Stores run-off for life-saving irrigation |

| Mulch | Material |
|---|---|
| Dust (soil) mulch | Loose surface soil |
| Stubble or straw mulch | Crop residue |
| Plastic mulch | Polythene sheet |
| Live mulch | Cover crop |

### Anti-transpirants

| Type | How it works | Example |
|---|---|---|
| **Stomata closing** | Closes the stomata | **PMA** (phenyl mercuric acetate), atrazine in low dose |
| **Film forming** | Thin film on the leaf | Mobileaf, hexadecanol, silicone |
| **Reflecting** | Reflects light and cools the leaf | **Kaolin** 5%, lime wash |
| **Growth retardant** | Less shoot, more root | **CCC (cycocel)** |

### Mid-season corrections and contingency crops

- Thin the plants, spray 2% urea after rain, and give one life-saving irrigation.
- When the monsoon is late, choose short-duration crops such as **green gram, black gram, cowpea, pearl millet, sesame, castor or horse gram**.

### Agroforestry

**Agroforestry (कृषि वानिकी)** grows trees with crops or animals on the same land, together or in turn.

[[fig]]

| System | Parts |
|---|---|
| **Agri-silviculture** | Crops + trees |
| **Silvi-pasture** | Trees + pasture + animals |
| **Agri-silvi-pasture** | Crops + trees + pasture |
| **Agri-horticulture** | Crops + fruit trees |
| **Horti-pasture** | Fruit trees + pasture |
| **Alley cropping** | Crops between hedgerows |
| **Taungya** | Crops between young forest trees |
| **Shelterbelt, windbreak** | Tree rows against wind |

- **Taungya** began in **Burma (Myanmar)**: *taung* means hill and *ya* means cultivation.
- India made a **National Agroforestry Policy** in **2014**, the first country to do so.
- The Central Agroforestry Research Institute is at **Jhansi**.
- **ICRAF** (World Agroforestry) has its headquarters at **Nairobi, Kenya**.
- **Khejri** (*Prosopis cineraria*) is the main agroforestry tree of Rajasthan. **Poplar** is planted with wheat and sugarcane in Punjab, Haryana and western UP.

### One-liners: dryland and agroforestry

- Dry farming: rainfall below **750 mm**.
- The main limiting factor of dryland is **soil moisture**.
- CRIDA: **Hyderabad**; CAZRI: **Jodhpur**; agroforestry institute: **Jhansi**.
- Broad bed and furrow suits **black soils**.
- PMA **closes stomata**; kaolin **reflects light**; cycocel **slows growth**.
- Taungya started in **Burma**.
- National Agroforestry Policy: **2014**.
- Khejri is *Prosopis cineraria*; subabul is *Leucaena leucocephala*.
"""

FARMING_SYSTEMS = r"""
### Farming system and its parts

A **farming system (कृषि प्रणाली)** is the whole set of enterprises on a farm: crops, animals, trees and the household. An **integrated farming system (IFS)** links them so that the waste of one becomes the input of another.

| Term | Meaning |
|---|---|
| Cropping pattern | Yearly share and order of crops in an area |
| Cropping system | Crops of a farm and how they interact with resources |
| **Farming system** | Crops plus livestock, fish, trees and other enterprises |
| Specialised farming | 50% or more income from one enterprise |
| Diversified farming | No single enterprise gives 50% of income |
| **Mixed farming** | Crops with livestock; livestock gives at least 10% of income |

**Exam trap:** **Mixed cropping** is two crops in one field. **Mixed farming** is crops with animals.

[[fig]]

### Links between enterprises

| From | Gives | To |
|---|---|---|
| Crops | Straw, bran, fodder | Cattle, poultry |
| Cattle | Dung, urine | Biogas, manure, fish pond |
| Biogas plant | Slurry | Crops, fish pond |
| Poultry | Droppings, rich in N and P | Fish pond, crops |
| Fish pond | Silt and nutrient-rich water | Crops |
| Bees | Pollination | Oilseeds, fruits |

### Systems for different land

| Land | Suitable system |
|---|---|
| Wetland | Rice + fish + duck, rice + Azolla, rice + poultry |
| Irrigated upland | Crops + dairy + biogas |
| Dryland | Crops + goat or sheep + trees |
| Hills | Crops + horticulture + pig or poultry |

- In **rice-fish culture** a trench gives the fish shelter when water is low.
- Benefits: more income per hectare, year-round work, recycling, better soil and lower risk.

### One-liners: farming systems

- The key idea of IFS is **recycling** of waste between enterprises.
- Mixed farming joins **crops and livestock**.
- Specialised farm: one enterprise gives **50% or more** of the income.
- Biogas slurry is a manure and a fish-pond input.
- IFS gives work and income **round the year**.
"""

CLIMATE = r"""
### Greenhouse gases

**Greenhouse gases (हरितगृह गैसें)** trap the long-wave radiation given out by the earth. Without them the average temperature of the earth would be about **-18 °C** instead of about 15 °C.

| Gas | Main farm source | Warming power over 100 years (CO₂ = 1) |
|---|---|---|
| **Carbon dioxide (CO₂)** | Fuel, residue burning, loss of soil carbon | 1 |
| **Methane (CH₄)** | **Flooded rice**, cattle digestion, manure | About **27 to 30** |
| **Nitrous oxide (N₂O)** | **Nitrogen fertiliser**, manure | About **273** |

- The figures are from the **IPCC Sixth Assessment Report**. Older books give 21 or 25 for methane and 310 or 298 for nitrous oxide.
- **Water vapour** is the most abundant greenhouse gas.
- **CO₂** adds most to global warming because so much of it is released.

[[fig]]

### Effect on Indian agriculture

| Factor | Effect |
|---|---|
| Higher CO₂ | Helps **C₃** crops (wheat, rice) more than **C₄** crops (maize, sugarcane) |
| **Terminal heat** in March | Shrivelled wheat grain |
| Hot nights | Lower rice yield |
| Less winter chill | Apple belt moves to higher land |
| Heat in dairy animals | Less milk |
| Warmer weather | More insect generations and new pest areas |

### Agreements and missions

| Year | Event |
|---|---|
| **1972** | **Stockholm** conference; UNEP |
| **1985, 1987** | Vienna Convention; **Montreal Protocol** (ozone) |
| **1988** | **IPCC** by WMO and UNEP |
| **1992** | **Rio Earth Summit**: UNFCCC, CBD, UNCCD |
| **1997** | **Kyoto Protocol**, in force 2005 |
| **2008** | India's **National Action Plan on Climate Change**, 8 missions |
| **2011** | ICAR starts **NICRA** |
| **2015** | **Paris Agreement**: well below **2 °C**, try for **1.5 °C** |
| **2016** | **Kigali**: cuts HFCs |
| **2021** | **Glasgow (COP26)**: India's **Panchamrit**, net zero by **2070** |
| **2022** | COP27: loss and damage fund; India's **LiFE** mission |

- India's target for **net zero** emissions is **2070**.

### Adaptation and mitigation

| Adaptation: live with the change | Mitigation: cut the gases |
|---|---|
| Heat, drought and flood-tolerant varieties | **Alternate wetting and drying** in rice |
| Changed sowing date | **Direct-seeded rice** |
| Micro-irrigation, rainwater harvesting | **Neem-coated urea**, leaf colour chart |
| Crop insurance | No residue burning, zero tillage |
| Weather advisory | Agroforestry, biogas |

**Memory aid:** **M**itigation cuts e**M**issions. **A**daptation **A**djusts the farm.

### One-liners: climate change

- Methane comes from **flooded rice** and **cattle**.
- Nitrous oxide comes from **nitrogen fertiliser**.
- The Kyoto Protocol was adopted in **1997**; the Paris Agreement in **2015**.
- NICRA was started in **2011** by ICAR.
- India aims for net zero by **2070**.
- C₃ crops gain more from extra CO₂ than C₄ crops.
- Alternate wetting and drying cuts **methane** from rice.
"""

CROP_DIVERSITY = r"""
### Botanical names, families and origin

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
| **Indian mustard** | *Brassica juncea* | Brassicaceae | 36 | India, China |
| **Sunflower** | *Helianthus annuus* | Asteraceae | 34 | North America |
| **Sesame** | *Sesamum indicum* | Pedaliaceae | 26 | Africa, India |
| **Castor** | *Ricinus communis* | Euphorbiaceae | 20 | Ethiopia |
| **Linseed** | *Linum usitatissimum* | Linaceae | 30 | South-west Asia |
| **Cotton (American)** | *Gossypium hirsutum* | Malvaceae | 52 | Mexico |
| **Jute** | *Corchorus* spp. | Malvaceae (Tiliaceae) | 14 | India, Africa |
| **Sugarcane** | *Saccharum officinarum* | Poaceae | 80 | New Guinea |
| **Potato** | *Solanum tuberosum* | Solanaceae | 48 | Peru |
| **Tobacco** | *Nicotiana tabacum* | Solanaceae | 48 | Central America |
| **Safflower** | *Carthamus tinctorius* | Asteraceae | 24 | South-west Asia |
| **Berseem** | *Trifolium alexandrinum* | Fabaceae | 16 | Egypt |
| **Lucerne** | *Medicago sativa* | Fabaceae | 32 | South-west Asia |

All of these belong to the grass family, **Poaceae (Gramineae)**.

| Pulse | Botanical name |
|---|---|
| **Chickpea (gram)** | *Cicer arietinum* |
| **Pigeon pea (arhar)** | *Cajanus cajan* |
| **Green gram (moong)** | *Vigna radiata* |
| **Black gram (urd)** | *Vigna mungo* |
| **Lentil (masur)** | *Lens culinaris* |
| **Pea** | *Pisum sativum* |
| **Cowpea** | *Vigna unguiculata* |

Pulses belong to the family **Leguminosae (Fabaceae)**.

[[fig]]

### Crops by season

| Season | Sowing | Harvest | Crops |
|---|---|---|---|
| **Kharif** | June to July | September to October | Rice, maize, sorghum, pearl millet, cotton, groundnut, soybean |
| **Rabi** | October to November | March to April | Wheat, barley, gram, mustard, lentil, pea |
| **Zaid (summer)** | March to April | May to June | Moong, watermelon, cucumber |

### Crops by use

| Group | Meaning | Example |
|---|---|---|
| **Cover crop** | Protects soil from erosion | Cowpea, groundnut |
| **Green manure crop** | Ploughed in while green | Dhaincha, sunhemp |
| **Catch crop** | Fills a short gap | Moong |
| **Smother crop** | Suppresses weeds | Cowpea, mustard |
| **Nurse crop** | Helps the main crop establish | |
| **Cash crop** | Grown for sale | Cotton, sugarcane, tobacco |

### Day-length groups

| Group | Crops |
|---|---|
| **Short-day** | Rice, sorghum, soybean |
| **Long-day** | Wheat, barley, oat |
| **Day-neutral** | Cotton, sunflower, tomato |

### Forage facts

- **Berseem** is called the king of fodder crops; **lucerne** the queen.
- **Maize** is the best crop for silage. Silage is green fodder kept without air.
- **Hay** is dried fodder with about 15% moisture or less.
- **Paddy straw** is rich in **oxalates**.
- Young sorghum can carry **HCN (prussic acid)**. Do not graze it early.

### One-liners: crop diversity

- Pulses belong to **Leguminosae**.
- Maize came from **Mexico**; finger millet and sorghum from **Africa**.
- Mustard family: **Cruciferae**; sunflower family: **Compositae**; cotton family: **Malvaceae**.
- Wheat is a **long-day** plant; rice is a **short-day** plant.
- Maize is best for **silage**.
- Dhaincha (*Sesbania aculeata*) and sunhemp (*Crotalaria juncea*) are **green manure** crops.
"""

WEED_BASICS = r"""
### What is a weed

A **weed (खरपतवार)** is a plant growing where it is not wanted. **Jethro Tull** first used the word in print in its present sense.

| Pest | Share of the total loss caused by pests in India |
|---|---|
| **Weeds** | **37%** |
| Insects | 29% |
| Diseases | 22% |
| Others | 12% |

### Characters of weeds

| Character | Example |
|---|---|
| **Huge seed number** | *Chenopodium album*, about 72,000 seeds per plant; *Amaranthus retroflexus*, about 1,96,000 |
| **Long seed life** | *Convolvulus arvensis*, about 50 years; *Cirsium arvense*, about 20 years |
| **Seed dormancy** | *Avena fatua* |
| **Looks like the crop (mimicry)** | *Phalaris minor* and *Avena* in wheat; *Echinochloa* in rice |
| **Fast early growth** | *Trianthema portulacastrum* |
| **Many ways to multiply** | *Cyperus rotundus* by tubers |
| **Allelopathy** | *Parthenium* releases harmful chemicals |

### Kinds of weeds

| Basis | Group | Example |
|---|---|---|
| Life cycle | Annual, kharif | *Echinochloa*, *Trianthema* |
| | Annual, rabi | *Chenopodium album* (bathua), *Phalaris minor* |
| | Biennial | *Daucus carota* (wild carrot) |
| | Perennial | *Cynodon dactylon* (doob), *Cyperus rotundus* (motha) |
| Leaf | Grass | *Cynodon dactylon* |
| | Sedge | *Cyperus rotundus* |
| | Broad-leaved | *Parthenium hysterophorus* |
| Habitat | Aquatic | *Eichhornia crassipes* (water hyacinth), *Salvinia* |

- **Sedges** have a solid, **triangular** stem. Grasses have a round stem with nodes.
- An **obligate weed** grows only with man's cultivation; a **facultative weed** grows in both wild and cultivated land.
- A **relative weed** is a crop plant out of place, such as mustard in wheat. An **absolute weed** is always unwanted.
- A **noxious weed** is very hard to control: *Cyperus rotundus*, *Parthenium*, *Eichhornia*.

### Parasitic weeds

| Weed | Hindi | Type | Host |
|---|---|---|---|
| *Striga* | Agia | **Partial root** parasite | Sorghum, maize, sugarcane |
| *Orobanche* | Bhuiphod | **Total root** parasite | Mustard, tobacco, tomato |
| *Cuscuta* (dodder) | Amarbel | **Total stem** parasite | Lucerne, berseem |
| *Loranthus* | Banda | **Partial stem** parasite | Mango and other trees |

**Memory aid:** **CO** are **CO**mplete parasites: **C**uscuta on the stem, **O**robanche on the root. Striga and Loranthus are partial.
"""

WEED_SPREAD = r"""
### How weeds spread

| Agent | Name | Example |
|---|---|---|
| Wind | **Anemochory** | *Calotropis*, *Cirsium*, *Saccharum spontaneum* |
| Water | **Hydrochory** | *Eichhornia*, *Echinochloa* |
| Animals, outside | Zoochory | *Xanthium*, *Achyranthes* stick to the coat |
| Animals, through dung | **Endozoochory** | *Prosopis*; seed passes through cattle alive |
| Man | Anthropochory | Impure crop seed, machines, raw manure |

- *Phalaris minor* and *Parthenium* came to India with imported wheat.
- *Satellite weeds* travel with crop seed because they ripen and look like it.
- Well-rotted manure carries far fewer live weed seeds than fresh dung.

### How weeds multiply

| Part | Weed |
|---|---|
| Seed | *Parthenium*, *Chenopodium* |
| **Rhizome** | *Sorghum halepense*, *Imperata cylindrica* |
| **Stolon, runner** | *Cynodon dactylon* |
| **Tuber (nut)** | *Cyperus rotundus* |
| **Bulb** | *Oxalis* |
| **Root sucker** | *Convolvulus arvensis*, *Cirsium arvense* |
| **Offset** | *Eichhornia crassipes*, *Pistia* |
"""

WEED_CROPS = r"""
### Critical period of crop-weed competition

The **critical period** is the time when weeding gives the highest return. As a thumb rule, keep a 100-day crop weed-free for the first **30 to 35 days**.

| Crop | Weed-free period needed (days from sowing) |
|---|---|
| Lowland rice | 35 |
| Upland rice | 60 |
| Sorghum | 30 |
| Maize | 30 |
| Cotton | 35 |
| Sugarcane | **90** |
| Groundnut | 45 |
| Soybean | 45 |
| Onion | 60 |
| Tomato | 30 |

### Main weeds of crops

| Crop | Weeds |
|---|---|
| **Rice** | *Echinochloa crus-galli*, *E. colona*, *Cyperus difformis* |
| **Wheat** | *Phalaris minor*, *Avena ludoviciana*, *Chenopodium album* |
| **Sorghum** | *Striga* |
| **Sugarcane** | *Cyperus rotundus*, *Striga* |
| **Mustard** | *Orobanche* |
| **Lucerne** | *Cuscuta* |
"""

WEED_CONTROL = r"""
### Physical and cultural control

| Method | Point |
|---|---|
| **Prevention** | Clean seed, clean channels, rotted manure, weed laws |
| Hand weeding, hoeing | Best for annual weeds |
| **Stale seedbed** | Weeds are made to germinate, then killed before sowing |
| **Soil solarisation** | Clear polythene on moist soil in the hot season; kills weed seeds, fungi and nematodes |
| Mulching | Black polythene stops light |
| Flooding | Controls many rice weeds |
| Crop rotation | Breaks *Phalaris minor*, for example with berseem or sugarcane |
| Close spacing, quick-growing variety | Crop shades the weeds |

$$\text{Weed control efficiency (\%)} = \frac{\text{weed dry weight in control} - \text{weed dry weight in treatment}}{\text{weed dry weight in control}} \times 100$$

$$\text{Weed index (\%)} = \frac{\text{yield of weed-free plot} - \text{yield of treated plot}}{\text{yield of weed-free plot}} \times 100$$

- A **high** weed control efficiency is good. A **low** weed index is good.
"""

WEED_BIO = r"""
### Biological control of weeds

| Weed | Agent |
|---|---|
| *Parthenium hysterophorus* (congress grass) | Mexican beetle, *Zygogramma bicolorata* |
| *Lantana camara* | *Teleonemia scrupulosa* (lace bug), *Ophiomyia lantanae* |
| *Opuntia* (prickly pear) | Cochineal insect *Dactylopius*; moth *Cactoblastis cactorum* |
| *Eichhornia crassipes* (water hyacinth) | Weevils *Neochetina eichhorniae* and *N. bruchi* |
| *Salvinia molesta* | Weevil *Cyrtobagous salviniae* |
| *Orobanche* | Fly *Phytomyza orobanchia* |
| Water weeds | **Grass carp** (*Ctenopharyngodon idella*) |

| Mycoherbicide | Fungus | Target |
|---|---|---|
| **Devine** | *Phytophthora palmivora* | Strangler vine in citrus |
| **Collego** | *Colletotrichum gloeosporioides* | Joint vetch in rice and soybean |

**Exam trap:** The beetle *Zygogramma* eats *Parthenium*. *Neochetina* eats water hyacinth. Papers often swap the two.
"""

HERBICIDES = r"""
### Herbicides by time of use

| Time | Meaning | Example |
|---|---|---|
| **Pre-plant incorporated** | Mixed in the soil before sowing | Fluchloralin, trifluralin |
| **Pre-emergence** | After sowing, before crop and weeds emerge | Pendimethalin, butachlor, atrazine, alachlor |
| **Post-emergence** | On growing weeds | 2,4-D, isoproturon, sulfosulfuron, clodinafop |

### Herbicides by action

| Group | Example |
|---|---|
| **Selective** | 2,4-D, atrazine, butachlor, isoproturon |
| **Non-selective** | **Glyphosate**, **paraquat** |
| **Contact** | Paraquat, diquat, propanil |
| **Systemic (translocated)** | Glyphosate, 2,4-D, atrazine |

| Herbicide | Blocks |
|---|---|
| **Glyphosate** | **EPSP synthase**, so no aromatic amino acids |
| **Atrazine, simazine, diuron** | **Photosystem II** |
| **Paraquat, diquat** | **Photosystem I**; forms toxic oxygen |
| **2,4-D** | Acts like too much auxin |
| **Sulfonylureas, imidazolinones** | **ALS (AHAS)** enzyme |
| **Clodinafop, fenoxaprop** | **ACCase** enzyme, fat synthesis |
| **Glufosinate** | Glutamine synthetase |

### Crop and herbicide

| Crop | Herbicide |
|---|---|
| Transplanted rice | **Butachlor**, pretilachlor, anilofos |
| Wheat, grassy weeds | **Isoproturon**, sulfosulfuron, clodinafop |
| Wheat, broad-leaved weeds | **2,4-D**, metsulfuron |
| Maize, sorghum, sugarcane | **Atrazine** |
| Soybean, groundnut, cotton | **Pendimethalin**, fluchloralin, alachlor |

$$\text{Product needed (kg or L/ha)} = \frac{\text{active ingredient (kg/ha)} \times 100}{\text{strength of product (\%)}}$$

**Worked example (Herbicide dose):** Isoproturon is needed at 1.0 kg active ingredient per ha. The product is 75% WP.

$$\frac{1.0 \times 100}{75} = 1.33 \text{ kg per ha}$$

- **2,4-D** was the first selective hormonal herbicide; it came into use in the **1940s**.
- *Phalaris minor* in north-west India became resistant to **isoproturon** in the early **1990s**.
- Maize tolerates atrazine because it breaks the herbicide down.
- **Herbicide safener (antidote)**: a chemical that protects the crop, such as naphthalic anhydride.

**Caution:** Doses here are for exam study. In the field, use only a product registered for the crop and follow its label.
"""

WEED_ONE_LINERS = r"""
### One-liners: weeds

- Weeds cause the **largest** share of pest losses in India: **37%**.
- *Phalaris minor* is the main mimic weed of **wheat**.
- *Cyperus rotundus* is the worst perennial **sedge**; it spreads by **tubers**.
- *Striga* is a **partial root** parasite of sorghum.
- *Orobanche* is a **total root** parasite; *Cuscuta* is a **total stem** parasite.
- *Parthenium* is controlled by the beetle *Zygogramma bicolorata*.
- Water hyacinth is called the **terror of Bengal**.
- Sugarcane needs weed control for the first **90 days**.
- Glyphosate is **non-selective and systemic**; paraquat is **non-selective and contact**.
- Atrazine blocks **photosystem II**.
- The ICAR-Directorate of Weed Research is at **Jabalpur**.
"""


def section(text, start, end=None):
    """The part of a text from one ### heading up to another."""
    i = text.index("### " + start)
    return "\n" + (text[i:text.index("### " + end)] if end else text[i:])


AFO_REPLACE = {
    "P04.T01.S01": AGRONOMY.replace("### Laws used", CROPPING.strip() + "\n\n### Laws used"),
    "P04.T01.S02": AGROMET,
    "P04.T01.S03": DRYLAND,
    "P04.T01.S05": FARMING_SYSTEMS,
    "P04.T01.S06": CLIMATE,
    "P04.T01.S07": CROP_DIVERSITY,
    "P04.T01.S12": WEED_BASICS + WEED_SPREAD + WEED_CROPS + WEED_CONTROL + WEED_BIO + HERBICIDES + WEED_ONE_LINERS,
    "U04.T01.S01": WEED_BASICS + WEED_ONE_LINERS,
    "U04.T01.S02": section(WEED_SPREAD, "How weeds spread", "How weeds multiply"),
    "U04.T01.S04": section(WEED_SPREAD, "How weeds multiply"),
    "U04.T02.S01": WEED_CONTROL,
    "U05.T04.S01": section(DRYLAND, "Dry farming, dryland", "Saving soil moisture"),
    "U05.T04.S02": section(DRYLAND, "Saving soil moisture", "Agroforestry") + section(DRYLAND, "One-liners"),
}
AFO_APPEND = {
    "U04.T01.S03": WEED_CROPS,
    "U04.T02.S02": WEED_BIO,
    "U04.T02.S03": HERBICIDES,
}
