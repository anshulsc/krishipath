"""
Indian History Textbook Module (Ancient, Medieval, Modern & Freedom Struggle)
----------------------------------------------------------------------------
Written in clear, warm, student-friendly English combining NCERT conceptual
clarity with comprehensive SSC CGL / CHSL / Lucent coverage.

Exports:
  - HISTORY_TOPIC_PLANS: 3 topic groupings for Paper-I (P01)
  - HISTORY_LEAVES: 14 detailed lessons (P01.H01 to P01.H14)
  - HISTORY_MCQS: 32 practice multiple-choice questions
  - HISTORY_REVISION_ROWS: 14 concise rapid-revision summary rows
"""

from typing import Any, Dict, List


HISTORY_TOPIC_PLANS: List[Dict[str, Any]] = [
    {
        "id": "P01.TH1",
        "letter": "B",
        "title": "Ancient Indian History",
        "leaf_order": [
            "P01.H01",
            "P01.H02",
            "P01.H03",
            "P01.H04",
            "P01.H05",
            "P01.H06",
            "P01.H07",
        ],
    },
    {
        "id": "P01.TH2",
        "letter": "C",
        "title": "Medieval Indian History",
        "leaf_order": [
            "P01.H08",
            "P01.H09",
            "P01.H10",
            "P01.H11",
        ],
    },
    {
        "id": "P01.TH3",
        "letter": "D",
        "title": "Modern Indian History and Freedom Struggle",
        "leaf_order": [
            "P01.H12",
            "P01.H13",
            "P01.H14",
            "P01.T02.S01",
        ],
    },
]


