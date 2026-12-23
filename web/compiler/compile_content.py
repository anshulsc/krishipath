#!/usr/bin/env python3
"""
KrishiPath Content Compiler
---------------------------
Compiles the read-only ICAR T-3/T-4 (2026) study corpus in `book_build/` into
structured JSON, optimized WebP figures, auto-mined flashcards, CBT mock papers,
reference vaults, current affairs briefs, and a hybrid browser search index
inside `web/public/`.

Never modifies anything inside `book_build/`.
"""

import hashlib
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml
from PIL import Image

from expansions_p02_p03_p04 import (
    EXTRA_P03_LEAVES,
    EXTRA_P03_MCQS,
    EXTRA_P03_REVISION_ROWS,
)
from mains_depth_enrichments import (
    MAINS_DEEP_LEAVES,
    MAINS_DEEP_MCQS,
)

sys.path.insert(0, str(Path(__file__).resolve().parent / "textbook"))
from gk_history import (
    HISTORY_LEAVES,
    HISTORY_MCQS,
    HISTORY_REVISION_ROWS,
    HISTORY_TOPIC_PLANS,
)
from gk_polity_economy import (
    POLITY_ECON_LEAVES,
    POLITY_ECON_MCQS,
    POLITY_ECON_REVISION_ROWS,
    POLITY_ECON_TOPIC_PLANS,
)
from gk_geo_sci_static import (
    GEO_SCI_LEAVES,
    GEO_SCI_MCQS,
    GEO_SCI_REVISION_ROWS,
    GEO_SCI_TOPIC_PLANS,
)
from english_quant_exhaustive import (
    ENGLISH_LEAVES,
    ENGLISH_MCQS,
    ENGLISH_REVISION_ROWS,
    ENGLISH_TOPIC_PLANS,
)
from quant_elaborations import (
    QUANT_ELABORATIONS,
    QUANT_EXTRA_MCQS,
)
from agri_exhaustive import (
    AGRI_ELABORATIONS,
    AGRI_EXTRA_LEAVES,
    AGRI_EXTRA_MCQS,
    AGRI_EXTRA_TOPIC,
    AGRI_REVISION_ROWS,
)
from mains_tnau_icar_deep import (
    MAINS_LEAF_ELABORATIONS,
)
from deep_p01_p02 import DEEP_P01_P02
from deep_p03_p04 import DEEP_P03_P04
from deep_u01_u05 import DEEP_U01_U05
from deep_u06_u10 import DEEP_U06_U10
from deep_u11_u15 import DEEP_U11_U15
from deep_u16_u20 import DEEP_U16_U20
import afo_food
import afo_more_1
import afo_more_2
import afo_more_3
import afo_more_5
import afo_more_6
import afo_more_7
import afo_more_8
import afo_social_engg
import afo_u01_u02
import afo_u03
import afo_u05_u06
import afo_u10
import afo_u11
import afo_u12_u14
import afo_u15_u16
import full_agronomy
import full_diseases
import full_propagation
import full_seed
import full_tissue
import full_weather
import full_breeding
import full_soilfert
import full_biotech
import full_crops
import full_engineering
import full_postharvest
import full_water
import full_agribiz
import full_institutions
import full_laws
import afo_oneliners
import full_weeds
from main_facts_highlights import FLAGSHIP_MAIN_FACTS
from section_practice_part1 import SECTION_PRACTICE_MCQS_PART1
from section_practice_part2 import SECTION_PRACTICE_MCQS_PART2
from svg_map_p01_p02 import SVG_DIAGRAMS_P01_P02
from svg_map_p03_p04 import SVG_DIAGRAMS_P03_P04
from svg_map_u01_u10 import SVG_DIAGRAMS_U01_U10
from svg_map_u11_u20 import SVG_DIAGRAMS_U11_U20

ALL_SVG_DIAGRAMS: List[Dict[str, Any]] = (
    SVG_DIAGRAMS_P01_P02
    + SVG_DIAGRAMS_P03_P04
    + SVG_DIAGRAMS_U01_U10
    + SVG_DIAGRAMS_U11_U20
)
SVG_BY_LEAF: Dict[str, List[Dict[str, Any]]] = {}
for svg_spec in ALL_SVG_DIAGRAMS:
    SVG_BY_LEAF.setdefault(svg_spec["leafId"], []).append(svg_spec)

AFO_MODULES = (full_diseases, afo_u01_u02, afo_u03, afo_u05_u06, afo_u10, afo_u11, afo_u12_u14, afo_u15_u16, afo_food, afo_social_engg, full_tissue, full_propagation, full_seed, full_weeds, full_agronomy, full_weather, full_breeding, full_soilfert, full_biotech, full_crops, full_engineering, full_postharvest, full_water, full_agribiz, full_institutions, full_laws, afo_oneliners)
AFO_MORE_MODULES = (afo_more_1, afo_more_2, afo_more_3, afo_more_5, afo_more_6, afo_more_7, afo_more_8)
AFO_REPLACE: Dict[str, str] = {k: v for m in AFO_MODULES for k, v in m.AFO_REPLACE.items()}
AFO_APPEND: Dict[str, str] = {}
for _m in AFO_MODULES:
    for _lid, _text in _m.AFO_APPEND.items():
        AFO_APPEND[_lid] = AFO_APPEND.get(_lid, "") + _text
# More book material for a lesson: goes in before its one-liners; text after "%%" joins the one-liners.
for _m in AFO_MORE_MODULES:
    for _ids, _text in _m.AFO_MORE.items():
        _body, _, _lines = _text.partition("\n%%\n")
        for _lid in _ids:
            _head, _mark, _tail = AFO_REPLACE[_lid].rpartition("\n### One-liners")
            if not _mark:
                _head, _mark, _tail = _tail, "\n### One-liners", "\n"
            AFO_REPLACE[_lid] = f"{_head.rstrip()}\n\n{_body.strip()}\n{_mark}{_tail.rstrip()}\n{_lines.strip()}\n"

DEEP_CHAPTER_ELABORATIONS: Dict[str, str] = {
    **DEEP_P01_P02,
    **DEEP_P03_P04,
    **DEEP_U01_U05,
    **DEEP_U06_U10,
    **DEEP_U11_U15,
    **DEEP_U16_U20,
}

P01_EXHAUSTIVE_TOPIC_PLAN = [
    {
        "id": "P01.TA1",
        "letter": "A",
        "title": "General Awareness and Current Events",
        "leaf_order": ["P01.T01.S01", "P01.T01.S02"],
    },
    *HISTORY_TOPIC_PLANS,
    GEO_SCI_TOPIC_PLANS[0],
    GEO_SCI_TOPIC_PLANS[1],
    *POLITY_ECON_TOPIC_PLANS,
    GEO_SCI_TOPIC_PLANS[2],
]
P01_EXHAUSTIVE_LEAVES: Dict[str, Any] = {
    **HISTORY_LEAVES,
    **POLITY_ECON_LEAVES,
    **GEO_SCI_LEAVES,
}
P01_EXHAUSTIVE_MCQS: List[Dict[str, Any]] = (
    HISTORY_MCQS + POLITY_ECON_MCQS + GEO_SCI_MCQS
)
P01_EXHAUSTIVE_REVISION_ROWS: List[Dict[str, str]] = (
    HISTORY_REVISION_ROWS + POLITY_ECON_REVISION_ROWS + GEO_SCI_REVISION_ROWS
)
ALL_LEAF_ELABORATIONS: Dict[str, str] = {
    **QUANT_ELABORATIONS,
    **AGRI_ELABORATIONS,
    **MAINS_LEAF_ELABORATIONS,
}

REPO_ROOT = Path(__file__).resolve().parents[2]
BOOK_BUILD = REPO_ROOT / "book_build"
CHAPTERS_DIR = BOOK_BUILD / "04_chapters"
DESIGN_DIR = BOOK_BUILD / "06_design"
APPENDICES_DIR = BOOK_BUILD / "05_build" / "appendices"
SYLLABUS_FILE = BOOK_BUILD / "00_syllabus" / "syllabus_tree.yaml"
BOOKS_YAML = DESIGN_DIR / "books.yaml"
CA_SOURCES_DIR = DESIGN_DIR / "content" / "sources"

WEB_PUBLIC = REPO_ROOT / "web" / "public"
OUT_DATA = WEB_PUBLIC / "data"
OUT_CHAPTERS = OUT_DATA / "chapters"
OUT_FIGURES = WEB_PUBLIC / "figures"

# Reuse exact verified patterns from book_build/06_design/build.py
DEVA = re.compile(r"[ऀ-ॿ‌‍]+(?:[ \u00a0]+[ऀ-ॿ‌‍]+)*")
CITE = re.compile(r"[ \t]*\[((?=[^\]\[]*\b[A-Z][A-Z0-9]*-[A-Z0-9]+:p\d)[^\]\[]*)\](?![({])")
SINGLE = re.compile(r"\[single-source:[^\]]*\]")
LEAF_ID = re.compile(r"\b([PU]\d\d\.(?:T\d\d\.S\d\d[A-Z]?|[A-Z]\d\d))\b")
LEAF_HEAD = re.compile(r"^### ([PU]\d\d\.T\d\d\.S\d\d[A-Z]?)\s*[—–-]\s*(.+)$")
HINDI_TAIL = re.compile(r"^(.*?)\s*\(([^()]*[ऀ-ॿ][^()]*)\)\s*$")
FIGREF = re.compile(r"\b(Figs?\.)\s*(\d+\.\d+(?:\s*(?:–|-|,|and|to)\s*\d+\.\d+)*)")
PAIR = re.compile(r"(\d+)\.(\d+)")
IMGLINK = re.compile(r"(?<!!)\[([^\]]*)\]\([^)\s]+\.(?:png|jpe?g|svg|pdf)\)")
IMG = re.compile(r"^!\[(?P<alt>.*)\]\((?P<src>[^)\s]+)\)(?:\{(?P<attr>[^}]*)\})?\s*$", re.S)
OPTION = re.compile(r"^\s*(?:[-*]\s+)?\(?([A-D])[.)]\s+(.*?)\s*$")
PRACTICE_HEAD = re.compile(r"^(?:### Practice\s*(\d+)\b\s*(?:[—–-]\s*(.*))?|\*\*(\d+)\.\s*([^*]*?)\*\*\s*(.*))$")
PYQ_HEAD = re.compile(r"^(?:#{3,4}\s+|\*\*)(?:T3-)?2016[-\s]+Q0*(\d+)\b\s*(?:[—–-]\s*(.*?))?(?:\*\*)?\s*$")
ANSWER = re.compile(r"^\s*\**\s*(?:(?:official|final)[-\s]+)*(?:answer|key)(?:\s+outcome)?\s*:\s*(.*)$", re.I)
BOLD_LEAD = re.compile(r"^\*\*([^*]{2,140}?)\*\*\s*")
BOLD_TERM = re.compile(r"\*\*([^*\n]{2,70}?)\*\*")
TERM_HINDI = re.compile(r"^(.*?)\s*\(([^()]*[ऀ-ॿ][^()]*)\)$")

SECTION_KINDS = [
    ("coverage", r"^Coverage"),
    ("core", r"^Core notes"),
    ("topic", r"^[PU]\d\d\.T\d\d\b"),
    ("keyfacts", r"^key facts"),
    ("memory", r"^Mnemonics"),
    ("deeper", r"^T-4 depth"),
    ("pyq", r"^Mapped historical PYQs"),
    ("practice", r"^New exam-style practice MCQs"),
    ("revision", r"^Rapid revision"),
    ("sources", r"^Sources"),
]

LETTERS = "ABCD"

EXAM_RULES = {
    "name": "ICAR Centralized Combined Examination–2026",
    "posts": "Technical Assistant (T-3) & Senior Technical Assistant (T-4)",
    "group": "Field/Farm Technician & Laboratory Technician (Agriculture)",
    "mode": "Computer Based Test (CBT) · Objective MCQs · No Interview",
    "languages": "English & Hindi (except General English)",
    "prelims": {
        "title": "Paper-I: Preliminary Examination",
        "qualifying": True,
        "questions": 100,
        "maxMarks": 100,
        "minutes": 60,
        "right": 1,
        "wrong": 0.25,
        "qualifyingPct": {"UR": 30, "EWS/OBC": 25, "SC/ST/PwBD": 20},
        "sections": [
            {"unit": "P01", "title": "General Knowledge", "questions": 25, "marks": 25},
            {"unit": "P02", "title": "General English", "questions": 25, "marks": 25},
            {"unit": "P03", "title": "Quantitative Aptitude", "questions": 25, "marks": 25},
            {"unit": "P04", "title": "General Agriculture", "questions": 25, "marks": 25},
        ],
    },
    "mains": {
        "title": "Paper-II: Mains Examination",
        "qualifying": False,
        "questions": 100,
        "maxMarks": 300,
        "minutes": 120,
        "right": 3,
        "wrong": 1,
        "qualifyingPct": {"UR": 30, "EWS/OBC": 25, "SC/ST/PwBD": 20},
    },
}


