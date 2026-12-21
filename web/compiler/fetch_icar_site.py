#!/usr/bin/env python3
"""Map icar.org.in into web/public/data/icar_site.json: its pages by section with their text, and its institutes.

Starts from ICAR's own site map and reads each section's pages. Run daily by
.github/workflows/deploy-pages.yml, or by hand: python3 web/compiler/fetch_icar_site.py
Titles and text are ICAR's own; nothing is generated. Exits non-zero, leaving the previous file
untouched, when the site cannot be read.
"""
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

from fetch_icar import SITE, get, text_of

OUT = Path(__file__).resolve().parents[1] / "public/data/icar_site.json"
LINK = re.compile(r'<a[^>]*href="([^"]*)"[^>]*>(.*?)</a>', re.S)
# Menu items under these have pages of their own, so each is a section.
PARENTS = {"Divisions", "Units"}
NOT_STUDY = re.compile(r"shebox|/(form|quicktabs)/|/(feedback|help|sitemap)$|policy$|disclaimer|terms-|helpline|\?")
PRIVATE = re.compile(r"\S+\[(?:at|dot)\]\S*|(?:\+?91[- ]?)?\b\d{2,5}[- ]\d{6,8}(?:[-/]\d+)*\b|\b\d{8,11}\b")


def menu(page: str) -> list[tuple[str, str, str]]:
    """(section, title, address) for every item of the site map."""
    items, above, title = [], [], ""
    start = page.index("sitemap-plugin--menu")
    for tag in re.finditer(r"<ul>|</ul>|" + LINK.pattern, page[start : page.index('class="region ', start)], re.S):
        if tag[0] == "<ul>":
            above.append(title)
        elif tag[0] == "</ul>":
            above.pop()
        else:
            title = text_of(tag[2])
            parents = [p for p in above if p]
            section = title if not parents or parents[0] in PARENTS else parents[0]
            if tag[1]:
                items.append((section, title, tag[1]))
    return items


def content(page: str) -> str:
    start = page.index(">", page.index('class="region region-content')) + 1
    return page[start : page.index('<div class="region ', start)]


def words(fragment: str) -> str:
    text = PRIVATE.sub("", text_of(re.sub(r"<(script|style|form)\b.*?</\1>", " ", fragment, flags=re.S)))
    return "" if "website is being updated" in text or "No data found" in text else re.sub(r"\s+", " ", text)


def heading(page: str) -> str:
    return text_of(re.search(r"<title>(.*?)</title>", page, re.S)[1]).split(" | ")[0]


def institutes(page: str) -> list[dict]:
    found = []
    for table in re.findall(r"<table.*?</table>", content(page), re.S):
        kind = re.sub(r"\s*\(\d+\)", "", text_of(re.findall(r"<th.*?</th>", table, re.S)[1]))
        for row in re.findall(r"<tr>.*?</tr>", table, re.S):
            cells = re.findall(r"<td.*?</td>", row, re.S)
            link = LINK.search(row)
            if len(cells) > 3 and link:
                found.append({"title": text_of(cells[1]), "section": "Institutes", "url": link[1], "text": f"{text_of(cells[2])}. {kind}. {text_of(cells[3])}"})
    return found


def main() -> None:
    top = [(s, t, a) for s, t, a in menu(get("/en/sitemap")) if a != "/en" and not NOT_STUDY.search(a)]
    section_of = {a: s for s, _, a in reversed(top) if a.startswith("/en/")}
    section_of["/en/institutes"] = "About Us"
    with ThreadPoolExecutor(6) as pool:
        pages = dict(zip(section_of, pool.map(get, section_of)))
        inner = {}
        for address, page in pages.items():
            root = "/".join(address.split("/")[:3])
            for link, _ in LINK.findall(page):
                link = link.removeprefix(SITE).rstrip("/")
                if link.startswith(root) and link not in section_of and not NOT_STUDY.search(link) and "." not in link:
                    inner[link] = section_of[address]
        pages |= dict(zip(inner, pool.map(get, inner)))
    section_of |= inner

    title_of = {a: t for _, t, a in reversed(top)}
    entries, seen = [], set()
    for address, page in pages.items():
        text = words(content(page))
        if text and text in seen:  # the same page under a second address
            continue
        seen.add(text)
        title = heading(page)
        entries.append({"title": title_of[address] if address in title_of and len(title) > 80 else title, "section": section_of[address], "url": SITE + address, "text": "" if title == "Contact" else text})
    order = list(dict.fromkeys(s for s, _, _ in top))
    entries.sort(key=lambda e: order.index(e["section"]))
    entries += institutes(pages["/en/institutes"])
    footer = get("/en/sitemap").split('class="region region-important-link', 1)[1].split('<div class="region ', 1)[0]
    related = {a: t for _, t, a in top if a.startswith("http")} | {a: text_of(t) for a, t in LINK.findall(footer) if a.startswith("http")}
    entries += [{"title": t, "section": "Related sites", "url": a, "text": ""} for a, t in related.items()]
    assert len(entries) > 200, f"only {len(entries)} entries: the ICAR page layout has changed"
    OUT.write_text(json.dumps({"checked": date.today().isoformat(), "pages": entries}, ensure_ascii=False, indent=0) + "\n")
    print(f"{len(entries)} entries, {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