HISTORY_LEAVES: Dict[str, Dict[str, Any]] = {
    # =========================================================================
    # P01.H01: PREHISTORIC INDIA AND THE INDUS VALLEY CIVILIZATION
    # =========================================================================
    "P01.H01": {
        "id": "P01.H01",
        "title": "Prehistoric India and the Indus Valley Civilization",
        "hindi": "प्रागैतिहासिक भारत और सिंधु घाटी सभ्यता",
        "visual": False,
        "searchTerms": [
            "prehistoric India palaeolithic mesolithic neolithic chalcolithic",
            "Bhimbetka Mehrgarh Burzahom Koldihwa Bagor Adamgarh",
            "Indus Valley Civilization Harappa Mohenjo-daro Lothal Dholavira Kalibangan",
            "Banawali Chanhudaro Rakhigarhi Surkotada Pashupati seal Great Bath",
            "सिंधु घाटी सभ्यता हड़प्पा मोहनजोदड़ो पाषाण काल",
        ],
        "markdown": r"""
History begins long before human beings ever learned to write on palm leaves or carve inscriptions on stone. To study our earliest past cleanly, historians divide human history into three broad stages. **Prehistory (प्रागैतिहास)** covers the vast period when no written records existed at all, so we rely entirely on stone tools, bones, pottery, and cave paintings. **Proto-history (आद्य-इतिहास)** refers to periods where writing did exist, but scholars have not yet been able to read it — the Indus Valley Civilization belongs right here. Finally, **History (इतिहास)** begins when we have written records that can be read and verified, starting in India around the 6th century BCE with inscriptions and texts.

#### 1. The Stone Age and Early Metal Cultures (पाषाण काल और ताम्रपाषाण काल)

For hundreds of thousands of years, early humans survived by hunting wild animals and gathering fruits, roots, and nuts. Because their main tools were made of stone, archaeologists call this long span the **Stone Age (पाषाण काल)** and divide it into three phases based on how finely those stones were shaped and how people lived.

- **Palaeolithic Age (Old Stone Age, ~5,00,000 – 10,000 BCE):** People were nomadic hunter-gatherers who knew neither farming nor pottery, and lived in rock shelters and open camps near rivers. Their heavy tools — hand axes, cleavers, and scrapers — were chipped mainly from hard **quartzite (क्वार्टजाइट)** stone, which is why Palaeolithic people in India are sometimes called *Quartzite Men*. The first Palaeolithic stone hand axe in India was discovered by British geologist **Robert Bruce Foote in 1863** at **Pallavaram** (near Chennai). Important sites include the **Soan Valley** (Punjab/Pakistan), **Belan Valley** (Uttar Pradesh), **Hunsgi** (Karnataka), **Kurnool Caves** (Andhra Pradesh, showing early traces of ash and fire), and the famous **Bhimbetka rock shelters** in Madhya Pradesh (discovered by **V.S. Wakankar in 1957**, now a UNESCO World Heritage Site), whose paintings depict hunting, dancing, and wild animals across thousands of years.
- **Mesolithic Age (Middle Stone Age, ~10,000 – 6,000 BCE):** As the Ice Age ended and the climate turned warmer, grasslands spread and small fast animals like deer multiplied. Humans adapted by crafting tiny, razor-sharp stone blades called **microliths (सूक्ष्म पाषाण उपकरण)**, often fitted into wooden or bone handles to make arrows and sickles. Most importantly, humans began **domesticating animals** during this phase. The earliest clear evidence of animal domestication in India comes from **Bagor** (Rajasthan) and **Adamgarh** (Madhya Pradesh). Other well-known Mesolithic sites are **Sarai Nahar Rai** and **Mahadaha** in Uttar Pradesh, which have yielded human burials and bone ornaments.
- **Neolithic Age (New Stone Age, ~6,000 – 1,000 BCE):** This stage brought one of the greatest turning points in human life: people moved from merely gathering food to **producing food through agriculture**. Because crops take months to grow, families built permanent villages, made **polished stone axes**, and shaped clay pottery (first handmade, then on the potter's wheel) to store grain and cook food.
  - **Mehrgarh** (Baluchistan, Pakistan, ~7000 BCE) gives the earliest evidence of wheat, barley, and cotton cultivation in the Indian subcontinent, along with mud-brick houses and even early drilled teeth (proto-dentistry).
  - **Koldihwa** and **Mahagara** (Belan Valley, UP) and **Lahuradewa** (UP) provide some of the world's earliest evidence of **rice cultivation**.
  - **Burzahom** and **Gufkral** (Kashmir) are famous for underground **pit dwellings (गर्त आवास)** built to escape freezing winters; at Burzahom, archaeologists also found a **domestic dog buried alongside its human master**.
  - **Chirand** (Bihar) is notable for its rich collection of **bone tools** (especially made from deer antlers).
  - **Daojali Hading** (Assam) yielded jadeite tools and cord-marked pottery, while **Piklihal, Maski, Brahmagiri, and Hallur** (South India) are known for cattle-herders' **ash mounds**.
- **Chalcolithic Age (Copper-Stone Age, ~3,000 – 700 BCE):** Eventually humans discovered metal. The **very first metal used by humans was copper (तांबा)**. Communities now used copper tools alongside stone blades, lived in rural villages, and made distinctive **Black-and-Red Ware (BRW)** pottery painted with white geometric lines. Major regional Chalcolithic cultures include **Ahar-Banas** (Rajasthan, near copper-rich Khetri — Ahar was called *Tambavati*, city of copper), **Kayatha** and **Malwa** (Madhya Pradesh), and the **Jorwe Culture** (Maharashtra — **Inamgaon** and **Daimabad**, where heavy bronze models of a chariot, rhino, elephant, and buffalo were found). In the Ganga plain, a related culture used **Ochre Coloured Pottery (OCP)**.

#### 2. Discovery and Extent of the Indus Valley Civilization (सिंधु घाटी सभ्यता)

In 1921, while British railway engineers had already noticed ancient burnt bricks near Harappa decades earlier, Indian archaeologist **Daya Ram Sahni** excavated **Harappa** (on the Ravi river, now in Pakistan). The very next year, in 1922, **Rakhal Das Banerji** excavated **Mohenjo-daro** (meaning *"Mound of the Dead"*, on the Indus river in Sindh). Seeing the astonishing uniformity between both cities, **Sir John Marshall**, then Director-General of the Archaeological Survey of India (ASI), announced to the world in 1924 the discovery of a Bronze Age urban civilization as ancient and sophisticated as Mesopotamia and Egypt.

Radiocarbon dating places the **Mature Harappan phase** between **2600 BCE and 1900 BCE** (textbooks often cite 2500–1750 BCE). It was far larger in geographical area than Egypt and Mesopotamia combined, stretching across roughly 1.3 million square kilometres in a rough triangle:
- **Northernmost site:** **Manda** (on the Chenab river, Jammu & Kashmir)
- **Southernmost site:** **Daimabad** (on the Pravara river, Maharashtra)
- **Easternmost site:** **Alamgirpur** (on the Hindon river, Uttar Pradesh)
- **Westernmost site:** **Sutkagendor** (on the Dasht river, Makran coast, Baluchistan)

The largest known Indus site overall is **Mohenjo-daro** (and Ganweriwala in Pakistan), while the **largest Harappan site within present-day India is Rakhigarhi** (Hisar district, Haryana), followed closely by **Dholavira** (Gujarat).

#### 3. Major Indus Valley Sites and What Was Found There

Exam questions frequently match a Harappan city with its river, excavator, and signature discovery. Study this table carefully:

| Site | River & Region | Excavator & Year | Important Discoveries |
|---|---|---|---|
| **Harappa** | Ravi (Punjab, Pakistan) | Daya Ram Sahni (1921) | **Six granaries** in two rows, workmen's quarters, **Cemetery R-37**, stone symbols of linga and yoni, terracotta mother goddess, copper measuring scale, vanity case. |
| **Mohenjo-daro** | Indus (Sindh, Pakistan) | R.D. Banerji (1922) | **Great Bath** (ritual bathing tank waterproofed with bitumen), **Great Granary** (largest building), **Bronze Dancing Girl** (lost-wax method), **Steatite Bearded Priest**, **Pashupati Mahadeva Seal**, woven cotton fragment, assembly hall. |
| **Lothal** | Bhogava (Gujarat) | S.R. Rao (1954) | World's earliest known **brick dockyard (गोदीवाड़ा)**, bead-making factory, **rice husks**, fire altars, double burial (male & female together), ivory scale, Persian Gulf seal, chess-like terracotta pieces. |
| **Dholavira** | Luni basin / Khadir Bet (Kutch, Gujarat) | J.P. Joshi (1967) & R.S. Bisht (1990) | Only site divided into **three parts** (Citadel, Middle Town, Lower Town), advanced **stone rainwater reservoirs and dams**, stadium, famous **10-character signboard** inscription; declared **UNESCO World Heritage Site (2021)**. |
| **Kalibangan** | Ghaggar (Rajasthan) | A. Ghosh (1953) & B.B. Lal | Meaning *"Black Bangles"*; world's earliest **ploughed agricultural field** (furrows at right angles for two crops together!), **seven fire altars**, camel bones, mud-brick houses, cylindrical Mesopotamian seal. |
| **Chanhudaro** | Indus (Sindh, Pakistan) | N.G. Majumdar (1931) | The **only major Indus city without a citadel (दुर्ग)**; specialized craft hub for **bead-making**, shell bangles, inkpot, lipstick, and footprints of a dog chasing a cat on a brick. |
| **Banawali** | Rangoi / Saraswati (Haryana) | R.S. Bisht (1974) | **Terracotta toy plough**, good quality barley, radial street pattern, lacked the standard chessboard drainage system. |
| **Rakhigarhi** | Ghaggar-Hakra (Haryana) | Amarendra Nath / Vasant Shinde | **Largest Harappan site in India**; shows continuous transition from Early to Mature Harappan; ancient DNA study confirmed strong indigenous South Asian ancestry. |
| **Surkotada** | Kutch (Gujarat) | J.P. Joshi (1964) | Fortified settlement yielding the **only widely cited remains of horse bones** in a Harappan site (though historians debate whether horses were truly common). |
| **Ropar** | Sutlej (Punjab, India) | Y.D. Sharma (1953) | First Harappan site excavated in independent India; dog buried under a human grave. |
| **Rangpur** | Madar (Gujarat) | M.S. Vats / S.R. Rao | Evidence of **rice husks** (along with Lothal) and Late Harappan phase. |

#### 4. Town Planning, Drainage, Economy and Trade

What amazes modern engineers most about the Harappans is not giant palaces or pyramids — they built none — but their extraordinary care for everyday civic cleanliness and urban planning.

- **Grid System and Two-Part Cities:** Streets were laid out on a neat **chessboard (grid) pattern**, intersecting at sharp 90-degree angles. Almost every major town (except Chanhudaro and three-tiered Dholavira) was divided into two parts: a raised, walled **Citadel (दुर्ग)** on the west containing public buildings like granaries and ritual baths, and a larger **Lower Town (निचला नगर)** on the east where ordinary citizens lived.
- **Standardized Bricks and Drainage:** Houses were built of **kiln-burnt bricks** following a strict, uniform length-to-breadth-to-thickness ratio of **4 : 2 : 1** across cities separated by a thousand kilometres! Houses opened onto quiet side lanes rather than noisy main roads (Lothal was an exception). Every home had a private courtyard, bathroom, and often a brick-lined well. Dirty water flowed out into street drains covered with removable brick slabs and fitted with **soakage pits (manholes)** for regular cleaning — a public sanitation system unmatched anywhere in the ancient world.
- **Agriculture and Diet:** Floodwaters of the Indus deposited rich alluvial silt every year, so farmers sowed crops in November and harvested in April without needing deep ploughing. Main crops were **wheat, barley, peas, mustard, sesame, dates, and melons**; rice was limited mainly to Gujarat (Lothal, Rangpur). Harappans were the **first people in the world to grow cotton** — the ancient Greeks later named cotton *Sindon* after the region of Sindh! They domesticated humped cattle (zebu), buffalo, sheep, goats, pigs, dogs, cats, camels, and elephants.
- **Craft, Trade and Weights:** Because Harappans knew how to alloy copper with tin to make **bronze (कांसा)**, this is a **Bronze Age civilization**. They traded by **barter (वस्तु विनिमय)** — no metal coins were used — and maintained remarkably accurate cubical **chert weights** structured in multiples of **16** (1, 2, 4, 8, 16, 32, 64...). Raw materials came from far-flung networks: **copper** from Khetri (Rajasthan) and Oman, **tin** from Afghanistan/Iran, **gold** from Kolar (Karnataka), **lapis lazuli** from Badakhshan (Shortughai, Afghanistan), **carnelian** from Bharuch (Gujarat), and **steatite** from Rajasthan. Mesopotamian clay tablets speak warmly of sea trade with **Meluhha** (the Indus region) via intermediate ports **Dilmun** (Bahrain) and **Magan** (Oman).

#### 5. Script, Seals, Art, Religion and Decline

- **Seals and Script:** Over 2,000 square **steatite (सेलखड़ी)** seals have been found, used to stamp trade bales and mark ownership. They show lifelike engravings of the **unicorn (one-horned bull)**, humped bull, elephant, rhinoceros, and tiger — notably **never the cow or lion**. The **Harappan script** is **pictographic** (around 400 basic signs) and written in **boustrophedon (गोमूत्रिका)** style: right-to-left on the first line, then left-to-right on the next. Because no bilingual Rosetta Stone has yet been found, the script remains **undeciphered**.
- **Religion and Burial Customs:** Remarkably, **not a single temple** has been discovered at any Harappan site. Their religious life was grounded in fertility and nature: clay figurines of the **Mother Goddess (मातृदेवी)**, the **Pashupati Mahadeva seal** (a three-faced horned yogi seated in padmasana surrounded by an **elephant, tiger, rhinoceros, and buffalo**, with **two deer** beneath his seat), worship of the **Pipal tree**, humped bull, fire altars (Kalibangan, Lothal), and amulets against evil spirits. Dead bodies were generally buried in north-south orientation with pottery and ornaments (extended burial), though fractional and urn burials also appear.
- **How Did the Civilization End?** Around **1900 BCE**, the great cities slowly emptied, brickwork turned shabby, long-distance trade dried up, and people shifted eastward into smaller rural villages. Earlier, British archaeologist **Mortimer Wheeler** blamed an "Aryan invasion," but modern archaeology has largely rejected that theory because no evidence of mass warfare exists and the decline took centuries. Today, scholars point to a combination of **ecological and river changes** — repeated devastating Indus floods, the drying up of the **Ghaggar-Hakra (ancient Saraswati) river**, falling monsoon rainfall, overuse of soil, and the collapse of Mesopotamian trade.

**Common mistake to avoid:** Students often assume Harappans knew iron or worshipped cows and horses. Remember clearly: **Iron (लोहा) was completely unknown** to the Indus Valley people (it entered India only around 1000 BCE in the Later Vedic period), **no temples** were built, the **cow never appears on any Harappan seal**, and the **horse** was not a regular part of Indus life. Also do not confuse **Kalibangan** (ploughed field + fire altars) with **Banawali** (terracotta toy plough) or **Lothal** (brick dockyard).
""",
    },

    # =========================================================================
    # P01.H02: THE VEDIC AGE — EARLY AND LATER VEDIC INDIA
    # =========================================================================
    "P01.H02": {
        "id": "P01.H02",
        "title": "The Vedic Age — Early and Later Vedic India",
        "hindi": "वैदिक काल — ऋग्वैदिक एवं उत्तर वैदिक भारत",
        "visual": False,
        "searchTerms": [
            "Vedic age Early Vedic Later Vedic Rigveda Samaveda Yajurveda Atharvaveda",
            "Sapta Sindhu Dasarajna War Sabha Samiti Vidatha",
            "Upanishads Brahmanas Aranyakas Vedangas Shad Darshana philosophy",
            "Satyameva Jayate Mundaka Upanishad Gayatri Mantra Ramayana Mahabharata",
            "वैदिक सभ्यता चार वेद उपनिषद षड्दर्शन सभा समिति",
        ],
        "markdown": r"""
After the urban cities of the Indus Valley faded away, a very different culture took shape in northern India between roughly **1500 BCE and 600 BCE**. We know about these people primarily through their sacred hymns called the **Vedas (वेद)** — derived from the Sanskrit root *vid*, meaning *"to know"* — which is why historians call this era the **Vedic Age**. Unlike the city-dwelling Harappans, the early Vedic people were rural, pastoral communities who spoke an early form of Sanskrit and called themselves **Aryas (आर्य)**, meaning *"noble"* or *"cultured"* (a linguistic and cultural group, not a biological race).

Scholars have long debated the original homeland of the Indo-Aryans. The most widely accepted view, put forward by German scholar **Max Müller** and supported by modern linguistic and steppe-archaeological studies, traces Indo-Aryan speakers to **Central Asia / the Eurasian Steppes**. However, exams also ask about two famous alternate theories: **Bal Gangadhar Tilak** argued for the **Arctic Region** in his book *The Arctic Home in the Vedas*, while **Swami Dayananda Saraswati** proposed **Tibet**.

#### 1. Geography: From Sapta Sindhu to the Ganga Plains

Historians divide the Vedic era into two clear halves because Indian society changed dramatically between them:
1. **Early Vedic / Rigvedic Period (1500 – 1000 BCE):** People lived in the northwestern region called **Sapta Sindhu (सप्त सिन्धु — Land of Seven Rivers)**, covering eastern Afghanistan, Punjab, and parts of Haryana. The **Rigveda** mentions the Indus (*Sindhu*) most frequently, calls the **Saraswati** the holiest river (*Naditarna* — best of rivers), mentions the **Yamuna** thrice, and the **Ganga** only once!
2. **Later Vedic Period (1000 – 600 BCE):** With the discovery of **iron** (called *Shyama Ayas* or *Krishna Ayas* — "black metal"), people cleared the dense forests of the **Ganga-Yamuna Doab** and spread eastwards into Bihar and northern India, now called **Aryavarta**. Archaeologically, this era matches **Painted Grey Ware (PGW)** pottery.

| Rigvedic River Name | Modern River Name | Quick Note |
|---|---|---|
| **Sindhu (सिन्धु)** | Indus | Most frequently mentioned river in Rigveda |
| **Vitasta (वितस्ता)** | Jhelum | Greek name *Hydaspes* |
| **Asikni (असिक्नी)** | Chenab | Greek name *Acesines* |
| **Parushni (परुष्णी)** | Ravi | Site of the famous **Battle of Ten Kings** |
| **Vipasha (विपाशा)** | Beas | Greek name *Hyphasis* |
| **Shutudri (शुतुद्री)** | Sutlej | Easternmost of the five Punjab rivers |
| **Saraswati / Naditarna** | Ghaggar-Hakra (now dry) | Revered as the most sacred Rigvedic river |
| **Kubha (कुभा)** | Kabul | Shows Early Vedic ties with Afghanistan |

#### 2. Early Vedic vs. Later Vedic India: How Life Changed

Understanding the shift from Early to Later Vedic times makes hundreds of exam questions effortless, because almost every institution moved from **simple, flexible, and tribal** to **complex, hereditary, and territorial**.

| Aspect | Early Vedic / Rigvedic (1500–1000 BCE) | Later Vedic (1000–600 BCE) |
|---|---|---|
| **Political Unit** | Tribal clans (*Jana*); no fixed territory. King (**Rajan**) was a protector of tribes and cattle (*Gopati*), not a land owner. | Large territorial kingdoms (**Janapadas / Rashtra**). Kingship became hereditary and powerful with titles like *Samrat* and *Ekarat*. |
| **Assemblies & Officials** | Tribal assemblies checked the king: **Sabha** (council of elders), **Samiti** (general folk assembly that elected the Rajan), **Vidatha** (oldest assembly; women attended), **Gana**. Key aides: *Purohita* (priest), *Senani* (army chief), *Gramani* (village head). | *Vidatha* disappeared; *Sabha* and *Samiti* lost power and became male, aristocratic bodies. Royal sacrifices rose: **Rajasuya** (consecration), **Ashvamedha** (horse sacrifice for supremacy), **Vajapeya** (chariot race). |
| **Taxation** | No regular tax; people offered a voluntary gift called **Bali (बलि)**. No standing army. | **Bali** became a compulsory tax alongside *Bhaga*. Revenue officers appeared: **Bhagadugha** (tax collector) and **Sangrahitri** (treasurer). |
| **Economy** | **Pastoral** (cattle herding was primary; farming secondary). Cow was wealth (*Gomat* = rich man; **Aghanya** = not to be killed; **Gavishti** = war for cows). Main grain: **Yava (barley)**. Exchange ornament: **Nishka**. | **Agricultural** (iron ploughshares enabled deep tilling). Main crops: **Vrihi (rice)** and **Godhuma (wheat)**. Growth of crafts, merchant guilds (**Shreni**), and weight/coin units like **Nishka, Satamana, and Krishnala**. |
| **Society & Caste** | **Varna (वर्ण)** was flexible and based on occupation, not rigid birth. The **Purusha Sukta** (10th Mandala of Rigveda) mentions the four varnas (*Brahmana, Kshatriya, Vaishya, Shudra*) for the first time. | **Varna became rigid and birth-based**. **Gotra** (clan lineage) system and **Ashrama** (four stages of life: *Brahmacharya, Grihastha, Vanaprastha, Sanyasa* — first listed together in *Jabala Upanishad*) emerged. Untouchability began. |
| **Status of Women** | Respected and active: could attend *Sabha* and *Vidatha*, receive education, and compose Vedic hymns (**Lopamudra, Ghosha, Apala, Vishwavara**). Widow remarriage (**Niyoga**) existed; **no child marriage, purdah, or sati**. | Status declined sharply: barred from assemblies, denied inheritance, child marriage appeared. Still, brilliant philosophical women like **Gargi** and **Maitreyi** debated sages in the Upanishads. |
| **Religion** | Simple **nature worship** via open-air fire offerings (*Yajna*) for health, sons, and cattle. **No temples or idol worship.** Top gods: **Indra** (*Purandara* — breaker of forts, 250 hymns), **Agni** (fire mediator, 200 hymns), **Varuna** (guardian of *Rta* — cosmic moral order), **Soma** (plant deity, entire 9th Mandala), **Surya, Savitri, Ushas** (dawn). | Indra and Agni receded; **Prajapati** (creator), **Vishnu** (preserver), and **Rudra / Shiva** became supreme. **Pushan** became the god of Shudras. Sacrifices turned expensive and priest-dominated, sparking philosophical questioning in the **Upanishads**. |

One famous political event of the Rigvedic era is the **Battle of Ten Kings (दाशराज्ञ युद्ध / Dasarajna War)**, fought on the banks of the **Parushni (Ravi)** river (recorded in Mandala 7 of the Rigveda). King **Sudas** of the **Bharata** tribe — guided by sage Vasishtha — defeated a confederacy of ten rival tribes led by sage Vishwamitra. The Bharatas later merged with the Purus to form the powerful **Kuru** tribe, giving India its ancient name **Bharatavarsha**.

#### 3. Vedic Literature: Shruti and Smriti (वैदिक साहित्य)

Ancient Indian sacred texts are grouped into **Shruti (श्रुति — "that which is heard")**, believed to be divinely revealed and passed down orally for centuries, and **Smriti (स्मृति — "that which is remembered")**, composed by human sages. The four Vedas, Brahmanas, Aranyakas, and Upanishads form Shruti.

| Veda | Core Subject & Features | Reciting Priest | Associated Upaveda |
|---|---|---|---|
| **Rigveda (ऋग्वेद)** | Oldest Veda (~1500 BCE); **1,028 hymns (Suktas)** in **10 Mandalas** (books). Books 2–7 are oldest (*Family Books*). **Mandala 3** contains the **Gayatri Mantra** (composed by **Vishwamitra**, dedicated to solar deity **Savitri**). **Mandala 10** has *Purusha Sukta* and *Nasadiya Sukta* (creation hymn). | **Hotri** | **Ayurveda** (Medicine) |
| **Samaveda (सामवेद)** | Collection of melodies and chants drawn mostly from Rigveda; hailed as the **origin of Indian classical music** (contains the seven musical notes). | **Udgatri** | **Gandharvaveda** (Music & Dance) |
| **Yajurveda (यजुर्वेद)** | Manual of sacrificial rituals and formulas; the only Veda written in **both prose and verse**. Divided into **Shukla (White)** and **Krishna (Black)** Yajurveda. | **Adhvaryu** | **Dhanurveda** (Archery & Warfare) |
| **Atharvaveda (अथर्ववेद)** | Book of everyday life: charms, spells, herbal medicine, marriage, and disease cures; mentions **Sabha and Samiti as the twin daughters of Prajapati**; composed largely outside the strict priestly triad (*Vedatrayi* = first three Vedas only!). | **Brahma** (supervising priest) | **Shilpaveda** (Architecture & Crafts) |

Each Veda is followed by three layers of commentary:
- **Brahmanas (ब्राह्मण ग्रंथ):** Prose texts explaining the exact meaning and procedure of Vedic rituals. Important ones include **Aitareya** and **Kaushitaki** (Rigveda), **Shatapatha Brahmana** (Yajurveda — largest and most historically informative, mentions eastward Aryan spread), and **Gopatha** (Atharvaveda).
- **Aranyakas (आरण्यक — "Forest Books"):** Written for hermits living in forests, bridging outer ritual and inner spiritual reflection.
- **Upanishads (उपनिषद — "sitting near the teacher"):** Also called **Vedanta** ("end/culmination of the Vedas"), these **108 philosophical texts** rejected blind ritual and asked deep questions about the soul (**Atman**) and ultimate reality (**Brahman**). Crucial exam quotes:
  - **"Satyameva Jayate" (सत्यमेव जयते — Truth Alone Triumphs):** Taken from the **Mundaka Upanishad**.
  - **Nachiketa and Yama dialogue** (on death and immortality): **Katha Upanishad**.
  - **"Tamaso Ma Jyotirgamaya"** (Lead me from darkness to light) and Gargi–Yajnavalkya debate: **Brihadaranyaka Upanishad** (oldest & largest).
  - **"Vasudhaiva Kutumbakam"** (The world is one family): **Maha Upanishad**.
  - **First reference to Krishna** (son of Devaki): **Chandogya Upanishad**.

Supporting Smriti literature includes the **Six Vedangas (वेदांग — limbs of the Vedas)** designed to preserve accurate Vedic chanting and study: **Shiksha** (phonetics), **Kalpa** (ritual rules — *Sulvasutras* contain early Indian geometry!), **Vyakarana** (grammar — later perfected by **Panini** in *Ashtadhyayi*), **Nirukta** (etymology — by Yaska), **Chhandas** (metre — by Pingala), and **Jyotisha** (astronomy). Alongside them stand the **18 Puranas** (the **Matsya Purana** is the oldest, preserving royal genealogies) and **Dharmashastras** (law books like *Manusmriti*, oldest law text).

#### 4. The Six Schools of Indian Philosophy (षड्दर्शन) and the Two Great Epics

By the end of the Vedic age, Indian thinkers organized orthodox (*Astika* — accepting the Vedas) philosophy into **six classical schools (Shad-Darshana)**:

| School (Darshana) | Founder / Key Sage | Core Philosophical Idea |
|---|---|---|
| **Samkhya (सांख्य)** | **Kapila** | Oldest school; dualism of **Purusha** (consciousness) and **Prakriti** (matter); rational, originally non-theistic. |
| **Yoga (योग)** | **Patanjali** | Practical companion to Samkhya; liberation through physical discipline, breath control, and meditation (*Ashtanga Yoga*). |
| **Nyaya (न्याय)** | **Gautama (Akshapada)** | School of **logic and valid reasoning** (*Pramanas*) to reach true knowledge. |
| **Vaisheshika (वैशेषिक)** | **Kanada** | Early **atomic theory (Paramanu)**; everything physical is made of eternal indivisible atoms. |
| **Purva Mimamsa (पूर्व मीमांसा)** | **Jaimini** | Emphasizes the authority of the Vedas, proper performance of rituals, and *Dharma*. |
| **Uttara Mimamsa / Vedanta (वेदांत)** | **Badarayana** | Focuses on the Upanishads (*Brahma Sutras*) — unity of Atman and Brahman; later expanded by Shankara, Ramanuja, and Madhva. |

Alongside these six stood the **heterodox (*Nastika*)** schools that rejected Vedic authority: **Buddhism, Jainism**, and **Charvaka (Lokayata)** — a bold materialist philosophy founded by Brihaspati/Charvaka that accepted only direct sensory perception and rejected the soul and afterlife.

Finally, the Vedic world passed down India's two beloved epics (*Itihasa*):
- **Ramayana (रामायण):** Composed in Sanskrit by **Maharishi Valmiki** (known as *Adikavi*, first poet, and the work as *Adikavya*). Divided into **7 Kandas** and ~24,000 verses, telling the ideal life of Lord Rama of Ayodhya.
- **Mahabharata (महाभारत):** Composed by **Maharishi Ved Vyasa**. Growing from *Jaya Samhita* (8,800 verses) to *Bharata* (24,000) to *Shatasahasri Samhita* (**1,00,000 verses** in **18 Parvas**), it is the world's longest epic. Its **6th book (Bhishma Parva)** contains the **Bhagavad Gita**, teaching selfless duty (*Nishkama Karma*).

**Exam trap:** Never confuse **Vedatrayi (वेदत्रयी)** with all four Vedas — *Vedatrayi* includes only **Rigveda, Samaveda, and Yajurveda** (excluding Atharvaveda). Also note that **Satyameva Jayate** is from **Mundaka Upanishad** (not *Mandukya Upanishad* — examiners love placing both options side by side!).
""",
    },

    # =========================================================================
    # P01.H03: THE SIXTEEN MAHAJANAPADAS, RISE OF MAGADHA & FOREIGN INVASIONS
    # =========================================================================
    "P01.H03": {
        "id": "P01.H03",
        "title": "The Sixteen Mahajanapadas, Rise of Magadha and Early Foreign Invasions",
        "hindi": "सोलह महाजनपद, मगध का उत्कर्ष और प्रारंभिक विदेशी आक्रमण",
        "visual": False,
        "searchTerms": [
            "Sixteen Mahajanapadas Anguttara Nikaya Bhagavati Sutra capitals",
            "Rise of Magadha Haryanka Bimbisara Ajatashatru Udayin Pataliputra",
            "Shishunaga Kalashoka Nanda Mahapadma Nanda Dhana Nanda",
            "Persian invasion Darius Kharoshthi Alexander Battle of Hydaspes Porus 326 BCE",
            "सोलह महाजनपद मगध हर्यक वंश नंद वंश सिकंदर पोरस",
        ],
        "markdown": r"""
Around **600 BCE**, India witnessed what historians call the **Second Urbanization (द्वितीय नगरीकरण)** — the first great wave of towns and cities since the fall of the Indus Valley over a thousand years earlier. What sparked this sudden burst of growth? **Iron.** Plentiful iron ore in eastern Uttar Pradesh and Bihar gave farmers strong iron ploughshares to break heavy Gangetic clay soils and iron axes to clear dense forests. Larger harvests of wet-paddy rice produced food surpluses that could feed artisans, merchants, soldiers, and kings in growing fortified cities. Trade revived rapidly with the arrival of India's earliest metallic money — **silver and copper Punch-Marked Coins (आहत सिक्के / Karshapanas)** — and sleek, glossy **Northern Black Polished Ware (NBPW)** pottery.

Out of dozens of smaller tribal territories (*Janapadas*), sixteen major kingdoms and republics rose to prominence across northern and central India. These are the famous **Sixteen Mahajanapadas (सोलह महाजनपद)**, listed systematically in the Buddhist text **Anguttara Nikaya** and also mentioned in the Jain text **Bhagavati Sutra**.

#### 1. The Sixteen Mahajanapadas and Their Capitals

Most Mahajanapadas were **monarchies** ruled by hereditary kings (like Magadha, Kosala, Vatsa, and Avanti), while a few were **Gana-Sanghas (गणसंघ)** — early oligarchic **republics** governed by clan assemblies rather than a single king (notably **Vajji** and **Malla**, along with smaller republics like the **Shakyas** of Kapilavastu, Buddha's own clan).

| # | Mahajanapada | Capital(s) | Present-Day Region / Key Exam Fact |
|---|---|---|---|
| 1 | **Anga (अंग)** | **Champa** | Bhagalpur & Munger (Bihar); major river port; annexed by Bimbisara. |
| 2 | **Magadha (मगध)** | **Rajagriha (Girivraja)** → **Pataliputra** | Patna & Gaya (Bihar); grew into India's first mighty empire. |
| 3 | **Kashi (काशी)** | **Varanasi** | Varanasi (UP); famous for textiles and horses; early rival of Kosala. |
| 4 | **Kosala (कोसल)** | **Shravasti** (North) / **Kushavati** (South) | Eastern UP (Ayodhya region); King **Prasenajit** was Buddha's contemporary. |
| 5 | **Vajji (वज्जि)** | **Vaishali** | North Bihar; confederacy of 8 clans led by the **Lichchhavis** — often called the **world's earliest republic**! |
| 6 | **Malla (मल्ल)** | **Kusinara** and **Pava** | Deoria/Kushinagar (UP); republic where Buddha died (Kusinara) and Mahavira died (Pava). |
| 7 | **Chedi (चेदि)** | **Shuktimati** | Bundelkhand (UP/MP); ruled by Shishupala in Mahabharata legends. |
| 8 | **Vatsa (वत्स)** | **Kaushambi** | Prayagraj/Allahabad region (UP); romantic King **Udayana** (hero of Bhasa's play *Swapnavasavadattam*). |
| 9 | **Kuru (कुरु)** | **Indraprastha** (Hastinapura) | Delhi–Meerut–Haryana region; famous in the Mahabharata. |
| 10 | **Panchala (पांचाल)** | **Ahichhatra** (North) / **Kampilya** (South) | Western UP (Bareilly–Farrukhabad). |
| 11 | **Matsya (मत्स्य)** | **Viratanagara (Bairat)** | Jaipur–Alwar–Bharatpur (Rajasthan). |
| 12 | **Surasena (शूरसेन)** | **Mathura** | Western UP; Yadava clan; centre of early Krishna worship. |
| 13 | **Asmaka / Assaka (अश्मक)** | **Potana / Potali (Paithan)** | Banks of the **Godavari** (Maharashtra/Telangana) — the **ONLY Mahajanapada located in South India**! |
| 14 | **Avanti (अवंति)** | **Ujjain** (North) / **Mahishmati** (South) | Malwa (Madhya Pradesh); powerful King **Pradyota**, fierce rival of Magadha. |
| 15 | **Gandhara (गांधार)** | **Taxila (तक्षशिला)** | Rawalpindi/Peshawar (Pakistan); famed centre of ancient learning & trade. |
| 16 | **Kamboja (कम्बोज)** | **Rajapura / Hataka** | Hazara/NW Pakistan & Kashmir border; renowned for fine war horses. |

#### 2. Why Magadha Rose Above All Rivals

Over two centuries, four major powers — **Magadha, Kosala, Vatsa, and Avanti** — competed for supremacy, and **Magadha** absorbed them all. This was not luck; geography and leadership gave Magadha four unbeatable advantages:
1. **Rich Iron Reserves:** South Bihar and Jharkhand held India's richest iron mines right in Magadha's backyard, giving its armies superior weapons and its farmers productive ploughs.
2. **War Elephants:** Dense forests nearby supplied thousands of **elephants**, which could smash fortress gates and march through marshy terrain where horse chariots got stuck.
3. **Natural Fortress Capitals and River Trade:** Its first capital, **Rajagriha**, was encircled by five protective hills. Its later capital, **Pataliputra**, stood at the confluence of the **Ganga, Son, and Gandak** rivers — acting as a natural *Jaladurga* (water fortress) and commanding river trade taxes across North India.
4. **Ambitious, Practical Rulers:** Unburdened by rigid Vedic taboos (Magadha was outside the orthodox Kuru-Panchala heartland), its kings used diplomacy, marriage, new weapons, and ruthless administration to expand steadily.

#### 3. Dynasties of Pre-Mauryan Magadha (544 – 321 BCE)

Three vigorous dynasties built Magadha into an imperial superpower before the Mauryas:

**A. Haryanka Dynasty (हर्यक वंश, 544 – 412 BCE)**
- **Bimbisara (544 – 492 BCE):** The real architect of Magadhan power, contemporary of both Gautama Buddha and Mahavira, with his capital at **Rajagriha**. He combined war with smart diplomacy: he conquered **Anga** (gaining the port of Champa), formed **three strategic marriage alliances** — with **Kosala** (receiving the revenue of Kashi as dowry!), the **Lichchhavis** of Vaishali, and the **Madra** clan of Punjab — and won friendship with King Pradyota of Avanti by sending his celebrated royal physician **Jivaka** to cure Pradyota of jaundice. He maintained India's first permanent standing army (*Seniya*).
- **Ajatashatru (492 – 460 BCE):** Imprisoned and killed his own father Bimbisara to seize the throne (*Pitrihanta* — patricide). When Kosala took back Kashi, Ajatashatru defeated King Prasenajit and won Kashi permanently. He then waged a **16-year war against the Lichchhavi (Vajji) republic**, sowing internal dissension through his minister **Vassakara** and unveiling two terrifying new war machines: the **Rathamusala** (a chariot fitted with whirling iron blades) and the **Mahashilakantaka** (a giant catapult hurling massive stones). Following Buddha's death in **483 BCE**, Ajatashatru sponsored the **First Buddhist Council at Rajagriha**.
- **Udayin (460 – 444 BCE):** Son of Ajatashatru, remembered for building the city of **Pataliputra (modern Patna)** at the confluence of the Ganga and Son rivers and making it Magadha's permanent capital. Weak patricidal successors (Anuruddha, Munda, Nagadasaka) followed until citizens grew disgusted and installed a minister named Shishunaga.

**B. Shishunaga Dynasty (शिशुनाग वंश, 412 – 344 BCE)**
- **Shishunaga:** Former viceroy of Banaras; his greatest triumph was **defeating and annexing Avanti**, ending a century-long Magadha–Avanti rivalry. He shifted the capital temporarily to Vaishali.
- **Kalashoka (Kakavarna):** Shifted the capital permanently back to **Pataliputra** and patronized the **Second Buddhist Council at Vaishali (383 BCE)**.

**C. Nanda Dynasty (नंद वंश, 344 – 321 BCE)**
- **Mahapadma Nanda:** Founder of India's **first non-Kshatriya empire** (Puranas describe him as of Shudra/mixed origin). A fierce conqueror, he took the titles **Ekarat** (sole sovereign) and **Sarvakshatrantaka** (uprooter of all Kshatriyas), annexing Koshala, Panchala, Kuru, and **Kalinga** (confirmed centuries later by King Kharavela's Hathigumpha inscription, which mentions a Nanda king digging a canal in Kalinga and carrying away a Jina statue!).
- **Dhana Nanda:** The last Nanda ruler (called *Agrammes* or *Xandrames* by Greek writers). He commanded an immense army of 2,00,000 infantry, 20,000 cavalry, 2,000 chariots, and 3,000 war elephants — a force so daunting that even **Alexander's undefeated Greek soldiers refused to march east across the Beas river**! Yet Dhana Nanda's oppressive taxes and arrogance made him hated by his own subjects, allowing young **Chandragupta Maurya** and his teacher **Chanakya** to topple him in **322–321 BCE**.

#### 4. Early Foreign Invasions: Persians and Alexander the Great

While eastern India unified under Magadha, northwestern India (Punjab and Sindh) remained fractured among small rival princes, inviting two historic invasions from the west.

**1. The Persian (Achaemenid) Invasion (6th Century BCE)**
- **Cyrus the Great** first reached the Afghan borderlands, but it was **Darius I (दारा प्रथम)** who crossed into India in **516 BCE** and annexed the Indus valley (western Punjab and Sindh).
- As recorded in Darius's **Behistun** and **Persepolis** inscriptions, this Indian territory became the **20th and wealthiest satrapy (province)** of the Persian Empire, paying a staggering annual tribute of **360 talents of gold dust** — nearly one-third of all Asian revenue Persia collected!
- **Lasting Impact on India:** Persian scribes introduced the **Kharoshthi script (खरोष्ठी लिपि)** — derived from Aramaic and written **right to left** — which Ashoka later used on his northwestern rock edicts. Persian architectural styles (bell-shaped lotus capitals, polished stone pillars) and the custom of carving royal proclamations onto rock faces influenced Mauryan art. Trade also grew, bringing Iranian silver coins (*Sigloi*) into India.

**2. Alexander's Invasion of India (326 BCE)**
- After crushing the Persian Empire under Darius III, the brilliant young Macedonian king **Alexander the Great** (a pupil of Aristotle) crossed the **Khyber Pass** into India in **326 BCE**.
- **King Ambhi of Taxila** surrendered peacefully and allied with Alexander against his neighbour **King Porus (पोरस)**, who ruled the fertile land between the Jhelum and Chenab rivers.
- **Battle of the Hydaspes (Jhelum River, 326 BCE):** Porus met Alexander heroically with war elephants, though heavy monsoon mud slowed Indian chariots and Alexander executed a daring night river crossing. Wounded and captured, Porus was asked by Alexander how he wished to be treated; he replied proudly, *"Like a king treats another king."* Impressed by his dignity, Alexander restored Porus's kingdom and made him an ally.
- Pushing east to the **Beas River (Greek: Hyphasis)**, Alexander wanted to march toward the Ganga, but his exhausted Greek troops — homesick after ten years of campaigning and terrified by reports of the giant Nanda army — flatly refused to go further. Alexander erected twelve giant stone altars on the Beas, turned back down the Indus, founded cities like **Boukephala** (named after his beloved horse) and **Nikaia**, and left **Seleucus Nicator** and other Greek governors behind. He died of fever in **Babylon in 323 BCE**, aged just 32.
- **Why Alexander's Brief Visit Mattered:** Politically, Alexander left no permanent empire in India, because Chandragupta Maurya swept away Greek garrisons within a few years. Yet culturally and historically, his campaign opened direct **land and sea trade routes** between India and the Mediterranean, sparked Indo-Greek cultural exchange (later blooming into **Gandhara art**), and shattered petty northwestern kingdoms — making political unification under the Mauryas much easier. Crucially, the exact dates kept by Alexander's Greek historians (**326 BCE**) gave modern scholars the **sheet-anchor of ancient Indian chronology**!

**Common mistake to avoid:** Do not mix up **Asmaka (Assaka)** (the ONLY Mahajanapada in South India, on the Godavari) with **Avanti** (Central India / Malwa). Also remember that **Udayin** (not Bimbisara or Ajatashatru) founded **Pataliputra** and shifted the capital there, and that **Darius I** (not Cyrus) actually conquered the Indus valley in 516 BCE.
""",
    },

    # =========================================================================
    # P01.H04: BUDDHISM AND JAINISM — LIFE, TEACHINGS, COUNCILS AND LEGACY
    # =========================================================================
    "P01.H04": {
        "id": "P01.H04",
        "title": "Buddhism and Jainism — Life, Teachings, Councils and Legacy",
        "hindi": "बौद्ध धर्म एवं जैन धर्म — जीवन, शिक्षाएँ, संगीतियाँ और विरासत",
        "visual": False,
        "searchTerms": [
            "Gautama Buddha life Four Noble Truths Eightfold Path Buddhist Councils",
            "Tripitaka Hinayana Mahayana Vajrayana Bodhisattva Sarnath Bodh Gaya Lumbini",
            "Vardhamana Mahavira 24 Tirthankaras Five Vows Triratna Anekantavada Syadvada",
            "Jain Councils Agamas Digambara Shvetambara Dilwara Shravanabelagola",
            "बौद्ध धर्म गौतम बुद्ध जैन धर्म महावीर बौद्ध संगीति त्रिपिटक",
        ],
        "markdown": r"""
The **6th century BCE** was a time of remarkable spiritual questioning across the Gangetic plains. By this period, Vedic religion had grown heavy with costly, priest-controlled animal sacrifices, rigid birth-based caste distinctions, and complex Sanskrit hymns that ordinary people could barely understand. At the same time, iron-age peasants desperately needed cattle for ploughing rather than losing them in sacrifices, and wealthy merchants (*Vaishyas*) and proud warrior rulers (*Kshatriyas*) resented the social supremacy of priests.

Out of this restlessness rose the **Shramana (श्रमण)** tradition — wandering seekers who questioned the Vedas and looked for direct, ethical paths to inner peace. Among more than sixty reform sects, two enduring world religions emerged: **Buddhism** and **Jainism**. Both were founded by Kshatriya princes, both preached in **everyday spoken languages** (Pali and Prakrit) instead of elite Sanskrit, both rejected caste discrimination and animal sacrifice, and both welcomed women and ordinary working people into their spiritual communities.

#### 1. Life of Gautama Buddha (गौतम बुद्ध का जीवन)

- **Birth (563 BCE):** Born as **Siddhartha** in the **Shakya (शाक्य)** Kshatriya clan at **Lumbini** (in southern Nepal — later confirmed by Ashoka's Rummindei Pillar inscription). His father was **Suddhodana** (chief of Kapilavastu) and his mother was **Maya Devi**, who died seven days after his birth; he was lovingly raised by his maternal aunt **Mahapajapati Gotami** (who later became the **first woman admitted to the Buddhist Sangha**).
- **Early Life & The Four Sights:** Married to **Yashodhara** with a son named **Rahula**, Siddhartha was sheltered inside royal palaces so he would never see sorrow. One day, riding out with his charioteer **Channa**, he encountered **Four Sights** that shook him to the core: an **old man**, a **sick man**, a **dead body**, and a calm, glowing **ascetic**. Realizing that wealth could not shield anyone from ageing, illness, and death, he left his palace at **age 29** on his horse **Kanthaka** — an event revered as the **Mahabhinishkramana (महाभिनिष्क्रमण — Great Renunciation)**.
- **Enlightenment (Nirvana / Sambodhi):** After studying meditation with teachers **Alara Kalama** and **Uddaka Ramaputta** and testing six years of harsh fasting that left him near death, he discovered that starving the body did not bring wisdom. Sitting peacefully beneath a **Pipal (Bodhi) tree** on the banks of the **Niranjana (Phalgu)** river at **Bodh Gaya (Uruvela, Bihar)**, he attained supreme enlightenment at **age 35** on **Vaishakha Purnima** (Buddha Purnima), becoming **the Buddha** (*"The Awakened One"*) and *Shakyamuni*.
- **First Sermon and Passing:** He walked to the Deer Park (*Rishipatana*) at **Sarnath** near Varanasi and delivered his **First Sermon** to five former ascetic companions — known as **Dharmachakrapravartana (धर्मचक्रप्रवर्तन — Turning the Wheel of Law)**. For 45 years he walked across Bihar and UP teaching in **Pali**, delivering the highest number of sermons at **Shravasti** (capital of Kosala). At **age 80 (483 BCE)**, he attained **Mahaparinirvana (महापरिनिर्वाण — final passing)** at **Kusinara** (Kushinagar, UP) in Malla territory.

| Great Event in Buddha's Life | Buddhist Term | Traditional Symbol |
|---|---|---|
| **Birth** (Lumbini) | Janma | **Lotus and Bull** (White Elephant for conception) |
| **Great Renunciation** (age 29) | Mahabhinishkramana | **Horse (Kanthaka)** |
| **Enlightenment** (Bodh Gaya) | Nirvana / Sambodhi | **Bodhi Tree (Pipal)** |
| **First Sermon** (Sarnath) | Dharmachakrapravartana | **Wheel (*Dharmachakra* — 8 spokes)** |
| **Final Passing** (Kusinara) | Mahaparinirvana | **Stupa / Footprints** |

#### 2. Core Buddhist Teachings, Councils, Sects and Literature

Buddha was deeply practical — he refused to waste time debating whether the universe was eternal, comparing such speculation to a man shot by a poisoned arrow demanding to know the archer's caste before pulling the arrow out! His core message rests on the **Three Jewels (*Triratna*)** — **Buddha** (the teacher), **Dhamma** (the teachings), and **Sangha** (the monastic community) — and the **Four Noble Truths (*Chatvari Arya Satyani*)**:
1. **Dukkha (दुःख):** Life is full of suffering and dissatisfaction.
2. **Samudaya (समुदय):** The root cause of suffering is craving or selfish desire (**Trishna / Tanha**).
3. **Nirodha (निरोध):** Suffering can be ended by letting go of craving (attaining **Nirvana**).
4. **Magga (मार्ग):** The practical way to end suffering is the **Noble Eightfold Path (अष्टांगिक मार्ग)** — Right View, Right Resolve, Right Speech, Right Action, Right Livelihood, Right Effort, Right Mindfulness, and Right Concentration.

Buddha taught the **Middle Path (मध्यम प्रतिपदा)** — avoiding both luxury and extreme self-torture. Philosophically, he taught **Pratityasamutpada** (dependent origination — everything arises from causes), **Karma** and rebirth, and **Anatta (अनात्मवाद)** — that there is **no permanent, unchanging soul (Atman)**.

After Buddha's death, four historic **Buddhist Councils (बौद्ध संगीतियाँ)** were convened to preserve his teachings. Every SSC aspirant should memorize this table cold:

| Council | Year | Venue | Patron King | President | Key Outcome |
|---|---|---|---|---|---|
| **1st** | **483 BCE** | **Rajagriha** (Saptaparni Cave) | **Ajatashatru** (Haryanka) | **Mahakassapa** | Compiled **Sutta Pitaka** (by Ananda) and **Vinaya Pitaka** (by Upali). |
| **2nd** | **383 BCE** | **Vaishali** | **Kalashoka** (Shishunaga) | **Sabakami** | First monastic split into **Sthaviravadins** (orthodox elders) & **Mahasanghikas** (liberals). |
| **3rd** | **250 BCE** | **Pataliputra** | **Ashoka** (Maurya) | **Moggaliputta Tissa** | Compiled **Abhidhamma Pitaka**; purified Sangha; sent missionaries abroad (Ashoka's son **Mahendra** & daughter **Sanghamitra** to Sri Lanka). |
| **4th** | **72 CE** (1st c. CE) | **Kundalavana** (Kashmir) | **Kanishka** (Kushana) | **Vasumitra** (Vice-Pres: **Ashvaghosha**) | Formal division into **Hinayana** and **Mahayana** Buddhism; commentaries (*Vibhasha Shastra*) written in Sanskrit. |

- **Three Major Buddhist Sects:**
  - **Hinayana ("Lesser Vehicle" / Theravada):** Orthodox, uses **Pali**, views Buddha as an enlightened human teacher (not a god), opposes idol worship, aims at individual liberation (**Arhat**). Strong today in Sri Lanka, Myanmar, Thailand.
  - **Mahayana ("Great Vehicle"):** Uses **Sanskrit**, worships Buddha as a divine saviour through **statues/idols**, champions the compassionate **Bodhisattva** ideal (an enlightened being who delays own Nirvana to help all others, e.g., Avalokiteshvara, Maitreya — future Buddha, Manjushri). Strong in China, Japan, Korea.
  - **Vajrayana ("Thunderbolt Vehicle"):** Emerged in eastern India (~7th–8th c. CE) blending Buddhism with Tantric rituals, mantras, and female deities (*Taras*); flourished in Bengal, Bihar, and Tibet.
- **Buddhist Literature & Architecture:** The Pali canon is the **Tripitaka ("Three Baskets")**: **Vinaya Pitaka** (monastic discipline), **Sutta Pitaka** (Buddha's discourses, including ~550 **Jataka tales** of Buddha's previous births), and **Abhidhamma Pitaka** (higher philosophy). Non-canonical gems include **Milindapanho** (Nagasena–Menander dialogue), Sri Lankan chronicles **Dipavamsa** and **Mahavamsa**, and **Ashvaghosha's Buddhacharita** (in Sanskrit). Buddhist buildings fall into three types: **Stupa** (hemispherical relic mound), **Chaitya** (prayer/worship hall with a stupa inside), and **Vihara** (monks' residential monastery).

#### 3. Jainism: The 24 Tirthankaras and Life of Vardhamana Mahavira

Unlike Buddhism, which began with Gautama Buddha, Jain tradition traces its lineage through **24 Tirthankaras (तीर्थंकर — "ford-makers" or spiritual bridge-builders)**:
- **1st Tirthankara:** **Rishabhanatha / Adinatha** (emblem: **Bull**; mentioned even in the Rigveda).
- **22nd Tirthankara:** **Neminatha / Arishtanemi** (emblem: Conch; linked in tradition to Krishna's Yadava clan).
- **23rd Tirthankara:** **Parshvanatha** (emblem: **Hooded Serpent**; historical prince of Varanasi ~8th century BCE who taught the first **four great vows**).
- **24th and Last Tirthankara:** **Vardhamana Mahavira** (emblem: **Lion**).

**Life of Mahavira (वर्धमान महावीर):** Born in **540 BCE** (traditional Jain calendar: 599 BCE) at **Kundagrama** near Vaishali (Bihar) into the **Jnatrika (ज्ञातृक)** Kshatriya clan. His father was chief **Siddhartha** and his mother **Trishala** (sister of Lichchhavi chief Chetaka). Married to **Yashoda**, he had a daughter **Priyadarshana (Anojja)**, whose husband **Jamali** became Mahavira's first disciple. At **age 30**, after his parents passed away, he renounced worldly life and wandered naked in intense austerity for 12 years. At **age 42**, beneath a **Sal tree** on the bank of the **Rijupalika** river at **Jrimbhikagrama**, he attained **Kaivalya (कैवल्य — supreme omniscience)**, earning the titles **Jina** (*conqueror of passions* — hence "Jain"), **Mahavira** (*great hero*), and **Kevalin**. He preached in **Prakrit (Ardhamagadhi)** for 30 years and attained **Nirvana** at **age 72 (468 BCE)** at **Pavapuri** (near Rajgir, Bihar).

#### 4. Jain Teachings, Councils, Sects and Heritage

- **Triratna (Three Jewels of Jainism):** Liberation (*Moksha*) is achieved through **Samyak Darshana** (Right Faith), **Samyak Jnana** (Right Knowledge), and **Samyak Charitra** (Right Conduct).
- **Pancha Mahavratas (Five Great Vows):** **Ahimsa** (strict non-violence — the highest duty), **Satya** (truthfulness), **Asteya** (non-stealing), **Aparigraha** (non-possession of property), and **Brahmacharya** (celibacy — the **5th vow added by Mahavira** to Parshvanatha's original four!).
- **Unique Jain Philosophy:** Jainism believes every living creature — and even plants, water, fire, and stones — possesses an eternal **soul (*Jiva*)**, which is why Jains practice extraordinary non-violence (strict monks wear face-cloths and sweep the ground before stepping, and Jains traditionally preferred trade over agriculture to avoid harming soil insects). It rejects a creator God (placing Tirthankaras above gods) and teaches **Anekantavada (अनेकांतवाद)** — that reality has many sides — and **Syadvada (स्याद्वाद)**, that every human statement is only conditionally true (*"perhaps"*).

| Jain Council | Year | Venue | President | Key Outcome |
|---|---|---|---|---|
| **1st** | **~300 BCE** | **Pataliputra** | **Sthulabhadra** (Patron: Chandragupta Maurya) | Compiled **12 Angas**; southern monks led by **Bhadrabahu** (who had migrated to Karnataka during a 12-year Magadha famine) boycotted it, causing the great Digambara–Shvetambara split. |
| **2nd** | **512 CE** | **Vallabhi** (Gujarat) | **Devardhi Kshamasramana** | Final written compilation of the Jain canon (**Agamas** — 12 Angas and 12 Upangas) in **Prakrit (Ardhamagadhi)**. |

- **Two Main Jain Sects:**
  - **Digambara ("Sky-clad"):** Led by **Bhadrabahu**; orthodox; senior monks renounce all clothing; believe women cannot directly attain liberation in the same birth; reject the 12 Angas compiled at Pataliputra.
  - **Shvetambara ("White-clad"):** Led by **Sthulabhadra**; wear simple white robes; accept the Agamas; believe women can attain liberation (and view the 19th Tirthankara, Mallinatha, as a woman).
- **Great Jain Architecture:** The towering 57-foot monolithic statue of **Gomateshwara (Bahubali)** at **Shravanabelagola** (Karnataka, carved ~981 CE by Ganga minister **Chamundaraya**), the exquisite white-marble **Dilwara Jain Temples** at **Mount Abu** (Rajasthan, built by Solanki ministers Vimal Shah and Tejpala), **Udayagiri–Khandagiri** caves (Odisha, by Kharavela), **Ranakpur Temple**, and **Ellora** Jain caves.

**Common mistake to avoid:** Examiners love confusing the **Triratnas** and **souls** of the two religions! In **Buddhism**, Triratna means *Buddha, Dhamma, Sangha* and there is **no eternal soul (*Anatta*)**. In **Jainism**, Triratna means *Right Faith, Right Knowledge, Right Conduct* and **every being has an eternal soul (*Jiva*)**. Also remember: Buddha got enlightenment under a **Pipal tree** on the **Niranjana** river; Mahavira got Kaivalya under a **Sal tree** on the **Rijupalika** river.
""",
    },

    # =========================================================================
    # P01.H05: THE MAURYAN EMPIRE — CHANDRAGUPTA, CHANAKYA AND ASHOKA
    # =========================================================================
    "P01.H05": {
        "id": "P01.H05",
        "title": "The Mauryan Empire — Chandragupta, Chanakya and Ashoka",
        "hindi": "मौर्य साम्राज्य — चंद्रगुप्त, चाणक्य और सम्राट अशोक",
        "visual": False,
        "searchTerms": [
            "Mauryan Empire Chandragupta Maurya Chanakya Kautilya Arthashastra Saptanga",
            "Megasthenes Indica Bindusara Ashoka Kalinga War 261 BCE Dhamma",
            "Ashokan Rock Edicts Pillar Edicts James Prinsep 1837 Maski Rummindei",
            "Sanchi Stupa Sarnath Lion Capital Barabar caves Mauryan administration",
            "मौर्य साम्राज्य चंद्रगुप्त मौर्य चाणक्य अर्थशास्त्र अशोक अभिलेख",
        ],
        "markdown": r"""
Until the late fourth century BCE, India was a patchwork of rival kingdoms and tribal republics. That changed dramatically in **322–321 BCE**, when a brilliant political strategist from Taxila — **Chanakya (Kautilya / Vishnugupta)** — trained an ambitious young leader named **Chandragupta Maurya** to overthrow the unpopular Nanda ruler Dhana Nanda and sweep away Alexander's Greek garrisons in the northwest. Together they built the **Mauryan Empire (322 – 185 BCE)**, the first pan-Indian empire uniting almost the entire subcontinent from Afghanistan to Karnataka under one efficient administration centered at **Pataliputra**.

We know the Mauryas in remarkable detail thanks to three priceless sources:
1. **Kautilya's Arthashastra (अर्थशास्त्र):** A masterly Sanskrit treatise on statecraft, diplomacy, espionage, law, and public finance (15 books / *Adhikaranas*), rediscovered in 1905 by **R. Shamasastry**.
2. **Megasthenes' Indica (इंडिका):** An eyewitness account of Pataliputra and Indian society written by the Greek ambassador of Seleucus Nicator (the original book is lost, but surviving quotations by Arrian, Strabo, and Diodorus preserve its core).
3. **Ashoka's Inscriptions (अशोक के अभिलेख):** Royal proclamations carved permanently onto rocks and tall sandstone pillars across India — the earliest deciphered historical records of ancient India. (Other sources include Vishakhadatta's later Sanskrit play **Mudrarakshasa**, Buddhist chronicles *Dipavamsa* and *Mahavamsa*, and Rudradaman's Junagadh inscription.)

#### 1. The Three Great Mauryan Emperors

- **Chandragupta Maurya (322 – 298 BCE):** Greek historians called him **Sandrocottus** — a crucial link identified by Sir William Jones in 1793 that fixed Indian chronology. In **305 BCE**, Alexander's successor in West Asia, **Seleucus Nicator**, tried to reclaim northwestern India, but Chandragupta defeated him. By the peace treaty, Seleucus ceded four wealthy provinces — **Kabul, Kandahar, Herat, and Baluchistan** — gave his daughter (traditionally named Helena) in marriage, and sent **Megasthenes** as ambassador to Pataliputra; in return, Chandragupta gifted **500 war elephants**. Under Chandragupta's governor **Pushyagupta Vaishya**, the famous irrigation reservoir **Sudarshana Lake** was constructed in Saurashtra (Gujarat). Late in life, Chandragupta embraced **Jainism** under sage **Bhadrabahu**, abdicated the throne in favour of his son, walked south to **Shravanabelagola (Karnataka)**, and ended his life through **Sallekhana** (voluntary ritual fasting).
- **Bindusara (298 – 273 BCE):** Known in Sanskrit as **Amitraghata** (*"slayer of enemies"*) and to the Greeks as *Amitrochates*, Bindusara pushed Mauryan frontiers deep into the Deccan up to Mysore — leaving only Kalinga and the far South independent. Unlike his Jain father and Buddhist son, Bindusara patronized the **Ajivika (आजीवक)** fatalist sect (founded by **Makkhali Gosala**). He maintained friendly ties with the Syrian Greek king Antiochus I, who sent ambassador **Deimachus** — Bindusara famously wrote asking for sweet wine, dried figs, and a Greek philosopher (Antiochus replied that Greece did not export philosophers!).
- **Ashoka the Great (273 – 232 BCE):** Before becoming emperor, Ashoka served as viceroy of **Taxila** (where he quelled a revolt) and **Ujjain**. Following a four-year succession struggle, his formal coronation took place in **269 BCE**. In his eighth regnal year (**261 BCE**), Ashoka invaded **Kalinga (modern Odisha)** to secure lucrative eastern land and sea trade routes. The victory came at a horrifying human price: Ashoka's own **Major Rock Edict XIII** records **1,00,000 killed** and **1,50,000 deported**, plus countless deaths from grief and famine. Deeply shaken, Ashoka abandoned military conquest (**Bherighosha** — sound of war drums) in favour of moral conquest (**Dhammaghosha** — sound of righteousness) — a unique moment in world history where a victorious emperor renounced war at the peak of his power. He embraced Buddhism under the influence of Buddhist monk **Upagupta** (Buddhist texts also name Nigrodha and Moggaliputta Tissa).

#### 2. Ashoka's Dhamma and His Inscriptions

**Ashoka's Dhamma (धम्म)** was not a narrow sectarian effort to force Buddhism on subjects; rather, it was a humane, universal civic code meant to hold a vast, multi-religious empire together peacefully. It urged obedience to parents and elders, kindness to servants, truthfulness, non-violence toward animals, and **respect for all religious sects** (Major Rock Edict XII warns that praising one's own faith while insulting another's actually harms one's own faith). To carry this message to every corner, Ashoka appointed special welfare officers called **Dhamma Mahamatras** (Rock Edict V), planted shade trees, dug wells, and opened free hospitals for both humans and animals.

For centuries, no one could read Ashoka's strange ancient letters until British scholar **James Prinsep deciphered the Brahmi script in 1837**. Most inscriptions are composed in **Prakrit** and engraved in **Brahmi** (left to right), while those in northwestern Pakistan (**Shahbazgarhi and Mansehra**) use **Kharoshthi** (right to left), and those in Afghanistan (**Kandahar**) are bilingual in **Greek and Aramaic**. Across almost all edicts, Ashoka refers to himself as **Devanampiya Piyadasi** (*"Beloved of the Gods, of gentle appearance"*). His personal name **"Ashoka"** appears in only four minor rock edicts: **Maski** (Karnataka — the first to prove *Devanampiya* was Ashoka!), **Gujarra** (MP), **Nettur**, and **Udegolam** (Andhra/Karnataka).

| Major Rock Edict | Core Message (Frequently Tested) |
|---|---|
| **Edict I** | Prohibits animal sacrifice and wasteful festive gatherings; reduces royal kitchen slaughter. |
| **Edict II** | Medical care for humans and animals; names independent southern neighbours (**Cholas, Pandyas, Satiyaputras, Keralaputras**, and *Tamraparni*/Sri Lanka). |
| **Edict III** | Orders officials (**Yuktas, Rajukas, Pradeshikas**) to tour districts every five years to spread Dhamma. |
| **Edict IV** | Celebrates the replacement of *Bherighosha* (war) by *Dhammaghosha* (moral law). |
| **Edict V** | Announces the creation of **Dhamma Mahamatras** (in 13th regnal year) to look after welfare and prisoners. |
| **Edict VII & XII** | Pleads for complete **religious tolerance and harmony** among all sects. |
| **Edict VIII** | Describes Ashoka's first **Dhamma-yatra (moral tour)** to **Bodh Gaya** (10th year), replacing royal hunting trips. |
| **Edict XIII** | Longest and most famous edict: describes the **Kalinga War (261 BCE)**, Ashoka's remorse, and Dhamma missions sent to five Greek kings (Antiochus, Ptolemy, Antigonus, Magas, Alexander). |

Among the **Seven Pillar Edicts** and minor pillars, remember four standout monuments:
- **Sarnath Pillar (UP):** Its four back-to-back **Asiatic Lions** standing over an abacus with a 24-spoke *Dharmachakra*, bull, horse, elephant, and lion became **India's National Emblem (adopted 26 January 1950)**.
- **Rummindei Pillar (Lumbini, Nepal):** Commemorates Ashoka's visit to Buddha's birthplace; Ashoka exempted Lumbini from *Bali* and reduced land tax (*Bhaga*) to **1/8th**.
- **Allahabad–Kosam Pillar:** Carries Ashoka's edicts (including the Queen's Edict naming Karuvaki), Samudragupta's *Prayag Prashasti*, and later an inscription of Mughal emperor Jahangir.
- **Delhi–Topra and Delhi–Meerut Pillars:** Originally erected in Haryana and UP, these towering pillars were carefully transported to Delhi centuries later by Sultan **Firoz Shah Tughlaq**.

#### 3. Mauryan Administration, Economy, Art and Decline

Kautilya's *Arthashastra* describes the state through the **Saptanga Theory (सप्तांग सिद्धांत — Seven Limbs of the State)**: **Svamin** (King), **Amatya** (Ministers), **Janapada** (Territory and population), **Durga** (Fort), **Kosha** (Treasury), **Danda** (Army/Justice), and **Mitra** (Ally).

- **Central and Provincial Structure:** The emperor was assisted by a council (*Mantriparishad*), **18 senior officers (*Tirthas*)**, and **27 departmental heads (*Adhyakshas*)**. Key officers included **Samaharta** (Chief Revenue Collector), **Sannidhata** (Chief Treasurer), **Sitadhyaksha** (Superintendent of Crown Agriculture), **Panyadhyaksha** (Commerce), and **Pautavadhyaksha** (Weights and Measures). The empire was divided into **five provinces** governed by royal princes (*Kumaras*): **Uttarapatha** (Taxila), **Avantiratha** (Ujjain), **Dakshinapatha** (Suvarnagiri), **Prachya** (Pataliputra), and **Kalinga** (Tosali). Below provinces stood districts (*Ahara / Vishaya*) run by **Pradeshikas** (general admin), **Rajukas** (land measurement and rural justice), and **Yuktas** (accounts), down to the village under a **Gramika**.
- **Pataliputra City, Army and Spies:** Megasthenes tells us that Pataliputra was governed by **six municipal committees of five members each (30 officers)** handling crafts, foreigners, birth-death census, trade, manufactured goods, and sales tax. Similarly, the huge Mauryan army was managed by **six boards of five** (infantry, cavalry, elephants, chariots, navy, and transport). To watch over officials and enemies alike, the state ran an elaborate spy network called **Gudhapurushas** — split into **Sanstha** (stationary agents) and **Sanchara** (wandering spies).
- **Economy and Taxes:** Agriculture was the backbone; crown lands were called **Sita**. Main land tax (**Bhaga**) ranged from **1/4th to 1/6th** of produce, supplemented by *Bali* (tribute), *Pranaya* (emergency tax), *Pindakara* (village tax), and *Vishti* (forced labour). Standard currency was the silver punch-marked **Pana (Karshapana)**. *(Note: Megasthenes wrongly believed India had 7 social castes and zero slavery because he misunderstood Indian varna-occupation groups and mild domestic bondage.)*
- **Mauryan Art and Architecture:** Mauryan stone craftsmen achieved a breathtaking mirror-like shine known as **Mauryan Polish** using Chunar sandstone. Masterpieces include the **Sanchi Stupa** (Madhya Pradesh, originally brick-built by Ashoka and enlarged with stone gateways under the Shungas), monolithic **Ashokan Pillars** (Sarnath, Rampurva Bull, Lauriya Nandangarh), the **Didarganj Yakshi** statue (Patna), and India's earliest rock-cut caves — the **Barabar and Nagarjuni Caves** (Bihar, including Lomas Rishi cave), donated by Ashoka and his grandson Dasharatha to **Ajivika ascetics**.
- **Decline (185 BCE):** After Ashoka died in 232 BCE, weak successors split the vast empire into eastern and western halves. Heavy bureaucratic costs, financial strain, and oppressive provincial governors eroded loyalty. Finally, in **185 BCE**, the last Mauryan ruler **Brihadratha** was assassinated during a military parade by his own Brahmin commander-in-chief, **Pushyamitra Shunga**.

**Exam trap:** Never assume the **Barabar Caves** were donated to Buddhists — Ashoka carved and gifted them to the **Ajivika sect**! Also remember that **Kautilya's Arthashastra** is a treatise on **politics and statecraft** (not merely economics), and that **James Prinsep (1837)** deciphered Brahmi, while **Maski** was the first edict linking *Devanampiya Piyadasi* to the name **Ashoka**.
""",
    },

    # =========================================================================
    # P01.H06: POST-MAURYAN DYNASTIES AND THE SANGAM AGE
    # =========================================================================
    "P01.H06": {
        "id": "P01.H06",
        "title": "Post-Mauryan Dynasties and the Sangam Age",
        "hindi": "मौर्योत्तर राजवंश और संगम काल",
        "visual": False,
        "searchTerms": [
            "Post-Mauryan Shunga Pushyamitra Patanjali Kanva Satavahana Gautamiputra Satakarni",
            "Indo-Greeks Menander Milindapanho Shakas Rudradaman Junagadh inscription",
            "Kushanas Kanishka Saka Era 78 CE Silk Route Gandhara Mathura Amaravati art",
            "Sangam Age Cheras Cholas Pandyas Tirukkural Silappadikaram Arikamedu Roman trade",
            "मौर्योत्तर काल शुंग सातवाहन कुषाण कनिष्क संगम साहित्य",
        ],
        "markdown": r"""
The five centuries between the fall of the Mauryas and the rise of the Guptas (**~185 BCE – 300 CE**) are often misread as a "dark age" simply because no single emperor ruled all of India. In reality, this was one of the most dynamic, prosperous, and cosmopolitan periods in Indian history. Northern and central India saw vigorous indigenous dynasties rise alongside Central Asian and Greek newcomers who quickly adopted Indian faiths and culture, while far to the south, the three Tamil kingdoms of the **Sangam Age** grew rich trading pepper, pearls, and fine cotton directly with the Roman Empire.

#### 1. Indigenous Post-Mauryan Dynasties (Magadha, Kalinga and the Deccan)

- **Shunga Dynasty (शुंग वंश, 185 – 73 BCE):** Founded by **Pushyamitra Shunga**, who slew the last Maurya, Brihadratha. Ruling from Pataliputra and Vidisha, he revived Vedic traditions by performing two **Ashvamedha** sacrifices and repelled Indo-Greek invasions. The great Sanskrit grammarian **Patanjali** — author of **Mahabhashya** (commentary on Panini's *Ashtadhyayi*) — was his contemporary and chief priest. Pushyamitra's son **Agnimitra** is the romantic hero of Kalidasa's famous drama *Malavikagnimitram*. During late Shunga rule, Greek ambassador **Heliodorus** (sent by Indo-Greek king Antialcidas) erected the **Besnagar (Vidisha) Garuda Pillar** declaring himself a devotee of **Vasudeva (Vishnu)** — the earliest archaeological evidence of Vaishnavism! Despite orthodox Brahmanical leanings, the Shungas did not halt Buddhist art: the exquisite carved gateways (*Toranas*) and railings of **Bharhut and Sanchi Stupas** were built in this era.
- **Kanva Dynasty (कण्व वंश, 73 – 28 BCE):** Founded by **Vasudeva Kanva**, who killed the last Shunga king Devabhuti. This brief Brahmin dynasty was later swept away by the Satavahanas.
- **Chedi (Mahameghavahana) Dynasty of Kalinga:** Remembered for its mighty Jain king **Kharavela** (1st century BCE), whose conquests, canal-building, and devotion to Jainism are recorded in the famous **Hathigumpha Inscription** at Udayagiri hills near Bhubaneswar (Odisha).
- **Satavahana Dynasty (सातवाहन / आंध्र वंश, ~1st c. BCE – 3rd c. CE):** Founded by **Simuka** with capitals at **Pratishthana (Paithan, Maharashtra)** and later **Amaravati (Dhanyakataka)**. The Satavahanas bridged North and South India for nearly 300 years.
  - Their greatest king was **Gautamiputra Satakarni (106 – 130 CE)**, celebrated in the **Nasik Prashasti** carved by his mother **Gautami Balashri**. He crushed the Shaka ruler Nahapana and called himself *Ekabrahmana* (protector of Brahmins).
  - King **Hala** compiled the lovely Prakrit love-poetry anthology **Gatha Saptashati** (700 verses).
  - **Key Historical Firsts of the Satavahanas:** They were the **first Indian rulers to grant tax-free land (*Brahmadeya / Agrahara*)** to Brahmins and Buddhist monks — planting the earliest seeds of Indian feudalism. They issued abundant **lead and potin coins** (alongside copper and silver), used **metronymics** (naming kings after their mothers, such as *Gautamiputra* and *Vasishthiputra*, though royal succession stayed patrilineal), and sponsored glorious Buddhist monuments like the **Amaravati Stupa** and rock-cut Chaityas at **Karle, Bhaja, and Nasik**.

#### 2. Foreign Rulers Who Made India Their Home

Through the northwestern passes came four successive waves — **Indo-Greeks, Shakas, Parthians, and Kushanas** — each adding fresh threads to Indian coinage, art, astronomy, and trade.

- **Indo-Greeks (Bactrian Greeks, ~2nd c. BCE):** Led by Demetrius and most famously **Menander (Milinda, ~165–145 BCE)**, who ruled from **Sakala (Sialkot)**. Menander debated Buddhist philosophy with monk **Nagasena** and converted to Buddhism — their lively conversation survives in the Pali classic **Milindapanho ("Questions of Milinda")**. **Exam milestone:** The Indo-Greeks were the **very first rulers in India to issue gold coins** and the **first to put royal portraits and kings' names on coins**! They also introduced Greek astrology (*Hora Shastra*) and the theatre curtain (**Yavanika**).
- **Shakas / Scythians (~1st c. BCE – 4th c. CE):** Nomadic Central Asian horsemen who settled in five branches (most durably as Western Kshatrapas in Gujarat/Malwa). Around **57 BCE**, a legendary Ujjain king **Vikramaditya** is credited with repelling the Shakas and launching the **Vikram Samvat** calendar era. The greatest Shaka ruler was **Rudradaman I (130 – 150 CE)**, immortalized by the **Junagadh (Girnar) Rock Inscription** — the **first long inscription written in chaste, classical Sanskrit**! It proudly records how he repaired the breached **Sudarshana Lake** entirely out of his personal treasury without levying any extra tax or forced labour on his people.
- **Parthians / Pahlavas:** Ruled briefly in the northwest; during the reign of their best-known king **Gondophernes (1st century CE)**, Christian apostle **St. Thomas** is traditionally believed to have arrived in India.
- **Kushanas (कुषाण वंश, 1st – 3rd c. CE):** Belonging to the Central Asian **Yueh-chi** tribe, **Kujula Kadphises** founded the dynasty and **Vima Kadphises** issued large-scale gold coins bearing images of Lord Shiva, Nandi, and the trident.
  - Their greatest emperor, **Kanishka (78 – 101 CE)**, ruled from **Purushapura (Peshawar)** and **Mathura** over an empire spanning Central Asia to Varanasi.
  - Kanishka launched the **Saka Era in 78 CE** — which the Government of India adopted in **1957 as India's official National Calendar**!
  - By controlling the **Silk Route** linking China with Rome, Kushana customs tolls brought immense wealth, letting them issue India's **purest gold coins (*Dinaras*)**.
  - A devout Mahayana Buddhist, Kanishka convened the **Fourth Buddhist Council** in Kashmir and gathered an extraordinary circle of scholars: **Ashvaghosha** (wrote *Buddhacharita*), **Nagarjuna** (propounded *Madhyamaka / Shunyavada* philosophy, often called the *"Einstein of India"*), **Vasumitra**, and the great Ayurvedic physician **Charaka** (author of **Charaka Samhita**).

#### 3. Three Great Schools of Post-Mauryan Art

This era produced the very first human statues of the Buddha (earlier art used only symbols like the wheel or Bodhi tree). Notice the clear contrasts between the three sculptural schools:

| Feature | Gandhara School | Mathura School | Amaravati School |
|---|---|---|---|
| **Region & Patron** | NW Frontier (Taxila, Peshawar); **Kushanas** | Mathura (UP); **Kushanas** | Krishna–Godavari valley (Andhra); **Satavahanas** |
| **Main Material** | **Bluish-grey schist** (later stucco) | **Spotted red sandstone** | **White marble / limestone** |
| **Artistic Influence** | **Greco-Roman (Hellenistic)** fusion with Indian themes | **Purely indigenous** Indian style | **Purely indigenous** narrative style |
| **Religions Covered** | Exclusively **Buddhism** | **Buddhism, Jainism & Hinduism** | Exclusively **Buddhism** |
| **Visual Style** | Realistic wavy hair, Apollo-like calm face, thick folded Greek toga-like drapery, muscular build. | Smiling spiritual face, shaven head or tight curls, transparent thin drapery, cross-legged yogic pose; headless standing statue of **Kanishka**. | Dynamic crowded **narrative panels** depicting Jataka stories with graceful slender figures. |

#### 4. The Sangam Age in Deep South India (~300 BCE – 300 CE)

While Kushanas and Satavahanas ruled the north and Deccan, the fertile lands of **Tamilakam** (modern Tamil Nadu and Kerala) flourished during the **Sangam Age (संगम काल)**. The word *Sangam* means an **assembly of Tamil poets and scholars** held under the royal patronage of the **Pandya kings**. Tamil tradition remembers **three Sangams**: the First at Madurai (headed by sage Agastya — no text survives), the Second at **Kapadapuram** (producing the oldest surviving Tamil grammar, **Tolkappiyam**, by **Tolkappiyar**), and the Third at Madurai (which gave us the rich surviving Sangam corpus).

Three crowned kingdoms — known collectively as the **Muvendar (Three Crowned Kings)** — ruled Tamilakam:

| Kingdom | Region | Capital & Key Port | Royal Emblem | Greatest Ruler & Achievement |
|---|---|---|---|---|
| **Cheras (चेर)** | Kerala & western TN | **Vanji (Karur)**; Port: **Muziris (Muchiri)** | **Bow and Arrow** | **Senguttuvan** ("Red Chera") — started the **Pattini cult** (worship of Kannagi as ideal wife) and sent embassy to China. |
| **Cholas (चोल)** | Kaveri delta (central TN) | **Uraiyur** (cotton hub) & coastal **Puhar (Kaveripattinam)** | **Tiger** | **Karikala** — won Battle of Venni; built the famous **Kallanai (Grand Anicut)** stone dam across the Kaveri (still standing!). |
| **Pandyas (पांड्य)** | Southernmost TN | **Madurai**; Port: **Korkai** (famous for **pearls**) | **Fish (Carp)** | **Nedunjeliyan** — victorious at Talaiyalanganam; Pandyas patronized all three Tamil Sangams. |

- **Sangam Literature and Society:** The secular, vivid poems fall into *Akam* (love) and *Puram* (war/heroism), grouped into *Ettutogai* (Eight Anthologies), *Pattuppattu* (Ten Idylls), and *Patinenkilkanakku* (Eighteen Minor Works). The crown jewel of Tamil wisdom is the **Tirukkural** by **Thiruvalluvar** (1,330 couplets on virtue, wealth, and love — lovingly called the *"Fifth Veda"* or *"Bible of Tamil Land"*). Soon after came the great Tamil epics: **Silappadikaram** (*"Story of the Anklet"*, by **Ilango Adigal**, narrating the tragic injustice against Kovalan and Kannagi) and its Buddhist sequel **Manimekalai** (by **Sattanar**). Sangam poets classified Tamil land into five ecological landscapes (**Tinai**): *Kurinji* (hills), *Mullai* (pastoral forests), *Marudam* (fertile farmland), *Neydal* (coastal fishing zone), and *Palai* (arid dryland).
- **Thriving Indo-Roman Sea Trade:** Using monsoon winds (documented in the anonymous Greek sailor's guide *Periplus of the Erythraean Sea*), Roman merchant ships sailed straight to **Muziris, Korkai, Puhar**, and the famous Indo-Roman trading depot at **Arikamedu** (near Puducherry). India exported **black pepper** (so prized in Rome that Sanskrit texts called it *Yavanapriya* — "beloved of the Greeks/Romans"), pearls, ivory, spices, and translucent muslin; in return, Rome poured rivers of **gold and silver coins** into South India — causing Roman writer **Pliny the Elder** to complain bitterly that India was draining Rome's gold treasury!

**Common mistake to avoid:** Keep these two coinage facts distinct: the **Indo-Greeks** were the *first* to issue gold coins in India, the **Kushanas** issued the *purest* gold coins, and the **Guptas** (next lesson) issued the *largest number* of gold coins! Also remember that **Kautilya** belonged to the Mauryas, **Patanjali** to the Shungas, and **Charaka** to the Kushana court of Kanishka.
""",
    },

    # =========================================================================
    # P01.H07: THE GUPTA AGE, HARSHAVARDHANA AND SOUTH INDIAN KINGDOMS
    # =========================================================================
    "P01.H07": {
        "id": "P01.H07",
        "title": "The Gupta Age, Harshavardhana and South Indian Kingdoms",
        "hindi": "गुप्त काल, हर्षवर्धन और दक्षिण भारत के प्रमुख राजवंश",
        "visual": False,
        "searchTerms": [
            "Gupta Empire Sri Gupta Chandragupta I Samudragupta Prayag Prashasti Harishena",
            "Chandragupta II Vikramaditya Fa-Hien Navaratnas Kalidasa Kumaragupta Nalanda Skandagupta",
            "Aryabhata Varahamihira Brahmagupta Sushruta Mehrauli Iron Pillar Ajanta",
            "Harshavardhana Hiuen Tsang Banabhatta Pallavas Mahabalipuram Chalukyas Pulakeshin II",
            "Rashtrakutas Ellora Kailasha Imperial Cholas Rajaraja I Rajendra I Brihadisvara Uttaramerur",
            "गुप्त काल समुद्रगुप्त विक्रमादित्य हर्षवर्धन पल्लव चालुक्य राष्ट्रकूट चोल",
        ],
        "markdown": r"""
After the Kushanas and Satavahanas faded in the third century CE, northern India once again came under a unifying empire — the **Gupta Empire (~319 – 550 CE)**. Historians often refer to the Gupta period as the **Classical Age (or Golden Age) of Ancient India** — not because every ordinary villager lived in luxury (caste rigidity actually grew and women's rights declined), but because Sanskrit literature, mathematics, astronomy, metallurgy, medicine, temple architecture, and mural painting reached dazzling heights that shaped Indian civilization for the next thousand years.

#### 1. Rulers of the Gupta Dynasty (गुप्त वंश के प्रमुख शासक)

- **Sri Gupta (c. 240–280 CE) and Ghatotkacha:** Early feudatories who laid the dynasty's foundations with the modest title *Maharaja*.
- **Chandragupta I (319 – 335 CE):** The real founder of imperial power. He married the prestigious **Lichchhavi princess Kumaradevi**, assumed the grand title **Maharajadhiraja**, issued gold coins depicting himself and his queen, and inaugurated the **Gupta Era in 319–320 CE**.
- **Samudragupta (335 – 375 CE):** A military genius who never lost a single battle, earning the nickname **"Napoleon of India"** from historian V.A. Smith. Every detail of his campaigns is inscribed in graceful Sanskrit on the **Prayag Prashasti (Allahabad Pillar Inscription)** composed by his court poet and minister **Harishena**. His policy was remarkably smart: in North India (*Aryavarta*), he defeated and **directly annexed** nine kingdoms; in South India (*Dakshinapatha*), knowing distant territories were hard to police, he defeated twelve kings and **reinstated them as tribute-paying allies** (*Grahana-Moksha-Anugraha*). A gifted scholar and musician (*Kaviraja*), his gold coins depict him playing the **Veena**. He performed the *Ashvamedha* sacrifice and generously allowed Sri Lankan king Meghavarman to build a Buddhist monastery at Bodh Gaya.
- **Chandragupta II "Vikramaditya" (375 – 415 CE):** Reached the empire's cultural peak. By defeating the last Western Shaka rulers of Gujarat and Malwa (earning the title **Sakari** — destroyer of Shakas), he gained rich western sea ports and established a second capital at **Ujjain**. He was the **first Gupta king to issue silver coins (*Rupaka*)** and is widely identified with the **"King Chandra"** praised on Delhi's rust-free **Mehrauli Iron Pillar** (near Qutub Minar — standing 1,600 years in open rain without corroding!). During his reign, the **first Chinese Buddhist pilgrim Fa-Hien (Faxian, 399–414 CE)** visited India; he praised the peaceful roads, charitable hospitals, vegetarianism, and mild punishments, while also candidly recording the sad segregation of untouchables (*Chandalas*) and everyday use of cowrie shells for small purchases.
  - **The Navaratnas (Nine Gems) of Vikramaditya's Court at Ujjain:** **Kalidasa** (greatest Sanskrit poet-dramatist: *Abhijnanashakuntalam*, *Meghaduta*, *Raghuvamsha*, *Kumarasambhava*, *Ritusamhara*, *Malavikagnimitram*), **Amarasimha** (*Amarakosha* — famous Sanskrit dictionary), **Dhanvantari** (legendary physician), **Varahamihira** (*Brihat Samhita*, *Panchasiddhantika* — astronomy/astrology), **Vararuchi**, **Vetala Bhatta**, **Shanku**, **Kshapanaka**, and **Ghatakarpara**.
- **Kumaragupta I (415 – 455 CE):** Maintained peace for forty years, worshipped Kartikeya, and won eternal fame by founding **Nalanda University (नालंदा विश्वविद्यालय)** in Bihar — the ancient world's premier Buddhist residential university.
- **Skandagupta (455 – 467 CE):** The last great Gupta emperor. As recorded in the **Bhitari Pillar Inscription**, he heroically repelled the ferocious Central Asian **Hunas (White Huns)** and once again repaired the Sudarshana Lake. After his death, renewed Huna invasions under Toramana and Mihirakula, combined with rebellious regional governors, broke the empire apart. The last known Gupta ruler was **Vishnugupta**.

#### 2. Gupta Administration, Society, Science and Art

- **Decentralized Administration:** Unlike the tightly centralized Mauryas, Gupta administration leaned heavily on local governors and feudatories. The empire was divided into provinces (**Bhuktis** under *Uparikas*) → districts (**Vishayas** under *Vishayapatis*) → villages (**Gramas**). Tax-free land grants (**Agrahara / Brahmadeya**) with administrative rights multiplied, deepening feudalism. The Guptas issued the **largest number of gold coins (*Dinaras*)** in Indian history (though less pure than Kushana coins).
- **Society:** Hinduism revived in its modern temple-and-Purana form (worship of Vishnu, Shiva, Shakti, and Dashavatara). Sadly, social rigidity sharpened: untouchability widened, and women's position declined — the **Eran Stone Pillar Inscription (510 CE, MP — reign of Bhanugupta)** records the **earliest epigraphic evidence of Sati** in India!
- **Golden Age of Science, Mathematics and Literature:**
  - **Aryabhata (476 CE, Kusumapura/Patna):** Authored **Aryabhatiya** and *Surya Siddhanta*; popularized the **decimal place-value system and zero**, calculated $\pi \approx 3.1416$ and the solar year as $365.358$ days, and boldly proved that **the Earth rotates on its axis** and that **eclipses are caused by shadows of the Earth and Moon** (not demons Rahu and Ketu!).
  - **Brahmagupta (598–668 CE):** Wrote *Brahmasphutasiddhanta*, gave formal mathematical rules for **zero and negative numbers**, and hinted at **gravity** (*"all heavy things fall toward Earth by a law of nature"*) a thousand years before Newton!
  - **Medicine & Literature:** **Sushruta** (*Sushruta Samhita* — "Father of Surgery", describing 121 surgical instruments and plastic surgery/rhinoplasty; text compiled in early centuries CE, alongside **Vagbhata's** *Ashtanga Hridaya* in the Gupta-post-Gupta era — note that **Charaka** belonged earlier to Kanishka's court). Secular literary classics included **Vishnu Sharma's Panchatantra**, **Shudraka's Mrichchhakatika** (*The Little Clay Cart*), and **Vishakhadatta's Mudrarakshasa**.
- **Art & Temple Architecture:** The Guptas launched **structural stone temple building** (early *Nagara* style with a *Garbhagriha* sanctum and *Shikhara* tower): the **Dashavatara Temple at Deogarh (UP — Panchayatana style)** and the **Bhitargaon Brick Temple (Kanpur)**. Buddhist painting reached perfection in the luminous murals of the **Ajanta Caves (Maharashtra, UNESCO)** — patronized largely by the Guptas' Deccan allies, the **Vakatakas** — and the **Bagh Caves (MP)**, alongside the serene stone **Sarnath Sitting Buddha**.

#### 3. Harshavardhana of Kannauj (हर्षवर्धन, 606 – 647 CE)

After Gupta collapse, North India splintered until young **Harshavardhana** of the **Pushyabhuti (Vardhana) Dynasty** ascended the throne at age 16 to avenge the treacherous murder of his brother Rajyavardhana by Shashanka of Gauda (Bengal). Shifting his capital from **Thanesar (Haryana)** to **Kannauj (UP)**, Harsha united most of North India and became the **last great Hindu emperor of northern India**. When he marched south across the Narmada River, however, he suffered his only major defeat at the hands of Chalukya king **Pulakeshin II** (~618 CE, proudly recorded by court poet **Ravikirti** in the **Aihole Inscription**).

- **Hiuen Tsang (Xuanzang):** Known as the **"Prince of Pilgrims,"** this Chinese Buddhist scholar stayed in India for 15 years (**630 – 645 CE**), studied at **Nalanda** under Chancellor Silabhadra, and wrote the invaluable travelogue **Si-Yu-Ki** (*Record of the Western World*).
- **Assemblies & Charity:** Originally a Shaivite who later favoured Mahayana Buddhism, Harsha hosted two legendary gatherings: the **Kannauj Religious Assembly** (honouring Hiuen Tsang) and the **Prayag Quinquennial Assembly (*Maha Moksha Parishad*)** held every five years at the Ganga-Yamuna confluence, where Harsha famously **gave away his entire royal treasury — even his own royal robes — in charity**!
- **Literature:** Harsha's court poet **Banabhatta** wrote **Harshacharita** (India's earliest historical royal biography) and the Sanskrit novel **Kadambari**. Harsha himself was an accomplished playwright who authored three famous Sanskrit dramas: **Nagananda, Ratnavali, and Priyadarshika**.

#### 4. Great Kingdoms of the Deccan and South India (600 – 1200 CE)

While northern kingdoms rose and fell, four magnificent southern powers created India's greatest stone temples, bronze sculptures, and democratic village institutions:

| Kingdom & Capital | Iconic Rulers | Landmark Cultural & Historical Contributions |
|---|---|---|
| **Pallavas** (*Kanchipuram*, TN) | Simhavishnu, **Mahendravarman I**, **Narasimhavarman I ("Mamalla")**, **Narasimhavarman II (Rajasimha)** | Pioneers of **Dravida** rock-cut & structural temple art. Mahendravarman wrote satirical play *Mattavilasa Prahasana*. Narasimhavarman I defeated Pulakeshin II (*Vatapikonda*) and carved the **Pancha Rathas** at **Mahabalipuram (Mamallapuram, UNESCO)**. Narasimhavarman II built the **Shore Temple** (Mahabalipuram) and **Kailasanatha Temple** (Kanchi). |
| **Chalukyas of Badami** (*Vatapi / Badami*, Karnataka) | Pulakeshin I, **Pulakeshin II**, Vikramaditya II | **Pulakeshin II** halted Harshavardhana at the Narmada (**Aihole Inscription** by Ravikirti) and received a Persian embassy. Developed hybrid **Vesara** temple style across **Aihole** (*"cradle of Indian temple architecture"*), **Badami**, and **Pattadakal** (UNESCO — Virupaksha Temple). |
| **Rashtrakutas** (*Manyakheta / Malkhed*, Karnataka) | **Dantidurga** (founder), **Krishna I**, Dhruva, **Amoghavarsha I** | Dominant Deccan power in the Tripartite Struggle. **Krishna I** carved the breathtaking monolithic **Kailasha Temple (Cave 16) at Ellora** top-down out of a single cliff! **Amoghavarsha I** ruled 64 peaceful years and wrote **Kavirajamarga** (earliest Kannada poetics). **Elephanta Caves** (Mumbai) also belong to this era. |
| **Imperial Cholas** (*Thanjavur* & *Gangaikondacholapuram*, TN) | **Vijayalaya** (founder), Parantaka I, **Rajaraja I (985–1014)**, **Rajendra I (1014–1044)** | Peak of South Indian maritime & artistic glory. **Rajaraja I** built the massive granite **Brihadisvara (Rajarajeshwara) Temple at Thanjavur** (UNESCO) and conquered Maldives & northern Sri Lanka. **Rajendra I** took all Sri Lanka, marched to the Ganga (*Gangaikondachola*), and launched an unprecedented **naval conquest of Srivijaya (Malaya/Sumatra, SE Asia)**! Famous for lost-wax **Bronze Nataraja** sculptures. |

**Chola Village Self-Government (An SSC Favourite!):** The Cholas perfected rural local democracy centuries before modern Panchayati Raj. As engraved in detail on the **Uttaramerur Inscriptions** (Tamil Nadu, reign of **Parantaka I**), villages ran their own affairs through assemblies — **Ur** (general village assembly), **Sabha / Mahasabha** (Brahmin *Agrahara* village assembly), and **Nagaram** (merchant town assembly). Specialized committees called **Variyams** (for irrigation tanks, gardens, justice, and gold) elected members by drawing palm-leaf tickets from a pot (**Kudavolai** lottery system), enforcing strict rules on honesty, property qualification, and re-election limits!

**Common mistake to avoid:** Do not confuse **Fa-Hien** (visited **Chandragupta II**, ~400 CE) with **Hiuen Tsang** (visited **Harshavardhana**, ~630 CE)! Also remember that the **Ellora Kailasha Temple** was built by **Rashtrakuta Krishna I**, whereas the **Kanchi Kailasanatha Temple** and **Mahabalipuram Shore Temple** were built by **Pallava Narasimhavarman II (Rajasimha)**.
""",
    },

    # =========================================================================
    # P01.H08: EARLY MEDIEVAL INDIA AND THE DELHI SULTANATE
    # =========================================================================
    "P01.H08": {
        "id": "P01.H08",
        "title": "Early Medieval India and the Delhi Sultanate",
        "hindi": "पूर्व मध्यकालीन भारत और दिल्ली सल्तनत",
        "visual": False,
        "searchTerms": [
            "Tripartite Struggle Palas Pratiharas Rashtrakutas Rajput kingdoms Khajuraho Konark",
            "Muhammad bin Qasim 712 Mahmud of Ghazni Al-Biruni Muhammad Ghori Tarain 1191 1192",
            "Delhi Sultanate Slave Khilji Tughlaq Sayyid Lodi Aibak Iltutmish Razia Balban",
            "Alauddin Khilji market reforms Amir Khusrau Muhammad bin Tughlaq Ibn Battuta Firoz Shah",
            "Iqta system Diwan departments Qutub Minar Sikandar Lodi Ibrahim Lodi",
            "दिल्ली सल्तनत गुलाम वंश खिलजी वंश तुगलक वंश सैय्यद लोदी वंश",
        ],
        "markdown": r"""
After Harshavardhana died in 647 CE without an heir, northern India had no single imperial centre for over five centuries. Instead, regional kingdoms — especially the **Palas, Pratiharas, Rashtrakutas, and Rajput clans** — built magnificent temples, universities, and regional literatures while competing fiercely for supremacy. That political division eventually opened the northwestern frontier to Turkish armies, leading to the foundation of the **Delhi Sultanate (1206 – 1526 CE)**, which reshaped India's administration, cities, language, music, and architecture for three centuries.

#### 1. Early Medieval India: Tripartite Struggle and Rajput Kingdoms (750 – 1200 CE)

- **The Tripartite Struggle for Kannauj (त्रिपक्षीय संघर्ष):** Because Kannauj had been Harsha's imperial capital and controlled rich Ganga trade, three great dynasties fought a 200-year three-way war over it:
  1. **Gurjara-Pratiharas** (West/North India — founded by **Nagabhata I**; greatest king **Mihira Bhoja**, devotee of Vishnu *Adivaraha*, checked Arab expansion east of Sindh).
  2. **Palas of Bengal & Bihar** (East — founded by **Gopala**, unusually **elected by nobles** to end anarchy; his son **Dharmapala** founded **Vikramshila University** and revived Nalanda; staunch patrons of Mahayana/Vajrayana Buddhism).
  3. **Rashtrakutas** (Deccan — repeatedly raided north under Dhruva and Govinda III).
  Though the Pratiharas eventually held Kannauj, the endless war exhausted all three empires.
- **Major Rajput and Eastern Kingdoms:** Legend (*Prithviraj Raso*) grouped four clans — Pratiharas, Chauhans, Paramaras, and Solankis — as **Agnikula** (born from a sacred fire pit on Mount Abu). Key builders and courts included:
  - **Chandelas of Bundelkhand:** Built the sculptural masterpieces of the **Khajuraho Temples (MP, UNESCO)** — including Kandariya Mahadeva Temple (Vidyadhara).
  - **Paramaras of Malwa:** Scholar-king **Raja Bhoja** of Dhara (founded Bhopal / Bhojtal lake, authored treatises on architecture and medicine).
  - **Solankis (Chalukyas) of Gujarat:** Built the **Modhera Sun Temple** (Bhima I) and supported the **Dilwara Marble Temples** (Mount Abu).
  - **Chauhans (Chahamanas) of Ajmer & Delhi:** **Prithviraj Chauhan III** — celebrated by his court poet **Chand Bardai** in the epic **Prithviraj Raso**.
  - **Gahadavalas of Kannauj:** **Jaichand** (rival of Prithviraj).
  - **Senas of Bengal:** Replaced Palas; under **Lakshmana Sena**, poet **Jayadeva** composed the lyrical **Gita Govinda**.
  - **Eastern Gangas of Odisha:** **Anantavarman Chodaganga** began the **Jagannath Temple at Puri**, and **Narasimhadeva I** built the iconic chariot-shaped **Konark Sun Temple ("Black Pagoda", UNESCO)**.

#### 2. Early Islamic Invasions (Arabs and Turks)

1. **First Arab Invasion (712 CE):** **Muhammad bin Qasim**, a young Arab general of the Umayyad Caliphate, defeated **King Dahir of Sindh** (Battle of Rewar, detailed in the Persian text **Chachnama**). He introduced **Jizya** (poll tax on non-Muslims) in Sindh, though Arab rule stayed confined to Sindh and Multan.
2. **Mahmud of Ghazni (1000 – 1027 CE):** Seeking wealth to fund his Central Asian empire, this Turkish ruler raided India **17 times** — earning the title *But-Shikan* (idol breaker). His most notorious raid was on the wealthy **Somnath Temple in Gujarat (1025 CE)**. Yet his court also held brilliant scholars: **Al-Biruni** accompanied him to India, mastered Sanskrit, and wrote the remarkably objective **Kitab-ul-Hind (Tahqiq-i-Hind)**, while Persian poet **Firdausi** wrote the epic **Shahnamah** at Ghazni.
3. **Muhammad Ghori (Mu'izz ad-Din, 1175 – 1206 CE):** Unlike Mahmud who only wanted plunder, **Ghori aimed to establish permanent rule in India** — making him the **real founder of Turkish rule in India**. Initially defeated in Gujarat by **Bhima II / Queen Naiki Devi (1178)**, he shifted focus to Punjab and clashed with **Prithviraj Chauhan**:
   - **First Battle of Tarain (1191):** **Prithviraj Chauhan decisively defeated Ghori.**
   - **Second Battle of Tarain (1192):** Ghori returned with swift mounted archers and **defeated and executed Prithviraj** — a watershed battle that opened the heart of North India to Turkish rule.
   - **Battle of Chandawar (1194):** Ghori defeated **Jaichand of Kannauj**.
   - Meanwhile, Ghori's reckless general **Bakhtiyar Khilji** marched east into Bihar and Bengal and tragically **destroyed Nalanda and Vikramshila universities** (~1193–1200 CE). When Ghori was assassinated in 1206 without a son, his trusted Turkish slave-general **Qutb-ud-din Aibak** took charge of his Indian territories, launching the Delhi Sultanate.

#### 3. The Five Dynasties of the Delhi Sultanate (1206 – 1526 CE)

Remember the exact chronological order of the five dynasties with the simple memory key **S – K – T – S – L**: **Slave → Khilji → Tughlaq → Sayyid → Lodi**. The **Tughlaqs ruled the longest (94 years)** and the **Khiljis the shortest (30 years)**; the first four dynasties were Turkish, while the **Lodis were the first Afghan dynasty**!

**1. Slave / Mamluk Dynasty (गुलाम / ममलूक वंश, 1206 – 1290)**
- **Qutb-ud-din Aibak (1206–1210):** Ruled from **Lahore**; called **Lakh Baksh** (*giver of lakhs*) for his generosity. Built India's earliest surviving mosques — **Quwwat-ul-Islam** (Delhi) and **Adhai Din Ka Jhonpra** (Ajmer) — and laid the foundation of **Qutub Minar** in memory of Sufi saint **Khwaja Qutbuddin Bakhtiar Kaki**. Died accidentally in 1210 falling from a horse while playing **Chaugan (polo)**!
- **Shams-ud-din Iltutmish (1211–1236):** Aibak's son-in-law and the **real consolidator of the Delhi Sultanate**. Shifted the capital from Lahore to **Delhi**; saved India from Mongol conqueror **Genghis Khan (1221)** through shrewd diplomacy (refusing shelter to Khwarazm prince Jalaluddin Mangbarni); organized a loyal inner council of forty Turkish nobles called **Turkan-i-Chahalgani (The Forty)**; introduced the **Iqta system** (assigning land revenue territories to officers in place of cash salaries); standardized pure **silver Tanka** and **copper Jital** coins; and **completed the Qutub Minar**.
- **Razia Sultana (1236–1240):** Iltutmish's talented daughter — the **first and only female Muslim ruler of Delhi**. She discarded the veil, wore male royal attire, and led troops in person, which enraged the jealous *Chahalgani* nobles. After marrying rebel governor Altunia, she was killed near Kaithal (Haryana).
- **Ghiyas-ud-din Balban (1266–1287):** A ruthless former member of the Forty who **crushed the Chahalgani** to restore royal authority. He adopted the policy of **"Blood and Iron"** (*Lauh evam Rakt*) against bandits and rebels, claimed **Divine Kingship** (*Zil-i-Ilahi* — Shadow of God on Earth), created the dedicated military department **Diwan-i-Arz**, and introduced stern Persian court customs — **Sijda** (prostration) and **Paibos** (kissing the Sultan's feet) — along with the Persian New Year festival **Navroz**.

**2. Khilji Dynasty (खिलजी वंश, 1290 – 1320)**
- **Jalal-ud-din Khilji (1290–1296):** Elderly, gentle founder who was murdered by his fiercely ambitious nephew **Alauddin Khilji**.
- **Alauddin Khilji (1296–1316):** Arguably the Sultanate's sharpest military and economic strategist, calling himself *Sikandar-i-Sani* (Second Alexander) and separating politics from clerical interference. He crushed repeated Mongol invasions, conquered Gujarat, Ranthambore, **Chittor (1303 — immortalized in Malik Muhammad Jayasi's *Padmavat*)**, and Malwa, and sent his brilliant slave-general **Malik Kafur** (*Hazar Dinari*) to conquer the South — defeating the Yadavas (Devagiri), Kakatiyas (Warangal — obtaining the **Koh-i-Noor** diamond), Hoysalas (Dwarasamudra), and Pandyas (Madurai).
  - **Military & Revenue Reforms:** Maintained the **first permanent standing army paid in cash**; introduced **Dagh** (branding horses to stop fake substitution) and **Chehra / Huliya** (descriptive identity roll of soldiers). Measured land (*Biswa*), raised land revenue (**Kharaj**) to **50%**, abolished middlemen's privileges, levied house tax (**Ghari**) and grazing tax (**Charai**), and created **Diwan-i-Mustakhraj** to collect arrears.
  - **Market Control System:** To keep soldiers' salaries affordable, he strictly **fixed prices of every essential item** across three specialized Delhi markets (grain, cloth, horses/slaves) monitored by **Shahna-i-Mandi** (market superintendent) under **Diwan-i-Riyasat** — cheating merchants had an equal weight of flesh cut from their bodies!
  - **Culture & Monuments:** Built the graceful **Alai Darwaza** (true horseshoe arch & dome), **Siri Fort**, and **Hauz Khas**. His court glittered with the legendary poet-musician **Amir Khusrau** — hailed as **"Tuti-i-Hind" (Parrot of India)**, pioneer of Hindavi/Urdu poetry and **Qawwali**, and credited with popularizing the **sitar and tabla**.

**3. Tughlaq Dynasty (तुगलक वंश, 1320 – 1414)**
- **Ghiyas-ud-din Tughlaq (1320–1325):** Founder; built **Tughlaqabad Fort**; the **first Sultan to build irrigation canals** and streamline postal relays. Famous for his rift with Sufi saint Nizamuddin Auliya (who remarked *"Hunuz Dilli Dur Ast"* — Delhi is still far away — just before the Sultan died under a collapsing wooden pavilion!).
- **Muhammad bin Tughlaq (1325–1351):** A genius fluent in philosophy, astronomy, and calligraphy, yet notoriously called the *"Wisest Fool"* because his **five bold experiments** all misfired through poor execution:
  1. **Taxation in Ganga-Yamuna Doab:** Raised taxes just as a severe famine struck, triggering peasant rebellions.
  2. **Capital Transfer (1327):** Ordered Delhi's entire elite population to march 1,100 km south to **Devagiri (renamed Daulatabad)** to control the Deccan — then marched them back to Delhi when the northwest became vulnerable!
  3. **Token Currency (1329–30):** Issued bronze/copper coins at the exact face value of silver *Tankas* without anti-counterfeit controls — every household turned into a mint, forcing him to buy back fake coins with real silver!
  4. **Khurasan Expedition:** Raised a massive army of 3.7 lakh soldiers for a Central Asian campaign, then disbanded it, draining the treasury.
  5. **Qarachil Expedition:** Sent troops into harsh Himalayan terrain where cold and ambush wiped them out.
  - *Positive steps often tested:* He created a dedicated agriculture department (**Diwan-i-Kohi**) and offered low-interest farm loans (**Takkavi / Sondhar**). The famous Moroccan traveller **Ibn Battuta** stayed at his court, served as Qazi of Delhi, and wrote **Rihla** (*Kitab-ul-Rehla*). During MBT's chaotic last years, both **Vijayanagara (1336)** and **Bahmani (1347)** broke free!
- **Firoz Shah Tughlaq (1351–1388):** Adopted a lenient policy to soothe nobles and orthodox clerics — making *Iqtas* and army posts **hereditary** (which weakened the state long-term) and imposing **Jizya strictly even on Brahmins**. He abolished 24 non-Islamic taxes, keeping only four (*Kharaj, Zakat, Khams, Jizya*), plus a 10% irrigation cess (**Haqq-i-Sharb**). Yet he was an energetic builder: dug **five major irrigation canals** (Yamuna to Hisar, Sutlej to Ghaggar), founded **Jaunpur** (in memory of MBT / Jauna Khan), **Firozabad (Firoz Shah Kotla), Hisar, and Fatehabad**, established **Diwan-i-Khairat** (charity/marriage aid for poor girls), **Dar-ul-Shafa** (free hospital), **Diwan-i-Bandagan** (managing 1,80,000 slaves!), an employment bureau, and transported two Ashokan pillars to Delhi.
- In **1398**, Central Asian warlord **Timur (Tamerlane)** brutally sacked Delhi during weak ruler **Nasir-ud-din Mahmud's** reign, leaving the Tughlaqs crippled.

**4. Sayyid Dynasty (1414 – 1451) & 5. Lodi Dynasty (1451 – 1526)**
- **Sayyid Dynasty:** Founded by **Khizr Khan** (Timur's governor of Multan, who modestly took the title *Rayat-i-Ala* rather than Sultan), followed by Mubarak Shah, Muhammad Shah, and Alam Shah.
- **Lodi Dynasty (First Afghan Rulers):** Founded by **Bahlul Lodi** (1451–1489). His capable son **Sikandar Lodi (1489–1517)** **founded Agra in 1504** and made it his capital, introduced a uniform 32-digit land measuring yard called **Gazz-i-Sikandari**, and composed Persian poetry under the pen name **Gulrukhi**. The last Sultan, **Ibrahim Lodi (1517–1526)**, insulted proud Afghan nobles; Punjab governor Daulat Khan Lodi invited **Babur** from Kabul, who defeated and killed Ibrahim in the **First Battle of Panipat (21 April 1526)** — ending the Delhi Sultanate forever.

#### 4. Key Departments of Delhi Sultanate Administration

| Department | Function | Introduced / Notable Sultan |
|---|---|---|
| **Diwan-i-Wizarat** | Revenue & Finance (headed by **Wazir**) | Core central department |
| **Diwan-i-Arz** | Military recruitment & inspection (headed by **Ariz-i-Mamalik**) | **Balban** |
| **Diwan-i-Insha** | Royal correspondence & state records | Core central department |
| **Diwan-i-Risalat** | Religious affairs, charities & diplomacy | Core central department |
| **Diwan-i-Mustakhraj** | Recovery of unpaid revenue arrears | **Alauddin Khilji** |
| **Diwan-i-Kohi** | Agricultural improvement & farm loans | **Muhammad bin Tughlaq** |
| **Diwan-i-Khairat & Diwan-i-Bandagan** | Charity department & Slaves department | **Firoz Shah Tughlaq** |

**Common mistake to avoid:** Keep these three builders/founders crystal clear: **Qutb-ud-din Aibak** *started* Qutub Minar, **Iltutmish** *completed* it, and **Firoz Shah Tughlaq** *repaired* its upper storeys after lightning struck! Similarly, **Ghiyas-ud-din Tughlaq** was the *first* Sultan to dig irrigation canals, while **Firoz Shah Tughlaq** built the *largest canal network*. Finally, remember **Sikandar Lodi** (not Akbar or Shah Jahan!) founded the city of **Agra in 1504**.
""",
    },

    # =========================================================================
    # P01.H09: VIJAYANAGARA, BAHMANI, BHAKTI, SUFI AND SIKH TRADITIONS
    # =========================================================================
    "P01.H09": {
        "id": "P01.H09",
        "title": "Vijayanagara, Bahmani Kingdoms, Bhakti and Sufi Movements, and the Ten Sikh Gurus",
        "hindi": "विजयनगर, बहमनी राज्य, भक्ति एवं सूफी आंदोलन और सिख गुरु",
        "visual": False,
        "searchTerms": [
            "Vijayanagara Harihara Bukka Krishnadevaraya Hampi Ashtadiggajas Talikota 1565",
            "Bahmani five Deccan Sultanates Ahmadnagar Bijapur Golconda Bidar Berar",
            "Bhakti Alvars Nayanars Shankaracharya Ramanuja Basavanna Kabir Mirabai Tulsidas Surdas",
            "Sufi Chishti Ajmer Nizamuddin Suhrawardi Naqshbandi silsilas",
            "ten Sikh Gurus Nanak Angad Amar Das Ram Das Arjan Hargobind Tegh Bahadur Gobind Singh",
            "विजयनगर साम्राज्य भक्ति आंदोलन सूफी संप्रदाय दस सिख गुरु",
        ],
        "markdown": r"""
Fourteenth-century South India saw two powerful states grow out of the weakening Delhi Sultanate: **Vijayanagara in 1336** and the **Bahmani kingdom in 1347**. Alongside these kingdoms, popular religious teachers used regional languages, music, personal devotion, and direct moral instruction to reach people beyond learned court circles. Their teachings survive in temple traditions, Sufi khanqahs, the Guru Granth Sahib, and the everyday literature of India.

#### 1. Vijayanagara Empire: Rise, Rulers and Society

Tradition credits the Sangama brothers **Harihara and Bukka**, guided by the teacher **Vidyaranya**, with founding Vijayanagara around **1336**. Its capital, also called Vijayanagara, stood at **Hampi on the Tungabhadra river** in present Karnataka. Rocky hills, river water, fertile tracts, and control of western and eastern ports gave the state military and commercial strength. Its principal dynasties were **Sangama, Saluva, Tuluva, and Aravidu**.

- **Harihara I and Bukka I:** Consolidated the new kingdom, resisted Delhi's authority, and expanded across the Raichur Doab and neighbouring regions. **Bukka I** strengthened administration and diplomacy.
- **Deva Raya II:** An important Sangama ruler who improved the army and received foreign visitors. The Italian **Nicolo Conti** visited around 1420, and the Persian envoy **Abdur Razzaq** visited in 1443.
- **Krishnadevaraya (1509–1529), Tuluva dynasty:** The empire's most celebrated ruler. He defeated the Gajapatis, Ummattur chiefs, and other rivals, recovered Raichur, and built the **Hazara Rama temple** and the **Vitthala temple complex**. He composed the Telugu work **Amuktamalyada**, which discusses kingship and devotion. His court's eight eminent Telugu poets were called the **Ashtadiggajas**; they included **Allasani Peddana**, called *Andhra Kavita Pitamaha*, and **Tenali Ramakrishna**.
- **Administration and economy:** The king stood at the centre, supported by ministers, provincial governors, and local institutions. **Nayakas** held military and revenue assignments, while village assemblies and temple authorities handled many local matters. Land revenue supported armies, irrigation, roads, and temples. Hampi contained royal enclosures, markets, aqueducts, tanks, and monumental temples. Diamonds, textiles, spices, horses, and other goods moved through busy ports such as **Bhatkal and Goa-area harbours**.
- **Foreign travellers:** **Ibn Battuta** visited in 1333 before the empire was firmly founded, **Conti** and **Abdur Razzaq** described its fortifications and wealth, and the Portuguese **Domingo Paes** and **Fernao Nuniz** recorded Krishnadevaraya's court, markets, cavalry, and city life. Their accounts are valuable but should be read alongside inscriptions and archaeology.

Rivalry over the fertile **Raichur Doab** repeatedly brought Vijayanagara and the Deccan Sultans into conflict. In **1565**, the combined armies of **Bijapur, Golconda, Ahmadnagar, and Bidar** defeated Vijayanagara in the **Battle of Talikota**, also called the Battle of Rakshasa-Tangadi. **Rama Raya**, the empire's effective ruler, was killed and Hampi was devastated. The **Aravidu dynasty** continued from other centres, including Penukonda and Chandragiri, so Talikota did not instantly end the dynasty, but it destroyed imperial power at Hampi. Hampi is now a UNESCO World Heritage Site.

#### 2. Bahmani Kingdom and the Five Deccan Sultanates

**Alauddin Hasan Bahman Shah** founded the **Bahmani kingdom in 1347**, with **Gulbarga** as its first capital; later the capital shifted to **Bidar**. The kingdom stretched across much of the northern Deccan and competed with Vijayanagara for land, ports, taxes, and prestige. **Mahmud Gawan**, a Persian merchant who became a leading minister, improved administration and founded the famous **madrasa at Bidar**. Rivalries between **Deccani** and **Afaqi or foreign-born** nobles weakened the state.

By the early sixteenth century, five successor Sultanates emerged:

| Sultanate | Founding line | Important centre or feature |
|---|---|---|
| **Ahmadnagar** | Nizam Shahi | Malik Ahmad founded it; Chand Bibi later defended it against Mughal expansion |
| **Bijapur** | Adil Shahi | Ibrahim Adil Shah II patronised learning and music; Gol Gumbaz is associated with Muhammad Adil Shah |
| **Golconda** | Qutb Shahi | Hyderabad and Charminar developed under this dynasty; diamond trade was important |
| **Bidar** | Barid Shahi | Grew around the former Bahmani capital |
| **Berar** | Imad Shahi | Northernmost successor state, centred at Ellichpur |

Bijapur and Golconda eventually joined the Mughals, while Ahmadnagar was annexed during **Akbar's reign**. These states contributed decisively to Deccani language, painting, music, architecture, and regional politics.

#### 3. Bhakti Movement: Devotion in Many Languages

Bhakti means loving devotion to a chosen deity. South India's **Alvars**, devotees of Vishnu, and **Nayanars**, devotees of Shiva, composed Tamil hymns between approximately the sixth and ninth centuries. Their collections are associated respectively with the **Divya Prabandham** and **Tevaram/Tirumurai traditions**. Bhakti was not one centrally organised movement: teachers differed over God, caste, ritual, and the path to liberation, yet many made devotion accessible through song and vernacular speech.

- **Shankaracharya (traditionally eighth century):** Taught **Advaita**, non-dualism, and established mathas in different regions. His philosophical work greatly shaped Vedanta, though it is distinct from later emotional bhakti.
- **Ramanuja (eleventh–twelfth century):** Taught **Vishishtadvaita**, qualified non-dualism, and emphasised devotion to Vishnu. **Basavanna (twelfth century)** led the Virashaiva or **Lingayat** movement in Karnataka and used Kannada **vachanas** to stress devotion, work, and social dignity.
- **Kabir:** A fifteenth-century poet associated with Varanasi who rejected empty ritual, caste pride, and religious division. His verses use direct everyday language and appear in collections including the **Bijak** and the **Guru Granth Sahib**.
- **Guru Nanak:** Taught one God, honest work, sharing with others, remembrance of the divine Name, and equality. He founded the Sikh tradition examined below.
- **Mirabai:** A Rajput princess devoted to Krishna whose songs remain famous in Rajasthani and wider North Indian traditions. **Tulsidas** wrote the **Ramcharitmanas** in Awadhi, retelling Rama's story for ordinary people. **Surdas**, associated with the Pushtimarga tradition, composed devotional lyrics on Krishna, especially in the **Sursagar**.
- **Chaitanya Mahaprabhu:** Spread ecstatic Krishna devotion through **kirtan** in Bengal; the Gaudiya Vaishnava tradition developed around his teaching. **Sankardev** established Assamese Vaishnavism through **sattras**, **namghars**, plays, and congregational song. In Maharashtra, the Varkari line associated with Jnaneshwar, Namdev, Eknath, and **Tukaram** used Marathi **abhangas** to praise Vithoba; Tukaram's verses also question pride and hypocrisy.

#### 4. Sufi Orders and Their Social Reach

Sufis sought direct experience of God through discipline, love, remembrance, and guidance from a **pir or sheikh**. Disciples gathered in **khanqahs**, and teachers belonged to chains called **silsilas**. Music and sama were accepted by some orders but resisted by others.

- **Chishti:** Introduced in India by **Khwaja Moinuddin Chishti**, whose dargah is at **Ajmer**. **Baba Farid** at Pakpattan, **Nizamuddin Auliya** in Delhi, and Nizamuddin's disciple **Nasiruddin Chirag-i-Delhi** continued the tradition. Chishtis generally favoured simplicity, service, and sama. Nizamuddin discouraged close involvement with rulers.
- **Suhrawardi:** Particularly strong in Sindh and Multan; **Bahauddin Zakariya** of Multan was an important saint. Compared with Chishtis, members often accepted state service or grants more readily.
- **Naqshbandi:** Entered the Mughal court through **Khwaja Baqi Billah** and became influential under **Shah Ahmad Sirhindi**. It emphasised strict observance and generally opposed practices it considered innovations.

#### 5. The Ten Sikh Gurus: A Continuous Line of Guidance

| Guru | Main contribution to remember |
|---|---|
| **1. Guru Nanak (1469–1539)** | Founded Sikh teaching; emphasised one God, equality, honest labour, sharing, and *naam simran* |
| **2. Guru Angad (1504–1552)** | Standardised and promoted the **Gurmukhi script**, extended langar, and encouraged physical training |
| **3. Guru Amar Das (1479–1574)** | Organised the community into **manjis**, strengthened langar, and opposed social practices including sati |
| **4. Guru Ram Das (1534–1581)** | Founded **Ramdaspur**, which became **Amritsar**, and began work linked with the sacred pool |
| **5. Guru Arjan (1563–1606)** | Built the **Harmandir Sahib**, compiled the **Adi Granth in 1604**, and was executed under Jahangir |
| **6. Guru Hargobind (1595–1644)** | Introduced **miri-piri**, temporal and spiritual authority, built **Akal Takht**, and organised armed defence |
| **7. Guru Har Rai (1630–1661)** | Maintained the community, expanded missionary work, and was known for compassion and herbal healing |
| **8. Guru Har Krishan (1656–1664)** | Became Guru as a child and served people during a smallpox outbreak in Delhi |
| **9. Guru Tegh Bahadur (1621–1675)** | Defended freedom of conscience and was executed under Aurangzeb in 1675 |
| **10. Guru Gobind Singh (1666–1708)** | Founded the **Khalsa in 1699**, introduced the **Five Ks**, completed the Guru line in human form, and vested authority in the **Guru Granth Sahib** and the community |

The **Five Ks** are **kesh, kangha, kara, kachera, and kirpan**. Guru Gobind Singh also fought defensive battles and sent **Banda Singh Bahadur** to challenge Mughal authority in Punjab.

**Common mistake to avoid:** Talikota severely damaged Vijayanagara but did not finish every later ruler immediately. Also separate **Guru Arjan**, who compiled the Adi Granth, from **Guru Gobind Singh**, who founded the Khalsa and made the scripture the eternal Guru.
""",
    },

    # =========================================================================
    # P01.H10: THE MUGHAL EMPIRE
    # =========================================================================
    "P01.H10": {
        "id": "P01.H10",
        "title": "The Mughal Empire — Rulers, Administration, Economy and Culture",
        "hindi": "मुगल साम्राज्य — शासक, प्रशासन, अर्थव्यवस्था और संस्कृति",
        "visual": False,
        "searchTerms": [
            "Babur Panipat Khanwa Chanderi Ghaghra Humayun Sher Shah Suri",
            "Akbar Bairam Khan Second Panipat mansabdari Zabti Dahsala Todar Mal Sulh-i-Kul",
            "Din-i-Ilahi Navaratnas Fatehpur Sikri Jahangir Nur Jahan Thomas Roe",
            "Shah Jahan Taj Mahal Aurangzeb Deccan Mughal administration jagirdari economy",
            "मुगल साम्राज्य अकबर मनसबदारी शेर शाह सूरी",
        ],
        "markdown": r"""
The **Mughal Empire (1526–1857 in formal terms)** began as a Central Asian conquest state and became a vast Indian polity with Persianate administration, multilingual culture, and deep links to local society. Its greatest territorial and institutional expansion occurred from Akbar to Aurangzeb, but its day-to-day government always depended on military nobles, revenue officials, zamindars, merchants, bankers, and local communities.

#### 1. Babur and Humayun: Foundation and Interruption

**Zahir-ud-din Muhammad Babur**, a Timurid descended through his father and connected to Chinggis Khan through his mother, ruled Kabul before turning towards India. His memoir, **Baburnama**, combines political history with unusually direct observations on nature and people. His four decisive battles are:

1. **First Battle of Panipat (21 April 1526):** Defeated and killed **Ibrahim Lodi**. Field artillery, mobile cavalry, and the *tulughma* flanking tactic helped Babur overcome a larger army.
2. **Battle of Khanwa (1527):** Defeated **Rana Sanga of Mewar** and his allies, weakening the main Rajput challenge near Agra.
3. **Battle of Chanderi (1528):** Defeated **Medini Rai**, completing the campaign against this Rajput-Afghan alliance.
4. **Battle of Ghaghra (1529):** Defeated the eastern Afghan confederacy and Sultan Muhammad Lodi, securing the eastern approach.

Babur died in 1530. His son **Humayun (1530–1540; 1555–1556)** faced hostile brothers, Afghan opposition, and poor coordination. **Sher Khan**, later **Sher Shah Suri**, defeated him at **Chausa in 1539** and **Kannauj in 1540**, forcing him out of India. Humayun lived at the Safavid court before recovering Kabul and finally regaining Delhi in 1555. He died in January 1556 after falling down the stairs of his library, **Sher Mandal**, leaving the young Akbar a still-fragile inheritance.

#### 2. Sher Shah Suri and the Sur Administration (1540–1545)

Born Farid, Sher Shah built a remarkably effective state during his short reign. His reforms linked military roads, local revenue records, money, and justice.

- **Roads and communication:** Restored and extended the **Grand Trunk route** from Sonargaon in Bengal towards the Indus region, planted trees, dug wells, and built **sarais**. These offered travellers food and lodging and also separated accommodation for different communities. Horses at stages supported an efficient **dak chowki** postal and intelligence system.
- **Revenue:** Used careful measurement and crop assessment, fixed the state's demand, and protected cultivators from excessive collections in principle. A **patta** stated the peasant's liability, while a **qabuliyat** recorded acceptance of the assessment. Officials were instructed to collect directly and check local corruption.
- **Currency:** Issued the standard silver **rupiya**, a direct ancestor of the modern rupee, with copper coinage for smaller payments.
- **Government:** Kept central oversight of provincial officials, maintained a strong army, and emphasised accessible justice.

Sher Shah died in 1545 from an explosion during the siege of **Kalinjar**. His son **Islam Shah** continued much of the system, but succession struggles allowed Humayun to return.

#### 3. Akbar: Military Expansion and Political Settlement

**Akbar (1556–1605)** began under the regency of **Bairam Khan**. At the **Second Battle of Panipat (5 November 1556)**, Mughal forces defeated **Hemu**, who had taken Delhi and assumed the title Vikramaditya. Akbar later ended Bairam Khan's regency and gradually asserted personal authority.

Akbar conquered Gujarat, Bengal, Kashmir, parts of Rajasthan, and the Deccan, but durable rule required alliances as much as battles. His **Rajput policy** combined submissions, high offices, and matrimonial alliances with resistance where necessary. **Raja Bhagwan Das** and **Man Singh of Amber** became leading commanders. Chittor fell after the siege of 1567–68, but **Maharana Pratap of Mewar** continued resistance and fought at **Haldighati in 1576**.

- **Mansabdari:** Officers received a numerical rank. **Zat** indicated personal position and pay; **sawar** indicated the cavalry obligation. A mansab was an office, not simply a piece of land. Many officers received **jagirs**, temporary revenue assignments, while others were paid from the treasury.
- **Zabti and Dahsala:** Under **Raja Todar Mal**, surveyed land and assessed productive regions systematically. In the Dahsala arrangement used in selected areas, average produce and prices over ten years helped set revenue. Crop rates and measurement sought predictability, though actual burdens varied by region and official practice.
- **Provincial government:** The empire was divided into **subas**, each under a **subadar**, with a **diwan** handling revenue and other officials administering justice and military intelligence. Districts were **sarkars**, and fiscal subdivisions were **parganas**.
- **Religious and political ideas:** Akbar held discussions at the **Ibadat Khana in Fatehpur Sikri**. His principle of **Sulh-i-Kul**, peace with all, sought imperial loyalty across religious differences. The **Din-i-Ilahi or Tauhid-i-Ilahi (1582)** was a limited ethical discipleship circle, not a mass conversion campaign. The **mahzar of 1579**, signed by leading ulama, recognised the ruler's interpretive authority in certain religious disputes.

Akbar's court included the traditional **Navaratnas**, among them **Abul Fazl**, author of *Akbarnama* and *Ain-i-Akbari*; **Faizi**, poet; **Tansen**, musician; **Birbal**, courtier; **Todar Mal**, finance administrator; and **Man Singh**, general. Lists vary in retellings, so focus on the people and their work rather than treating every name as a fixed constitutional office. **Fatehpur Sikri**, with the Buland Darwaza, Jama Masjid, Salim Chishti's tomb, and palace complexes, blended Timurid, Gujarati, Rajasthani, and other Indian forms. Akbar's own tomb stands at **Sikandra**.

#### 4. Jahangir and Shah Jahan: Court Culture at Its Height

**Jahangir (1605–1627)** continued expansion and administrative practice. He married **Nur Jahan**, who exercised exceptional political influence alongside her father **Itimad-ud-Daulah** and brother **Asaf Khan**. Jahangir's memoir **Tuzuk-i-Jahangiri** records events and natural observations. Prince Khurram's rebellion and the later role of **Mahabat Khan** reveal court strains. The English envoy **Sir Thomas Roe**, representing King James I, stayed at the Mughal court from 1615 and obtained trading permissions; these were not a charter to conquer India.

Mughal painting became especially refined under Jahangir. Portraiture, birds, animals, flowers, fine margins, and allegorical royal scenes flourished. Artists such as **Ustad Mansur**, **Abul Hasan**, and **Manohar** produced carefully observed images. Jahangir also ordered the execution of **Guru Arjan in 1606**, an event that deeply affected the Sikh community.

**Shah Jahan (1628–1658)** presided over immense architectural projects. The **Taj Mahal at Agra**, built in memory of **Mumtaz Mahal**, combines a central dome, minarets, gardens, inlay, and calligraphy; **Ustad Ahmad Lahauri** is often associated with its design. Other works include the **Red Fort and Jama Masjid in Delhi**, the planned city **Shahjahanabad**, and additions at Agra Fort and Lahore. The Peacock Throne symbolised court magnificence. His final years were marked by costly Central Asian and Deccan campaigns and a war of succession among his sons. **Aurangzeb** defeated Dara Shikoh, imprisoned his father, and took the throne.

#### 5. Aurangzeb: Expansion, Deccan Policy and Strain

**Aurangzeb (1658–1707)** was an able, austere, and hard-working ruler whose long reign brought the empire to its greatest territorial extent. He enforced measures favoured by orthodox jurists, appointed *muhtasibs*, and **reimposed jizya in 1679**. His relations with different communities were complex: temples were supported in some contexts and destroyed in others, often amid political conflict; simple claims that every act had one religious motive hide this variation.

The central problem was the **Deccan**. Aurangzeb annexed **Bijapur in 1686** and **Golconda in 1687**, but prolonged warfare against the Marathas consumed soldiers, jagirs, money, and attention. He executed **Sambhaji in 1689**, yet resistance continued under **Rajaram and Tarabai**. Long absences from the north strained provincial control. Conflicts with Rajputs, Sikhs, Jats, Satnamis, and others further exposed the difficulty of imposing uniform authority. After his death in 1707, succession conflicts, fiscal pressure, jagir shortages, regional autonomy, and invasions accelerated fragmentation.

#### 6. Economy, Society and Cultural Legacy

Mughal agriculture produced food grains, cotton, indigo, sugarcane, tobacco, and other commercial crops. Peasants paid revenue through layered rights involving the state, zamindars, and local collectivities; they were not a single undifferentiated class. Land revenue was the state's largest ordinary income. Silver arriving through overseas trade supported monetisation. Textiles from Bengal, Gujarat, and the Coromandel coast, along with indigo, saltpetre, and spices, entered Asian and European markets. **Sarais, ports, hundis, banking houses, and merchant communities** linked villages to distant trade.

The empire also left a shared vocabulary and institutional inheritance: district revenue records, surveying, official histories, miniatures, Hindustani music, Persian prose, Urdu's growth through many social settings, gardens, forts, mosques, and tombs. Its success rested on accommodation as well as coercion; its decline similarly had several connected fiscal, military, political, and regional causes.

**Common mistake to avoid:** **Sher Shah**, not Akbar, standardised the silver rupiya and issued patta and qabuliyat. **First Panipat (1526)** brought Babur against Ibrahim Lodi, while **Second Panipat (1556)** brought Akbar's forces under Bairam Khan against Hemu.
""",
    },

    # =========================================================================
    # P01.H11: MARATHAS AND EIGHTEENTH-CENTURY REGIONAL KINGDOMS
    # =========================================================================
    "P01.H11": {
        "id": "P01.H11",
        "title": "The Maratha Empire and 18th-Century Regional Kingdoms",
        "hindi": "मराठा साम्राज्य और अठारहवीं सदी के क्षेत्रीय राज्य",
        "visual": False,
        "searchTerms": [
            "Shivaji Raigad 1674 Ashtapradhan Chauth Sardeshmukhi guerrilla forts navy",
            "Sambhaji Rajaram Tarabai Shahu Balaji Vishwanath Baji Rao Balaji Baji Rao",
            "Third Panipat 1761 Anglo Maratha Wars Nadir Shah 1739 later Mughals",
            "Bengal Awadh Hyderabad Mysore Hyder Ali Tipu Sultan Ranjit Singh",
            "मराठा साम्राज्य शिवाजी पेशवा रणजीत सिंह",
        ],
        "markdown": r"""
The eighteenth century did not bring political life to a halt after Mughal decline. Marathas, successor-state governors, Sikh misls, merchant bankers, Rajputs, Jats, Afghan groups, and European companies all competed and negotiated. The **Marathas** created the widest Indian military-fiscal network of the century, while regional states developed their own armies, tax systems, courts, and diplomatic strategies.

#### 1. Chhatrapati Shivaji Maharaj and the Maratha State

**Shivaji (1630–1680)** grew up around Pune in the service world of the Bijapur Sultanate. From **Torna**, captured in 1646, he took or built hill forts and brought local **deshmukhs**, soldiers, and officials into his service. The killing of **Afzal Khan in 1659** and the escape from **Agra in 1666** became famous moments in his struggle with Bijapur and the Mughals. In **1674**, he was formally crowned **Chhatrapati at Raigad**, asserting independent sovereignty.

His military strength rested on mountainous geography, mobile cavalry, intelligence, surprise, and carefully selected engagements. The description **guerrilla warfare** captures swift raids, cutting supply lines, avoiding disadvantageous set battles, and using forts as secure bases; it does not mean an absence of organisation. Shivaji's forces also campaigned far into southern India, including the **Carnatic expedition of 1677**.

- **Ashtapradhan:** A council of eight leading ministers assisted the king. The **Peshwa** was the senior minister; **Amatya** handled finance; **Mantri or Waqia-navis** dealt with intelligence and court records; **Sachiv** managed correspondence; **Senapati** commanded forces; **Sumant** handled foreign affairs; **Nyayadhish** administered justice; and **Panditrao** supervised religious and charitable matters. Officers were generally paid salaries rather than left to form independent hereditary principalities.
- **Chauth and Sardeshmukhi:** **Chauth** was one-fourth of standard land revenue claimed from territory as protection against Maratha raids and as recognition of Maratha power. **Sardeshmukhi** was an additional levy of one-tenth, traditionally linked to Shivaji's claimed hereditary headship of the Deccan. These were revenue demands, not two names for the same tax.
- **Forts and navy:** Forts such as **Raigad, Rajgad, Pratapgad, Purandar, and Sindhudurg** served as administrative and defensive centres. Each had stores and responsible officers. Shivaji's fleet and coastal forts protected trade, checked Siddi and European power, and earned him recognition as an important builder of an Indian navy.

Shivaji had both Hindu and Muslim officials and soldiers, and protected places of worship; his state-building cannot be reduced to a modern religious category alone. He died in 1680 at Raigad.

#### 2. Succession Struggles and Recovery

**Sambhaji (r. 1681–1689)** faced Mughal invasion and internal rivalry. Aurangzeb captured and executed him in 1689. His brother **Rajaram (r. 1689–1700)** moved to **Jinji or Gingee**, where Maratha resistance continued during a long Mughal siege. After Rajaram's death, his widow **Tarabai** acted for her young son Shivaji II and directed determined resistance. Aurangzeb could capture forts but could not permanently extinguish the Maratha leadership.

**Shahu**, Sambhaji's son, returned from Mughal custody in 1707 and established himself at Satara after a succession struggle with Tarabai. In 1713 he appointed **Balaji Vishwanath as Peshwa**. Balaji negotiated recognition of Maratha revenue claims in the Deccan, brought rivals into a working coalition, and made the Peshwa's office central. Effective executive power increasingly passed from the Chhatrapati to the **hereditary Bhat Peshwa family at Pune**.

#### 3. The Peshwas: Expansion and Panipat

**Baji Rao I (Peshwa 1720–1740)** was an outstanding cavalry commander. He advocated expansion northwards, defeated Nizam-ul-Mulk at **Palkhed in 1728**, and intervened in Malwa and Bundelkhand. Maratha leaders established houses at **Indore under the Holkars**, **Gwalior under the Scindias**, **Nagpur under the Bhonsles**, and **Baroda under the Gaekwads**, while the Peshwa ruled from Pune.

**Balaji Baji Rao, or Nanasaheb (1740–1761)**, expanded and regularised administration at home and sent forces across India. Maratha influence reached Delhi and Punjab, but wide expansion also created overextended supply lines and fragile alliances. In **1761**, **Sadashivrao Bhau** led the Maratha army at the **Third Battle of Panipat (14 January)** against **Ahmad Shah Durrani (Abdali)**. The Marathas suffered enormous losses; Balaji Baji Rao died soon afterwards.

Panipat did not destroy the Maratha polity permanently. **Madhav Rao I** restored much authority, defeated Hyder Ali at points, and reasserted influence in the north before his death in 1772. Later rivalry among Maratha chiefs and British intervention weakened collective action.

The **three Anglo-Maratha Wars** were **1775–1782**, **1803–1805**, and **1817–1818**. The first ended with the **Treaty of Salbai**, the second brought major subsidiary arrangements after victories over Scindia and Bhonsle, and the third ended effective Peshwa power. **Baji Rao II** was pensioned at Bithoor, while the British installed a descendant of Shahu at Satara. Different Maratha houses retained separate states under British paramountcy.

#### 4. Later Mughals and Nadir Shah

After Aurangzeb, **Bahadur Shah I (1707–1712)** attempted conciliation with Rajputs and Marathas. Later emperors struggled with powerful nobles, fiscal decline, and short reigns. **Jahandar Shah, Farrukhsiyar, Muhammad Shah, Ahmad Shah Bahadur, Alamgir II, Shah Alam II, Akbar II, and Bahadur Shah II** occupy the later sequence, though effective power often rested elsewhere.

During **Muhammad Shah's** reign, Persian ruler **Nadir Shah invaded in 1739**, defeated the Mughals at **Karnal**, and sacked Delhi. He carried away immense treasure, including the **Peacock Throne** and the **Koh-i-Noor**. The invasion exposed military weakness and accelerated loss of imperial prestige. Afghan invasions under Ahmad Shah Durrani and growing regional autonomy followed.

#### 5. Bengal, Awadh and Hyderabad: Successor States

- **Bengal:** **Murshid Quli Khan** shifted the capital to **Murshidabad** and improved revenue collection. **Alivardi Khan** faced Maratha raids. His grandson **Siraj-ud-Daulah** succeeded him in 1756 and soon clashed with the English East India Company, leading to Plassey in 1757. Nominally subordinate nawabs governed after the battle while Company influence grew.
- **Awadh:** Founded as an autonomous state by **Saadat Khan, Burhan-ul-Mulk**, and consolidated by **Safdar Jang** and **Shuja-ud-Daulah**. Its capital moved from Faizabad to **Lucknow** under **Asaf-ud-Daulah**. Shuja joined Mir Qasim and Shah Alam II against the British at Buxar in 1764. Awadh later became a subsidiary ally and was annexed in 1856.
- **Hyderabad:** **Nizam-ul-Mulk Asaf Jah I** founded the Asaf Jahi state in 1724, though his career was tied to Mughal court politics. The Nizams ruled a large Deccan territory, contended with Marathas and Mysore, and entered subsidiary alliance with the British in 1798.

#### 6. Mysore and Punjab

**Hyder Ali**, a soldier who rose to control **Mysore**, modernised forces with French assistance and fought the British in the first two Anglo-Mysore wars. His son **Tipu Sultan** resisted expansion, sought overseas alliances, introduced administrative and commercial initiatives, and developed a modern army including iron-cased rockets. The British, Marathas, and Hyderabad fought him in the Third Anglo-Mysore War, which ended with the **Treaty of Seringapatam in 1792** and territorial losses. Tipu died defending **Seringapatam in the Fourth Anglo-Mysore War in 1799**. He had refused to surrender his independence and accept the Company's subsidiary system.

In northwest India, **Maharaja Ranjit Singh** united Sikh misls, captured **Lahore in 1799**, and was proclaimed Maharaja in 1801. He built a diverse administration and a modern army trained partly by European officers, employed officials from different communities, and extended power over Punjab and towards Multan, Kashmir, and Peshawar. The **Treaty of Amritsar (1809)** with the British fixed the Sutlej as a broad boundary of expansion. His death in 1839 was followed by court quarrels, two Anglo-Sikh wars, and British annexation of Punjab in 1849.

**Common mistake to avoid:** The **Third Battle of Panipat** was fought between the Marathas and Ahmad Shah Durrani, not between the Mughals and the British. Likewise, **Raigad 1674** recalls Shivaji's coronation, while **Satara and Pune** became central under Shahu and the Peshwas respectively.
""",
    },

    # =========================================================================
    # P01.H12: EUROPEANS, BRITISH EXPANSION AND ECONOMIC POLICIES
    # =========================================================================
    "P01.H12": {
        "id": "P01.H12",
        "title": "Advent of Europeans, British Expansion and Economic Policies (1498–1856)",
        "hindi": "यूरोपीयों का आगमन, ब्रिटिश विस्तार और आर्थिक नीतियाँ (1498–1856)",
        "visual": False,
        "searchTerms": [
            "Vasco da Gama 1498 Portuguese Dutch English East India Company 1600 French",
            "Carnatic Wars Wandiwash 1760 Plassey 1757 Buxar 1764 Allahabad 1765 Dual Government",
            "Subsidiary Alliance Wellesley Doctrine of Lapse Dalhousie",
            "Permanent Settlement Ryotwari Mahalwari Drain of Wealth Dadabhai Naoroji",
            "Warren Hastings Cornwallis Wellesley William Bentinck Dalhousie land revenue",
            "ब्रिटिश विस्तार स्थायी बंदोबस्त रैयतवाड़ी महалवाड़ी सहायक संधि",
        ],
        "markdown": r"""
European companies first came for Asian trade, especially spices and textiles. Fortified ports, naval power, bullion, credit, and alliances with Indian merchants made commerce profitable. During the eighteenth century the **English East India Company** used victory in local wars, control of revenue, and agreements with Indian rulers to turn a trading body into a territorial power. British rule then rested as much on Indian soldiers, taxes, credit, and collaborators as on officials sent from Britain.

#### 1. Portuguese, Dutch, English and French Settlements

**Vasco da Gama**, guided across the Indian Ocean by an experienced pilot commonly identified in Indian accounts as **Ibn Majid**, reached **Kappad near Calicut on 20 May 1498**. The ruler of Calicut was the **Zamorin**. Direct sea contact allowed the Portuguese to bypass some older trading intermediaries.

- **Portuguese:** Established a factory at **Cochin in 1503** and developed bases at Goa, Daman, Diu, Salsette, Bassein, and Hooghly. **Afonso de Albuquerque** captured **Goa in 1510**; it became the centre of Portuguese India. Their **cartaz** system forced Asian ships to buy passes or risk seizure. Portuguese strength declined because of limited resources, religious conflict, local resistance, and Dutch and English competition, though Goa remained Portuguese until 1961.
- **Dutch:** Formed in 1602, the Dutch East India Company opened its first Indian factory at **Masulipatnam in 1605**, followed by Pulicat, Surat, Cochin, Chinsura, and other centres. It exported textiles and spices but increasingly focused on Indonesia. **Travancore defeated the Dutch at Colachel in 1741**, while Dutch political influence in India declined gradually.
- **English:** The **English East India Company received its royal charter from Elizabeth I on 31 December 1600**. Captain Hawkins reached Jahangir's court in 1608, and the Company established a factory at **Surat in 1613** after naval success against the Portuguese at Swally. **Sir Thomas Roe's embassy of 1615–1618** secured further farmans. Madras developed around **Fort St George (1639)**, Bombay came under Company control in **1668**, and **Fort William** grew at Calcutta after Job Charnock obtained the relevant villages in the 1690s.
- **French:** The French Company was formed in **1664** under Colbert and opened its first Indian factory at **Surat in 1668**. **Pondicherry**, founded by Francois Martin in 1674, became its main base. **Chandernagore, Mahe, Karaikal, and Yanaon** were other centres.

#### 2. The Carnatic Wars and French Defeat

Conflict in Europe spilled into South India, where both companies allied with rival Indian claimants. In the **First Carnatic War (1746–1748)**, the French captured Madras; the **Treaty of Aix-la-Chapelle** returned it. The **Second Carnatic War (1749–1754)** centred on succession in Hyderabad and the Carnatic. **Robert Clive's defence associated with Arcot in 1751** raised English prestige against French-supported forces. The **Third Carnatic War (1758–1763)** proved decisive: **Count de Lally** faced **Sir Eyre Coote**, who defeated the French at **Wandiwash on 22 January 1760**. The **Peace of Paris (1763)** restored some French settlements but sharply curtailed their military-political power. Henceforth the main European challenger in India was effectively defeated.

#### 3. Plassey, Buxar and Diwani

The young Nawab **Siraj-ud-Daulah** opposed unauthorised English fortifications and political interference in Bengal. He captured Calcutta in 1756. Robert Clive retook it and conspired with **Mir Jafar**, a commander in the Nawab's army, and influential brokers including the **Jagat Seths** and **Omi Chand**. At **Plassey on 23 June 1757**, only part of the Nawab's army fought; Mir Jafar's large contingent held back. The Company won, Siraj was killed, and Mir Jafar became a dependent Nawab.

Continuous demands for money led **Mir Qasim**, who succeeded Mir Jafar, to reform his administration and move his capital from Murshidabad to **Monghyr**. Disputes over internal customs duties ended in war. At **Buxar on 22 October 1764**, **Major Hector Munro** defeated the combined forces of **Mir Qasim, Shuja-ud-Daulah of Awadh, and Mughal emperor Shah Alam II**. Unlike Plassey, Buxar was a hard-fought military encounter and gave the victory wider strategic significance.

By the **Treaty of Allahabad (1765)**, Robert Clive obtained the **Diwani of Bengal, Bihar and Orissa** from Shah Alam II for the Company. Diwani meant the right to collect revenue, not simply the title to every field. The Company agreed to payments to the emperor and Nawab. **Dual Government in Bengal (1765–1772)** separated revenue authority from much judicial and administrative responsibility: the Company drew financial benefit while Indian deputies retained many burdens. This arrangement contributed to administrative confusion and misery, including during the Bengal famine of 1770. Warren Hastings ended dual government in 1772 and took revenue administration under direct Company control.

#### 4. Subsidiary Alliance and Doctrine of Lapse

Under **Lord Wellesley (1798–1805)**, the **Subsidiary Alliance** became a major instrument of expansion. An Indian ruler accepted a British subsidiary force, paid for its support or ceded territory, excluded other Europeans, and usually agreed to consult the Company in external affairs. A British Resident watched the court. The alliance promised protection but made the ruler financially and politically dependent. **Hyderabad accepted it in 1798**, Mysore after Tipu's defeat in 1799, Awadh in 1801, and the Peshwa through the **Treaty of Bassein in 1802**.

**Lord Dalhousie (1848–1856)** applied the **Doctrine of Lapse**, under which an adopted son could inherit a dependent ruler's private estate but the British could refuse recognition of succession to the state, causing annexation. Important annexations included **Satara (1848), Sambalpur (1850), Udaipur (1852), Jhansi (1853), and Nagpur (1854)**. The doctrine was not used for every Indian kingdom, and **Awadh was annexed in 1856 on the stated ground of misgovernment**, not lapse.

#### 5. Land-Revenue Settlements

| System | Where and when | Who paid whom | Main effect |
|---|---|---|---|
| **Permanent Settlement** | Bengal, Bihar and Orissa, **Cornwallis, 1793** | **Zamindars to Company**, collecting from cultivators | Revenue fixed permanently for the state; zamindars received proprietary status, while many peasants lost security and faced high rents |
| **Ryotwari** | Much of Madras and Bombay presidencies, early nineteenth century; linked with **Thomas Munro and Alexander Read** | **Individual cultivator to state** | Settlement directly with the ryot, periodically revised; heavy initial assessments and collection pressure remained |
| **Mahalwari** | North-Western Provinces, Punjab and parts of Central India, from the 1820s–1830s; linked with **Holt Mackenzie and William Bentinck** | Jointly through a **mahal**, often a village or estate | Village body and headmen became responsible for revenue; revenue was periodically revised rather than permanent |

Revenue demand encouraged commercial crops and linked land to sale and credit, but it also caused indebtedness, evictions, and pressure on customary rights. The exact impact differed by region. These systems should not be memorised merely as labels: fixed versus revised assessment, zamindar versus ryot versus village body, and geographical area are the key distinctions.

#### 6. Economic Transformation and Drain of Wealth

Company exports were increasingly financed from Indian revenues after Diwani. **Home charges**, interest, pensions, military costs, trade surpluses, and private remittances transferred resources abroad. Land-revenue pressure, the weakening of older courts and artisan demand, tariff asymmetries, and later industrial imports harmed many handicraft producers. Railways from 1853 and steamship links improved troop movement, grain trade, and commodity exports, but their first financing and route priorities served imperial and commercial interests.

**Dadabhai Naoroji**, the first Indian elected to the British House of Commons, explained the mechanism in **Poverty and Un-British Rule in India (1901)** and earlier writings. His **Drain of Wealth** argument held that India exported commodities without receiving equivalent economic return because much of the surplus paid for British rule and claims. Nationalists used statistics to turn poverty from an accusation of laziness into a question of policy and power.

#### 7. Governor-Generals from Warren Hastings to Dalhousie

| Governor-General | Major associations |
|---|---|
| **Warren Hastings (1772–1785)** | Governor of Bengal until 1774, then first Governor-General under the Regulating Act; ended Dual Government, faced First Anglo-Maratha War, founded Asiatic Society support network; later impeached in Britain but acquitted |
| **Lord Cornwallis (1786–1793)** | Third Anglo-Mysore War, **Permanent Settlement 1793**, judicial and civil-service reforms; called father of Indian Civil Service |
| **Sir John Shore (1793–1798)** | Generally followed non-intervention while tensions with Mysore and other states continued |
| **Lord Wellesley (1798–1805)** | Subsidiary Alliance, Fourth Anglo-Mysore War, Second Anglo-Maratha War; founded Fort William College in 1800 |
| **Lord Minto I (1807–1813)** | Treaty of Amritsar with Ranjit Singh in 1809 and Charter Act of 1813 |
| **Lord Hastings (1813–1823)** | Third Anglo-Maratha War, Gurkha War, suppression of Pindaris and consolidation of British supremacy |
| **Lord Amherst (1823–1828)** | First Anglo-Burmese War and Barrackpore mutiny of 1824 |
| **Lord William Bentinck (1828–1835)** | Abolition of sati by regulation in 1829, measures against thuggee, administrative economy; English became the language of higher government instruction in 1835 after Macaulay's Minute |
| **Lord Auckland (1836–1842)** | First Anglo-Afghan War and its disastrous retreat |
| **Lord Ellenborough (1842–1844)** | End of Afghan campaign and annexation of Sindh in 1843 |
| **Lord Hardinge I (1844–1848)** | First Anglo-Sikh War |
| **Lord Dalhousie (1848–1856)** | Second Anglo-Sikh War, annexation of Punjab, Doctrine of Lapse, Awadh's annexation; first railway and telegraph lines, post reforms, and Wood's Despatch of 1854 |

**Common mistake to avoid:** Plassey brought political control in Bengal, but **Buxar and the Diwani grant** consolidated the fiscal base. And **Awadh was annexed for alleged misgovernment**, not under the Doctrine of Lapse.
""",
    },

    # =========================================================================
    # P01.H13: THE REVOLT OF 1857 AND SOCIO-RELIGIOUS REFORM
    # =========================================================================
    "P01.H13": {
        "id": "P01.H13",
        "title": "The Revolt of 1857 and Socio-Religious Reform Movements",
        "hindi": "1857 का विद्रोह और सामाजिक-धार्मिक सुधार आंदोलन",
        "visual": False,
        "searchTerms": [
            "Revolt 1857 Mangal Pandey Meerut Delhi Kanpur Lucknow Jhansi Kunwar Singh Bareilly",
            "Bahadur Shah Nana Saheb Tantia Tope Begum Hazrat Mahal Rani Lakshmibai 1858 Act",
            "Raja Ram Mohan Roy Brahmo Samaj Vidyasagar Dayananda Arya Samaj Vivekananda",
            "Jyotiba Savitribai Phule Syed Ahmad Khan Prarthana Theosophical Narayana Guru",
            "Indigo revolt Santhal Sidhu Kanhu Munda Birsa Ulgulan",
            "1857 विद्रोह समाज सुधार ब्रह्म समाज आर्य समाज",
        ],
        "markdown": r"""
The uprising of **1857–1858** brought together sepoys, dispossessed rulers, peasants, artisans, religious leaders, and local chiefs, though their aims were not identical. It was therefore a sepoy mutiny in origin, but in several regions it became a much wider revolt against Company power. Nineteenth-century India also saw powerful debates inside society: reformers challenged caste, gender injustice, priestly authority, and educational exclusion while responding to colonial government and missionary criticism in different ways.

#### 1. Why the Revolt Happened

- **Political causes:** Annexation through conquest, Subsidiary Alliance, and the **Doctrine of Lapse** damaged rulers and their dependents. **Jhansi's annexation in 1853** angered Rani Lakshmibai, while **Awadh's annexation in 1856** displaced a large court and military establishment. The claim that the Mughal emperor's successor would lose the imperial title deepened uncertainty.
- **Economic causes:** Heavy land revenue, loss of land, destruction of older court demand, commercialisation, and pressure on artisans created hardship. Taluqdars in Awadh resented settlements that dispossessed many of them. Sepoys were also peasants connected to this rural world.
- **Military causes:** Indian soldiers faced lower pay, racial discrimination, limited promotion, and service across seas or far frontiers. The **General Service Enlistment Act of 1856** required new recruits to undertake overseas service if ordered.
- **Religious and social fears:** Missionary activity, laws on widow remarriage and inheritance of converts, tax changes, and official interference produced anxiety among both Hindus and Muslims that customs were under attack.
- **Immediate spark:** Cartridges of the new **Enfield rifle** were rumoured to be greased with cow or pig fat and had to be bitten before loading. This insulted religious sensibilities; discipline around the refusal to use cartridges then triggered revolt.

**Mangal Pandey**, a sepoy at **Barrackpore**, attacked British officers on **29 March 1857** and was executed on 8 April. At **Meerut**, sepoys punished for refusing cartridges rose on **10 May 1857**, freed comrades, and marched to Delhi. They reached Delhi on 11 May and proclaimed **Bahadur Shah Zafar** emperor. The revolt then spread through military cantonments and civil centres, but not uniformly across India; the Punjab, much of the south, and several princely states remained loyal or comparatively quiet.

#### 2. Main Centres and Leaders

| Centre | Leaders and course |
|---|---|
| **Delhi** | **Bahadur Shah Zafar** as symbolic emperor; **General Bakht Khan** commanded rebel forces after arriving from Bareilly. British troops recaptured Delhi in September 1857 |
| **Kanpur** | **Nana Saheb**, assisted by **Tantia Tope** and **Azimullah Khan**, expelled the British. Campaigns there involved killings and reprisals by both sides; the British later retook the city |
| **Lucknow/Awadh** | **Begum Hazrat Mahal**, acting in the name of her son **Birjis Qadr**, led resistance alongside figures including **Maulvi Ahmadullah of Faizabad**. Taluqdars and peasants played a major part |
| **Jhansi and Central India** | **Rani Lakshmibai** defended Jhansi and later joined campaign operations around Gwalior. She died fighting near Gwalior in June 1858 |
| **Jagdishpur/Bihar** | **Kunwar Singh**, an elderly zamindar of Arrah, conducted mobile resistance and died in May 1858 |
| **Bareilly/Rohilkhand** | **Khan Bahadur Khan** led the rising and proclaimed an independent administration against Company rule |

The British advantage lay in loyal Sikh, Gurkha, and other troops, reinforcements brought by sea, telegraph communication, and control of major supply routes. The rebels lacked a common high command, coordinated programme, regular finances, and simultaneous countrywide support. Tantia Tope continued resistance until his betrayal, capture, and execution in 1859; Begum Hazrat Mahal escaped to Nepal.

#### 3. Consequences and the Government of India Act 1858

The **Government of India Act 1858** abolished the East India Company's political rule and transferred India to the **British Crown**. A **Secretary of State for India**, advised by a council, governed from London. The **Governor-General received the additional title Viceroy**, with **Lord Canning** as the first Viceroy.

**Queen Victoria's Proclamation of 1 November 1858** promised to respect treaties with princes, avoid further annexation as a general policy, and declare religious non-interference and impartiality. In practice the army was reorganised, the proportion and deployment of European troops increased, and artillery largely remained in European hands. Officials used both conciliation towards princes and taluqdars and sharper racial separation. The revolt encouraged policies of divide and rule, including different treatment of communities. The White Revolution idea is inaccurate here: the key shift was from Company rule to **Crown rule**, with no democratic transfer to Indians.

#### 4. Socio-Religious Reformers and Institutions

Reform was neither a single movement nor limited to English-educated elites. Some leaders worked through associations and legislation; others built schools, monastic orders, or community organisations.

- **Raja Ram Mohan Roy (1772–1833):** Opposed sati, polygamy, idolatry as he understood it, and caste privilege while supporting women's property rights and modern education. He founded the **Atmiya Sabha (1815)** and **Brahmo Samaj (1828)**. His Persian work *Tuhfat-ul-Muwahhidin* argued for monotheism. His campaigning contributed to the regulation against sati in 1829. **Debendranath Tagore** and **Keshab Chandra Sen** later led different phases of Brahmo activity.
- **Ishwar Chandra Vidyasagar (1820–1891):** A Sanskrit scholar and educator in Bengal who campaigned for widow remarriage and girls' education. His efforts supported the **Hindu Widows' Remarriage Act of 1856**.
- **Swami Dayananda Saraswati (1824–1883):** Founded the **Arya Samaj in 1875**, wrote **Satyarth Prakash**, and called Indians to **go back to the Vedas**. He attacked idolatry, caste by birth, and untouchability and supported education and **Shuddhi**, a reconversion movement.
- **Swami Vivekananda (1863–1902):** A disciple of **Ramakrishna Paramhansa**, he represented Hindu thought at the **1893 Chicago Parliament of Religions** and founded the **Ramakrishna Mission in 1897**, combining spiritual practice with education and service. **Belur Math** became its headquarters.
- **Jyotiba and Savitribai Phule:** The Phules opened a school for girls at **Pune in 1848**, challenged Brahmanical caste dominance, and worked among women, lower castes, and widows. Jyotiba founded the **Satyashodhak Samaj in 1873** and wrote **Gulamgiri**. Savitribai is remembered as a pioneering woman teacher.
- **Sir Syed Ahmad Khan (1817–1898):** Sought modern scientific education and social reform among Muslims. He founded the **Scientific Society in 1864** and the **Muhammadan Anglo-Oriental College at Aligarh in 1875**. He opposed blind adherence to custom and encouraged interpretation of religion in harmony with reason.
- **Prarthana Samaj:** Founded at **Bombay in 1867**, associated with **Atmaram Pandurang**, **Mahadev Govind Ranade**, and others. It emphasised monotheism, social reform, women's education, and opposition to caste barriers.
- **Theosophical Society:** Founded by **Helena Petrovna Blavatsky and Henry Steel Olcott in New York in 1875**; its international headquarters moved to **Adyar, Madras, in 1882**. **Annie Besant** linked it to Indian religious revival, education, and later nationalist politics.
- **Sri Narayana Guru (1856–1928):** Worked against caste exclusion among the Ezhavas of Kerala, consecrated a temple at **Aruvippuram in 1888**, and helped inspire the **SNDP Yogam (1903)**. His message **one caste, one religion, one God for humankind** expressed human equality.

#### 5. Peasant and Tribal Resistance

The **Indigo Revolt of 1859–1860** spread among Bengal cultivators forced to accept exploitative indigo contracts. Ryots resisted planters, organised strikes, and received support from local people and sections of the intelligentsia; **Digambar Biswas and Bishnu Biswas of Nadia** are remembered as early leaders. Harish Chandra Mukherjee's journalism supported the peasants.

The **Santhal Hul of 1855–1856**, led by **Sidhu and Kanhu**, along with Chand and Bhairav, arose in the **Damin-i-Koh/Rajmahal hills** against moneylenders, traders, zamindars, and police oppression. The **Munda Ulgulan of 1899–1900**, led by **Birsa Munda**, opposed outsider control of land, forest restrictions, moneylenders, and officials. Birsa was called **Dharti Aba**, father of the earth. The movement contributed to pressure behind the **Chotanagpur Tenancy Act of 1908**, which offered some protection to Khuntkatti land and restricted transfers.

**Common mistake to avoid:** The **Widows' Remarriage Act was 1856**, before the revolt, and Crown rule began in **1858**. Sidhu and Kanhu led the Santhal Hul; Birsa Munda led the later Munda Ulgulan.
""",
    },

    # =========================================================================
    # P01.H14: THE INDIAN FREEDOM STRUGGLE, ACTS AND VICEROYS
    # =========================================================================
    "P01.H14": {
        "id": "P01.H14",
        "title": "The Indian Freedom Struggle (1885–1947), Key British Acts and Viceroys",
        "hindi": "भारतीय स्वतंत्रता संग्राम (1885–1947), प्रमुख अधिनियम और वायसराय",
        "visual": False,
        "searchTerms": [
            "Indian National Congress 1885 Moderates Extremists Surat Split Lucknow Pact",
            "Bengal Partition Swadeshi Muslim League Morley Minto Montagu Chelmsford",
            "Ghadar HRA HSRA Kakori Bhagat Singh Surya Sen Chittagong",
            "Champaran Ahmedabad Kheda Rowlatt Jallianwala Non Cooperation Chauri Chaura",
            "Simon Nehru Report Lahore 1929 Dandi Gandhi Irwin Poona Pact 1932",
            "1935 Act Quit India Bose INA Cabinet Mission Mountbatten Independence 1947",
            "Viceroys British Acts 1773 1784 1813 1833 1853 1858 1861 1892 1909 1919 1935",
        ],
        "markdown": r"""
Indian nationalism grew through associations, newspapers, economic criticism, constitutional negotiations, revolution, and mass movements. Peasants, workers, women, students, and tribal communities widened the freedom struggle beyond the **Indian National Congress (INC)**.

#### 1. Congress Formation, Early Methods and Bengal Partition

The INC first met at **Bombay in December 1885**, with **72 delegates**, **Womesh Chandra Bonnerjee** as president, and retired civil servant **A.O. Hume** helping convene it. Early leaders included **Dadabhai Naoroji, Surendranath Banerjee, Gopal Krishna Gokhale, Firoz Shah Mehta, and Badruddin Tyabji**. Naoroji presided at **Calcutta in 1886**, and Tyabji became its first Muslim president at **Madras in 1887**.

**Moderates** used petitions, speeches, press, and resolutions to seek administrative reform and Indian representation. **Extremists**, including **Tilak, Bipin Chandra Pal, and Lala Lajpat Rai — Lal-Bal-Pal**, called for assertive boycott, swadeshi, and national education.

**Lord Curzon's Bengal Partition**, implemented on **16 October 1905**, separated largely Muslim eastern districts and Assam from a Hindu-majority western province. Nationalists saw an attempt to divide Bengali political unity. **Swadeshi and Boycott** promoted Indian goods, indigenous institutions, arbitration, and national education. At **Calcutta in 1906**, Naoroji declared **Swaraj** the goal, and Congress adopted resolutions on self-government, swadeshi, boycott, and national education.

Disputes over methods caused the **Surat Split of 1907**. **Nawab Salimullah, the Aga Khan**, and others formed the **Muslim League at Dacca in 1906**. The **Morley-Minto Reforms, or Indian Councils Act 1909**, enlarged legislative councils and introduced **separate Muslim electorates**. Bengal's partition was **annulled in 1911**, and the imperial capital moved to **Delhi**, effective in 1912.

#### 2. Home Rule, Lucknow Pact and 1919 Reforms

**Tilak** started his **Home Rule League at Poona in April 1916**, and **Annie Besant** launched hers at **Madras in September**. They campaigned for self-government within the empire. The **Lucknow Pact of 1916** joined Congress and the Muslim League in a reform scheme, with Congress accepting separate electorates. The **Lucknow Congress**, under **Ambica Charan Mazumdar**, reunited Moderates and Extremists.

The **Montagu-Chelmsford Reforms, enacted in 1919**, introduced **provincial dyarchy**. Elected ministers handled **transferred subjects** such as education; officials retained **reserved subjects** such as police and revenue. The Act created a bicameral central legislature and extended communal electorates, but restricted franchise and official control prevented responsible central self-government.

#### 3. Revolutionary Nationalism

The **Ghadar Party**, founded at **San Francisco in 1913** and associated with **Lala Har Dayal and Sohan Singh Bhakna**, mobilised Indians abroad. The **Komagata Maru episode of 1914** intensified anti-imperial anger.

**Sachindranath Sanyal, Ram Prasad Bismil**, and comrades formed the **Hindustan Republican Association (HRA) in 1924**. Members carried out the **Kakori train action on 9 August 1925**. **Bismil, Ashfaqullah Khan, Rajendra Lahiri, and Roshan Singh** were hanged in 1927. The **HSRA**, reorganised in 1928 by **Chandrashekhar Azad, Bhagat Singh, Sukhdev**, and comrades, added socialism to anti-imperial revolution. Bhagat Singh and **Batukeshwar Dutt** threw low-intensity Assembly bombs on **8 April 1929** and courted arrest. **Jatin Das** died on hunger strike. Bhagat Singh, **Rajguru, and Sukhdev** were hanged on **23 March 1931**.

In Bengal, **Surya Sen (Masterda)** led the **Chittagong Armoury Raid on 18 April 1930**. **Pritilata Waddedar and Kalpana Dutt** were among the women revolutionaries in its wider struggle.

#### 4. Gandhi's Early Movements and Non-Cooperation

**Mohandas Karamchand Gandhi** returned from South Africa in 1915, and **Gopal Krishna Gokhale** advised him to understand India first. Three early movements showed his method:

- **Champaran (1917):** Invited by **Raj Kumar Shukla**, Gandhi investigated the **tinkathia system**, which compelled indigo planting on three-twentieths of land. An inquiry accepted many peasant demands and the system ended.
- **Ahmedabad (1918):** Gandhi mediated between mill workers and owners during a wage dispute and undertook his first hunger strike in an Indian public struggle.
- **Kheda (1918):** After crop failure, peasants sought suspension of land revenue according to the relief provisions of the revenue code.

The **Rowlatt Act of 1919** allowed detention without ordinary trial and provoked nationwide protest. On **13 April 1919**, troops under **General Reginald Dyer** fired without effective warning on a gathering at **Jallianwala Bagh, Amritsar**, killing hundreds. **Tagore returned his knighthood**, and Gandhi returned his **Kaiser-i-Hind medal**.

Gandhi supported **Khilafat leaders Muhammad Ali and Shaukat Ali** after World War I. Punjab and Khilafat grievances fed **Non-Cooperation (1920–1922)**, confirmed at **Nagpur in December 1920**. People surrendered titles, boycotted schools, courts, councils, and foreign goods, and built national institutions.

After policemen were killed at **Chauri Chaura on 5 February 1922**, Gandhi withdrew the movement, insisting that mass satyagraha could not advance through violence. **C.R. Das and Motilal Nehru founded the Swaraj Party in 1923** to enter councils and obstruct unresponsive government; others continued non-cooperation outside the legislatures.

#### 5. Simon Commission, Purna Swaraj and Civil Disobedience

The **Simon Commission**, appointed in 1927 and arriving in 1928, had **no Indian member**, so Indians boycotted it. **Lala Lajpat Rai** was injured in the Lahore lathi charge and died later; revolutionaries targeted **J.P. Saunders**, an officer associated with the assault.

The **Nehru Report of 1928**, prepared under **Motilal Nehru**, proposed dominion status, fundamental rights, universal adult franchise, joint electorates with minority reservations, and linguistic provinces. Disagreement over its provisions and British refusal of dominion status pushed Congress further. At **Lahore in December 1929**, under **Jawaharlal Nehru**, Congress adopted **Purna Swaraj**; **26 January 1930** was Independence Day.

Gandhi launched Civil Disobedience with the **Dandi March from Sabarmati, 12 March–6 April 1930**, breaking the salt law. The attack on peaceful satyagrahis at **Dharasana** exposed official violence. Salt protests, tax refusal, boycott, and local no-rent campaigns drew wide participation, including many women.

The **Gandhi-Irwin Pact of 5 March 1931** suspended Civil Disobedience and released political prisoners not convicted of violence; Congress attended the **Second Round Table Conference**. Gandhi joined it in London but self-government was not agreed. The **First Conference (1930)** met without Congress, and the **Third (1932)** achieved little.

**Ramsay MacDonald's Communal Award of August 1932** granted separate electorates to the Depressed Classes. Gandhi fasted against a division of the Hindu electorate. **B.R. Ambedkar** sought secured representation, and negotiations produced the **Poona Pact of September 1932**: **joint electorates with reserved seats** for the Depressed Classes.

#### 6. Act of 1935, Quit India, Bose and the INA

The **Government of India Act 1935** proposed an **All-India Federation** of British provinces and willing princely states. The central federation never operated, but **provincial autonomy** began in 1937. The Act ended provincial dyarchy, envisaged it at the centre, created a **Federal Court**, and separated **Burma and Aden**. Congress formed provincial ministries in 1937 but resigned in 1939 after India entered World War II without consultation.

The **Cripps Mission of 1942** failed to offer immediate transfer of power. Congress launched **Quit India at Bombay on 8 August 1942**; Gandhi called **Do or Die**. Leaders were arrested on 9 August, leaving an underground movement of strikes, sabotage, and parallel governments in **Ballia, Satara, and Tamluk**.

**Subhas Chandra Bose**, president at **Haripura (1938)** and **Tripuri (1939)**, resigned and founded the **Forward Bloc in 1939**. After escaping in 1941, he reached Southeast Asia. The **Indian National Army**, first organised with **Mohan Singh** and sponsored afresh by **Rash Behari Bose**, came under Subhas Bose in 1943. He proclaimed the **Azad Hind Government** at Singapore, while **Lakshmi Sahgal** led the **Rani of Jhansi Regiment**. INA troops advanced towards Imphal and Kohima but retreated. The 1945 **Red Fort trials** of **Shah Nawaz Khan, Prem Kumar Sehgal, and Gurbaksh Singh Dhillon** aroused wide sympathy.

#### 7. Cabinet Mission, Partition and Independence

Post-war military unrest, popular activism, and international change made continued rule unsustainable. The **Cabinet Mission of 1946 — Pethick-Lawrence, Stafford Cripps, and A.V. Alexander** proposed a Union controlling defence, foreign affairs, and communications, with other powers left to provinces that could form groups. Disputes over grouping and the interim government deepened Congress-League division. The League's **Direct Action Day, 16 August 1946**, brought horrific communal violence.

The **Constituent Assembly first met on 9 December 1946**. **Clement Attlee** announced transfer of power by June 1948, but **Lord Mountbatten** accelerated the timetable. The **Mountbatten Plan of 3 June 1947**, enacted by the **Indian Independence Act of 18 July**, created **India and Pakistan as dominions from 15 August 1947**. Punjab and Bengal were partitioned, and princely states could accede to either dominion as paramountcy lapsed. **Cyril Radcliffe** chaired the boundary commissions. Independence brought mass displacement and communal killings.

#### 8. British Acts and Viceroys at a Glance

| Act | Main provision |
|---|---|
| **Regulating Act 1773** | Oversight of Company; Governor-General of Bengal and council; Calcutta Supreme Court |
| **Pitt's India Act 1784** | Dual control: Board of Control for politics, Court of Directors for commerce |
| **Charter Act 1813** | Ended trade monopoly except tea and China trade; regulated missionary entry |
| **Charter Act 1833** | Ended Company's commerce; **Governor-General of India**; law member added |
| **Charter Act 1853** | Competitive civil service and expanded legislative council |
| **Government of India Act 1858** | Crown rule; Secretary of State and Viceroy |
| **Indian Councils Act 1861** | Expanded councils; portfolio system; non-official Indian members |
| **Indian Councils Act 1892** | Indirect nomination and limited budget discussion |
| **Indian Councils Act 1909** | Morley-Minto reforms; separate Muslim electorates |
| **Government of India Act 1919** | Provincial dyarchy; bicameral central legislature; restricted franchise |
| **Government of India Act 1935** | Proposed federation; provincial autonomy; Federal Court; Burma and Aden separated |
| **Indian Independence Act 1947** | Indian and Pakistani dominions; British rule and paramountcy ended |

| Viceroy | Events to associate |
|---|---|
| **Lord Canning (1858–1862)** | Queen's Proclamation, 1861 Councils Act |
| **Lord Lytton (1876–1880)** | Vernacular Press Act, Second Afghan War, Delhi Durbar 1877 |
| **Lord Ripon (1880–1884)** | Local self-government 1882, Press Act repeal, Ilbert Bill |
| **Lord Dufferin (1884–1888)** | INC formed in 1885 |
| **Lord Curzon (1899–1905)** | Bengal Partition 1905 |
| **Lord Minto II (1905–1910)** | Muslim League 1906, Morley-Minto Reforms |
| **Lord Hardinge II (1910–1916)** | Partition annulled, capital shifted to Delhi |
| **Lord Chelmsford (1916–1921)** | 1919 Act, Jallianwala Bagh, Non-Cooperation |
| **Lord Irwin (1926–1931)** | Simon boycott, Dandi March, Gandhi-Irwin Pact, Second RTC |
| **Lord Willingdon (1931–1936)** | Poona Pact, Third RTC, 1935 Act |
| **Lord Linlithgow (1936–1944)** | Provincial autonomy, Cripps Mission, Quit India |
| **Lord Wavell (1943–1947)** | Shimla Conference, Cabinet Mission, Interim Government |
| **Lord Mountbatten (1947)** | Partition and Independence; then India's first Governor-General |

**Common mistake to avoid:** **Surat 1907** marks the Congress split; **Lucknow 1916** marks reunion and the Congress-League Pact. The **Dandi March was 1930**, the **Gandhi-Irwin Pact 1931**, and the **Poona Pact 1932**.
""",
    },
}