def plain_text(md: str) -> str:
    s = CITE.sub("", md)
    s = SINGLE.sub("", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)(?:\{[^}]*\})?", " ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[*_`#>|]", " ", s)
    s = re.sub(r"\$\$?([^$]+)\$\$?", r" \1 ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def split_blocks(text: str) -> List[str]:
    blocks = []
    for b in re.split(r"\n[ \t]*\n", text.strip("\n")):
        b = b.strip("\n")
        if not b.strip():
            continue
        first, _, rest = b.partition("\n")
        if first.startswith("#") and rest.strip():
            blocks += [first, rest]
        else:
            blocks.append(b)
    return blocks


def parse_md_table(block: str) -> Optional[Dict[str, Any]]:
    lines = [ln.strip() for ln in block.strip().split("\n") if ln.strip()]
    if len(lines) < 2 or not lines[0].startswith("|"):
        return None
    if not re.match(r"^\|[\s:|-]+\|?$", lines[1]):
        return None

    def split_row(ln: str) -> List[str]:
        s = ln.strip()
        if s.startswith("|"):
            s = s[1:]
        if s.endswith("|"):
            s = s[:-1]
        return [c.strip() for c in s.split("|")]

    headers = split_row(lines[0])
    rows = [split_row(ln) for ln in lines[2:] if ln.startswith("|")]
    return {"headers": headers, "rows": rows}


def infer_figure_category(caption: str, unit_id: str) -> str:
    low = caption.lower()
    if any(k in low for k in ["map", "river", "drainage", "zone", "india", "geography", "physiography", "plateau"]):
        return "Maps & Zones"
    if any(k in low for k in ["soil", "horizon", "profile", "erosion", "terrace", "check dam", "watershed", "texture", "drip", "sprinkler", "irrigation"]):
        return "Soil & Water"
    if any(k in low for k in ["pest", "insect", "borer", "aphid", "weevil", "mite", "disease", "blight", "rust", "smut", "wilt", "mosaic", "rot", "weed", "symptom", "deficiency", "chlorosis", "purpling"]):
        return "Pests, Diseases & Symptoms"
    if any(k in low for k in ["tractor", "plough", "drill", "sprayer", "thresher", "engine", "pump", "machinery", "implement", "ergonomic", "sickle", "dryer", "solar", "biogas", "drone"]):
        return "Machinery & Engineering"
    if any(k in low for k in ["cell", "chromosome", "mitosis", "meiosis", "dna", "rna", "crispr", "pcr", "plasmid", "gene", "photosynthesis", "calvin", "c4", "krebs", "stomata", "nodul", "flower", "seed", "embryo", "tissue culture"]):
        return "Plant Science & Biotech"
    if any(k in low for k in ["triangle", "circle", "graph", "histogram", "pie chart", "prism", "cone", "cylinder", "sphere", "pyramid", "angle", "tangent"]):
        return "Math & Geometry"
    if any(k in low for k in ["food", "pasteur", "canning", "haccp", "microb", "bacteria", "fungi", "ferment", "nutrition", "packaging", "milk", "grain"]):
        return "Food & Lab"
    if unit_id in ("P03",):
        return "Math & Geometry"
    return "Crops & Systems"


class Compiler:
    def __init__(self):
        self.books_cfg = yaml.safe_load(BOOKS_YAML.read_text(encoding="utf-8"))
        self.tree = yaml.safe_load(SYLLABUS_FILE.read_text(encoding="utf-8"))
        self.palette = self.books_cfg["palette"]
        self.units = {u["id"]: u for u in self.tree["units"]}

        # Global maps: old chapter prefix (01..24) -> (book_id, volume, chapter_num, unit_id)
        self.fig_map: Dict[int, Tuple[str, int, int, str]] = {}
        self.leaf_map: Dict[str, Dict[str, Any]] = {}
        self.chapter_meta: Dict[str, Dict[str, Any]] = {}

        for bid, book in self.books_cfg["books"].items():
            for part in book["parts"]:
                for ch in part["chapters"]:
                    old = int(ch["file"][:2])
                    uid = ch["unit"]
                    accent_key = ch.get("accent") or part["accent"]
                    self.fig_map[old] = (bid, book["volume"], ch["number"], uid)
                    self.chapter_meta[uid] = {
                        "bookId": bid,
                        "volume": book["volume"],
                        "unitId": uid,
                        "number": ch["number"],
                        "file": ch["file"],
                        "title": ch["title"],
                        "subtitle": ch["subtitle"],
                        "accentKey": accent_key,
                        "accent": self.palette[accent_key],
                        "partNumeral": part.get("numeral"),
                        "partTitle": part.get("title") or book["paper"],
                        "partSubtitle": part.get("subtitle") or book["tagline"],
                        "officialTitle": self.units[uid]["title"],
                    }
                    leaves = [
                        (t_idx, t, lf)
                        for t_idx, t in enumerate(self.units[uid]["topics"])
                        for lf in t["leaves"]
                    ]
                    for k, (t_idx, topic, lf) in enumerate(leaves, 1):
                        self.leaf_map[lf["id"]] = {
                            "id": lf["id"],
                            "bookId": bid,
                            "volume": book["volume"],
                            "unitId": uid,
                            "chapterNum": ch["number"],
                            "sectionNum": f"{ch['number']}.{k}",
                            "topicLetter": "ABCDEFGH"[t_idx],
                            "topicId": topic["id"],
                            "topicTitle": topic["title"],
                            "title": lf["title"],
                            "visual": bool(lf.get("visual", False)),
                            "searchTerms": lf.get("search_terms", []),
                        }

        # Load supplementary content (exercises & mock1)
        ex_path = DESIGN_DIR / "content" / "prelims" / "exercises.yaml"
        self.exercises: Dict[str, List[Dict[str, Any]]] = (
            yaml.safe_load(ex_path.read_text(encoding="utf-8")) if ex_path.is_file() else {}
        )
        mock1_path = DESIGN_DIR / "content" / "prelims" / "mock1.yaml"
        self.prelims_mock1 = (
            yaml.safe_load(mock1_path.read_text(encoding="utf-8")) if mock1_path.is_file() else None
        )

        self.converted_figures: Dict[str, Dict[str, Any]] = {}
        self.all_figures_by_label: Dict[str, Dict[str, Any]] = {}
        self.all_practice_by_unit: Dict[str, List[Dict[str, Any]]] = {}
        self.all_pyqs_in_chapters: List[Dict[str, Any]] = []
        self.all_bilingual_terms: Dict[str, Dict[str, Any]] = {}
        self.all_flashcards: List[Dict[str, Any]] = []
        self.search_docs: List[Dict[str, Any]] = []
        self.svg_atlas_entries: List[Dict[str, Any]] = []

    def optimize_figure(self, src_path: Path, unit_hint: str) -> Dict[str, Any]:
        key = str(src_path.resolve())
        if key in self.converted_figures:
            return self.converted_figures[key]

        rel_subdir = unit_hint or src_path.parent.name
        out_dir = OUT_FIGURES / rel_subdir
        out_dir.mkdir(parents=True, exist_ok=True)

        stem = src_path.stem
        suffix = src_path.suffix.lower()

        if suffix == ".svg":
            dest = out_dir / src_path.name
            shutil.copy2(src_path, dest)
            info = {
                "url": f"./figures/{rel_subdir}/{src_path.name}",
                "width": 800,
                "height": 600,
            }
            self.converted_figures[key] = info
            return info

        dest = out_dir / f"{stem}.webp"
        with Image.open(src_path) as im:
            w, h = im.size
            max_w = 1280
            if w > max_w:
                new_h = int(round(h * (max_w / w)))
                im_resized = im.resize((max_w, new_h), Image.Resampling.LANCZOS)
                w, h = max_w, new_h
            else:
                im_resized = im

            if not dest.exists():
                if im_resized.mode in ("RGBA", "LA", "P"):
                    im_save = im_resized.convert("RGBA")
                else:
                    im_save = im_resized.convert("RGB")
                im_save.save(dest, "WEBP", quality=82, method=4)

        info = {
            "url": f"./figures/{rel_subdir}/{dest.name}",
            "width": w,
            "height": h,
        }
        self.converted_figures[key] = info
        return info

    def clean_inline(self, text: str, keep_cites: bool = False) -> str:
        s = text
        if not keep_cites:
            s = CITE.sub("", s)
            s = re.sub(r"\bphysical (?:PDF )?(?=pp?\.?\s?\d)", "", s)
            s = re.sub(r"`?pyq_?mapping\.csv`?", "the verified 2016 mapping", s)
            s = SINGLE.sub("*(single source)*", s)
        # Unwrap markdown links to figure images into plain text
        s = IMGLINK.sub(r"\1", s)
        # Rewrite Fig. X.Y references to renumbered chapter figures
        def repl_fig(m):
            word, nums = m.group(1), m.group(2)
            def one_pair(pm):
                old_ch, n = int(pm.group(1)), int(pm.group(2))
                if old_ch in self.fig_map:
                    bid, _, new_ch, uid = self.fig_map[old_ch]
                    return f"[{new_ch}.{n}](fig://{uid}/{new_ch}.{n})"
                return pm.group(0)
            return f"{word} " + PAIR.sub(one_pair, nums)
        s = FIGREF.sub(repl_fig, s)

        # Rewrite leaf IDs into internal links
        def repl_leaf(m):
            lid = m.group(1)
            if lid in self.leaf_map:
                info = self.leaf_map[lid]
                return f"[§{info['sectionNum']}](leaf://{lid})"
            return m.group(0)
        s = LEAF_ID.sub(repl_leaf, s)
        return s.strip()

    def extract_bilingual_terms(self, block: str, leaf_id: str, unit_id: str):
        for m in BOLD_TERM.finditer(block):
            inner = m.group(1).strip()
            hm = TERM_HINDI.match(inner)
            if hm:
                parts = [x.strip() for x in hm.group(2).split(";")]
                hindi = next((x for x in parts if DEVA.search(x)), "")
                term = hm.group(1).strip()
                extra = "".join(f" ({x})" for x in parts if not DEVA.search(x))
                full_term = f"{term}{extra}".strip()
                k = full_term.lower()
                if k not in self.all_bilingual_terms and hindi and len(full_term) <= 65:
                    self.all_bilingual_terms[k] = {
                        "term": full_term,
                        "hindi": hindi,
                        "leafId": leaf_id,
                        "unitId": unit_id,
                    }

    def parse_figure_block(self, block: str, unit_id: str, leaf_id: Optional[str]) -> Dict[str, Any]:
        m = IMG.match(block)
        if not m:
            raise ValueError(f"Unparsed image block in {unit_id}: {block[:80]}")
        alt, src = m.group("alt"), m.group("src")
        label, rest = None, alt
        lm = re.match(r"^\*\*(Figs?\.\s*(\d+)\.(\d+))[:.]?\*\*[:.]?\s*(.*)$", alt, re.S)
        if lm:
            old_ch, n = int(lm.group(2)), int(lm.group(3))
            if old_ch in self.fig_map:
                _, _, new_ch, _ = self.fig_map[old_ch]
                label = f"{new_ch}.{n}"
            else:
                label = f"{old_ch}.{n}"
            rest = lm.group(4)

        cm = re.search(
            r"\s(?=(?:\*\*)?(?:Sources?|Credit|Photo(?:graph)?s?|Image|Generated|Reproduced|"
            r"Redrawn|Adapted|Re-cropped|Cropped)\b)",
            rest,
        )
        desc, credit = (rest[:cm.start()], rest[cm.end():]) if cm else (rest, "")
        credit = re.sub(r"^\*\*Credit:\*\*\s*", "", credit)
        credit_clean = self.clean_inline(credit, keep_cites=False)
        credit_clean = re.sub(r";?\s*re-cropped from retained original evidence[^.;]*", "", credit_clean)
        credit_clean = re.sub(r";?\s*same asset as Fig\.\s*[\d.]+", "", credit_clean).strip().rstrip(".;,")

        path = (CHAPTERS_DIR / src).resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Missing figure file {src} ({path})")
        img_info = self.optimize_figure(path, unit_id)
        fig_id = path.stem

        fig_obj = {
            "type": "figure",
            "figId": fig_id,
            "figNum": label or fig_id,
            "url": img_info["url"],
            "width": img_info["width"],
            "height": img_info["height"],
            "caption": self.clean_inline(desc, keep_cites=False),
            "auditCaption": self.clean_inline(desc, keep_cites=True),
            "credit": credit_clean,
            "auditCredit": credit.strip(),
            "unitId": unit_id,
            "leafId": leaf_id,
            "category": infer_figure_category(desc, unit_id),
        }
        if label:
            self.all_figures_by_label[f"{unit_id}/{label}"] = fig_obj
        return fig_obj

    def detect_callout(self, block: str):
        if block.startswith("⚠"):
            body = re.sub(r"^⚠\s*\**[^:*]{0,40}:\**\s*", "", block)
            return "note", "Note on evidence", body, None
        m = re.match(r"^\*\*([^*]{2,120}?)[:.]?\*\*[:.]?\s*", block)
        if not m:
            return None
        lead, body = m.group(1).strip().rstrip(":."), block[m.end():]
        low = lead.lower()
        if low.startswith("worked") or (len(lead) <= 40 and re.search(r"\bworked\b", low)):
            title = re.sub(r"^worked(?:\s+(?:example|calculation))?\s*[—–:-]?\s*", "", lead, flags=re.I)
            title = title.strip("() ")
            return "worked", "Worked example", body, (title[:1].upper() + title[1:]) if title else None
        if len(lead) <= 95 and low.startswith(("memory aid", "mnemonic", "quick spotter", "mental splitting")):
            return "memo", "Memory Aid", body, None
        if len(lead) <= 95 and low.startswith((
            "key fact", "key exam", "takeaway", "remember", "core insight", "golden rule",
            "the golden", "policy milestone", "exam insight", "exam habit", "important rule",
            "key distinction", "critical exam distinction", "critical distinction",
            "helpful conversion", "four crucial", "five essential", "three core",
            "three classic", "instant combinatorial", "rule ",
        )):
            return "fact", lead, body, None
        if len(lead) > 40:
            return None
        if "trap" in low:
            return "trap", "Exam trap", body, None
        if low.startswith("caution"):
            return "trap", "Caution", body, None
        if low.startswith(("evidence boundary", "evidence limitation", "source-error")):
            return "note", "Note on evidence", body, None
        return None

    def parse_flow_blocks(
        self, blocks: List[str], unit_id: str, leaf_id: Optional[str], chapter_figs: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        out: List[Dict[str, Any]] = []
        i = 0
        while i < len(blocks):
            b = blocks[i]
            if leaf_id:
                self.extract_bilingual_terms(b, leaf_id, unit_id)

            if b == "[[end]]":  # ends a worked example whose next bullets are not part of it
                pass
            elif b.startswith(("### ", "#### ", "##### ")):
                if b.startswith("### ") or b.startswith("#### Deep"):
                    level = 3
                else:
                    level = 4
                raw = b.lstrip("#").strip()
                out.append({
                    "type": "heading",
                    "level": level,
                    "text": self.clean_inline(raw, False),
                    "auditText": self.clean_inline(raw, True),
                })
            elif b.startswith("!["):
                fig = self.parse_figure_block(b, unit_id, leaf_id)
                chapter_figs.append(fig)
                out.append(fig)
            elif (c := self.detect_callout(b)) is not None:
                kind, label, body, title = c
                clean_parts = [self.clean_inline(body, False)] if body.strip() else []
                audit_parts = [self.clean_inline(body, True)] if body.strip() else []
                if kind == "worked":
                    while i + 1 < len(blocks) and (
                        blocks[i + 1].startswith("$$")
                        or re.match(r"^\s*(?:[-*]|\d+\.)\s", blocks[i + 1])
                        or not clean_parts
                    ):
                        i += 1
                        clean_parts.append(self.clean_inline(blocks[i], False))
                        audit_parts.append(self.clean_inline(blocks[i], True))
                out.append({
                    "type": "callout",
                    "kind": kind,
                    "label": label,
                    "title": title,
                    "content": "\n\n".join(clean_parts),
                    "auditContent": "\n\n".join(audit_parts),
                    "leafId": leaf_id,
                })
            elif (tbl := parse_md_table(b)) is not None:
                out.append({
                    "type": "table",
                    "headers": [self.clean_inline(h, False) for h in tbl["headers"]],
                    "rows": [[self.clean_inline(c, False) for c in r] for r in tbl["rows"]],
                    "auditRows": [[self.clean_inline(c, True) for c in r] for r in tbl["rows"]],
                })
            elif b.startswith("$$") and b.endswith("$$"):
                out.append({
                    "type": "math",
                    "content": b.strip(),
                })
            else:
                out.append({
                    "type": "prose",
                    "content": self.clean_inline(b, False),
                    "auditContent": self.clean_inline(b, True),
                })
            i += 1
        return out

    def inject_main_facts_for_leaf(
        self,
        lid: str,
        parsed_blocks: List[Dict[str, Any]],
    ) -> None:
        if lid not in FLAGSHIP_MAIN_FACTS:
            return
        parsed_blocks.insert(0, {
            "type": "callout",
            "kind": "fact",
            "label": "Main Exam Facts at a Glance",
            "title": None,
            "content": self.clean_inline(FLAGSHIP_MAIN_FACTS[lid], False),
            "auditContent": self.clean_inline(FLAGSHIP_MAIN_FACTS[lid], True),
            "leafId": lid,
        })

    def inject_svg_diagrams_for_leaf(
        self,
        meta: Dict[str, Any],
        uid: str,
        lid: str,
        parsed_blocks: List[Dict[str, Any]],
        chapter_figs: List[Dict[str, Any]],
        next_fig_num: int,
    ) -> int:
        if lid not in SVG_BY_LEAF:
            return next_fig_num

        used_labels = {fg["figNum"] for fg in chapter_figs}
        for spec in SVG_BY_LEAF[lid]:
            svg_path = WEB_PUBLIC / "figures" / "svg" / spec["filename"]
            if not svg_path.is_file():
                raise FileNotFoundError(f"Missing SVG figure {svg_path}")

            fig_label = f"{meta['number']}.{next_fig_num}"
            while fig_label in used_labels:
                next_fig_num += 1
                fig_label = f"{meta['number']}.{next_fig_num}"
            next_fig_num += 1
            used_labels.add(fig_label)
            fig_obj = {
                "type": "figure",
                "figId": spec["figId"],
                "figNum": fig_label,
                "url": f"./figures/svg/{spec['filename']}",
                "width": int(spec.get("width", 920)),
                "height": int(spec.get("height", 540)),
                "caption": spec["caption"],
                "auditCaption": spec["caption"],
                "credit": spec.get("credit", "KrishiPath Editorial Visual Diagram"),
                "auditCredit": spec.get("credit", "KrishiPath Editorial Visual Diagram"),
                "unitId": uid,
                "leafId": lid,
                "category": spec.get("category") or infer_figure_category(spec["caption"], uid),
            }

            after_heading = spec.get("afterHeading", "").lower()
            heading_idx = next((
                idx for idx, block in enumerate(parsed_blocks)
                if after_heading
                and block["type"] == "heading"
                and after_heading in block["text"].lower()
            ), None)
            if heading_idx is None:
                insert_at = min(2, len(parsed_blocks))
            else:
                insert_at = heading_idx + 1
                if insert_at < len(parsed_blocks) and parsed_blocks[insert_at]["type"] == "prose":
                    insert_at += 1
            parsed_blocks.insert(insert_at, fig_obj)
            chapter_figs.append(fig_obj)
            self.svg_atlas_entries.append(fig_obj)
        return next_fig_num

    def parse_question_chunk(self, lines: List[str], qid: str, unit_id: str) -> Dict[str, Any]:
        lines = list(lines)
        a = next((k for k, ln in enumerate(lines) if ANSWER.match(ln)), None)
        if a is None:
            raise ValueError(f"{qid}: no answer line")
        opt_idx = [k for k, ln in enumerate(lines[:a]) if OPTION.match(ln)]
        options = [OPTION.match(lines[k]).groups() for k in opt_idx]
        if [o[0] for o in options] != ["A", "B", "C", "D"]:
            raise ValueError(f"{qid}: expected A-D, got {[o[0] for o in options]}")
        raw_stem = "\n".join(lines[:opt_idx[0]]).strip()

        # Check if stem contains an embedded figure or link to a figure
        stem_figure = None
        stem_clean_blocks = []
        for sb in split_blocks(raw_stem):
            if sb.startswith("!["):
                stem_figure = self.parse_figure_block(sb, unit_id, None)
            else:
                # Check if there is an image link like [Inspect Fig. 9.19](../03_figures/final/U05/U05-F019.png)
                ilm = re.search(r"\[[^\]]*\]\(([^)\s]+\.(?:png|jpe?g|svg))\)", sb)
                if ilm and stem_figure is None:
                    fpath = (CHAPTERS_DIR / ilm.group(1)).resolve()
                    if fpath.is_file():
                        img_info = self.optimize_figure(fpath, unit_id)
                        stem_figure = {
                            "figId": fpath.stem,
                            "url": img_info["url"],
                            "width": img_info["width"],
                            "height": img_info["height"],
                            "caption": "",
                        }
                stem_clean_blocks.append(self.clean_inline(sb, False))

        value = ANSWER.match(lines[a]).group(1)
        bolded = lines[a].lstrip().startswith("**") or value.startswith("**")
        value = re.sub(r"^[*:\s]+", "", value)
        if bolded:
            value = value.replace("**", "", 1)

        lm = re.match(r"^([A-D](?:\s*(?:,|and|&)\s*[A-D])*)(?![A-Za-z])[.)]?\s*", value)
        if lm:
            letter_raw, rest = lm.group(1), re.sub(r"^[\s.,;:*—–-]+", "", value[lm.end():])
            found_letters = re.findall(r"[A-D]", letter_raw)
            if len(found_letters) == 1:
                letter = found_letters[0]
                text = dict(options)[letter]
                if rest.startswith(text):
                    rest = rest[len(text):]
                answer_text = self.clean_inline(text, False)
            else:
                letter = "&".join(found_letters)
                answer_text = ""
        elif value.lower().startswith("open"):
            letter, rest, answer_text = "Open", value[4:], ""
            rest = re.sub(r"^\**", "", rest)
        else:
            raise ValueError(f"{qid}: cannot read answer '{value[:40]}'")

        rest = re.sub(r"^[\s.,;:*—–-]+", "", rest)
        more = "\n".join(lines[a + 1:]).strip()
        explanation = "\n\n".join(x for x in (rest.strip(), more) if x)

        # Find any leaf references mentioned in raw chunk
        leaf_refs = LEAF_ID.findall("\n".join(lines))

        return {
            "id": qid,
            "stem": "\n\n".join(stem_clean_blocks),
            "stemFigure": stem_figure,
            "options": [{"label": lbl, "text": self.clean_inline(txt, False)} for lbl, txt in options],
            "answer": letter,
            "answerText": answer_text,
            "explanation": self.clean_inline(explanation, False),
            "leafId": leaf_refs[0] if leaf_refs else None,
        }

    def compile_chapter(self, uid: str) -> Dict[str, Any]:
        meta = self.chapter_meta[uid]
        unit = self.units[uid]
        raw_text = (CHAPTERS_DIR / meta["file"]).read_text(encoding="utf-8").replace("\r\n", "\n")
        raw_text, _ = re.subn(r"\t(?=ext\{)", r"\\t", raw_text)

        lines = raw_text.split("\n")
        if not lines[0].startswith("# "):
            raise ValueError(f"{meta['file']}: first line is not '# '")

        sections, head, buf = [], None, []
        for ln in lines[1:]:
            if ln.startswith("## "):
                sections.append((head, "\n".join(buf)))
                head, buf = ln[3:].strip(), []
            else:
                buf.append(ln)
        sections.append((head, "\n".join(buf)))

        intro = sections[0][1].strip()
        parts: Dict[str, str] = {}
        core_bodies: List[str] = []
        for h, body in sections[1:]:
            kind = next((k for k, pat in SECTION_KINDS if re.match(pat, h, re.I)), None)
            if kind is None:
                raise ValueError(f"{meta['file']}: unknown section '## {h}'")
            if kind in ("core", "topic"):
                core_bodies.append(body)
            else:
                parts[kind] = body

        # Parse core notes into topics & leaves matching syllabus_tree order
        expected = [
            (t_idx, t, lf)
            for t_idx, t in enumerate(unit["topics"])
            for lf in t["leaves"]
        ]
        chapter_figs: List[Dict[str, Any]] = []
        leaves_data: List[Dict[str, Any]] = []
        current_leaf_blocks: List[str] = []
        current_leaf_meta = None
        next_svg_fig_num = 1

        def flush_leaf():
            nonlocal current_leaf_blocks, current_leaf_meta, next_svg_fig_num
            if current_leaf_meta is None:
                return
            lid = current_leaf_meta["id"]
            parsed_blocks = self.parse_flow_blocks(current_leaf_blocks, uid, lid, chapter_figs)
            if lid in ALL_LEAF_ELABORATIONS:
                elab_blocks = self.parse_flow_blocks(
                    split_blocks(ALL_LEAF_ELABORATIONS[lid]), uid, lid, chapter_figs
                )
                parsed_blocks.extend(elab_blocks)
            if lid in DEEP_CHAPTER_ELABORATIONS:
                deep_blocks = self.parse_flow_blocks(
                    split_blocks(DEEP_CHAPTER_ELABORATIONS[lid]), uid, lid, chapter_figs
                )
                parsed_blocks.extend(deep_blocks)
            if lid in AFO_REPLACE:
                # The book-style chapter replaces the general text. Each [[fig]] keeps one of the
                # lesson's figures, in order; figures without a place go before the last section.
                # [[fig:3]] takes the third figure of the lesson.
                all_figs = [b for b in parsed_blocks if b["type"] == "figure"]
                figs = list(all_figs)
                parsed_blocks = []
                for b in self.parse_flow_blocks(split_blocks(AFO_REPLACE[lid]), uid, lid, chapter_figs):
                    slot = re.fullmatch(r"\[\[fig(?::(\d+))?\]\]", b.get("content") or "")
                    if not slot:
                        parsed_blocks.append(b)
                    elif figs:
                        fig = all_figs[int(slot[1]) - 1] if slot[1] else figs[0]
                        figs.remove(fig)
                        parsed_blocks.append(fig)
                last = max(i for i, b in enumerate(parsed_blocks) if b["type"] == "heading")
                parsed_blocks[last:last] = figs
            elif lid in AFO_APPEND:
                parsed_blocks.extend(
                    self.parse_flow_blocks(split_blocks(AFO_APPEND[lid]), uid, lid, chapter_figs)
                )
            next_svg_fig_num = self.inject_svg_diagrams_for_leaf(
                meta, uid, lid, parsed_blocks, chapter_figs, next_svg_fig_num
            )
            self.inject_main_facts_for_leaf(lid, parsed_blocks)
            leaf_figs = [b for b in parsed_blocks if b["type"] == "figure"]
            # Estimate reading minutes (~170 wpm for technical material; include table words)
            wc = 0
            for b in parsed_blocks:
                if b["type"] == "table":
                    tbl_txt = " ".join(b.get("headers", [])) + " " + " ".join(
                        " ".join(r) for r in b.get("rows", [])
                    )
                    wc += len(plain_text(tbl_txt).split())
                else:
                    wc += len(plain_text(b.get("content", "") or b.get("text", "")).split())
            est_min = max(
                3 if (lid in ALL_LEAF_ELABORATIONS or lid in DEEP_CHAPTER_ELABORATIONS) else 2,
                min(32, math.ceil(wc / 170)),
            )

            # Attach Prelims exercises for this leaf if any
            leaf_ex = []
            for idx_e, q in enumerate(self.exercises.get(lid, []), 1):
                leaf_ex.append({
                    "id": f"ex-{lid}-{idx_e}",
                    "number": idx_e,
                    "kind": "exercise",
                    "topic": current_leaf_meta["title"],
                    "stem": self.clean_inline(q["q"], False),
                    "options": [{"label": LETTERS[i], "text": self.clean_inline(o, False)} for i, o in enumerate(q["opts"])],
                    "answer": q["ans"],
                    "answerText": self.clean_inline(q["opts"][LETTERS.index(q["ans"])], False),
                    "explanation": self.clean_inline(q["why"], False),
                    "leafId": lid,
                    "unitId": uid,
                    "bookId": meta["bookId"],
                })

            current_leaf_meta["blocks"] = parsed_blocks
            current_leaf_meta["figureCount"] = len(leaf_figs)
            current_leaf_meta["estimatedMinutes"] = est_min
            current_leaf_meta["wordCount"] = wc
            current_leaf_meta["exercises"] = leaf_ex
            leaves_data.append(current_leaf_meta)

            # Add traps and memory aids to auto-flashcards
            for b_idx, blk in enumerate(parsed_blocks):
                if blk["type"] == "callout" and blk["kind"] == "trap":
                    self.all_flashcards.append({
                        "id": f"fc-trap-{lid}-{b_idx}",
                        "deck": "exam-traps",
                        "unitId": uid,
                        "bookId": meta["bookId"],
                        "leafId": lid,
                        "sectionNum": current_leaf_meta["sectionNum"],
                        "front": f"Exam Trap in §{current_leaf_meta['sectionNum']} — {current_leaf_meta['title']}\n\nWhat is the key caution or look-alike distinction here?",
                        "back": blk["content"],
                        "tag": meta["title"],
                    })
                elif blk["type"] == "prose" and blk["content"].startswith("**Memory aid"):
                    self.all_flashcards.append({
                        "id": f"fc-memo-{lid}-{b_idx}",
                        "deck": "mnemonics",
                        "unitId": uid,
                        "bookId": meta["bookId"],
                        "leafId": lid,
                        "sectionNum": current_leaf_meta["sectionNum"],
                        "front": f"Memory Aid — {current_leaf_meta['title']}",
                        "back": blk["content"],
                        "tag": meta["title"],
                    })

            # Add leaf to browser RAG / search index
            searchable_prose = " ".join(
                plain_text(
                    b.get("content", "")
                    or b.get("text", "")
                    or b.get("caption", "")
                    or (" ".join(" ".join(r) for r in b.get("rows", [])) if b["type"] == "table" else "")
                )
                for b in parsed_blocks
            )
            self.search_docs.append({
                "id": f"leaf:{lid}",
                "kind": "leaf",
                "bookId": meta["bookId"],
                "unitId": uid,
                "chapterNum": meta["number"],
                "chapterTitle": meta["title"],
                "leafId": lid,
                "sectionNum": current_leaf_meta["sectionNum"],
                "title": current_leaf_meta["title"],
                "hindi": current_leaf_meta.get("hindi", ""),
                "keywords": " ".join(self.leaf_map[lid]["searchTerms"]),
                "body": searchable_prose[:9000],
            })
            current_leaf_blocks = []
            current_leaf_meta = None

        for b in split_blocks("\n\n".join(core_bodies)):
            m = LEAF_HEAD.match(b)
            if not m:
                current_leaf_blocks.append(b)
                continue
            flush_leaf()
            lid = m.group(1)
            k = len(leaves_data)
            if k >= len(expected) or expected[k][2]["id"] != lid:
                raise ValueError(f"{meta['file']}: leaf {lid} out of syllabus order at idx {k}")
            t_idx, topic, lf = expected[k]
            hm = HINDI_TAIL.match(m.group(2))
            title, hindi = (hm.group(1).strip(), hm.group(2).strip()) if hm else (m.group(2).strip(), "")
            current_leaf_meta = {
                "id": lid,
                "sectionNum": f"{meta['number']}.{k + 1}",
                "topicLetter": "ABCDEFGH"[t_idx],
                "topicId": topic["id"],
                "topicTitle": topic["title"],
                "title": self.clean_inline(title, False),
                "hindi": hindi,
                "visual": bool(lf.get("visual", False)),
            }
        flush_leaf()

        if len(leaves_data) != len(expected):
            raise ValueError(f"{meta['file']}: found {len(leaves_data)}/{len(expected)} leaves")

        # Inject exhaustive SSC-level & authentic TNAU/ICAR textbook lessons for Paper-I (P01..P04) + Mains overviews
        extra_leaves_map: Dict[str, Dict[str, Any]] = {
            "P01": P01_EXHAUSTIVE_LEAVES,
            "P02": ENGLISH_LEAVES,
            "P03": EXTRA_P03_LEAVES,
            "P04": AGRI_EXTRA_LEAVES,
        }
        for m_uid, m_spec in MAINS_DEEP_LEAVES.items():
            extra_leaves_map[m_uid] = {m_spec["id"]: m_spec}

        custom_topic_plans = None
        if uid == "P01":
            custom_topic_plans = P01_EXHAUSTIVE_TOPIC_PLAN
        elif uid == "P02":
            custom_topic_plans = ENGLISH_TOPIC_PLANS
        elif uid == "P03":
            extra_keys = list(extra_leaves_map[uid].keys())
            prefix_ids = [k for k in extra_keys if k.startswith("P03.T00.")]
            custom_topic_plans = [
                {
                    "id": "P03.T00",
                    "letter": "A",
                    "title": "Foundations and Quick Calculation Methods",
                    "leaf_order": prefix_ids,
                }
            ]
            for t_idx, orig_t in enumerate(unit["topics"], 1):
                orig_ids = [lf["id"] for lf in orig_t["leaves"]]
                extra_in_topic = [
                    k for k in extra_keys
                    if k.startswith(f"{orig_t['id']}.") and k not in orig_ids
                ]
                custom_topic_plans.append({
                    "id": orig_t["id"],
                    "letter": "ABCDEFGHIJ"[t_idx],
                    "title": orig_t["title"],
                    "leaf_order": orig_ids + extra_in_topic,
                })
        elif uid == "P04":
            custom_topic_plans = [AGRI_EXTRA_TOPIC]
            for t_idx, orig_t in enumerate(unit["topics"], 1):
                custom_topic_plans.append({
                    "id": orig_t["id"],
                    "letter": "ABCDEFGHIJ"[t_idx],
                    "title": orig_t["title"],
                    "leaf_order": [lf["id"] for lf in orig_t["leaves"]],
                })
        elif uid in MAINS_DEEP_LEAVES:
            mspec = MAINS_DEEP_LEAVES[uid]
            custom_topic_plans = [
                {
                    "id": f"{uid}.T00",
                    "letter": "A",
                    "title": mspec["topicTitle"],
                    "leaf_order": [mspec["id"]],
                }
            ]
            for t_idx, orig_t in enumerate(unit["topics"], 1):
                custom_topic_plans.append({
                    "id": orig_t["id"],
                    "letter": "ABCDEFGHIJ"[t_idx],
                    "title": orig_t["title"],
                    "leaf_order": [lf["id"] for lf in orig_t["leaves"]],
                })

        if uid in extra_leaves_map and custom_topic_plans is not None:
            by_id = {lf["id"]: lf for lf in leaves_data}
            extra_spec_dict = extra_leaves_map[uid]
            for lid, spec in extra_spec_dict.items():
                raw_blocks = split_blocks(AFO_REPLACE.get(lid, spec["markdown"]))
                parsed_blocks = self.parse_flow_blocks(raw_blocks, uid, lid, chapter_figs)
                if lid in DEEP_CHAPTER_ELABORATIONS and lid not in AFO_REPLACE:
                    deep_blocks = self.parse_flow_blocks(
                        split_blocks(DEEP_CHAPTER_ELABORATIONS[lid]), uid, lid, chapter_figs
                    )
                    parsed_blocks.extend(deep_blocks)
                if lid in AFO_APPEND and lid not in AFO_REPLACE:
                    parsed_blocks.extend(
                        self.parse_flow_blocks(split_blocks(AFO_APPEND[lid]), uid, lid, chapter_figs)
                    )
                next_svg_fig_num = self.inject_svg_diagrams_for_leaf(
                    meta, uid, lid, parsed_blocks, chapter_figs, next_svg_fig_num
                )
                self.inject_main_facts_for_leaf(lid, parsed_blocks)
                wc = 0
                for b in parsed_blocks:
                    if b["type"] == "table":
                        tbl_txt = " ".join(b.get("headers", [])) + " " + " ".join(
                            " ".join(r) for r in b.get("rows", [])
                        )
                        wc += len(plain_text(tbl_txt).split())
                    else:
                        wc += len(plain_text(b.get("content", "") or b.get("text", "")).split())
                est_min = max(3, min(32, math.ceil(wc / 170)))
                by_id[lid] = {
                    "id": lid,
                    "sectionNum": "",
                    "topicLetter": "",
                    "topicId": "",
                    "topicTitle": "",
                    "title": spec["title"],
                    "hindi": spec["hindi"],
                    "visual": bool(spec.get("visual", False)),
                    "blocks": parsed_blocks,
                    "figureCount": sum(1 for b in parsed_blocks if b["type"] == "figure"),
                    "estimatedMinutes": est_min,
                    "wordCount": wc,
                    "exercises": [],
                    "pyqCount": 0,
                }
                for b_idx, blk in enumerate(parsed_blocks):
                    if blk["type"] == "callout" and blk["kind"] == "trap":
                        self.all_flashcards.append({
                            "id": f"fc-trap-{lid}-{b_idx}",
                            "deck": "exam-traps",
                            "unitId": uid,
                            "bookId": meta["bookId"],
                            "leafId": lid,
                            "sectionNum": lid,
                            "front": f"Exam Trap — {spec['title']}\n\nWhat key distinction or trap should you watch out for?",
                            "back": blk["content"],
                            "tag": meta["title"],
                        })
                    elif blk["type"] == "prose" and blk["content"].startswith("**Memory aid"):
                        self.all_flashcards.append({
                            "id": f"fc-memo-{lid}-{b_idx}",
                            "deck": "mnemonics",
                            "unitId": uid,
                            "bookId": meta["bookId"],
                            "leafId": lid,
                            "sectionNum": lid,
                            "front": f"Memory Aid — {spec['title']}",
                            "back": blk["content"],
                            "tag": meta["title"],
                        })

            reordered_leaves = []
            sec_counter = 0
            for tplan in custom_topic_plans:
                for lid in tplan["leaf_order"]:
                    lf = by_id[lid]
                    sec_counter += 1
                    lf["sectionNum"] = f"{meta['number']}.{sec_counter}"
                    lf["topicLetter"] = tplan["letter"]
                    lf["topicId"] = tplan["id"]
                    lf["topicTitle"] = tplan["title"]
                    self.leaf_map[lid] = {
                        "id": lid,
                        "bookId": meta["bookId"],
                        "volume": meta["volume"],
                        "unitId": uid,
                        "chapterNum": meta["number"],
                        "sectionNum": lf["sectionNum"],
                        "topicLetter": tplan["letter"],
                        "topicId": tplan["id"],
                        "topicTitle": tplan["title"],
                        "title": lf["title"],
                        "visual": lf["visual"],
                        "searchTerms": extra_spec_dict.get(lid, {}).get("searchTerms", []),
                    }
                    for fc in self.all_flashcards:
                        if fc.get("leafId") == lid and fc.get("unitId") == uid:
                            fc["sectionNum"] = lf["sectionNum"]
                    if lid in extra_spec_dict:
                        searchable_prose = " ".join(
                            plain_text(
                                b.get("content", "")
                                or b.get("text", "")
                                or (" ".join(" ".join(r) for r in b.get("rows", [])) if b["type"] == "table" else "")
                            )
                            for b in lf["blocks"]
                        )
                        self.search_docs.append({
                            "id": f"leaf:{lid}",
                            "kind": "leaf",
                            "bookId": meta["bookId"],
                            "unitId": uid,
                            "chapterNum": meta["number"],
                            "chapterTitle": meta["title"],
                            "leafId": lid,
                            "sectionNum": lf["sectionNum"],
                            "title": lf["title"],
                            "hindi": lf.get("hindi", ""),
                            "keywords": " ".join(extra_spec_dict[lid].get("searchTerms", [])),
                            "body": searchable_prose[:9000],
                        })
                    else:
                        for sd in self.search_docs:
                            if sd.get("id") == f"leaf:{lid}":
                                sd["sectionNum"] = lf["sectionNum"]
                    reordered_leaves.append(lf)
            leaves_data = reordered_leaves

        # Key facts
        kf_raw = parts.get("keyfacts", "")
        kf_raw = re.sub(r"^(\|.*?)\bExam-qualified evidence\b", r"\g<1>What to remember", kf_raw, count=1, flags=re.M)
        key_facts = self.parse_flow_blocks(split_blocks(kf_raw), uid, None, chapter_figs)

        # Memory aids
        mem_blocks = self.parse_flow_blocks(split_blocks(parts.get("memory", "")), uid, None, chapter_figs)
        for m_idx, mb in enumerate(mem_blocks):
            txt = mb.get("content", "")
            if txt and len(txt) > 25:
                # Extract individual bullet lines if list, else whole block
                bullets = [ln.lstrip("-*• ").strip() for ln in txt.split("\n") if ln.strip().startswith(("-", "*", "•"))]
                items = bullets if bullets else [txt]
                for b_i, item in enumerate(items[:8]):
                    lead_m = re.match(r"^\*\*([^*]+)\*\*[:.\s—–-]*(.+)$", item, re.S)
                    if lead_m:
                        self.all_flashcards.append({
                            "id": f"fc-memo-{uid}-{m_idx}-{b_i}",
                            "deck": "mnemonics",
                            "unitId": uid,
                            "bookId": meta["bookId"],
                            "leafId": leaves_data[0]["id"],
                            "sectionNum": f"Ch.{meta['number']}",
                            "front": f"Memory Aid ({meta['title']}): {lead_m.group(1).strip()}",
                            "back": lead_m.group(2).strip(),
                            "tag": meta["title"],
                        })

        # T-4 deeper
        deeper_blocks = []
        if "deeper" in parts:
            raw_d = [
                b for b in split_blocks(parts["deeper"])
                if not b.startswith("This is optional editorial enrichment")
            ]
            deeper_blocks = self.parse_flow_blocks(raw_d, uid, None, chapter_figs)

        # Rapid revision card
        rev_blocks = self.parse_flow_blocks(split_blocks(parts.get("revision", "")), uid, None, chapter_figs)
        rev_rows = []
        for rb in rev_blocks:
            if rb["type"] == "table":
                for r_idx, row in enumerate(rb["rows"]):
                    if len(row) >= 2:
                        focus = row[0]
                        recall = row[1]
                        caution = row[2] if len(row) >= 3 else ""
                        rev_rows.append({"focus": focus, "recall": recall, "caution": caution})
                        self.all_flashcards.append({
                            "id": f"fc-rev-{uid}-{len(rev_rows)}",
                            "deck": "rapid-revision",
                            "unitId": uid,
                            "bookId": meta["bookId"],
                            "leafId": leaves_data[0]["id"],
                            "sectionNum": f"Ch.{meta['number']}",
                            "front": f"{meta['title']} — {plain_text(focus)}",
                            "back": recall + (f"\n\n**Caution:** {caution}" if caution else ""),
                            "tag": meta["title"],
                        })

        # Append expanded Rapid Revision rows & flashcards for Paper-I chapters
        extra_rev_map = {
            "P01": P01_EXHAUSTIVE_REVISION_ROWS,
            "P02": ENGLISH_REVISION_ROWS,
            "P03": EXTRA_P03_REVISION_ROWS,
            "P04": AGRI_REVISION_ROWS,
        }
        if uid in extra_rev_map:
            for erow in extra_rev_map[uid]:
                rev_rows.append(erow)
                self.all_flashcards.append({
                    "id": f"fc-rev-{uid}-{len(rev_rows)}",
                    "deck": "rapid-revision",
                    "unitId": uid,
                    "bookId": meta["bookId"],
                    "leafId": leaves_data[0]["id"],
                    "sectionNum": f"Ch.{meta['number']}",
                    "front": f"{meta['title']} — {plain_text(erow['focus'])}",
                    "back": erow["recall"] + (f"\n\n**Caution:** {erow['caution']}" if erow.get("caution") else ""),
                    "tag": meta["title"],
                })

        # Practice MCQs
        practice_mcqs = []
        prac_lines = parts.get("practice", "").split("\n")
        p_starts = [k for k, ln in enumerate(prac_lines) if PRACTICE_HEAD.match(ln)]
        for n, s in enumerate(p_starts):
            end = p_starts[n + 1] if n + 1 < len(p_starts) else len(prac_lines)
            pm = PRACTICE_HEAD.match(prac_lines[s])
            number = int(pm.group(1) or pm.group(3))
            topic = (pm.group(2) or pm.group(4) or "").strip().rstrip(":")
            chunk = ([pm.group(5)] if pm.group(5) else []) + prac_lines[s + 1:end]
            qid = f"prac-{uid}-{number}"
            q = self.parse_question_chunk(chunk, qid, uid)
            q["number"] = number
            q["topic"] = self.clean_inline(topic, False)
            q["kind"] = "practice"
            q["unitId"] = uid
            q["bookId"] = meta["bookId"]
            q["chapterTitle"] = meta["title"]
            # If no explicit leafId, match best leaf by topic keyword overlap
            if not q["leafId"]:
                q["leafId"] = self._infer_best_leaf(f"{topic} {q['stem']}", leaves_data)
            practice_mcqs.append(q)
        extra_mcq_map: Dict[str, List[Dict[str, Any]]] = {
            "P01": list(P01_EXHAUSTIVE_MCQS),
            "P02": list(ENGLISH_MCQS),
            "P03": list(EXTRA_P03_MCQS) + list(QUANT_EXTRA_MCQS),
            "P04": list(AGRI_EXTRA_MCQS),
        }
        for source_map in (
            MAINS_DEEP_MCQS,
            SECTION_PRACTICE_MCQS_PART1,
            SECTION_PRACTICE_MCQS_PART2,
        ):
            for k_uid, q_list in source_map.items():
                extra_mcq_map.setdefault(k_uid, []).extend(q_list)
        if uid in extra_mcq_map:
            base_n = len(practice_mcqs)
            for idx_ex, emcq in enumerate(extra_mcq_map[uid], 1):
                num_q = base_n + idx_ex
                raw_opts = emcq["options"]
                if raw_opts and isinstance(raw_opts[0], str):
                    norm_opts = [{"label": LETTERS[i], "text": str(o)} for i, o in enumerate(raw_opts)]
                else:
                    norm_opts = [{"label": str(o["label"]), "text": str(o["text"])} for o in raw_opts]
                raw_ans = str(emcq["answer"]).strip()
                if raw_ans in ("A", "B", "C", "D"):
                    ans_letter = raw_ans
                    ans_text = next((o["text"] for o in norm_opts if o["label"] == ans_letter), "")
                else:
                    matched = next((o for o in norm_opts if o["text"].strip() == raw_ans), None)
                    if matched is None:
                        raise ValueError(f"Unmatched MCQ answer in {uid} #{num_q}: {raw_ans!r}")
                    ans_letter = matched["label"]
                    ans_text = matched["text"]
                practice_mcqs.append({
                    "id": f"prac-{uid}-{num_q}",
                    "number": num_q,
                    "topic": emcq["topic"],
                    "stem": emcq["stem"],
                    "stemFigure": None,
                    "options": norm_opts,
                    "answer": ans_letter,
                    "answerText": ans_text,
                    "explanation": emcq["explanation"],
                    "leafId": emcq["leafId"],
                    "kind": "practice",
                    "unitId": uid,
                    "bookId": meta["bookId"],
                    "chapterTitle": meta["title"],
                })
        self.all_practice_by_unit[uid] = practice_mcqs

        # Mapped 2016 PYQs
        pyqs = []
        pyq_note = ""
        if "pyq" in parts:
            pyq_lines = parts["pyq"].split("\n")
            y_starts = [k for k, ln in enumerate(pyq_lines) if PYQ_HEAD.match(ln)]
            if y_starts:
                pyq_note = self.clean_inline("\n".join(pyq_lines[:y_starts[0]]).strip(), False)
            for n, s in enumerate(y_starts):
                end = y_starts[n + 1] if n + 1 < len(y_starts) else len(pyq_lines)
                ym = PYQ_HEAD.match(pyq_lines[s])
                qno = int(ym.group(1))
                chunk = pyq_lines[s + 1:end]
                if not any(OPTION.match(ln) or ANSWER.match(ln) for ln in chunk):
                    continue
                topic_raw = ym.group(2) or ""
                explicit_leaves = LEAF_ID.findall(topic_raw)
                topic = LEAF_ID.sub("", re.sub(r"\([^)]*\)", "", topic_raw))
                topic = re.sub(r"\b(?:nearest|direct)(?: mapping)?\b", "", topic, flags=re.I).strip(" ,;:—–-")
                qid = f"pyq2016-{uid}-Q{qno}"
                q = self.parse_question_chunk(chunk, qid, uid)
                # Clean boilerplate stem leads as in build.py
                kept = []
                for b in split_blocks(q["stem"]):
                    if re.match(r"^\*\*(?:Paper|Source)\b[^*]*:\*\*", b):
                        continue
                    b = BOLD_LEAD.sub("", b) if re.match(r"^\*\*[^*]*:\*\*", b) else b
                    fb = re.fullmatch(r"\*\*(.+)\*\*", b.strip(), re.S)
                    b = (fb.group(1) if fb else b).strip().strip("“”\"")
                    if b:
                        kept.append(b)
                q["stem"] = "\n\n".join(kept)
                q["number"] = qno
                q["qno"] = qno
                q["topic"] = topic
                q["kind"] = "pyq"
                q["unitId"] = uid
                q["bookId"] = meta["bookId"]
                q["chapterTitle"] = meta["title"]
                if explicit_leaves:
                    q["leafId"] = explicit_leaves[0]
                elif not q["leafId"]:
                    q["leafId"] = leaves_data[0]["id"]
                pyqs.append(q)
                self.all_pyqs_in_chapters.append(q)

        # Sources
        sources_list = []
        evidence_boundary = ""
        for b in split_blocks(parts.get("sources", "")):
            if b.startswith("**Evidence boundary"):
                evidence_boundary = self.clean_inline(b, False)
            elif b.startswith("- "):
                for ln in b.split("\n"):
                    ln = ln.strip()
                    if ln.startswith("- "):
                        item = ln[2:].strip()
                        sm = re.match(r"^\*\*([A-Z0-9-]+)\s*\(([^)]+)\)\.\*\*\s*(.+)$", item)
                        if sm:
                            sources_list.append({
                                "id": sm.group(1),
                                "meta": sm.group(2),
                                "text": sm.group(3),
                            })
                        else:
                            sources_list.append({"id": "", "meta": "", "text": item})

        # Count PYQs per leaf
        pyq_per_leaf: Dict[str, int] = {}
        for pq in pyqs:
            if pq.get("leafId"):
                pyq_per_leaf[pq["leafId"]] = pyq_per_leaf.get(pq["leafId"], 0) + 1
        for lf in leaves_data:
            lf["pyqCount"] = pyq_per_leaf.get(lf["id"], 0)

        # Group leaves by topic for UI
        topics_out = []
        if custom_topic_plans is not None:
            for tplan in custom_topic_plans:
                t_leaves = [lf for lf in leaves_data if lf["topicId"] == tplan["id"]]
                topics_out.append({
                    "id": tplan["id"],
                    "letter": tplan["letter"],
                    "title": tplan["title"],
                    "leaves": t_leaves,
                })
        else:
            for t_idx, topic in enumerate(unit["topics"]):
                t_leaves = [lf for lf in leaves_data if lf["topicId"] == topic["id"]]
                topics_out.append({
                    "id": topic["id"],
                    "letter": "ABCDEFGH"[t_idx],
                    "title": topic["title"],
                    "leaves": t_leaves,
                })

        raster_fig_labels = {
            fg["figNum"] for fg in chapter_figs if not fg["url"].endswith(".svg")
        }
        assigned_svg_labels = set()
        next_svg_fig_num = 1
        for fg in chapter_figs:
            if not fg["url"].endswith(".svg"):
                continue
            fig_label = f"{meta['number']}.{next_svg_fig_num}"
            while fig_label in raster_fig_labels or fig_label in assigned_svg_labels:
                next_svg_fig_num += 1
                fig_label = f"{meta['number']}.{next_svg_fig_num}"
            fg["figNum"] = fig_label
            assigned_svg_labels.add(fig_label)
            next_svg_fig_num += 1

        # Deduplicate chapter figures
        seen_f, unique_figs = set(), []
        for fg in chapter_figs:
            k = fg["figId"] + ":" + fg["figNum"]
            if k not in seen_f:
                seen_f.add(k)
                unique_figs.append(fg)

        return {
            **meta,
            "lead": self.clean_inline(intro, False),
            "auditLead": self.clean_inline(intro, True),
            "topics": topics_out,
            "keyFacts": key_facts,
            "memoryAids": mem_blocks,
            "deeper": deeper_blocks,
            "revisionCard": rev_rows,
            "revisionBlocks": rev_blocks,
            "practiceMcqs": practice_mcqs,
            "pyqNote": pyq_note,
            "pyqs": pyqs,
            "sources": sources_list,
            "evidenceBoundary": evidence_boundary,
            "figures": unique_figs,
            "stats": {
                "leaves": len(leaves_data),
                "figures": len(unique_figs),
                "practiceMcqs": len(practice_mcqs),
                "exercises": sum(len(lf["exercises"]) for lf in leaves_data),
                "pyqs": len(pyqs),
                "estimatedMinutes": sum(lf["estimatedMinutes"] for lf in leaves_data),
            },
        }

    def _infer_best_leaf(self, text: str, leaves_data: List[Dict[str, Any]]) -> str:
        tokens = set(re.findall(r"[a-z]{4,}", text.lower()))
        best_id = leaves_data[0]["id"]
        best_score = -1
        for lf in leaves_data:
            lt = set(re.findall(r"[a-z]{4,}", (lf["title"] + " " + lf["topicTitle"]).lower()))
            score = len(tokens & lt)
            if score > best_score:
                best_score = score
                best_id = lf["id"]
        return best_id

    def compile_vaults(self) -> Dict[str, Any]:
        # 1. Glossary
        glossary_rows = []
        g_text = (APPENDICES_DIR / "glossary.md").read_text(encoding="utf-8")
        for b in split_blocks(g_text):
            tbl = parse_md_table(b)
            if tbl:
                for row in tbl["rows"]:
                    if len(row) >= 5:
                        entry = {
                            "term": row[0],
                            "hindi": row[1],
                            "meaning": self.clean_inline(row[2], False),
                            "evidence": row[3],
                            "leafId": row[4].strip(),
                        }
                        glossary_rows.append(entry)
                        self.all_flashcards.append({
                            "id": f"fc-gloss-{len(glossary_rows)}",
                            "deck": "bilingual-terms",
                            "unitId": entry["leafId"][:3] if entry["leafId"] else "P04",
                            "bookId": "prelims" if entry["leafId"].startswith("P") else "mains",
                            "leafId": entry["leafId"],
                            "sectionNum": self.leaf_map.get(entry["leafId"], {}).get("sectionNum", ""),
                            "front": f"{entry['term']}\n({entry['hindi']})",
                            "back": entry["meaning"],
                            "tag": "Glossary",
                        })
                        self.search_docs.append({
                            "id": f"gloss:{len(glossary_rows)}",
                            "kind": "glossary",
                            "title": entry["term"],
                            "hindi": entry["hindi"],
                            "leafId": entry["leafId"],
                            "unitId": entry["leafId"][:3] if entry["leafId"] else "",
                            "body": entry["meaning"],
                        })

        # Add extra unique chapter bold bilingual terms to glossary index
        g_seen = {x["term"].lower() for x in glossary_rows}
        extra_bilingual = [
            v for k, v in sorted(self.all_bilingual_terms.items()) if k not in g_seen
        ]

        # 2. Abbreviations
        abbr_rows = []
        a_text = (APPENDICES_DIR / "abbreviations.md").read_text(encoding="utf-8")
        for b in split_blocks(a_text):
            tbl = parse_md_table(b)
            if tbl:
                for row in tbl["rows"]:
                    if len(row) >= 3:
                        abbr_rows.append({
                            "abbr": row[0],
                            "expansion": row[1],
                            "scope": self.clean_inline(row[2], False),
                            "evidence": row[3] if len(row) >= 4 else "",
                        })
                        self.search_docs.append({
                            "id": f"abbr:{len(abbr_rows)}",
                            "kind": "abbreviation",
                            "title": f"{row[0]} — {row[1]}",
                            "body": self.clean_inline(row[2], False),
                        })

        # 3. Formulas & Scientific Names
        formulas = []
        sci_names = []
        f_text = (APPENDICES_DIR / "formulas_scientific_names.md").read_text(encoding="utf-8")
        cur_cat = "General"
        for b in split_blocks(f_text):
            if b.startswith("## "):
                cur_cat = b[3:].strip()
                continue
            tbl = parse_md_table(b)
            if not tbl:
                continue
            if "scientific name" in " ".join(tbl["headers"]).lower():
                for row in tbl["rows"]:
                    if len(row) >= 3:
                        sci_names.append({
                            "group": row[0],
                            "commonName": row[1],
                            "scientificName": row[2].strip("* "),
                            "evidence": row[3] if len(row) >= 4 else "",
                        })
                        self.all_flashcards.append({
                            "id": f"fc-sci-{len(sci_names)}",
                            "deck": "formulas-scinames",
                            "unitId": "U16" if row[0] in ("Disease agent", "Insect pest") else "U02",
                            "bookId": "mains",
                            "leafId": "",
                            "sectionNum": row[0],
                            "front": f"Scientific name ({row[0]}): {row[1]}",
                            "back": f"*{row[2].strip('* ')}*",
                            "tag": row[0],
                        })
                        self.search_docs.append({
                            "id": f"sci:{len(sci_names)}",
                            "kind": "sciname",
                            "title": f"{row[1]} ({row[2].strip('* ')})",
                            "body": f"{row[0]} scientific name {row[1]} {row[2]}",
                        })
            else:
                for row in tbl["rows"]:
                    if len(row) >= 3:
                        formulas.append({
                            "category": cur_cat,
                            "name": row[0],
                            "formula": row[1],
                            "explanation": self.clean_inline(row[2], False),
                            "evidence": row[3] if len(row) >= 4 else "",
                        })
                        self.all_flashcards.append({
                            "id": f"fc-form-{len(formulas)}",
                            "deck": "formulas-scinames",
                            "unitId": "U05",
                            "bookId": "mains",
                            "leafId": "",
                            "sectionNum": cur_cat,
                            "front": f"Formula ({cur_cat}): {row[0]}",
                            "back": f"{row[1]}\n\n{self.clean_inline(row[2], False)}",
                            "tag": cur_cat,
                        })
                        self.search_docs.append({
                            "id": f"form:{len(formulas)}",
                            "kind": "formula",
                            "title": f"{row[0]} ({cur_cat})",
                            "body": f"{row[1]} {self.clean_inline(row[2], False)}",
                        })

        # Also include Prelims Quant formulas sheet
        qf_path = DESIGN_DIR / "content" / "prelims" / "formulas.md"
        quant_formulas_md = qf_path.read_text(encoding="utf-8") if qf_path.is_file() else ""
        quant_sections = []
        if quant_formulas_md:
            q_cur = None
            for b in split_blocks(quant_formulas_md):
                if b.startswith("## "):
                    q_cur = {"title": b[3:].strip(), "items": []}
                    quant_sections.append(q_cur)
                elif q_cur is not None:
                    q_cur["items"].append(self.clean_inline(b, False))

        # 4. Institutions
        inst_groups = []
        i_text = (APPENDICES_DIR / "institutions.md").read_text(encoding="utf-8")
        cur_grp = None
        for b in split_blocks(i_text):
            if b.startswith("## "):
                cur_grp = {"title": b[3:].strip(), "headers": [], "rows": []}
                inst_groups.append(cur_grp)
            elif (tbl := parse_md_table(b)) is not None and cur_grp is not None:
                cur_grp["headers"] = tbl["headers"]
                for r in tbl["rows"]:
                    clean_r = [self.clean_inline(c, False) for c in r]
                    cur_grp["rows"].append(clean_r)
                    if len(clean_r) >= 2:
                        self.all_flashcards.append({
                            "id": f"fc-inst-{len(self.all_flashcards)+1}",
                            "deck": "institutions-schemes",
                            "unitId": "P04",
                            "bookId": "prelims",
                            "leafId": "P04.T04.S01",
                            "sectionNum": cur_grp["title"][:24],
                            "front": f"{clean_r[0]} — Headquarters / Key Role?",
                            "back": f"**{clean_r[1]}**" + (f"\n\n{clean_r[2]}" if len(clean_r) > 2 else ""),
                            "tag": "Institutions",
                        })
                        self.search_docs.append({
                            "id": f"inst:{len(self.search_docs)+1}",
                            "kind": "institution",
                            "title": clean_r[0],
                            "body": " · ".join(clean_r[1:]),
                        })

        # 5. Varieties, Schemes & Important Dates
        vsd_groups = []
        v_text = (APPENDICES_DIR / "varieties_schemes_dates.md").read_text(encoding="utf-8")
        cur_v = None
        for b in split_blocks(v_text):
            if b.startswith("## "):
                cur_v = {"title": b[3:].strip(), "headers": [], "rows": [], "notes": []}
                vsd_groups.append(cur_v)
            elif (tbl := parse_md_table(b)) is not None and cur_v is not None:
                cur_v["headers"] = tbl["headers"]
                for r in tbl["rows"]:
                    clean_r = [self.clean_inline(c, False) for c in r]
                    cur_v["rows"].append(clean_r)
                    if len(clean_r) >= 3:
                        self.all_flashcards.append({
                            "id": f"fc-vsd-{len(self.all_flashcards)+1}",
                            "deck": "institutions-schemes",
                            "unitId": "P04",
                            "bookId": "prelims",
                            "leafId": "P04.T03.S07",
                            "sectionNum": cur_v["title"][:24],
                            "front": f"{clean_r[0]} ({cur_v['title']})",
                            "back": " · ".join(clean_r[1:4]),
                            "tag": "Schemes & Dates",
                        })
                        self.search_docs.append({
                            "id": f"vsd:{len(self.search_docs)+1}",
                            "kind": "scheme",
                            "title": clean_r[0],
                            "body": " · ".join(clean_r[1:]),
                        })
            elif cur_v is not None and not b.startswith("# "):
                cur_v["notes"].append(self.clean_inline(b, False))

        # 6. Picture Atlas
        atlas = []
        pa_text = (APPENDICES_DIR / "picture_atlas.md").read_text(encoding="utf-8")
        cur_unit, cur_topic, cur_leaf = "", "", ""
        entries = re.split(r"^##### ", pa_text, flags=re.M)
        # Track unit/topic/leaf headers before each entry
        cur_u_m = cur_t_m = cur_l_m = ""
        for chunk in entries:
            for ln in chunk.split("\n"):
                if ln.startswith("## "):
                    m_u = re.match(r"^## ([PU]\d\d)\s*[—–-]\s*(.+)$", ln)
                    if m_u:
                        cur_u_m = m_u.group(1)
                elif ln.startswith("### "):
                    cur_t_m = ln[4:].strip()
                elif ln.startswith("#### "):
                    m_l = re.match(r"^#### ([PU]\d\d\.T\d\d\.S\d\d)\s*[—–-]\s*(.+)$", ln)
                    if m_l:
                        cur_l_m = m_l.group(1)
            # Check if this chunk starts with a Figure ID like P01-F001, P03-G001, P04A-F001
            fm = re.match(r"^([A-Z0-9]+-[A-Z0-9]+)\s*[—–-]", chunk)
            if not fm:
                continue
            fig_id = fm.group(1)
            file_m = re.search(r"\*\*File:\*\*\s*`([^`]+)`", chunk)
            cap_m = re.search(r"\*\*Caption:\*\*\s*(.+)", chunk)
            cred_m = re.search(r"\*\*Source credit:\*\*\s*(.+)", chunk)
            if not file_m:
                continue
            fpath = (BOOK_BUILD / file_m.group(1)).resolve()
            if not fpath.is_file():
                continue
            uid = cur_u_m or fig_id[:3]
            img_info = self.optimize_figure(fpath, uid)
            caption = cap_m.group(1).strip() if cap_m else ""
            credit = cred_m.group(1).strip() if cred_m else ""
            cat = infer_figure_category(caption, uid)
            leaf_info = self.leaf_map.get(cur_l_m, {})
            item = {
                "figId": fig_id,
                "unitId": uid,
                "bookId": self.chapter_meta.get(uid, {}).get("bookId", "mains"),
                "chapterTitle": self.chapter_meta.get(uid, {}).get("title", uid),
                "leafId": cur_l_m,
                "sectionNum": leaf_info.get("sectionNum", ""),
                "leafTitle": leaf_info.get("title", ""),
                "url": img_info["url"],
                "width": img_info["width"],
                "height": img_info["height"],
                "caption": caption,
                "credit": credit,
                "category": cat,
            }
            atlas.append(item)
            self.search_docs.append({
                "id": f"fig:{fig_id}",
                "kind": "figure",
                "title": f"{fig_id} — {item['chapterTitle']}",
                "unitId": uid,
                "leafId": cur_l_m,
                "url": img_info["url"],
                "body": f"{caption} {item['leafTitle']} {cat}",
            })

        for fig in self.svg_atlas_entries:
            uid = fig["unitId"]
            lid = fig["leafId"]
            leaf_info = self.leaf_map.get(lid, {})
            item = {
                "figId": fig["figId"],
                "figNum": fig["figNum"],
                "unitId": uid,
                "bookId": self.chapter_meta[uid]["bookId"],
                "chapterTitle": self.chapter_meta[uid]["title"],
                "leafId": lid,
                "sectionNum": leaf_info.get("sectionNum", ""),
                "leafTitle": leaf_info.get("title", ""),
                "url": fig["url"],
                "width": fig["width"],
                "height": fig["height"],
                "caption": fig["caption"],
                "credit": fig["credit"],
                "category": fig["category"],
            }
            atlas.append(item)
            self.search_docs.append({
                "id": f"fig:{fig['figId']}",
                "kind": "figure",
                "title": f"{fig['figId']} — {item['chapterTitle']}",
                "unitId": uid,
                "leafId": lid,
                "url": fig["url"],
                "body": f"{fig['caption']} {item['leafTitle']} {fig['category']}",
            })

        # Add curated Picture-ID flashcards (every 2nd or high-value visual across atlas, ~120 cards)
        for idx_a, item in enumerate(atlas):
            if idx_a % 2 == 0 or item["category"] in ("Pests, Diseases & Symptoms", "Soil & Water", "Machinery & Engineering"):
                self.all_flashcards.append({
                    "id": f"fc-pic-{item['figId']}",
                    "deck": "picture-id",
                    "unitId": item["unitId"],
                    "bookId": item["bookId"],
                    "leafId": item["leafId"],
                    "sectionNum": f"§{item['sectionNum']}" if item["sectionNum"] else item["unitId"],
                    "front": f"Identify this {item['category']} diagram/specimen ({item['chapterTitle']}):",
                    "frontImage": item["url"],
                    "back": f"**{item['figId']}:** {item['caption']}\n\n*Topic:* {item['leafTitle']}",
                    "tag": item["category"],
                })

        # 7. Complete 2016 PYQ Bank (100 official questions)
        pyq_bank = self.parse_pyq_bank()

        return {
            "glossary": glossary_rows,
            "bilingualIndex": extra_bilingual,
            "abbreviations": abbr_rows,
            "formulas": formulas,
            "scientificNames": sci_names,
            "quantFormulas": quant_sections,
            "institutions": inst_groups,
            "varietiesSchemesDates": vsd_groups,
            "pictureAtlas": atlas,
            "pyqBank": pyq_bank,
        }

    def parse_pyq_bank(self) -> List[Dict[str, Any]]:
        text = (APPENDICES_DIR / "pyq_bank.md").read_text(encoding="utf-8")
        out = []
        cur_section = ""
        lines = text.split("\n")
        q_starts = []
        for idx, ln in enumerate(lines):
            if ln.startswith("## Section "):
                cur_section = ln[3:].strip()
            if re.match(r"^### (\d+)\.\s+", ln):
                q_starts.append((idx, cur_section))

        for i, (start_idx, sec_name) in enumerate(q_starts):
            end_idx = q_starts[i + 1][0] if i + 1 < len(q_starts) else len(lines)
            chunk = lines[start_idx:end_idx]
            hm = re.match(r"^### (\d+)\.\s+(.*)$", chunk[0])
            qno = int(hm.group(1))
            stem_lines = [hm.group(2).strip()]
            options = []
            meta_lines = []
            mode = "stem"
            for ln in chunk[1:]:
                if ln.startswith("## "):
                    break
                om = OPTION.match(ln)
                if om:
                    mode = "opts"
                    options.append({"label": om.group(1), "text": om.group(2).strip()})
                elif ln.startswith("**2016") or ln.startswith("**Final-key") or ln.startswith("**Caution") or ln.startswith("**Pointer"):
                    mode = "meta"
                    meta_lines.append(ln.strip())
                elif mode == "stem" and ln.strip():
                    stem_lines.append(ln.strip())
                elif mode == "meta" and ln.strip():
                    meta_lines.append(ln.strip())

            meta_blob = "\n".join(meta_lines)
            leaf_m = LEAF_ID.search(meta_blob)
            leaf_id = leaf_m.group(1) if leaf_m else ""
            key_m = re.search(r"\*\*Final-key outcome:\*\*\s*\*\*([^*]+)\*\*", meta_blob)
            raw_key = key_m.group(1).strip() if key_m else ""
            if raw_key.lower().startswith("open"):
                answer = "Open"
                answer_text = "Open (all-correct official key)"
            else:
                km = re.match(r"^([A-D](?:&[A-D])*)\s*(?:[—–-]\s*(.*))?$", raw_key)
                answer = km.group(1) if km else raw_key[:4]
                answer_text = (km.group(2) or "").strip() if km else ""

            caution_m = re.search(r"\*\*Caution:\*\*\s*(.+)", meta_blob)
            pointer_m = re.search(r"\*\*Pointer:\*\*\s*(.+)", meta_blob)

            entry = {
                "id": f"pyq2016-full-Q{qno}",
                "qno": qno,
                "section": sec_name,
                "stem": "\n".join(stem_lines).strip(),
                "options": options,
                "answer": answer,
                "answerText": answer_text,
                "caution": caution_m.group(1).strip() if caution_m else "",
                "pointer": pointer_m.group(1).strip() if pointer_m else "",
                "leafId": leaf_id,
                "unitId": leaf_id[:3] if leaf_id else "",
                "explanation": " ".join(x for x in [
                    f"Official ASRB Final Key (10 Jan 2017): {raw_key}.",
                    caution_m.group(1).strip() if caution_m else "",
                    pointer_m.group(1).strip() if pointer_m else "",
                ] if x),
            }
            out.append(entry)
            self.search_docs.append({
                "id": f"pyq:Q{qno}",
                "kind": "pyq",
                "title": f"2016 T-3 Q{qno} ({sec_name})",
                "leafId": leaf_id,
                "unitId": leaf_id[:3] if leaf_id else "",
                "body": f"{entry['stem']} {' '.join(o['text'] for o in options)} {answer_text}",
            })
        return out

    def compile_mocks(self, pyq_bank: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        mocks = []

        # 1. Prelims Full Mock 1 (from mock1.yaml)
        if self.prelims_mock1:
            mk = self.prelims_mock1
            passages = mk.get("passages", {})
            secs = []
            q_counter = 0
            for s in mk["sections"]:
                qs_out = []
                for q in s["questions"]:
                    q_counter += 1
                    qs_out.append({
                        "id": f"pm1-q{q_counter}",
                        "number": q_counter,
                        "stem": self.clean_inline(q["q"], False),
                        "options": [{"label": LETTERS[i], "text": self.clean_inline(o, False)} for i, o in enumerate(q["opts"])],
                        "answer": q["ans"],
                        "answerText": self.clean_inline(q["opts"][LETTERS.index(q["ans"])], False),
                        "explanation": self.clean_inline(q["why"], False),
                        "leafId": q.get("leaf", ""),
                        "passageId": q.get("passage"),
                        "unitId": q.get("leaf", "")[:3] if q.get("leaf") else f"P0{s['chapter']}",
                    })
                secs.append({
                    "title": s["title"],
                    "chapter": s["chapter"],
                    "questions": qs_out,
                })
            mocks.append({
                "id": "prelims-mock-1",
                "paper": "prelims",
                "title": "Paper-I Full CBT Mock 1",
                "subtitle": "Official 2026 Prelims Pattern · 4 Sections × 25 Qs · Evidence-Verified Keys",
                "badge": "Book-Verified",
                "questionsCount": q_counter,
                "minutes": 60,
                "right": 1,
                "wrong": 0.25,
                "passages": passages,
                "sections": secs,
            })

        # 1b. Paper-I Full CBT Mock 2 (SSC-Style Easy–Moderate Prelims, 4 × 25 Qs = 100 Qs)
        prelims_secs_meta = [
            ("P01", "General Knowledge", 1),
            ("P02", "General English", 2),
            ("P03", "Quantitative Aptitude", 3),
            ("P04", "General Agriculture", 4),
        ]
        if all(len(self.all_practice_by_unit.get(u, [])) >= 25 for u, _, _ in prelims_secs_meta):
            p2_secs = []
            p2_counter = 0
            for uid, stitle, ch_num in prelims_secs_meta:
                # Take the newest 25 SSC-style & accessible practice MCQs from each Paper-I chapter
                pool = self.all_practice_by_unit[uid][-25:]
                qs_out = []
                for q in pool:
                    p2_counter += 1
                    qs_out.append({
                        "id": f"pm2-q{p2_counter}",
                        "number": p2_counter,
                        "topic": q.get("topic", ""),
                        "stem": q["stem"],
                        "stemFigure": q.get("stemFigure"),
                        "options": q["options"],
                        "answer": q["answer"],
                        "answerText": q["answerText"],
                        "explanation": q["explanation"],
                        "leafId": q.get("leafId", ""),
                        "unitId": uid,
                    })
                p2_secs.append({
                    "title": stitle,
                    "chapter": ch_num,
                    "questions": qs_out,
                })
            mocks.append({
                "id": "prelims-mock-2",
                "paper": "prelims",
                "title": "Paper-I Full Mock Test 2 (SSC-Level Practice)",
                "subtitle": "Full SSC-Level Syllabus Coverage · 4 Sections × 25 Questions",
                "badge": "SSC-Level Mock",
                "questionsCount": p2_counter,
                "minutes": 60,
                "right": 1,
                "wrong": 0.25,
                "passages": {},
                "sections": p2_secs,
            })

        # 2. Auto-assembled Paper-II Mains Full CBT Mocks (3 balanced 100-Q papers across all 20 units!)
        mains_units = [f"U{i:02d}" for i in range(1, 21)]
        for mock_idx in range(3):
            secs_by_part: Dict[str, List[Dict[str, Any]]] = {}
            q_counter = 0
            for uid in mains_units:
                pool = self.all_practice_by_unit.get(uid, [])
                # Take non-overlapping slice of 5 questions per unit per mock
                start = mock_idx * 5
                chosen = pool[start:start + 5]
                if len(chosen) < 5 and pool:
                    # Wrap cleanly only if a chapter has fewer than 15 questions
                    need = 5 - len(chosen)
                    chosen = chosen + pool[:need]
                part_label = f"Part {self.chapter_meta[uid]['partNumeral']}: {self.chapter_meta[uid]['partTitle']}"
                secs_by_part.setdefault(part_label, [])
                for q in chosen:
                    q_counter += 1
                    secs_by_part[part_label].append({
                        "id": f"mm{mock_idx+1}-q{q_counter}",
                        "number": q_counter,
                        "topic": f"{self.chapter_meta[uid]['title']} · {q.get('topic', '')}".strip(" ·"),
                        "stem": q["stem"],
                        "stemFigure": q.get("stemFigure"),
                        "options": q["options"],
                        "answer": q["answer"],
                        "answerText": q["answerText"],
                        "explanation": q["explanation"],
                        "leafId": q.get("leafId", ""),
                        "unitId": uid,
                    })

            sections_list = [
                {"title": pname, "chapter": idx + 1, "questions": qlist}
                for idx, (pname, qlist) in enumerate(secs_by_part.items())
            ]
            mocks.append({
                "id": f"mains-mock-{mock_idx+1}",
                "paper": "mains",
                "title": f"Paper-II Mains Full CBT Mock {mock_idx+1}",
                "subtitle": "Official 2026 Mains Pattern · Balanced 5 Qs × All 20 Units · +3 / −1 Marking",
                "badge": "Book-Verified",
                "questionsCount": q_counter,
                "minutes": 120,
                "right": 3,
                "wrong": 1,
                "passages": {},
                "sections": sections_list,
            })

        # 3. Official 2016 Historical T-3 Paper (Playable CBT Archive)
        if pyq_bank:
            by_sec: Dict[str, List[Dict[str, Any]]] = {}
            for pq in pyq_bank:
                by_sec.setdefault(pq["section"] or "2016 Paper", []).append({
                    "id": pq["id"],
                    "number": pq["qno"],
                    "stem": pq["stem"],
                    "options": pq["options"],
                    "answer": pq["answer"],
                    "answerText": pq["answerText"],
                    "explanation": pq["explanation"],
                    "leafId": pq["leafId"],
                    "unitId": pq["unitId"],
                })
            mocks.append({
                "id": "pyq-2016-official",
                "paper": "prelims",
                "title": "2016 ICAR T-3 Official Paper (Code 01)",
                "subtitle": "Historical Single-Stage Exam (17 July 2016) · Official ASRB Final Key (10 Jan 2017)",
                "badge": "2016 PYQ Archive",
                "questionsCount": len(pyq_bank),
                "minutes": 120,
                "right": 1,
                "wrong": 0.25,
                "passages": {},
                "sections": [
                    {"title": sname, "chapter": idx + 1, "questions": qs}
                    for idx, (sname, qs) in enumerate(by_sec.items())
                ],
            })

        return mocks

    def compile_current_affairs(self) -> List[Dict[str, Any]]:
        if not CA_SOURCES_DIR.is_dir():
            return []

        cat_map = {
            "CA-A": ("Agriculture & Schemes", ["P04.T03.S07", "P01.T01.S02"]),
            "CA-AW": ("Awards & Honours", ["P01.T01.S02"]),
            "CA-B": ("Union Budget & Policy", ["P01.T02.S04", "P01.T01.S02"]),
            "CA-C": ("Culture & Governance", ["P01.T02.S02", "P01.T01.S02"]),
            "CA-EC": ("Economy & Trade", ["P01.T02.S04"]),
            "CA-EN": ("Environment & Climate", ["U01.T02.S02", "P01.T01.S01"]),
            "CA-E": ("Education & Research", ["P04.T04.S06", "P01.T02.S05"]),
            "CA-G": ("Governance & Polity", ["P01.T02.S04"]),
            "CA-I": ("India & International", ["P01.T02.S01", "P01.T01.S02"]),
            "CA-L": ("Acts, Bills & Regulation", ["P04.T05.S02", "P01.T02.S04"]),
            "CA-M": ("MSP, Missions & Markets", ["P04.T03.S07", "U07.T02.S02"]),
            "CA-N": ("National Highlights", ["P01.T01.S02"]),
            "CA-P": ("Policy & Programmes", ["P01.T02.S04", "P04.T03.S07"]),
            "CA-SP": ("Science, Space & Tech", ["P01.T02.S05", "U01.T03.S01"]),
            "CA-S": ("Schemes & Social Sector", ["P01.T01.S02", "U08.T02.S03"]),
            "CA-T": ("Technology & Digital Agri", ["P04.T03.S04", "P01.T02.S05"]),
            "CA-W": ("World & Neighbours", ["P01.T02.S01", "P01.T01.S02"]),
        }

        noise_prefixes = (
            "Press Release", "Skip to Content", "Accessibility", "Screen Reader",
            "Region", "PIB ", "Home", "Language", "Font Size", "Login", "Search",
            "Toggle", "Menu", "Follow us", "Copyright", "Website",
        )

        items = []
        for path in sorted(CA_SOURCES_DIR.glob("CA-*.txt")):
            raw = path.read_text(encoding="utf-8", errors="replace")
            lines = [ln.strip() for ln in raw.splitlines()]
            cid = path.stem
            url = ""
            fetched = "2026-12-14"
            body_lines = []
            for ln in lines:
                if ln.startswith("=== URL "):
                    url = ln[8:].strip()
                elif ln.startswith("=== fetched "):
                    fetched = ln[12:].strip()
                elif ln.startswith("==="):
                    continue
                elif ln and not any(ln.startswith(np) for np in noise_prefixes):
                    body_lines.append(ln)

            # Find meaningful title and clean text
            title = cid
            for ln in body_lines[:20]:
                if 20 <= len(ln) <= 180 and not ln.isupper():
                    title = ln
                    break
            clean_body = "\n".join(body_lines)
            if len(clean_body) < 80:
                continue

            prefix = next((p for p in sorted(cat_map.keys(), key=len, reverse=True) if cid.startswith(p)), "CA-N")
            category, linked_leaves = cat_map[prefix]
            excerpt = re.sub(r"\s+", " ", clean_body)[:380].strip()

            entry = {
                "id": cid,
                "category": category,
                "title": title,
                "url": url,
                "fetchedDate": fetched,
                "excerpt": excerpt,
                "content": clean_body[:5500],
                "linkedLeaves": linked_leaves,
                "sourceType": "Official 2026 PIB / Govt Archive",
            }
            items.append(entry)
            self.search_docs.append({
                "id": f"ca:{cid}",
                "kind": "current_affairs",
                "title": f"[2026 CA · {category}] {title}",
                "url": url,
                "body": clean_body[:2500],
            })
        return items

    def run(self):
        OUT_DATA.mkdir(parents=True, exist_ok=True)
        OUT_CHAPTERS.mkdir(parents=True, exist_ok=True)
        OUT_FIGURES.mkdir(parents=True, exist_ok=True)

        print("Compiling 24 chapters from book_build/04_chapters/...")
        compiled_chapters: Dict[str, Dict[str, Any]] = {}
        manifest_books: Dict[str, Any] = {}

        for bid, book in self.books_cfg["books"].items():
            parts_out = []
            for part in book["parts"]:
                chs_out = []
                for ch in part["chapters"]:
                    uid = ch["unit"]
                    cdata = self.compile_chapter(uid)
                    compiled_chapters[uid] = cdata
                    (OUT_CHAPTERS / f"{uid}.json").write_text(
                        json.dumps(cdata, ensure_ascii=False), encoding="utf-8"
                    )
                    chs_out.append({
                        "unitId": uid,
                        "number": cdata["number"],
                        "title": cdata["title"],
                        "subtitle": cdata["subtitle"],
                        "officialTitle": cdata["officialTitle"],
                        "accentKey": cdata["accentKey"],
                        "accent": cdata["accent"],
                        "stats": cdata["stats"],
                        "topics": [
                            {
                                "id": t["id"],
                                "letter": t["letter"],
                                "title": t["title"],
                                "leaves": [
                                    {
                                        "id": lf["id"],
                                        "sectionNum": lf["sectionNum"],
                                        "title": lf["title"],
                                        "hindi": lf["hindi"],
                                        "estimatedMinutes": lf["estimatedMinutes"],
                                        "figureCount": lf["figureCount"],
                                        "pyqCount": lf["pyqCount"],
                                        "exerciseCount": len(lf["exercises"]),
                                        "visual": lf["visual"],
                                    }
                                    for lf in t["leaves"]
                                ],
                            }
                            for t in cdata["topics"]
                        ],
                    })
                parts_out.append({
                    "numeral": part.get("numeral"),
                    "title": part.get("title") or book["paper"],
                    "subtitle": part.get("subtitle") or book["tagline"],
                    "accentKey": part.get("accent") or book["accent"],
                    "accent": self.palette[part.get("accent") or book["accent"]],
                    "chapters": chs_out,
                })
            manifest_books[bid] = {
                "id": bid,
                "volume": book["volume"],
                "title": book["title"],
                "paper": book["paper"],
                "tagline": book["tagline"],
                "blurb": book["blurb"],
                "accentKey": book["accent"],
                "accent": self.palette[book["accent"]],
                "parts": parts_out,
            }

        print("Compiling reference vaults & Picture Atlas...")
        vaults = self.compile_vaults()
        (OUT_DATA / "vaults.json").write_text(json.dumps(vaults, ensure_ascii=False), encoding="utf-8")

        print("Assembling CBT Mocks (Prelims Mock 1 + 3 Mains Full Mocks + 2016 Official PYQ)...")
        mocks = self.compile_mocks(vaults["pyqBank"])
        (OUT_DATA / "mocks.json").write_text(json.dumps(mocks, ensure_ascii=False), encoding="utf-8")

        print("Compiling 2026 Current Affairs archive...")
        ca_items = self.compile_current_affairs()
        (OUT_DATA / "current_affairs.json").write_text(json.dumps(ca_items, ensure_ascii=False), encoding="utf-8")

        print("Writing auto-mined Flashcard decks...")
        deck_meta = [
            {"id": "rapid-revision", "title": "Rapid Revision Cards", "subtitle": "Night-before recall rows from all 24 chapters", "accent": "field", "icon": "zap"},
            {"id": "exam-traps", "title": "Exam Traps & Cautions", "subtitle": "High-frequency negative-marking traps", "accent": "food", "icon": "alert"},
            {"id": "mnemonics", "title": "Memory Aids & Mnemonics", "subtitle": "Structured mnemonics with expansions", "accent": "amber", "icon": "brain"},
            {"id": "bilingual-terms", "title": "English ↔ Hindi Glossary", "subtitle": "Key bilingual agricultural & science terms", "accent": "indigo", "icon": "languages"},
            {"id": "formulas-scinames", "title": "Formulas & Scientific Names", "subtitle": "Core equations, crops, weeds, pests & pathogens", "accent": "plant", "icon": "sigma"},
            {"id": "institutions-schemes", "title": "Institutions, Schemes & Dates", "subtitle": "ICAR/CGIAR headquarters, Acts, MSP & observances", "accent": "farm", "icon": "landmark"},
            {"id": "picture-id", "title": "Picture-ID Visual Deck", "subtitle": "Diagrams, soil profiles, symptoms, pests & implements", "accent": "protect", "icon": "image"},
        ]
        flashcards_payload = {"decks": deck_meta, "cards": self.all_flashcards}
        (OUT_DATA / "flashcards.json").write_text(json.dumps(flashcards_payload, ensure_ascii=False), encoding="utf-8")

        print("Writing client-side Hybrid Search & RAG index...")
        (OUT_DATA / "search_index.json").write_text(json.dumps(self.search_docs, ensure_ascii=False), encoding="utf-8")

        # Build flat leaf lookup for manifest
        total_practice = sum(c["stats"]["practiceMcqs"] for c in compiled_chapters.values())
        total_exercises = sum(c["stats"]["exercises"] for c in compiled_chapters.values())
        total_leaves = sum(c["stats"]["leaves"] for c in compiled_chapters.values())

        manifest = {
            "exam": EXAM_RULES,
            "palette": self.palette,
            "books": manifest_books,
            "stats": {
                "chapters": len(compiled_chapters),
                "leaves": total_leaves,
                "prelimsLeaves": sum(c["stats"]["leaves"] for u, c in compiled_chapters.items() if u.startswith("P")),
                "mainsLeaves": sum(c["stats"]["leaves"] for u, c in compiled_chapters.items() if u.startswith("U")),
                "practiceMcqs": total_practice,
                "exercises": total_exercises,
                "pyqs": len(vaults["pyqBank"]),
                "mockTests": len(mocks),
                "figures": len(vaults["pictureAtlas"]),
                "flashcards": len(self.all_flashcards),
                "currentAffairs": len(ca_items),
                "glossaryTerms": len(vaults["glossary"]) + len(vaults["bilingualIndex"]),
            },
        }
        (OUT_DATA / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")

        print("\n=== KrishiPath Compilation Complete ===")
        for k, v in manifest["stats"].items():
            print(f"  {k:18s}: {v}")
        print(f"  search_docs       : {len(self.search_docs)}")
        print(f"  optimized_figures : {len(self.converted_figures)}")


if __name__ == "__main__":
    Compiler().run()
