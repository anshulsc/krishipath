"""Agro-meteorology and climate change written in full: P04.T01.S02, P04.T01.S06 and U01.T02.S03.

Conventions: see full_diseases.py. Sources: ICAR e-Course AGRO101 lectures 18-25; IPCC AR6, India's fourth
biennial update report and other climate figures kept from the earlier short text (the old afo_agronomy, afo_more_2).

From general knowledge, not from a lecture: adiabatic lapse rates; IMD rainfall classes and its normal onset
and withdrawal dates; long-period average of 87 cm; El Nino and Indian Ocean dipole; local storm names;
Bergeron-Findeisen and coalescence theories; size of the class A pan; Garner and Allard, Lysenko; IMD 1875
and L. A. Ramdas; Panchamrit figures; how methane and nitrous oxide form in the soil;
HI 1563 and DBW 173 as wheats for late sowing; most "why" sentences.
"""

BASICS = r"""
### Weather, climate and why they matter

**Meteorology (मौसम विज्ञान)** is the science of the atmosphere. **Agricultural meteorology** studies how weather acts on crops and animals, and how to use this knowledge on the farm. In India it began at Pune in 1932 under **L. A. Ramdas**. The India Meteorological Department (IMD) dates from **1875**.

| Point | Weather (मौसम) | Climate (जलवायु) |
|---|---|---|
| Meaning | State of the air **now**, at one place | **Average** of weather over many years |
| Time | Hours, days | **30 years** for a normal |
| Area | Small | Large |
| Use | Decides the **yield** this year; when to spray or irrigate | Decides **which crop** suits the place |

**Memory aid:** Climate tells you what clothes to **buy**; weather tells you what to **wear today**.

**Scales.** *Macroclimate* is for a country, *mesoclimate* for an area of 10 to 100 km, and **microclimate (सूक्ष्म जलवायु)** for the air inside and just above the crop. The farmer cannot change the first two. The microclimate can be changed by mulch, spacing, irrigation, shelterbelts and polyhouses.

**What decides climate:** latitude, height above the sea, distance from the sea, mountains, winds, soil colour and plant cover.

### The atmosphere

| Gas in dry air | Share by volume |
|---|---|
| **Nitrogen** | **78.08%** |
| **Oxygen** | **20.95%** |
| **Argon** | 0.93% |
| **Carbon dioxide** | About 0.04% now; 0.03% in older books |

| Layer | Height | What happens |
|---|---|---|
| **Troposphere** | Up to 8 km at the poles, 16 km at the equator | **All weather**; 75% of the air and nearly all the water vapour; temperature **falls** |
| **Stratosphere** | Up to about 50 km | **Ozone** absorbs ultraviolet rays, so temperature **rises**; jet planes fly here |
| **Mesosphere** | 50 to 80 km | Coldest, about −95 °C; meteors burn |
| **Thermosphere (ionosphere)** | 80 to 400 km | Reflects **radio waves**; above 1000 °C |
| **Exosphere** | Above 400 km | Hydrogen and helium |

**Why the lower air is warmest.** The air is heated from below. Sunlight passes through it, warms the ground, and the ground warms the air.

- **Normal lapse rate:** temperature falls **6.5 °C for each km** of height.
- **Dry adiabatic lapse rate:** a rising block of dry air cools about 10 °C per km, only because it expands.
- **Temperature inversion (तापमान व्युत्क्रमण):** temperature **rises** with height. It happens on clear, calm winter nights, when the ground loses heat fast. It causes **fog, frost and trapped smoke**.

"""