HISTORY_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Prehistoric India and the Indus Valley Civilization",
        "leafId": "P01.H01",
        "stem": "Which Indus Valley site is especially famous for its brick dockyard?",
        "options": [
            {"label": "A", "text": "Kalibangan"},
            {"label": "B", "text": "Lothal"},
            {"label": "C", "text": "Burzahom"},
            {"label": "D", "text": "Mehrgarh"},
        ],
        "answer": "B",
        "explanation": "Lothal, in present-day Gujarat, had a brick dockyard connected with maritime trade. Kalibangan is associated with a ploughed field and fire altars.",
    },
    {
        "topic": "Prehistoric India and the Indus Valley Civilization",
        "leafId": "P01.H01",
        "stem": "Which metal was unknown to the people of the Indus Valley Civilization?",
        "options": [
            {"label": "A", "text": "Copper"},
            {"label": "B", "text": "Bronze"},
            {"label": "C", "text": "Gold"},
            {"label": "D", "text": "Iron"},
        ],
        "answer": "D",
        "explanation": "Harappans used copper, bronze, gold, and silver, but iron became familiar in India only later. This absence helps distinguish Harappan technology from Later Vedic life.",
    },
    {
        "topic": "The Vedic Age",
        "leafId": "P01.H02",
        "stem": "Which is the oldest of the four Vedas?",
        "options": [
            {"label": "A", "text": "Rig Veda"},
            {"label": "B", "text": "Sama Veda"},
            {"label": "C", "text": "Yajur Veda"},
            {"label": "D", "text": "Atharva Veda"},
        ],
        "answer": "A",
        "explanation": "The Rig Veda is the oldest Veda and the principal literary source for Early Vedic society. Its hymns were composed by priestly families over several generations.",
    },
    {
        "topic": "The Vedic Age",
        "leafId": "P01.H02",
        "stem": "Which Upanishad is the largest and contains the famous dialogue between Yajnavalkya and Gargi?",
        "options": [
            {"label": "A", "text": "Isha Upanishad"},
            {"label": "B", "text": "Kena Upanishad"},
            {"label": "C", "text": "Brihadaranyaka Upanishad"},
            {"label": "D", "text": "Mundaka Upanishad"},
        ],
        "answer": "C",
        "explanation": "The Brihadaranyaka Upanishad preserves philosophical debates including Gargi's questions to Yajnavalkya. It is one of the earliest and largest Upanishads.",
    },
    {
        "topic": "Mahajanapadas and the Rise of Magadha",
        "leafId": "P01.H03",
        "stem": "Which was the earliest ruling dynasty of Magadha among the following?",
        "options": [
            {"label": "A", "text": "Haryanka"},
            {"label": "B", "text": "Shishunaga"},
            {"label": "C", "text": "Nanda"},
            {"label": "D", "text": "Maurya"},
        ],
        "answer": "A",
        "explanation": "The Haryanka dynasty, associated with Bimbisara and Ajatashatru, laid much of Magadha's early imperial foundation before the Shishunagas and Nandas.",
    },
    {
        "topic": "Mahajanapadas and the Rise of Magadha",
        "leafId": "P01.H03",
        "stem": "Who founded Pataliputra and shifted Magadha's capital there?",
        "options": [
            {"label": "A", "text": "Bimbisara"},
            {"label": "B", "text": "Ajatashatru"},
            {"label": "C", "text": "Udayin"},
            {"label": "D", "text": "Mahapadma Nanda"},
        ],
        "answer": "C",
        "explanation": "Udayin, Ajatashatru's successor, founded Pataliputra at the meeting place of important river routes and shifted the capital there.",
    },
    {
        "topic": "Buddhism and Jainism",
        "leafId": "P01.H04",
        "stem": "Where did Gautama Buddha deliver his first sermon?",
        "options": [
            {"label": "A", "text": "Bodh Gaya"},
            {"label": "B", "text": "Sarnath"},
            {"label": "C", "text": "Kushinagar"},
            {"label": "D", "text": "Lumbini"},
        ],
        "answer": "B",
        "explanation": "Buddha delivered the Dhammachakka Pavattana, his first sermon, to five ascetics at Sarnath. Bodh Gaya recalls enlightenment and Kushinagar his mahaparinirvana.",
    },
    {
        "topic": "Buddhism and Jainism",
        "leafId": "P01.H04",
        "stem": "The Jain Triratna consists of which three principles?",
        "options": [
            {"label": "A", "text": "Buddha, Dhamma, Sangha"},
            {"label": "B", "text": "Satya, Ahimsa, Asteya"},
            {"label": "C", "text": "Right Faith, Right Knowledge, Right Conduct"},
            {"label": "D", "text": "Prayer, Charity, Pilgrimage"},
        ],
        "answer": "C",
        "explanation": "Right Faith, Right Knowledge, and Right Conduct are the three jewels of Jainism. Buddha, Dhamma, and Sangha form the Buddhist Triratna.",
    },
    {
        "topic": "The Mauryan Empire",
        "leafId": "P01.H05",
        "stem": "Which Ashokan inscription directly describes his remorse after the Kalinga War?",
        "options": [
            {"label": "A", "text": "Major Rock Edict XIII"},
            {"label": "B", "text": "Pillar Edict VII"},
            {"label": "C", "text": "Rummindei Pillar Inscription"},
            {"label": "D", "text": "Sohgaura Copper Plate"},
        ],
        "answer": "A",
        "explanation": "Major Rock Edict XIII describes the suffering at Kalinga and Ashoka's turn towards conquest by Dhamma rather than conquest by arms.",
    },
    {
        "topic": "The Mauryan Empire",
        "leafId": "P01.H05",
        "stem": "Kautilya's Arthashastra is primarily a treatise on which subject?",
        "options": [
            {"label": "A", "text": "Medicine and surgery"},
            {"label": "B", "text": "Poetics and drama"},
            {"label": "C", "text": "Statecraft, economy and administration"},
            {"label": "D", "text": "Astronomy and calendars"},
        ],
        "answer": "C",
        "explanation": "Traditionally associated with Kautilya or Chanakya, the Arthashastra discusses kingship, revenue, justice, espionage, foreign policy, and economic administration.",
    },
    {
        "topic": "Post-Mauryan Dynasties and the Sangam Age",
        "leafId": "P01.H06",
        "stem": "Which rulers are credited with issuing the first gold coins in India?",
        "options": [
            {"label": "A", "text": "Indo-Greeks"},
            {"label": "B", "text": "Shungas"},
            {"label": "C", "text": "Satavahanas"},
            {"label": "D", "text": "Pandyas"},
        ],
        "answer": "A",
        "explanation": "The Indo-Greeks issued the first gold coins in India. Kushanas later issued especially pure gold coins, while the Guptas issued a large and varied gold series.",
    },
    {
        "topic": "Post-Mauryan Dynasties and the Sangam Age",
        "leafId": "P01.H06",
        "stem": "Which set correctly names the three major political powers of the Sangam Age?",
        "options": [
            {"label": "A", "text": "Pallava, Chalukya, Rashtrakuta"},
            {"label": "B", "text": "Chola, Chera, Pandya"},
            {"label": "C", "text": "Chola, Pallava, Pandya"},
            {"label": "D", "text": "Chera, Satavahana, Kushana"},
        ],
        "answer": "B",
        "explanation": "The Cholas in the Kaveri delta, Cheras on the western coast, and Pandyas around Madurai were the three principal crowned powers of Sangam tradition.",
    },
    {
        "topic": "The Gupta Age and South Indian Kingdoms",
        "leafId": "P01.H07",
        "stem": "The Chinese pilgrim Fa-Hien visited India during the reign of which ruler?",
        "options": [
            {"label": "A", "text": "Samudragupta"},
            {"label": "B", "text": "Chandragupta II"},
            {"label": "C", "text": "Harshavardhana"},
            {"label": "D", "text": "Pulakeshin II"},
        ],
        "answer": "B",
        "explanation": "Fa-Hien travelled in India during Chandragupta II's reign. Hiuen Tsang came much later, during Harshavardhana's reign.",
    },
    {
        "topic": "The Gupta Age and South Indian Kingdoms",
        "leafId": "P01.H07",
        "stem": "Which ruler built the rock-cut Kailasha temple at Ellora?",
        "options": [
            {"label": "A", "text": "Pallava Narasimhavarman I"},
            {"label": "B", "text": "Chalukya Pulakeshin II"},
            {"label": "C", "text": "Rashtrakuta Krishna I"},
            {"label": "D", "text": "Chola Rajaraja I"},
        ],
        "answer": "C",
        "explanation": "Rashtrakuta king Krishna I commissioned the monolithic Kailasha temple at Ellora by cutting downwards into the basalt rock.",
    },
    {
        "topic": "Early Medieval India and the Delhi Sultanate",
        "leafId": "P01.H08",
        "stem": "Who introduced the silver Tanka and copper Jital as standard Sultanate coinage?",
        "options": [
            {"label": "A", "text": "Qutb-ud-din Aibak"},
            {"label": "B", "text": "Iltutmish"},
            {"label": "C", "text": "Balban"},
            {"label": "D", "text": "Alauddin Khilji"},
        ],
        "answer": "B",
        "explanation": "Iltutmish standardised the silver Tanka and copper Jital, consolidated Delhi as capital, and organised the Turkan-i-Chahalgani.",
    },
    {
        "topic": "Early Medieval India and the Delhi Sultanate",
        "leafId": "P01.H08",
        "stem": "The market-control regulations, Dagh and Chehra systems are associated with which Sultan?",
        "options": [
            {"label": "A", "text": "Muhammad bin Tughlaq"},
            {"label": "B", "text": "Firoz Shah Tughlaq"},
            {"label": "C", "text": "Alauddin Khilji"},
            {"label": "D", "text": "Sikandar Lodi"},
        ],
        "answer": "C",
        "explanation": "Alauddin Khilji controlled essential prices, recruited a cash-paid standing army, branded horses through Dagh, and maintained soldiers' descriptive rolls through Chehra.",
    },
    {
        "topic": "Early Medieval India and the Delhi Sultanate",
        "leafId": "P01.H08",
        "stem": "Which traveller's Rihla records his stay at the court of Muhammad bin Tughlaq?",
        "options": [
            {"label": "A", "text": "Marco Polo"},
            {"label": "B", "text": "Ibn Battuta"},
            {"label": "C", "text": "Al-Biruni"},
            {"label": "D", "text": "Fa-Hien"},
        ],
        "answer": "B",
        "explanation": "Moroccan traveller Ibn Battuta visited Muhammad bin Tughlaq's India and served as Qazi of Delhi. Al-Biruni wrote Kitab-ul-Hind centuries earlier.",
    },
    {
        "topic": "Vijayanagara, Bahmani, Bhakti, Sufi and Sikh Traditions",
        "leafId": "P01.H09",
        "stem": "The Ashtadiggajas were poets in the court of which ruler?",
        "options": [
            {"label": "A", "text": "Harihara I"},
            {"label": "B", "text": "Deva Raya II"},
            {"label": "C", "text": "Krishnadevaraya"},
            {"label": "D", "text": "Bukka I"},
        ],
        "answer": "C",
        "explanation": "The Ashtadiggajas were eight celebrated poets in Krishnadevaraya's court. The emperor himself wrote Amuktamalyada in Telugu.",
    },
    {
        "topic": "Vijayanagara, Bahmani, Bhakti, Sufi and Sikh Traditions",
        "leafId": "P01.H09",
        "stem": "With which Sufi saint is the dargah at Ajmer associated?",
        "options": [
            {"label": "A", "text": "Bahauddin Zakariya"},
            {"label": "B", "text": "Khwaja Moinuddin Chishti"},
            {"label": "C", "text": "Khwaja Baqi Billah"},
            {"label": "D", "text": "Nasiruddin Chirag-i-Delhi"},
        ],
        "answer": "B",
        "explanation": "Khwaja Moinuddin Chishti established the Chishti tradition in India and his dargah at Ajmer remains its most famous centre.",
    },
    {
        "topic": "Vijayanagara, Bahmani, Bhakti, Sufi and Sikh Traditions",
        "leafId": "P01.H09",
        "stem": "Which Sikh Guru founded the Khalsa in 1699?",
        "options": [
            {"label": "A", "text": "Guru Arjan"},
            {"label": "B", "text": "Guru Hargobind"},
            {"label": "C", "text": "Guru Tegh Bahadur"},
            {"label": "D", "text": "Guru Gobind Singh"},
        ],
        "answer": "D",
        "explanation": "Guru Gobind Singh founded the Khalsa in 1699 and introduced the Five Ks. He later vested eternal Guruship in the Guru Granth Sahib.",
    },
    {
        "topic": "The Mughal Empire",
        "leafId": "P01.H10",
        "stem": "Which sequence correctly lists Babur's four major battles in India?",
        "options": [
            {"label": "A", "text": "Panipat, Khanwa, Chanderi, Ghaghra"},
            {"label": "B", "text": "Khanwa, Panipat, Ghaghra, Chanderi"},
            {"label": "C", "text": "Panipat, Chausa, Kannauj, Khanwa"},
            {"label": "D", "text": "Chanderi, Ghaghra, Panipat, Khanwa"},
        ],
        "answer": "A",
        "explanation": "Babur fought First Panipat in 1526, Khanwa in 1527, Chanderi in 1528, and Ghaghra in 1529. Chausa and Kannauj were Humayun's defeats.",
    },
    {
        "topic": "The Mughal Empire",
        "leafId": "P01.H10",
        "stem": "The patta, qabuliyat and silver rupiya reforms are associated with which ruler?",
        "options": [
            {"label": "A", "text": "Akbar"},
            {"label": "B", "text": "Sher Shah Suri"},
            {"label": "C", "text": "Jahangir"},
            {"label": "D", "text": "Shah Jahan"},
        ],
        "answer": "B",
        "explanation": "Sher Shah standardised the silver rupiya and used patta and qabuliyat in revenue assessment. Akbar later expanded revenue administration through Zabti and Dahsala.",
    },
    {
        "topic": "The Mughal Empire",
        "leafId": "P01.H10",
        "stem": "Sir Thomas Roe visited the Mughal court during whose reign?",
        "options": [
            {"label": "A", "text": "Babur"},
            {"label": "B", "text": "Akbar"},
            {"label": "C", "text": "Jahangir"},
            {"label": "D", "text": "Aurangzeb"},
        ],
        "answer": "C",
        "explanation": "Sir Thomas Roe, ambassador of James I of England, stayed at Jahangir's court from 1615 and sought trading rights for the English Company.",
    },
    {
        "topic": "The Marathas and Regional Kingdoms",
        "leafId": "P01.H11",
        "stem": "Where was Shivaji formally crowned Chhatrapati in 1674?",
        "options": [
            {"label": "A", "text": "Raigad"},
            {"label": "B", "text": "Pune"},
            {"label": "C", "text": "Satara"},
            {"label": "D", "text": "Jinji"},
        ],
        "answer": "A",
        "explanation": "Shivaji's formal coronation in 1674 took place at Raigad, his capital. Jinji later sheltered Rajaram's resistance against Aurangzeb.",
    },
    {
        "topic": "The Marathas and Regional Kingdoms",
        "leafId": "P01.H11",
        "stem": "Who founded the autonomous Hyderabad state in the early eighteenth century?",
        "options": [
            {"label": "A", "text": "Murshid Quli Khan"},
            {"label": "B", "text": "Saadat Khan"},
            {"label": "C", "text": "Nizam-ul-Mulk Asaf Jah I"},
            {"label": "D", "text": "Hyder Ali"},
        ],
        "answer": "C",
        "explanation": "Nizam-ul-Mulk founded the Asaf Jahi state of Hyderabad in 1724. Murshid Quli Khan and Saadat Khan were associated with Bengal and Awadh respectively.",
    },
    {
        "topic": "European Companies and British Expansion",
        "leafId": "P01.H12",
        "stem": "By which arrangement did the English East India Company obtain the Diwani of Bengal, Bihar and Orissa?",
        "options": [
            {"label": "A", "text": "Treaty of Salbai"},
            {"label": "B", "text": "Treaty of Allahabad"},
            {"label": "C", "text": "Treaty of Bassein"},
            {"label": "D", "text": "Treaty of Seringapatam"},
        ],
        "answer": "B",
        "explanation": "The Treaty of Allahabad in 1765 granted Diwani to the Company through an agreement with Shah Alam II after Buxar.",
    },
    {
        "topic": "European Companies and British Expansion",
        "leafId": "P01.H12",
        "stem": "Who introduced the Permanent Settlement in 1793?",
        "options": [
            {"label": "A", "text": "Warren Hastings"},
            {"label": "B", "text": "Lord Cornwallis"},
            {"label": "C", "text": "Lord Wellesley"},
            {"label": "D", "text": "Lord Dalhousie"},
        ],
        "answer": "B",
        "explanation": "Lord Cornwallis introduced the Permanent Settlement in Bengal, Bihar and Orissa in 1793, fixing the Company's revenue demand on zamindars permanently.",
    },
    {
        "topic": "European Companies and British Expansion",
        "leafId": "P01.H12",
        "stem": "The Battle of Wandiwash (1760) was decisive in the conflict between which powers?",
        "options": [
            {"label": "A", "text": "English and French"},
            {"label": "B", "text": "English and Portuguese"},
            {"label": "C", "text": "French and Dutch"},
            {"label": "D", "text": "English and Marathas"},
        ],
        "answer": "A",
        "explanation": "Eyre Coote's English forces defeated the French under Lally at Wandiwash, effectively deciding the European contest for supremacy in India.",
    },
    {
        "topic": "The Revolt of 1857 and Reform Movements",
        "leafId": "P01.H13",
        "stem": "Who led the Revolt of 1857 in the Jagdishpur region of Bihar?",
        "options": [
            {"label": "A", "text": "Khan Bahadur Khan"},
            {"label": "B", "text": "Nana Saheb"},
            {"label": "C", "text": "Kunwar Singh"},
            {"label": "D", "text": "Bakht Khan"},
        ],
        "answer": "C",
        "explanation": "Kunwar Singh led resistance around Arrah and Jagdishpur. Khan Bahadur Khan led in Bareilly and Bakht Khan commanded rebel forces at Delhi.",
    },
    {
        "topic": "The Revolt of 1857 and Reform Movements",
        "leafId": "P01.H13",
        "stem": "Who was the leader of the Munda Ulgulan of 1899–1900?",
        "options": [
            {"label": "A", "text": "Birsa Munda"},
            {"label": "B", "text": "Sidhu"},
            {"label": "C", "text": "Kanhu"},
            {"label": "D", "text": "Digambar Biswas"},
        ],
        "answer": "A",
        "explanation": "Birsa Munda led the Munda Ulgulan against land alienation, moneylenders and official oppression. Sidhu and Kanhu led the earlier Santhal Hul.",
    },
    {
        "topic": "The Indian Freedom Struggle",
        "leafId": "P01.H14",
        "stem": "Which Congress session adopted Purna Swaraj as its goal under Jawaharlal Nehru's presidentship?",
        "options": [
            {"label": "A", "text": "Surat, 1907"},
            {"label": "B", "text": "Lucknow, 1916"},
            {"label": "C", "text": "Lahore, 1929"},
            {"label": "D", "text": "Karachi, 1931"},
        ],
        "answer": "C",
        "explanation": "The Lahore Congress of December 1929 adopted Purna Swaraj and designated 26 January 1930 for Independence Day observance.",
    },
    {
        "topic": "The Indian Freedom Struggle",
        "leafId": "P01.H14",
        "stem": "What did the Poona Pact of 1932 provide for the Depressed Classes?",
        "options": [
            {"label": "A", "text": "Separate electorates"},
            {"label": "B", "text": "Joint electorates with reserved seats"},
            {"label": "C", "text": "Nomination by provincial governors"},
            {"label": "D", "text": "Complete exclusion from central legislatures"},
        ],
        "answer": "B",
        "explanation": "The Poona Pact, negotiated by B.R. Ambedkar with Gandhi and others, replaced separate electorates with joint electorates and reserved seats.",
    },
]


