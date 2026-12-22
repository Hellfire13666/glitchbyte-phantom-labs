#!/usr/bin/env python3
"""Domain Phantom search edition. Results stay in memory."""
import argparse
import base64
import shutil
import sys
import zlib
import html
import json
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, urlopen

# Two 36 x 32 RGB details from the original 04_domain_phantom cover.
ROSIE, PHANTOM = (
    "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"
    "LDK1T/jG5wPjs0Uje8rGZ2zt/fZE5v8AoH2fEw=="
), (
    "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"
)

PINK, CYAN, RESET = "\033[95m", "\033[96m", "\033[0m"
PAGE = 100


def clean(value):
    plain = re.sub(r"<[^>]*>", " ", html.unescape(str(value or "")))
    return " ".join("".join(c if c.isprintable() else " " for c in plain).split())


def fetch(base, **params):
    req = Request(base + "?" + urlencode(params), headers={
        "User-Agent": "DomainPhantom/3.0 (https://github.com/Hellfire13666/glitchbyte-phantom-labs)"
    })
    with urlopen(req, timeout=10) as response:
        data = response.read(6_000_001)
    if len(data) > 6_000_000:
        raise ValueError("response too large")
    return data


def news(query):
    root = ET.fromstring(fetch("https://news.google.com/rss/search",
                               q=query, hl="en-US", gl="US", ceid="US:en"))
    for item in root.findall(".//item"):
        yield (item.findtext("title"), item.findtext("link"),
               item.findtext("pubDate"), item.findtext("description"))


def wiki(query):
    data = json.loads(fetch("https://en.wikipedia.org/w/api.php", action="query",
                            format="json", list="search", srsearch=query, srlimit=300))
    for x in data["query"]["search"]:
        yield (x["title"], "https://en.wikipedia.org/?curid=" + str(x["pageid"]),
               x.get("timestamp", "")[:10], x.get("snippet"))


def papers(query):
    data = json.loads(fetch("https://api.crossref.org/works", query=query,
                            rows=300, select="title,URL,published,container-title"))
    for x in data["message"]["items"]:
        date = x.get("published", {}).get("date-parts", [[]])[0]
        yield ((x.get("title") or [""])[0], x.get("URL"), "-".join(map(str, date)),
               (x.get("container-title") or [""])[0])


def archive(query):
    data = json.loads(fetch("https://archive.org/advancedsearch.php", q=query,
                            output="json", rows=300, **{"fl[]": "identifier,title,date,creator"}))
    for x in data["response"]["docs"]:
        yield (x.get("title"), "https://archive.org/details/" + quote(x["identifier"], safe=""),
               x.get("date"), x.get("creator"))


SOURCES = {"News": news, "Wikipedia": wiki, "Crossref": papers, "Internet Archive": archive}


def collect(name, query):
    try:
        rows = []
        for title, link, date, snippet in SOURCES[name](query):
            title, link = clean(title), clean(link)
            parsed = urlsplit(link)
            if title and parsed.scheme in ("https", "http") and parsed.hostname:
                rows.append((name, title, link, clean(date), clean(snippet)[:260]))
        return rows, ""
    except Exception as exc:
        return [], clean(exc) or type(exc).__name__


def search(query, names):
    groups = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = [(name, pool.submit(collect, name, query)) for name in names]
        for name, job in jobs:
            rows, error = job.result()
            print(name, "—", error or str(len(rows)) + " results")
            groups.append(rows)
    results, seen, titles = [], set(), set()
    for batch in zip_longest(*groups):
        for row in batch:
            if not row:
                continue
            key = row[2].split("#")[0]
            title = row[1].casefold()
            if key not in seen and title not in titles:
                seen.add(key)
                titles.add(title)
                results.append(row)
    terms = set(re.findall(r"\w+", query.casefold()))
    def relevance(row):
        words = set(re.findall(r"\w+", row[1].casefold()))
        return (len(words & terms), int("news" in terms and row[0] == "News"))
    return sorted(results, key=relevance, reverse=True)


