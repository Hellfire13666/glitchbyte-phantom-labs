#!/usr/bin/env python3
"""NEMESIS Signature: independent offline defensive learning companion."""
import argparse
import json
from pathlib import Path

LESSONS = [
  [
    "Cobalt Shield",
    "Recognize a fictional missing security header.",
    "Record the observation; recommend reviewing header configuration."
  ],
  [
    "Integrity Prism",
    "Compare two fictional file checksum labels.",
    "Different checksums indicate different content, not necessarily malicious alteration."
  ],
  [
    "Phantom Ledger",
    "Review an invented audit-log entry.",
    "Record its timestamp, source and stated event."
  ],
  [
    "Access Guardian",
    "A sample account has unnecessary administrator rights.",
    "Recommend least privilege and review authorized access."
  ],
  [
    "Patch Sentinel",
    "A fictional application has an overdue update.",
    "Verify the approved update and plan maintenance."
  ],
  [
    "Backup Shield",
    "A fictional backup has never been restored.",
    "Recommend an isolated restoration test."
  ],
  [
    "Evidence Vault",
    "A sample incident report lacks provenance.",
    "Record the missing source; do not assert unsupported facts."
  ],
  [
    "Privacy Prism",
    "A fictional report includes unnecessary personal data.",
    "Redact unnecessary personal data before sharing."
  ],
  [
    "Signal Matrix",
    "Two invented alerts have the same description.",
    "Check whether they duplicate the same event."
  ],
  [
    "False Positive",
    "A sample alert has no corroborating evidence.",
    "Keep the finding unconfirmed."
  ],
  [
    "Risk Compass",
    "Compare an invented low-impact issue with a critical service outage.",
    "Prioritize by impact, likelihood and business context."
  ],
  [
    "Recovery Beacon",
    "A fictional service is unavailable.",
    "Follow the approved recovery plan and document decisions."
  ],
  [
    "Dependency Guard",
    "A sample software inventory omits a dependency version.",
    "Request the version and record uncertainty."
  ],
  [
    "Configuration Atlas",
    "A fictional configuration differs from its approved baseline.",
    "Review the change with the responsible owner."
  ],
  [
    "Data Guardian",
    "A sample document lacks a sensitivity label.",
    "Determine its classification before distribution."
  ],
  [
    "Log Chronicle",
    "Arrange three fictional events in chronological order.",
    "Use stated timestamps and note inconsistent time zones."
  ],
  [
    "Report Forge",
    "Separate a fictional observation from a recommendation.",
    "Keep evidence and proposed actions distinct."
  ],
  [
    "Authorization Gate",
    "A laboratory exercise falls outside its approved scope.",
    "Stop and obtain authorization before continuing."
  ],
  [
    "Responsible Disclosure",
    "A fictional finding needs to reach its owner.",
    "Use the approved reporting channel and protect sensitive details."
  ],
  [
    "Final Nemesis",
    "Summarize a fictional defensive review.",
    "State evidence, limitations, priorities and recommended next steps."
  ]
]
def main():
    p = argparse.ArgumentParser(description="NEMESIS Signature offline learning lab")
    p.add_argument("--lesson", type=int, choices=range(1, 21), metavar="1-20")
    p.add_argument("--list", action="store_true")
    p.add_argument("--no-color", action="store_true")
    p.add_argument("--version", action="version", version="NEMESIS Signature Guest 1.0")
    a = p.parse_args()
    import sys
    color = sys.stdout.isatty() and not a.no_color
    def paint(s, code):
        return "\033[" + code + "m" + s + "\033[0m" if color else s
    print(paint("╔══════════════════════════════════════════════╗", "38;5;196"))
    print(paint("║   N E M E S I S  //  S I G N A T U R E      ║", "1;38;5;51"))
    print(paint("║   DEFEND  /  VERIFY  /  PRESERVE            ║", "38;5;118"))
    print(paint("╚══════════════════════════════════════════════╝", "38;5;196"))
    print("OFFLINE SECURITY ACADEMY | FICTIONAL DATA")
    def show(n):
        title, task, answer = LESSONS[n-1]
        print(paint(f"\n{n:02d} // {title.upper()}", "1;38;5;141"))
        print("MISSION:", task)
        print("REVIEW:", answer)
    if a.lesson:
        show(a.lesson)
        return
    for i, (title, _, _) in enumerate(LESSONS, 1):
        if (i-1)%5 == 0:
            print(paint("\nDECK " + str((i-1)//5+1), "38;5;51"))
        print(f"  {i:02d} // {title}")
    if a.list:
        return
    while True:
        try:
            choice = input("\nMission 01-20 | 0 exit: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if choice == "0":
            break
        if choice.isdigit() and 1 <= int(choice) <= 20:
            show(int(choice))
        else:
            print("Choose 01-20 or 0.")
if __name__ == "__main__":
    main()