HISTORY_REVISION_ROWS: List[Dict[str, str]] = [
    {
        "focus": "P01.H01 — Prehistory and Harappa",
        "recall": "Stone Ages → farming villages → Harappan cities; Lothal dockyard, Kalibangan ploughed field, Dholavira water system.",
        "caution": "Iron was unknown; script remains undeciphered; do not invent temples or a central cow-and-horse cult.",
    },
    {
        "focus": "P01.H02 — Vedic Age",
        "recall": "Rig Vedic Sapta Sindhu and pastoral assemblies changed towards later agrarian kingdoms, ritual elaboration and four ashramas.",
        "caution": "Keep Veda, Brahmana, Aranyaka and Upanishad distinct; Early Vedic polity was not yet a large territorial empire.",
    },
    {
        "focus": "P01.H03 — Mahajanapadas and Magadha",
        "recall": "Sixteen states; Magadha gained iron, elephants, rivers, fertile land and capable rulers; Haryanka → Shishunaga → Nanda.",
        "caution": "Udayin founded Pataliputra; Assaka lay on the Godavari; Alexander's invasion followed Persian control in the northwest.",
    },
    {
        "focus": "P01.H04 — Buddhism and Jainism",
        "recall": "Buddha: Four Noble Truths and Eightfold Path; Mahavira: five vows and Triratna; both used vernacular preaching.",
        "caution": "Buddhist Triratna is Buddha-Dhamma-Sangha; Jain Triratna is Right Faith-Right Knowledge-Right Conduct.",
    },
    {
        "focus": "P01.H05 — Mauryan Empire",
        "recall": "Chandragupta founded empire; Bindusara expanded; Ashoka's Kalinga remorse and Dhamma; centralised revenue and provincial rule.",
        "caution": "Arthashastra belongs to the statecraft tradition of Kautilya; Major Rock Edict XIII records Kalinga suffering.",
    },
    {
        "focus": "P01.H06 — Post-Mauryan and Sangam Age",
        "recall": "Shungas, Satavahanas, Indo-Greeks, Shakas and Kushanas; Gandhara-Mathura-Amaravati art; Chola-Chera-Pandya south.",
        "caution": "Indo-Greeks first issued Indian gold coins; Kushana coins were notably pure; Charaka belonged to Kanishka's context.",
    },
    {
        "focus": "P01.H07 — Guptas, Harsha and Southern Kingdoms",
        "recall": "Samudragupta's expansion, Chandragupta II's court, Aryabhata and classical Sanskrit; Pallava, Chalukya and Rashtrakuta architecture.",
        "caution": "Fa-Hien visited Chandragupta II, Hiuen Tsang visited Harsha; Ellora Kailasha is Rashtrakuta Krishna I's work.",
    },
    {
        "focus": "P01.H08 — Delhi Sultanate",
        "recall": "Slave → Khilji → Tughlaq → Sayyid → Lodi; Iqta, central departments, market controls, irrigation and Indo-Islamic monuments.",
        "caution": "Aibak began Qutub Minar and Iltutmish completed it; Alauddin's market system differs from Muhammad bin Tughlaq's experiments.",
    },
    {
        "focus": "P01.H09 — Regional Kingdoms and Religious Traditions",
        "recall": "Vijayanagara 1336 and Bahmani 1347; Talikota 1565; Bhakti and Sufi teachers; continuous line of ten Sikh Gurus.",
        "caution": "Guru Arjan compiled Adi Granth; Guru Gobind Singh founded Khalsa; Bahmani successors number five, not six.",
    },
    {
        "focus": "P01.H10 — Mughal Empire",
        "recall": "Babur's four battles, Sur reforms, Akbar's expansion and Mansabdari-Zabti systems, then Jahangir, Shah Jahan and Aurangzeb.",
        "caution": "Patta-qabuliyat and rupiya recall Sher Shah; Sulh-i-Kul means peace with all; Second Panipat was against Hemu.",
    },
    {
        "focus": "P01.H11 — Marathas and Regional States",
        "recall": "Shivaji's forts, Ashtapradhan and revenue claims; Peshwa expansion; Panipat 1761; Bengal, Awadh, Hyderabad, Mysore and Punjab.",
        "caution": "Chauth was one-fourth and Sardeshmukhi an additional tenth; Nadir Shah invaded in 1739; Third Panipat was 1761.",
    },
    {
        "focus": "P01.H12 — British Expansion and Economic Policy",
        "recall": "Plassey 1757 → Buxar 1764 → Diwani 1765; alliances and lapse; Permanent, Ryotwari and Mahalwari settlements; economic drain.",
        "caution": "Awadh fell for alleged misgovernment, not lapse; identify each revenue system by area, payer and whether demand was fixed.",
    },
    {
        "focus": "P01.H13 — 1857 and Social Reform",
        "recall": "Military spark joined political and economic grievances; Delhi, Kanpur, Lucknow, Jhansi, Bihar and Bareilly; Crown rule in 1858.",
        "caution": "Match reformer to institution and tribal revolt to leader: Sidhu-Kanhu Santhal, Birsa Munda Munda Ulgulan.",
    },
    {
        "focus": "P01.H14 — Freedom Struggle, Acts and Viceroys",
        "recall": "Congress and Swadeshi → revolutionary and Gandhian movements → provincial autonomy, Quit India, INA, Cabinet Mission and 1947.",
        "caution": "Surat split 1907, Lucknow reunion 1916, Dandi 1930, Gandhi-Irwin 1931, Poona Pact 1932; keep constitutional acts chronological.",
    },
]

