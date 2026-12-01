<div align="center">

# 👑 NEMESIS // SIGNATURE SECURITY LAB

**GLITCHBYTE PHANTOM LABS · SIGNATURE GUEST EDITION**

```text
╔══════════════════════════════════════════════╗
║   N E M E S I S  //  S I G N A T U R E      ║
║   DEFEND  /  VERIFY  /  PRESERVE            ║
╚══════════════════════════════════════════════╝
```

**🔴 COBALT SHIELD · 🟣 EVIDENCE PRISM · 🟢 DEFENSIVE ACADEMY**

</div>

## ⚡ Enter the lab

A separate offline educational companion for defensive security review, evidence interpretation and responsible reporting. It uses fictional scenarios and does not contain the original NEMESIS scanning engine. The original project and its installations are unchanged.

## 📦 EASY FOUR

Linux and Ubuntu WSL: Git and Python 3 required. Install missing prerequisites with `sudo apt install git python3`. Native Windows is not verified.

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-nemesis" &&
cd "$HOME/glitchbyte-guest-nemesis/guest-install/nemesis" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" nemesis
```

## 📋 ONE PASTE INSTALL

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-nemesis" && (cd "$HOME/glitchbyte-guest-nemesis/guest-install/nemesis" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

## ⚡ START

```bash
nemesis
```

Choose a numbered mission, read the scenario and compare its recommended review. Enter 0 to quit. No external requests, automatic saving or browser launch.

## 🎮 Four mission decks

| Deck | Missions | Focus |
| --- | --- | --- |
| 🔴 COBALT SHIELD | 01–05 | Defensive controls |
| 🟣 EVIDENCE PRISM | 06–10 | Integrity and evidence |
| 🔵 RECOVERY MATRIX | 11–15 | Resilience and governance |
| 🟢 SIGNATURE GUARD | 16–20 | Reporting and authorization |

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
```

```bash
nemesis --version
```

```bash
nemesis --no-color --lesson 1
```

```bash
nemesis --help
```

## 🧪 SIGNATURE SANDBOX // Isolated classroom edition

Run the same twenty missions in a disposable Python virtual environment, without installing a launcher or touching an existing NEMESIS environment. This is an offline learning sandbox, not an operating-system security boundary. No third-party Python packages are required.

Prerequisites if missing: `sudo apt install git python3 python3-venv`.

### 📦 SANDBOX EASY FOUR

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-nemesis-classroom" &&
cd "$HOME/glitchbyte-nemesis-classroom/guest-install/nemesis" &&
sh sandbox.sh --version &&
sh sandbox.sh
```

### 📋 SANDBOX ONE PASTE

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-nemesis-classroom" && (cd "$HOME/glitchbyte-nemesis-classroom/guest-install/nemesis" && sh sandbox.sh)
```

If the classroom checkout already exists, keep it and run its sandbox script directly. Do not clone over it.

### 💎 Twenty sandbox recipes

#### 01 // Mission 1

```bash
sh sandbox.sh --lesson 1
```

#### 02 // Mission 2

```bash
sh sandbox.sh --lesson 2
```

#### 03 // Mission 3

```bash
sh sandbox.sh --lesson 3
```

#### 04 // Mission 4

```bash
sh sandbox.sh --lesson 4
```

#### 05 // Mission 5

```bash
sh sandbox.sh --lesson 5
```

#### 06 // Mission 6

```bash
sh sandbox.sh --lesson 6
```

#### 07 // Mission 7

```bash
sh sandbox.sh --lesson 7
```

#### 08 // Mission 8

```bash
sh sandbox.sh --lesson 8
```

#### 09 // Mission 9

```bash
sh sandbox.sh --lesson 9
```

#### 10 // Mission 10

```bash
sh sandbox.sh --lesson 10
```

#### 11 // Mission 11

```bash
sh sandbox.sh --lesson 11
```

#### 12 // Mission 12

```bash
sh sandbox.sh --lesson 12
```

#### 13 // Mission 13

```bash
sh sandbox.sh --lesson 13
```

#### 14 // Mission 14

```bash
sh sandbox.sh --lesson 14
```

#### 15 // Mission 15

```bash
sh sandbox.sh --lesson 15
```

#### 16 // Mission 16

```bash
sh sandbox.sh --lesson 16
```

#### 17 // Mission 17

```bash
sh sandbox.sh --lesson 17
```

#### 18 // Mission 18

```bash
sh sandbox.sh --lesson 18
```

#### 19 // Mission 19

```bash
sh sandbox.sh --lesson 19
```

#### 20 // Mission 20

```bash
sh sandbox.sh --lesson 20
```

Run these from the classroom application directory. The temporary virtual environment is removed when the script exits; the checkout and original installations remain untouched. Runtime verification on a guest machine is pending.

## 🧰 Troubleshooting

Keep the guest checkout. If an existing launcher is found, the installer stops rather than overwriting it. To preview this guest companion without replacing the original, run `python3 nemesis.py` from the guest application folder. For a missing PATH entry, run `export PATH="$HOME/.local/bin:$PATH"`. Runtime verification remains pending.

## 👑 ORIGINAL NEMESIS // Legacy laboratory reference

**Original edition: 1.0.4 · Owner-confirmed sandbox help test: December 1, 2026.**

The original NEMESIS is a separate security research application. The Signature guest companion above is an independent offline learning edition, not its replacement or a redistribution of its original engine.

### 🛡️ Original sandbox reference recipes

