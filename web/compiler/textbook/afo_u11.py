"""AFO-book style chapter: plant breeding and biotechnology (U11, Prelims lesson P04.T01.S08).

Same conventions as full_diseases.py. Main sources: ICAR e-Course texts GPBR112, GBPR211, GPBR212,
GPBR311 (www.eagri.org) and U11*-*.txt, P04A-021 in book_build/01_sources/text.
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
}
AFO_APPEND = {}
