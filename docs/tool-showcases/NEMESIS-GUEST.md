# 👑 NEMESIS // SIGNATURE SECURITY LAB

**GLITCHBYTE PHANTOM LABS · DEFEND / VERIFY / PRESERVE**

```text
╔══════════════════════════════════════════════╗
║   N E M E S I S  //  S I G N A T U R E        ║
╚══════════════════════════════════════════════╝
```

## 🔥 Original NEMESIS v1.0.4

The original application runs inside its own Python virtual environment. Its existing executable is `Nemesis` (capital N). The owner verified its help command on December 1, 2026.

For an existing installation, replace the example directory with the location of your own environment. No activation is required.

### 01 // COMMAND CODEX

```bash
"$HOME/YOUR-NEMESIS-ENV/bin/Nemesis" --help
```

### 02 // ORIGINAL BANNER

```bash
"$HOME/YOUR-NEMESIS-ENV/bin/Nemesis" --banner
```

### 03 // TERMINAL RECEIPT

```bash
"$HOME/YOUR-NEMESIS-ENV/bin/Nemesis" --help | tee nemesis-reference.txt
```

Saves the original command menu to a local text file. An existing file with that name will be replaced.

### 04 // VERSION CHECK

```bash
"$HOME/YOUR-NEMESIS-ENV/bin/python" -m pip show nemesis-scan
```

Displays installed package metadata, including its version.

The banner option is documented in the original help. These recipes do not initiate a scan. This page does not install or redistribute the original engine.

---

## 🛡️ Signature guest edition

A separate offline defensive-security learning companion, with twenty fictional missions and a color terminal. It is not the original NEMESIS scanning engine.

### 📦 EASY FOUR

Linux / Ubuntu WSL. Requires Git and Python 3.

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-nemesis" &&
cd "$HOME/glitchbyte-guest-nemesis/guest-install/nemesis" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" nemesis
```

### 📋 ONE PASTE

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-nemesis" && (cd "$HOME/glitchbyte-guest-nemesis/guest-install/nemesis" && sh install.sh) && PATH="$HOME/.local/bin:$PATH" nemesis
```

### ⚡ START

```bash
nemesis
```

Choose a mission from 01–20. Enter 0 to quit.

### 🧪 Optional sandbox

From the guest application directory, with Python venv support installed:

```bash
sh sandbox.sh
```

This runs the same lessons in a disposable virtual environment, without installing a launcher. It is not an operating-system security boundary.

## 🎮 Twenty Signature missions

### 🔴 01 // COBALT SHIELD

Recognize a fictional missing security header.

```bash
nemesis --lesson 1
```

**Review:** Record the observation; recommend reviewing header configuration.

### 🔴 02 // INTEGRITY PRISM

Compare two fictional file checksum labels.

```bash
nemesis --lesson 2
```

**Review:** Different checksums indicate different content, not necessarily malicious alteration.

### 🔴 03 // PHANTOM LEDGER

Review an invented audit-log entry.

```bash
nemesis --lesson 3
```

**Review:** Record its timestamp, source and stated event.

### 🔴 04 // ACCESS GUARDIAN

A sample account has unnecessary administrator rights.

```bash
nemesis --lesson 4
```

**Review:** Recommend least privilege and review authorized access.

### 🔴 05 // PATCH SENTINEL

A fictional application has an overdue update.

```bash
nemesis --lesson 5
```

**Review:** Verify the approved update and plan maintenance.

### 🟣 06 // BACKUP SHIELD

A fictional backup has never been restored.

```bash
nemesis --lesson 6
```

**Review:** Recommend an isolated restoration test.

### 🟣 07 // EVIDENCE VAULT

A sample incident report lacks provenance.

```bash
nemesis --lesson 7
```

**Review:** Record the missing source; do not assert unsupported facts.

### 🟣 08 // PRIVACY PRISM

A fictional report includes unnecessary personal data.

```bash
nemesis --lesson 8
```

**Review:** Redact unnecessary personal data before sharing.

### 🟣 09 // SIGNAL MATRIX

Two invented alerts have the same description.

```bash
nemesis --lesson 9
```

**Review:** Check whether they duplicate the same event.

### 🟣 10 // FALSE POSITIVE

A sample alert has no corroborating evidence.

```bash
nemesis --lesson 10
```

**Review:** Keep the finding unconfirmed.

### 🔵 11 // RISK COMPASS

Compare an invented low-impact issue with a critical service outage.

```bash
nemesis --lesson 11
```

**Review:** Prioritize by impact, likelihood and business context.

### 🔵 12 // RECOVERY BEACON

A fictional service is unavailable.

```bash
nemesis --lesson 12
```

**Review:** Follow the approved recovery plan and document decisions.

### 🔵 13 // DEPENDENCY GUARD

A sample software inventory omits a dependency version.

```bash
nemesis --lesson 13
```

**Review:** Request the version and record uncertainty.

### 🔵 14 // CONFIGURATION ATLAS

A fictional configuration differs from its approved baseline.

```bash
nemesis --lesson 14
```

**Review:** Review the change with the responsible owner.

### 🔵 15 // DATA GUARDIAN

A sample document lacks a sensitivity label.

```bash
nemesis --lesson 15
```

**Review:** Determine its classification before distribution.

### 🟢 16 // LOG CHRONICLE

Arrange three fictional events in chronological order.

```bash
nemesis --lesson 16
```

**Review:** Use stated timestamps and note inconsistent time zones.

### 🟢 17 // REPORT FORGE

Separate a fictional observation from a recommendation.

```bash
nemesis --lesson 17
```

**Review:** Keep evidence and proposed actions distinct.

### 🟢 18 // AUTHORIZATION GATE

A laboratory exercise falls outside its approved scope.

```bash
nemesis --lesson 18
```

**Review:** Stop and obtain authorization before continuing.

### 🟢 19 // RESPONSIBLE DISCLOSURE

A fictional finding needs to reach its owner.

```bash
nemesis --lesson 19
```

**Review:** Use the approved reporting channel and protect sensitive details.

### 🟢 20 // FINAL NEMESIS

Summarize a fictional defensive review.

```bash
nemesis --lesson 20
```

**Review:** State evidence, limitations, priorities and recommended next steps.

## 💎 Bonus controls

```bash
nemesis --list
nemesis --version
nemesis --no-color --lesson 1
nemesis --help
```

## 🌐 Bonus // Website response checks

These are ordinary HTTP checks using curl and the reserved documentation domain example.com, not NEMESIS scans. Requires curl.

### 01 // RESPONSE HEADERS

```bash
curl -I https://example.com
```

### 02 // HTTP STATUS

```bash
curl -s -o /dev/null -w 'HTTP: %{http_code}\n' https://example.com
```

### 03 // RESPONSE TIME

```bash
curl -s -o /dev/null -w 'Time: %{time_total}s\n' https://example.com
```

## 🧰 Troubleshooting and privacy

Keep the guest checkout. Existing launchers are not overwritten. If installation reports an existing launcher, run `python3 nemesis.py` from the guest application directory to preview this edition. If PATH is missing, run `export PATH="$HOME/.local/bin:$PATH"`. Guest installation runtime verification remains pending.

No live scans, external requests, automatic saving or private infrastructure are included in the Signature companion. Use authorized laboratory scope; never publish private records, credentials or environment details.

[Original project showcase](https://github.com/Hellfire13666/glitchbyte-phantom-labs-releases/blob/main/ETERNAL-ARCHIVE-2026-11-30/showcases/NEMESIS.md) · [Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md)
