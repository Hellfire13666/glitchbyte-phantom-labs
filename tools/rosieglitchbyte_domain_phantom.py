#!/usr/bin/env python3
"""Domain Phantom search edition. Results stay in memory."""
import argparse
import shutil
import sys
import html
import json
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, urlopen

ROSE = r"""
         .-~~~-.   _
      .-'  .-.  '-(_)
    .'  .-'   '-.    '.
   /   /  .---.  \  .  \
  ;   ;  / .-. \  ;  \  ;
  |   \  \ '-' /  /  /  |
   \   '-.~~~.-'  .-'  /
    '.    '---'     _.'
      '-._______.-'
    __      \|/    __
   /  '---.  |  .-'  /
   '---.__ \ | / _.-'
          '\\|//'
             |/
            /|
           / '
""".strip("\n").splitlines()

SKULL = r"""
        .-========-.
      .'   _    _   '.
    .'   .' '──' '.   '.
   /    /          \    \
  /    |   ╲    ╱   |    \
 ;     | ▓██▌  ▐██▓ |     ;
 |     | ▀▀▀ /\ ▀▀▀ |     |
 |      \   /██\   /      |
 ;       '┐      ┌'       ;
  \       │┬┬┬┬┬┬│       /
   '.     └┴┴┴┴┴┴┘     .'
     '─.            .─'
     _.─'─.      .─'─._
  .─'      '────'      '─.
 /     ╱╱          ╲╲     \
'─────'              '─────'
""".strip("\n").splitlines()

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


def banner():
    width = min(115, shutil.get_terminal_size().columns - 1)
    if (width < 89 or
            (sys.stdout.encoding or "").lower() not in ("utf-8", "utf8")):
        if width >= 33 and (sys.stdout.encoding or "").lower() in ("utf-8", "utf8"):
            for line in SKULL:
                print(line.ljust(28).center(width))
        print("GLITCHBYTE LABS // DOMAIN PHANTOM")
        print("NEON INTEL // SEARCH EDITION")
        return
    pink, blue = "\033[38;2;255;56;166m", "\033[38;2;63;203;255m"
    background = "\033[48;2;8;8;19m"
    if not sys.stdout.isatty():
        pink = blue = background = ""
    reset = RESET if pink else ""
    panel = (width - 33) // 2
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
    for left, (ink, label), right in zip(ROSE, labels, SKULL):
        print(background + pink + left.ljust(28).center(panel) + ink + label.center(mid)
              + blue + right.ljust(28).center(panel) + reset)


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