RADIATION = r"""
### Sunlight

The sun gives over 99% of the energy on earth. The energy received at the top of the atmosphere on a surface facing the sun is the **solar constant**, about **2 cal/cm²/min** (1.94 in recent measurements), or about 1360 W/m².

| Kind | Wavelength | Effect on plants |
|---|---|---|
| **Ultraviolet** | Below 0.4 µm | Harmful; most is stopped by ozone |
| **Visible (light)** | **0.4 to 0.7 µm** | Photosynthesis. This part is **PAR**, photosynthetically active radiation |
| **Infrared** | Above 0.7 µm | Heat |

- The sun sends **short-wave** radiation. The earth, being cooler, sends back **long-wave** radiation.
- **Albedo** is the share of light that a surface **reflects**: fresh snow 80 to 90%, crops 10 to 40%, water 5 to 20%, the whole earth about 30% (34 to 43% in older books). Dark soil reflects little, so it warms early.
- **Three ways of heat movement:** conduction (through soil), convection (by moving air), radiation (through space).

**Light acts in three ways.**

**1. Intensity.** Photosynthesis rises with light up to a limit. At the **light compensation point** it only equals respiration, and the plant gains nothing. Lower leaves of a thick crop sit at this point. Cloudy weather in the last month before harvest is a main reason for low kharif rice yield. **Sun plants (heliophytes):** maize, rice. **Shade plants (sciophytes):** betel vine, ginger, coffee.

**2. Quality.** **Red** (about 660 nm) and **blue** light are used most in photosynthesis; green is reflected. Red light starts germination in light-sensitive seeds such as lettuce, and **far-red** (730 nm) stops it.

**3. Duration (photoperiod).** **Photoperiodism (दीप्तिकालिता)** is the flowering response to day length, found by **Garner and Allard (1920)**.

| Group | Flowers when days are | Crops |
|---|---|---|
| **Short-day** | Shorter than a critical length | **Rice**, soybean, sorghum, tobacco, sugarcane |
| **Long-day** | Longer than a critical length | **Wheat**, barley, oats, mustard, berseem |
| **Day-neutral** | Any length | Tomato, maize, cotton, sunflower |

**Exam trap:** The e-Course puts sunflower and cotton with short-day plants, while most modern varieties behave as day-neutral. Rice for short-day, wheat for long-day and tomato for day-neutral are safe answers.

"""

TEMPERATURE = r"""
### Temperature

Air is coolest at about **sunrise** and warmest at **1 to 2 pm**, although the sun is strongest at noon. The ground goes on gaining heat for a while after noon.

**Cardinal temperatures** are the lowest, the best and the highest at which a crop grows: wheat 4.5, 20 and 32 °C; rice 10, 32 and 38 °C.

| Injury | What happens | Example |
|---|---|---|
| **Chilling** | Harm above freezing, in warm-climate crops | Rice seedlings turn yellow; banana |
| **Freezing (frost)** | Ice forms in and between cells and breaks them | Potato, pea, mustard, tomato |
| **Heaving** | Freezing soil lifts plants out | Cold hills |
| **Suffocation** | Snow cover stops air | Hills |
| **Heat** | Pollen dies; leaves lose more water than roots bring | Rice above 35 °C at flowering |
| **Sun scald, stem girdle** | Hot soil surface burns the young stem | Cotton seedlings |

**Frost (पाला)** forms when the leaf surface falls below 0 °C. It comes on **clear, calm** nights, because no cloud sends heat back and no wind mixes the air.

*To protect a crop:* **light irrigation in the evening** (wet soil stores and gives heat), smoke, cover of straw or plastic, windbreak on the north-west side, thiourea or 0.1% sulphuric acid spray, and choosing varieties that flower after the danger.

**Vernalisation (वसंतीकरण)** is the need of some plants for a cold spell before they can flower, as in winter wheat, cabbage and carrot. **Lysenko** gave the term.

### Growing degree days

A crop does not count days. It counts **heat**. **Growing degree days (GDD)**, or heat units, add up the warmth above the **base temperature**, below which the crop does not grow.

$$GDD = \sum \left( \frac{T_{max} + T_{min}}{2} - T_{base} \right)$$

The base is about 10 °C for maize, rice and sorghum, and about 4.5 to 5 °C for wheat and other rabi crops.

**Worked example (Growing degree days):** Maximum 34 °C, minimum 20 °C, base 10 °C.

$$GDD = \frac{34 + 20}{2} - 10 = 17$$

If the crop needs 1,700 GDD and each day gives 17, it takes 1,700 ÷ 17 = **100 days**. In a hotter year each day gives more and the crop ripens sooner, with **less time to fill the grain**. This is why warm winters cut wheat yield.

| Unit | How it is made |
|---|---|
| **Photothermal unit** | GDD × **day length** |
| **Heliothermal unit** | GDD × **bright sunshine hours** |
| **Heat use efficiency** | Dry matter ÷ GDD |

"""

