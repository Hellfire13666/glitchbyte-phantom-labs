#!/usr/bin/env python3
"""DORKREIGN educational guest edition: manual topic links only."""
import argparse
from urllib.parse import urlencode

def main():
    parser = argparse.ArgumentParser(description="DORKREIGN educational topic link preview")
    parser.add_argument("topic", nargs="*")
    parser.add_argument("--manual-only", action="store_true", help="Preview links without fetching")
    args = parser.parse_args()
    print("=== DORKREIGN // TOXIC INDEX ===")
    print("EDUCATIONAL GUEST EDITION | MANUAL PREVIEW")
    try:
        topic = " ".join(args.topic).strip() or input("Educational topic: ").strip()
    except (EOFError, KeyboardInterrupt):
        return
    if not topic or not all(c.isalnum() or c.isspace() or c in "-'.,()" for c in topic):
        parser.error("Enter an ordinary educational topic, without search operators.")
    print("QUERY:", topic)
    for name, base in (("BRAVE", "https://search.brave.com/search"), ("DUCKDUCKGO", "https://duckduckgo.com/"), ("GOOGLE", "https://www.google.com/search")):
        print(name, base + "?" + urlencode({"q": topic}))
    print("Manual links only. No requests, browser launch or saved files.")

if __name__ == "__main__":
    main()