GREENS = tuple(f"\033[38;5;{code}m" for code in (154, 118, 82, 46, 48, 84, 120, 156))


def display(rows, page):
    start = page * PAGE
    for number, (source, title, link, date, snippet) in enumerate(rows[start:start+PAGE], start+1):
        green = GREENS[(number - 1) % len(GREENS)]
        print(f"\n{green}{number}  {title}\n  {source}  {date}")
        if snippet and snippet != title:
            print(" ", snippet)
        print(" ", link + RESET)
    print(f"\n{GREENS[0]}{len(rows)} unique results • Page {page+1}/{(len(rows)+PAGE-1)//PAGE}{RESET}")


def portrait(encoded, width):
    pixels = zlib.decompress(base64.b64decode(encoded))
    def color(x, y):
        offset = (y * 36 + int((x + .5) * 36 / width)) * 3
        return ";".join(map(str, pixels[offset:offset+3]))
    for y in range(0, 32, 2):
        yield "".join(f"\033[38;2;{color(x,y)};48;2;{color(x,y+1)}m▀"
                      for x in range(width)) + RESET


def banner():
    width = min(115, shutil.get_terminal_size().columns - 1)
    if (not sys.stdout.isatty() or width < 69 or
            (sys.stdout.encoding or "").lower() not in ("utf-8", "utf8")):
        print("GLITCHBYTE LABS // DOMAIN PHANTOM")
        print("NEON INTEL // SEARCH EDITION")
        return
    pink, blue = "\033[38;2;255;56;166m", "\033[38;2;63;203;255m"
    panel = min(36, (width - 33) // 2)
    mid = width - 2 * panel
    labels = [
        (blue, "───  GLITCHBYTE LABS  ───"),
        (pink, ""), (pink, "R O S I E G L I T C H B Y T E"),
        (pink, ""), (pink, "╱╱  D O M A I N  ╱╱"),
        (blue, "P  H  A  N  T  O  M"), (blue, ""),
        (blue, "─────╮  ╱╲    ╱╲  ╭─────"),
        (pink, "     ╰─╯  ╲╱╲╱  ╰─╯     "),
        (blue, ""), (blue, "N E O N   I N T E L"),
        (pink, "SEARCH EDITION"), (pink, ""),
        (blue, "TERMINAL ONLY"),
        (blue, "NO SAVED REPORTS"), (pink, "━━━━━━━━━━━━━━━━━━━━━━━━━"),
    ]
    for left, (ink, label), right in zip(portrait(ROSIE, panel), labels,
                                         portrait(PHANTOM, panel)):
        print(left + ink + label.center(mid) + RESET + right)


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    banner()
    while True:
        print("\n[1] All sources   [2] News   [3] Wikipedia   [4] Crossref   [5] Internet Archive   [00] Exit")
        choice = input("PHANTOM ❯ ").strip().lower()
        if choice in ("0", "00", "q", "exit"):
            return
        if choice.lstrip("0") not in ("1", "2", "3", "4", "5"):
            continue
        index = int(choice)
        names = list(SOURCES) if index == 1 else [list(SOURCES)[index-2]]
        query = input("SEARCH ❯ ").strip()
        if not query:
            continue
        print("Searching", ", ".join(names), flush=True)
        rows = search(query, names)
        if not rows:
            print("No results returned. Check source messages above.")
            continue
        page = 0
        display(rows, page)
        while True:
            cmd = input("[N] Next  [P] Previous  [Enter] New search  [00] Exit ❯ ").strip().lower()
            if cmd in ("q", "00", "exit"):
                return
            if not cmd:
                break
            if cmd == "n" and (page+1)*PAGE < len(rows):
                page += 1
            elif cmd == "p" and page:
                page -= 1
            else:
                print("Page unavailable")
                continue
            display(rows, page)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