HUMIDITY = r"""
### Pressure, wind and humidity

**Pressure** is the weight of the air above: about **1013 hPa (mb)** or 760 mm of mercury at sea level. It falls with height. Air moves from **high to low** pressure, and this moving air is **wind**.

- The **Coriolis force**, caused by the turning of the earth, bends wind to the **right in the Northern Hemisphere** and to the left in the Southern.
- **Cyclone (चक्रवात):** **low** pressure in the centre; wind blows **inward**, anticlockwise in the north; rain and storm.
- **Anticyclone:** **high** pressure in the centre; wind blows **outward**, clockwise in the north; fair weather.
- **Sea breeze** blows from sea to land by day; **land breeze** from land to sea at night. Land heats and cools faster than water. The monsoon is the same thing on a very large scale.

**Wind and crops.** A light wind of 4 to 6 km per hour brings fresh CO₂ and pollen. Strong wind lodges sugarcane and banana, dries the soil and carries spray to other fields.

| Local wind | Where | Effect |
|---|---|---|
| **Loo** | North India, May and June | Hot, dry; burns young fruit |
| **Kalbaisakhi (Nor'wester)** | Bengal, April and May | Thunder rain; good for **jute and pre-kharif rice** |
| **Mango shower** | Kerala, Karnataka | Helps mango to ripen |
| **Blossom shower** | Karnataka, Kerala | Helps **coffee** to flower |

**Humidity (आर्द्रता)**

- **Absolute humidity:** grams of water vapour in 1 m³ of air.
- **Relative humidity (RH):** how full the air is, compared with the most it can hold at that temperature.
- **Dew point:** the temperature at which the air becomes full and water starts to come out.

$$RH (\%) = \frac{\text{actual vapour pressure}}{\text{saturation vapour pressure}} \times 100$$

Warm air can hold more water. So RH is highest at dawn and lowest in the afternoon, although the water in the air is the same. An RH of 40 to 60% suits most crops. High RH with warmth brings **blast, downy mildew, late blight and rust**; low RH brings mites and dries pollen.

"""

RAIN = r"""
### Clouds

A **cloud (बादल)** forms when air rises, expands, cools to its dew point, and the vapour settles on tiny dust or salt grains called **condensation nuclei**. No nuclei, no cloud. The first naming was by **Luke Howard (1803)**. The WMO now has **10** kinds.

| Family | Height | Clouds | Look and weather |
|---|---|---|---|
| **High** | 5 to 13 km | **Cirrus** | Feathers of ice; no rain |
| | | Cirrocumulus | Ripples; "mackerel sky" |
| | | **Cirrostratus** | Milky sheet; **halo** round the sun or moon |
| **Middle** | 2 to 7 km | Altocumulus | Like a flock of sheep |
| | | Altostratus | Grey sheet |
| **Low** | 0 to 2 km | Stratus | Like raised fog; drizzle |
| | | Stratocumulus | Soft grey rolls |
| | | **Nimbostratus** | Dark, even; **long steady rain** |
| **Vertical** | 0 to 13 km and more | Cumulus | Cauliflower with a flat base; fair weather |
| | | **Cumulonimbus** | Tall, with an **anvil** top; **thunder, hail, heavy rain** |

Cloud amount is measured in **oktas**, eighths of the sky.

### Rain: how it forms and its kinds

A cloud droplet is about a million times smaller than a raindrop. Two ways make it grow:

- **Ice-crystal way (Bergeron-Findeisen):** in clouds colder than 0 °C, ice crystals grow by taking vapour from the drops round them. They fall and melt.
- **Collision-coalescence:** in warm clouds, big drops fall faster, hit small ones and join them.

| Kind of rain | Cause | Example |
|---|---|---|
| **Convectional** | Hot ground, hot air rises | Afternoon rain at the equator |
| **Orographic** | Moist wind climbs a mountain | **Western Ghats**, Cherrapunji. The far side stays dry (**rain shadow**) |
| **Cyclonic (frontal)** | Warm air climbs over cold air | Winter rain of north India |

| Form | Meaning |
|---|---|
| **Rain** | Drops larger than **0.5 mm** |
| **Drizzle** | Smaller than 0.5 mm |
| **Snow** | Ice crystals |
| **Sleet** | Frozen drops, or rain and snow together |
| **Hail** | Balls of ice in layers, 5 to 50 mm |
| **Dew, frost** | Water or ice formed on the leaf itself; not precipitation from clouds |

| IMD word | Rain in 24 hours (mm) |
|---|---|
| Rainy day | 2.5 or more |
| Moderate | 15.6 to 64.4 |
| **Heavy** | **64.5** to 115.5 |
| Very heavy | 115.6 to 204.4 |
| Extremely heavy | More than 204.4 |

**Cloud seeding (artificial rain).** A cloud that has water but gives no rain is helped with nuclei.

| Cloud | Material | How it works |
|---|---|---|
| **Cold** (below 0 °C) | **Silver iodide**; **dry ice** (solid CO₂, −80 °C) | Forms ice crystals. **Vincent Schaefer** found the dry-ice effect in 1946 |
| **Warm** (above 0 °C) | **Common salt**, water drops | Salt draws water and makes big drops |

Seeding cannot make rain from a clear sky, and its gain is hard to prove.

"""