For owners who already have the original NEMESIS installed in a Python virtual environment. Replace the example directory with your own existing environment's location. This does not install the original engine.

#### 01 // ACTIVATE YOUR EXISTING SANDBOX

```bash
source "$HOME/YOUR-NEMESIS-ENV/bin/activate"
```

#### 02 // COMMAND CODEX

```bash
Nemesis --help
```

#### 03 // ORIGINAL BANNER

```bash
Nemesis --banner
```

#### 04 // LEAVE THE SANDBOX

```bash
deactivate
```

The capital-N executable is available when its existing virtual environment is activated. If the activation fails, stop and check the environment location. Do not reinstall or replace an existing environment to resolve a PATH error.

The owner confirmed that the original executable's help works when invoked directly from its environment. Banner support is documented by its help text; banner execution and the activation sequence have not been independently tested here.

### 💎 ORIGINAL SANDBOX // 20 direct-command recipes

Set `NEMESIS_ENV` to your own existing virtual environment directory. The example below deliberately uses a generic placeholder, not an owner's private path. No activation or reinstall is needed.

```bash
export NEMESIS_ENV="$HOME/YOUR-NEMESIS-ENV"
```

These commands cover the original help and banner, environment verification and offline evidence practice. They do not perform live scans or change installed packages. Only the original help invocation has been owner-confirmed; the remaining commands are documented examples, not certified test results.

#### 🔴 01 // ORIGINAL BANNER

```bash
"$NEMESIS_ENV/bin/Nemesis" --banner
```

#### 🔴 02 // COMMAND CODEX

```bash
"$NEMESIS_ENV/bin/Nemesis" --help
```

#### 🔴 03 // PYTHON VERSION

```bash
"$NEMESIS_ENV/bin/python" --version
```

#### 🔴 04 // PACKAGE DETAILS

```bash
"$NEMESIS_ENV/bin/python" -m pip show nemesis-scan
```

#### 🔴 05 // DEPENDENCY INTEGRITY

```bash
"$NEMESIS_ENV/bin/python" -m pip check
```

#### 🟣 06 // PACKAGE INVENTORY

```bash
"$NEMESIS_ENV/bin/python" -m pip list
```

#### 🟣 07 // PIP VERSION

```bash
"$NEMESIS_ENV/bin/python" -m pip --version
```

#### 🟣 08 // INSTALLED VERSIONS

```bash
"$NEMESIS_ENV/bin/python" -m pip freeze
```

#### 🟣 09 // SETUPTOOLS DETAILS

```bash
"$NEMESIS_ENV/bin/python" -m pip show setuptools
```

#### 🟣 10 // WHEEL DETAILS

```bash
"$NEMESIS_ENV/bin/python" -m pip show wheel
```

#### 🔵 11 // PACKAGING DETAILS

```bash
"$NEMESIS_ENV/bin/python" -m pip show packaging
```

#### 🔵 12 // PYTHON IMPLEMENTATION

```bash
"$NEMESIS_ENV/bin/python" -c 'import platform; print(platform.python_implementation())'
```

#### 🔵 13 // PYTHON VERSION TUPLE

```bash
"$NEMESIS_ENV/bin/python" -c 'import sys; print(sys.version_info[:3])'
```

#### 🔵 14 // VIRTUAL ENVIRONMENT CHECK

```bash
"$NEMESIS_ENV/bin/python" -c 'import sys; print(sys.prefix != sys.base_prefix)'
```

#### 🔵 15 // PACKAGE VERSION ONLY

```bash
"$NEMESIS_ENV/bin/python" -c 'from importlib.metadata import version; print(version("nemesis-scan"))'
```

#### 🟢 16 // PACKAGE REQUIREMENTS

```bash
"$NEMESIS_ENV/bin/python" -c 'from importlib.metadata import requires; print(requires("nemesis-scan"))'
```

#### 🟢 17 // JSON LIBRARY CHECK

```bash
"$NEMESIS_ENV/bin/python" -c 'import json; print(json.dumps({"status":"ready"}))'
```

#### 🟢 18 // CHECKSUM PRACTICE

```bash
"$NEMESIS_ENV/bin/python" -c 'import hashlib; print(hashlib.sha256(b"fictional sample").hexdigest())'
```

#### 🟢 19 // UTC TIMESTAMP PRACTICE

```bash
"$NEMESIS_ENV/bin/python" -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).isoformat())'
```

#### 🟢 20 // OFFLINE EVIDENCE EXAMPLE

```bash
"$NEMESIS_ENV/bin/python" -c 'import json; print(json.dumps({"source":"fictional classroom record","status":"unconfirmed"}, indent=2))'
```

### 💎 Edition comparison

| Original NEMESIS | Signature guest |
| --- | --- |
| Original security research engine | Offline defensive learning companion |
| Existing owner-managed virtual environment | Separate guest checkout and disposable classroom environment |
| Original help and banner | Twenty educational missions and four bonus controls |

The original executable is case-sensitive: `Nemesis`. The Signature guest launcher is `nemesis`. Keep the environments separate. The original application's installation and active research workflows are not distributed by this reference. No private environment details are published.

## 🛡️ Responsible learning

Use fictional data and approved laboratory scope. Do not publish private paths, credentials, personal records or internal infrastructure. Educational purpose alone does not establish authorization.

[Original project showcase](https://github.com/Hellfire13666/glitchbyte-phantom-labs-releases/blob/main/ETERNAL-ARCHIVE-2026-11-30/showcases/NEMESIS.md) · [Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md)
