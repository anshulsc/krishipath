#!/usr/bin/env python3
"""Fetch research news from icar.org.in into web/public/data/icar_feed.json.

Run daily by .github/workflows/deploy-pages.yml, or by hand: python3 web/compiler/fetch_icar.py
Every entry is ICAR's own headline, opening lines, date and link; nothing is generated.
Exits non-zero, leaving the previous file untouched, when the site cannot be read.
"""
import html
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime
from pathlib import Path

SITE = "https://icar.org.in"
OUT = Path(__file__).resolve().parents[1] / "public/data/icar_feed.json"
NEWS_PAGES = 25
STORY_PAGES = 6
NOTE_CHARS = 600

# ICAR posts several items a day, most of them visits, pledges and training days. Keep the ones an
# exam asks about: a variety, technology, launch, licence or collaboration.
KEEP = re.compile(
    r"\b(variet\w+|hybrids?|genom\w+|gene|breed(s|ing)?|vaccines?|develop(s|ed)|releas(es|ed)|launch(es|ed)|"
    r"mou|collaborat\w+|commercialis\w+|commercializ\w+|licen[cs]\w+|patent\w*|breakthrough|unveils?|"
    r"centre of excellence|gi[- ]tag\w*|technology|first)\b",
    re.I,
)
DROP = re.compile(
    r"\b(training|workshop|pledge|swachh?ta|visits?|celebrat\w+|foundation day|webinar|seminar|webcast|"
    r"awareness|meeting|winter school|addresses|empowers|organi[sz]es|reviews|charts|publication|coffee table)\b",
    re.I,
)


def get(path: str) -> str:
    """The ICAR name server drops lookups now and then, so retry before giving up."""
    for attempt in range(4):
        try:
            req = urllib.request.Request(SITE + path, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as res:
                return res.read().decode("utf-8")
        except OSError:
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))
    raise AssertionError("unreachable")


def text_of(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def listing(path: str) -> list[tuple[str, str, str]]:
    """(link, headline, date) per row. ICAR prints a date for success stories but none for news posts."""
    rows = []
    for tr in re.findall(r"<tr>.*?</tr>", get(path), re.S):
        link = re.search(r'views-field-title"><a href="([^"]+)"[^>]*>(.*?)</a>', tr, re.S)
        if link:
            when = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})', tr)
            rows.append((link[1], text_of(link[2]), when[1] if when else ""))
    assert rows, f"no rows on {path}: the ICAR page layout has changed"
    return rows


DATELINE = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?(?:\s*[-–]\s*\d{1,2}(?:st|nd|rd|th)?)?\s+([A-Z][a-z]+),?\s+(20\d\d)\b")


def dateline(text: str) -> str:
    """'1 December 2026, Nagaland' near the top of a news post, as an ISO date; '' if there is none."""
    found = DATELINE.search(text[:400])
    if not found:
        return ""
    try:
        when = datetime.strptime(" ".join(found.groups()), "%d %B %Y").date()
    except ValueError:  # not a month name
        return ""
    return when.isoformat() if when <= date.today() else ""


def article(entry: tuple[str, str, str]) -> dict | None:
    href, title, when = entry
    page = get(href)
    body = re.search(r"<article.*?</article>", page, re.S)
    assert body, f"no article on {href}: the ICAR page layout has changed"
    paragraphs = [text_of(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", body.group(0), re.S)]
    paragraphs = [p for p in paragraphs if len(p) > 60 and not p.startswith("(Source")]
    if not paragraphs:
        return None  # a photo-only post
    note = ""
    for p in paragraphs:
        if note and len(note) + len(p) > NOTE_CHARS:
            break
        note = f"{note} {p}".strip()
    return {"title": title, "url": SITE + href, "date": when or dateline(text_of(body.group(0))), "note": note}


def main() -> None:
    pages = [f"/en/news-highlights?page={i}" for i in range(NEWS_PAGES)]
    pages += [f"/en/success-stories?page={i}" for i in range(STORY_PAGES)]
    with ThreadPoolExecutor(4) as pool:
        entries = {row[0]: row for rows in pool.map(listing, pages) for row in rows}
        wanted = [e for e in entries.values() if KEEP.search(e[1]) and not DROP.search(e[1])]
        found = [a for a in pool.map(article, wanted) if a]

    # The same story is sometimes posted twice under two addresses.
    items = list({a["title"].lower(): a for a in found}.values())
    items.sort(key=lambda a: a["date"], reverse=True)
    assert len(items) >= 10, f"only {len(items)} items: check the filters against the live site"
    OUT.write_text(
        json.dumps({"checked": date.today().isoformat(), "items": items}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"{len(items)} of {len(entries)} ICAR posts -> {OUT.name}")


if __name__ == "__main__":
    main()