MONSOON = r"""
### The Indian monsoon

**Monsoon (मानसून)** means winds that **change their direction with the season**. The word is from the Arabic *mausim*, season.

**How the south-west monsoon forms, step by step**

1. In April and May the land of north-west India becomes very hot. Air rises and **low pressure** forms there.
2. The Indian Ocean is cooler and has **high pressure**.
3. Air flows from sea to land. As it crosses the equator, the Coriolis force turns it to the right, so it comes from the **south-west**, full of water.
4. The **Arabian Sea branch** strikes the Western Ghats and gives heavy rain on the west side.
5. The **Bay of Bengal branch** goes to the North-East, is turned by the Himalaya, and moves up the Ganga plain. Rain becomes less from Kolkata to Delhi.
6. In September the land cools, the low weakens and the winds turn back.

| Season | Months | Point |
|---|---|---|
| **South-west monsoon** | June to September | About **75%** of India's rain. Normal: **87 cm** |
| **North-east monsoon** | October to December | Main rain of **Tamil Nadu**, since the returning wind picks up water over the Bay of Bengal |
| **Winter** | January, February | **Western disturbances** from the Mediterranean; small rain, but **very good for wheat** |
| **Summer (pre-monsoon)** | March to May | Local thunder showers |

- Normal onset: **Kerala, 1 June**; whole country by about 8 July. It starts to leave north-west Rajasthan in mid-September.
- **Break in the monsoon:** dry days in July or August, when the low-pressure line (trough) shifts to the Himalayan foot.
- **El Niño:** the eastern Pacific becomes warm; the Indian monsoon is often **weak**. **La Niña** is the opposite and mostly helps.
- **Indian Ocean Dipole:** if the **western** part is warmer (positive), the monsoon is helped.

"""

INSTRUMENTS = r"""
### The weather station

An agro-meteorological observatory stands on open, level, grassed ground, away from trees and buildings.

[[fig]]

| Instrument | Measures |
|---|---|
| **Maximum thermometer** | Highest temperature; **mercury** |
| **Minimum thermometer** | Lowest temperature; **alcohol**, which freezes only far below 0 °C |
| **Dry and wet bulb (psychrometer)** | Relative humidity |
| **Hygrograph, thermograph** | Written record of humidity, temperature |
| **Barometer** | Pressure |
| **Anemometer** (cup) | Wind **speed** |
| **Wind vane** | Wind **direction** |
| **Rain gauge** (Symon's) | Rain, read at **8:30 am** IST |
| **Campbell-Stokes recorder** | Hours of **bright sunshine**; a glass ball burns a card |
| **Pyranometer** | Total solar radiation |
| **Lux meter** | Light intensity |
| **USWB class A pan** | **Evaporation**; 122 cm wide, 25 cm deep |
| **Lysimeter** | **Evapotranspiration** |
| **Soil thermometer** | Soil temperature at 5, 10 and 20 cm |

- The **Stevenson screen** is a white wooden box with slatted sides, about 1.2 m above the ground. It shades the thermometers but lets air pass. It holds the maximum, minimum, dry-bulb and wet-bulb thermometers.
- **How the wet bulb works:** water evaporates from the wet cloth and cools it. The drier the air, the bigger the gap between the two readings.

| Line on a map | Joins places of equal |
|---|---|
| **Isobar** | Pressure |
| **Isotherm** | Temperature |
| **Isohyet** | Rainfall |
| **Isohel** | Sunshine |
| **Isohaline** | Salinity |

**Exam trap:** **Isohyet** is for rain (*hyetos* is Greek for rain). **Isobar** is for pressure, like a **barometer**.

"""

FORECAST = r"""
### Weather forecast and farm advice

| Range | Period | Use |
|---|---|---|
| **Nowcast** | Next few hours | Storm, hail, lightning |
| **Short range** | Up to **72 hours** | Spraying, irrigation, harvest |
| **Medium range** | **3 to 10 days** | Sowing, fertiliser, agro-advisory; the **most useful for farmers** |
| **Long range** | Beyond 10 days, up to a season | Choice of crop, food policy |

**How a forecast is used:** no irrigation or urea just before heavy rain; no spray if rain is due in a few hours; light irrigation if frost is forecast; harvest before a storm.

- **Gramin Krishi Mausam Sewa:** advice for each district **twice a week**, on Tuesday and Friday, made by IMD with agricultural universities. **Meghdoot** is its phone app; **Damini** warns of lightning.
- **Crop weather calendar:** a chart in three parts. The **bottom** shows crop stages and months, the **middle** the normal weather needed, and the **top** the warnings to be given.
- **Remote sensing** by satellites gives crop area, drought and cloud pictures.

### Drought and other bad weather

| Kind of drought | Meaning |
|---|---|
| **Meteorological** | Rain below **75%** of normal |
| **Hydrological** | Rivers, tanks and wells fall low |
| **Agricultural** | Soil moisture is too low for the crop |

A dry spell of more than 15 days in the rainy season already hurts crops. **Hail** can be reduced by nets over orchards. **Shelterbelts** guard against hot and cold winds.

"""

ONE_MET = r"""
### One-liners: agro-meteorology

- Climatic normals use **30 years** of data.
- Weather happens in the **troposphere**; ozone lies in the **stratosphere**.
- Normal lapse rate: **6.5 °C per km**. Rise with height: **inversion**.
- PAR: **0.4 to 0.7 µm**. Solar constant: about **2 cal/cm²/min**.
- Photoperiodism: **Garner and Allard**.
- Rice is **short-day**, wheat is **long-day**, tomato is **day-neutral**.
- Heat units: **GDD**. Base for maize: **10 °C**.
- Northern Hemisphere: wind turns **right**; cyclone turns **anticlockwise**.
- Halo: **cirrostratus**. Thunder and hail: **cumulonimbus**. Steady rain: **nimbostratus**.
- Cold cloud: **silver iodide**. Warm cloud: **common salt**.
- Sunshine hours: **Campbell-Stokes**. Evapotranspiration: **lysimeter**.
- Tamil Nadu gets its main rain from the **north-east monsoon**.
- Winter rain for wheat: **western disturbances**.
- Medium-range forecast: **3 to 10 days**.

"""

GREENHOUSE = r"""
### The greenhouse effect

**How it works**

1. Sunlight is **short wave**. It passes through the air and warms the ground.
2. The warm ground gives out **long-wave (infrared)** heat.
3. **Greenhouse gases (हरितगृह गैसें)** in the air absorb part of this heat and send some of it back down.
4. So the earth stays warm.

[[fig]]

This is natural and good. Without it the average temperature of the earth would be about **−18 °C** instead of about **15 °C**. The trouble is that man is adding more of these gases, so more heat is held. This extra warming is **global warming (भूमंडलीय तापन)**.

**Climate change** is wider than global warming. It includes changes in rain, storms, sea level and seasons.

- **Fourier (1824)** gave the idea. **Tyndall (1859)** tested the gases. **Arrhenius (1896)** worked out how much warming CO₂ would cause.
- **Nitrogen and oxygen are not greenhouse gases**, though they form 99% of the air.
- **Water vapour** is the most plentiful greenhouse gas. It follows the temperature, and man does not control it directly.

### The gases

**Global warming potential (GWP)** tells how much heat one kg of a gas holds in 100 years, compared with one kg of CO₂.

| Gas | Before 1750 | 2019 | Life in air | GWP (100 years) |
|---|---|---|---|---|
| **CO₂** | 280 ppm | **410 ppm** | Centuries | **1** |
| **CH₄** | 730 ppb | **1,866 ppb** | About 12 years | **27 to 30** |
| **N₂O** | 270 ppb | **332 ppb** | About 109 years | **273** |
| **SF₆** | 0 | Trace | 3,200 years | About **25,000** |

**Exam trap:** These GWP figures are from the **IPCC Sixth Assessment Report**. Older books give 21 or 25 for methane and 310 or 298 for nitrous oxide. **CO₂ has the lowest GWP but causes the most warming**, because so much of it is released.

**Worked example (CO₂ equivalent):** A rice farm gives off 100 kg of methane and 1 kg of nitrous oxide. With GWP 27 and 273: 100 × 27 + 1 × 273 = 2,973 kg, or about **3 tonnes of CO₂ equivalent**.

"""

FARMGAS = r"""
### How farming makes these gases

**Methane from rice fields.** Standing water shuts out air. In soil without oxygen, bacteria called **methanogens** break down straw and root matter and give off **methane**. About nine-tenths of it escapes through the hollow tissue of the rice plant. If the field dries for a few days, oxygen enters and methane stops.

**Methane from cattle.** Microbes in the first stomach (rumen) break down fibre and make methane, which the animal belches out. This **enteric fermentation** is the **largest farm source in India**. Poor, coarse feed makes more methane for each litre of milk.

**Nitrous oxide from fertiliser.** Soil bacteria turn ammonium into nitrate (**nitrification**, needs air) and nitrate into nitrogen gas (**denitrification**, without air). Nitrous oxide leaks out from both. The more unused nitrogen in the soil, the more the leak.

**CO₂** comes from diesel, electricity for pumps, burning of straw, making of urea, and ploughing, which lets humus oxidise.

| Sector (2020, India's fourth biennial update report) | Share of India's gases |
|---|---|
| **Energy** | About **76%** |
| **Agriculture** | About **14%** |
| Industry | 8% |
| Waste | 2 to 3% |

"""

IMPACT = r"""
### What has already changed

- The earth in 2011 to 2020 was about **1.1 °C** warmer than in 1850 to 1900.
- Seas are rising, glaciers are shrinking, and very heavy rain and heat waves come more often.

[[fig]]

### Effect on Indian agriculture

**1. More CO₂ alone helps some crops.** CO₂ is food for photosynthesis. **C₃ crops** (wheat, rice, pulses, oilseeds) gain more, about 10 to 20% at 550 ppm, since their enzyme Rubisco is short of CO₂. **C₄ crops** (maize, sorghum, sugarcane) already concentrate CO₂ inside the leaf and gain little. But the grain has less protein, zinc and iron, and the gain is lost if it is also hotter.

**2. Heat shortens the crop.** Degree days add up faster, so the crop ripens early with less time to fill grain.

- **Terminal heat** in March shrivels wheat. In March 2022 a heat wave cut the crop in Punjab and Haryana. India may lose about **4 to 6 million tonnes** of wheat for each **1 °C** rise.
- **Rice** pollen dies above **35 °C** at flowering. Hot **nights** burn up sugar by respiration; the loss is about 5 to 10% for each degree.
- Potato makes fewer tubers when nights are above 20 °C.

**3. Rain becomes less sure.** Longer dry spells and heavier bursts bring drought, flood and erosion in the same season.

**4. Pests move and multiply.** Insects have more generations in a warm year, and pests come to new, higher areas. Some herbicides work less well.

**5. Soil.** Humus breaks down faster; more salt rises in dry and coastal land.

| Sector | Effect |
|---|---|
| **Apple** | Less winter chill, so the belt has moved **higher** in Himachal |
| **Mango, litchi** | Early or uneven flowering, fruit cracking |
| **Dairy** | Milk falls when the temperature-humidity index goes above **72**; crossbreds suffer more than zebu |
| **Poultry** | Heat stroke, fewer and thinner-shelled eggs |
| **Fish** | Oil sardine and mackerel move north; corals bleach |
| **Water** | Glacier-fed rivers change; crops need more water |

"""

RESPONSE = r"""
### Two answers: adaptation and mitigation

**Mitigation (शमन)** cuts the cause. **Adaptation (अनुकूलन)** helps us live with the change.

**Memory aid:** **M**itigation cuts e**M**issions. **A**daptation **A**djusts the farm.

| Mitigation on the farm | Why it works |
|---|---|
| **Alternate wetting and drying (AWD)** in rice | Air enters the soil, so methane bacteria stop; saves about a quarter of the water |
| **Direct-seeded rice**, SRI | Less standing water |
| **Neem-coated urea**, split doses, leaf colour chart | Less spare nitrogen, less N₂O |
| Better feed, urea-molasses block, green fodder | Less methane per litre of milk |
| **Biogas** | Methane is burnt as fuel |
| Zero tillage, no straw burning | Carbon stays in the soil |
| **Agroforestry** | Trees store carbon |
| Solar pumps | No diesel |

| Adaptation | Example |
|---|---|
| **Tolerant varieties** | **Swarna-Sub1** (gene *Sub1*) lives under water for about two weeks; **Sahbhagi dhan** for drought; HI 1563 and DBW 173 wheats for late, warmer sowing |
| **Changed sowing time** | Early wheat escapes March heat |
| **Water saving** | Drip, laser levelling, farm ponds |
| **Mixed enterprises** | Crops with animals and trees |
| **Insurance and advice** | PMFBY, agromet advice |
| **Sheds and hardy breeds** | Fans, foggers; Sahiwal, Tharparkar |

**Climate-smart agriculture** (FAO, 2010) has three aims at once: more yield and income, better adaptation, less gas.

### Agreements in order

| Year | Event |
|---|---|
| **1972** | **Stockholm** conference; UNEP |
| **1985, 1987** | Vienna Convention; **Montreal Protocol** for **ozone** |
| **1988** | **IPCC**, set up by WMO and UNEP |
| **1992** | **Rio Earth Summit**: UNFCCC, CBD; UNCCD followed in 1994 |
| **1997** | **Kyoto Protocol**, in force 2005; targets only for rich countries |
| **2015** | **Paris Agreement**: keep warming well below **2 °C**, try for **1.5 °C**; every country gives its own target (NDC) |
| **2016** | **Kigali** change to the Montreal Protocol: cuts HFCs |
| **2021** | **Glasgow (COP26)**: India's **Panchamrit** |
| **2022** | COP27: loss and damage fund |

**Exam trap:** The **Montreal** Protocol is about the **ozone layer**. The **Kyoto** Protocol and **Paris** Agreement are about **greenhouse gases**.

**India's Panchamrit (five promises):** 500 GW of non-fossil power by 2030; half of energy needs from renewables by 2030; one billion tonnes less of CO₂ by 2030; carbon intensity of the economy down by 45%; and **net zero by 2070**.

**National Action Plan on Climate Change (30 June 2008)** has **eight missions**: solar, energy efficiency, sustainable habitat, water, Himalayan ecosystem, Green India, **sustainable agriculture**, and strategic knowledge.

- **NICRA** (ICAR, **2011**): research, demonstrations in climate-resilient villages, custom hiring centres.
- **LiFE** (Lifestyle for Environment), launched in 2022.
- One **carbon credit** is **one tonne of CO₂** saved or removed.

"""

ONE_CLIMATE = r"""
### One-liners: climate change

- Methane comes from **flooded rice** and **cattle**; largest farm source in India: **cattle**.
- Nitrous oxide comes from **nitrogen fertiliser**; its GWP is **273**.
- Highest GWP: **SF₆**. Most warming: **CO₂**. Most plentiful: **water vapour**.
- C₃ crops gain more from extra CO₂ than **C₄** crops.
- Alternate wetting and drying cuts **methane**.
- Flood gene of rice: *Sub1*.
- Kyoto: **1997**. Paris: **2015**. Montreal is for **ozone**.
- NAPCC: **2008**, **eight** missions. NICRA: **2011**.
- India's net zero year: **2070**.
- One carbon credit: **1 tonne of CO₂**.

"""

FIG = "[[fig]]\n\n"
CLIMATE = GREENHOUSE + FARMGAS + IMPACT + RESPONSE + ONE_CLIMATE

AFO_REPLACE = {
    "P04.T01.S02": BASICS + RADIATION + TEMPERATURE + HUMIDITY + RAIN + MONSOON + INSTRUMENTS + FORECAST + ONE_MET,
    # the one picture of the Prelims lesson is about impacts, so it goes to the second place
    "P04.T01.S06": CLIMATE.replace(FIG, "", 1),
    "U01.T02.S03": CLIMATE,
}
AFO_APPEND = {}
