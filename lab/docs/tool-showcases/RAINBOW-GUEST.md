# 🌈 RAINBOW // SCARLETVOID TERMINAL ADD-ON v0.3

## ☣️ BLACKBOX TRINITY // SERVER SHOWCASE

<div align="center">

**S C A R L E T V O I D  ◆  B L A C K B O X**

[![ENTER BLACKBOX](https://img.shields.io/badge/ENTER-BLACKBOX-A855F7?style=for-the-badge&logo=firefoxbrowser&logoColor=white)](https://rosieglitchbyte.pythonanywhere.com/blackbox/)

[![BLACK-ICE](https://img.shields.io/badge/BLACK--ICE-TOXIC_MATRIX-39FF14?style=flat-square)](BLACK-ICE-GUEST.md)
[![NEMESIS](https://img.shields.io/badge/NEMESIS-COBALT_FRACTURE-245BFF?style=flat-square)](NEMESIS-GUEST.md)
[![RAINBOW](https://img.shields.io/badge/RAINBOW-ACID_CASCADE-A855F7?style=flat-square)](RAINBOW-GUEST.md)

**🌈 RAINBOW // ACID CASCADE**

*Three terminal identities · One shared browser workspace*

</div>

### 🌈 Explore the BLACKBOX arcade

Visit the existing SCARLETVOID BLACKBOX workspace, home to the 16-board browser arcade. Explore its interface, themed research rooms and public learning resources.

**[Open SCARLETVOID BLACKBOX in your browser](https://rosieglitchbyte.pythonanywhere.com/blackbox/)**

The hosted workspace is separate from the local terminal and offline guest editions. No terminal installation is required to open the website.

---


## INSTALL THE COLOR DECK

**Purpose:** Read colorful local terminal previews and replay existing text reports without changing the original files.

> **GLITCHBYTE // GUEST HEXCODEX** · Offline preview and replay.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Windows guests use Ubuntu in WSL. If needed, run `wsl --install -d Ubuntu` in administrator PowerShell, finish setup and open Ubuntu. Native Windows is untested.

```bash
sudo apt update && sudo apt install -y git python3
```

### 📦 EASY FOUR

For a fresh installation, use a dedicated guest checkout. This never pulls into or switches branches in your existing HQ development folder. If this guest folder already exists, stop and preserve it; do not delete it to force a reinstall.

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-rainbow" &&
cd "$HOME/glitchbyte-guest-rainbow/guest-install/rainbow" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" rainbow
```

### 📋 ONE PASTE INSTALL

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-rainbow" && (cd "$HOME/glitchbyte-guest-rainbow/guest-install/rainbow" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
rainbow
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. Keep the guest checkout because some launchers reference its source. Existing launchers are protected. This is a separate checkout of HQ, not a standalone repository. Fresh-system runtime verification remains pending. The separate live engine is not included.

### 🎮 HOW TO USE

Start with the offline preview. Select a palette or replay a text report. For the bundled example recipes, enter the installation folder first. The one-paste command preserves your current directory. Existing launchers are not overwritten. Keep the source checkout. If the command is not found, run `export PATH="$HOME/.local/bin:$PATH"`. The launcher defaults to preview when no arguments are supplied. The separate live engine is not included.

## 10 beginner recipes

### 01 // Default preview

```bash
rainbow
```

### 02 // Prism preview

```bash
rainbow --preview --palette prism
```

### 03 // Aurora preview

```bash
rainbow --preview --palette aurora
```

### 04 // Cobalt preview

```bash
rainbow --preview --palette cobalt
```

### 05 // Plain text preview

```bash
rainbow --preview --no-color
```

### 06 // Help

```bash
rainbow --help
```

### 07 // Replay sample

```bash
rainbow --replay example-output.txt
```

### 08 // Prism replay

```bash
rainbow --replay example-output.txt --palette prism
```

### 09 // Aurora replay

```bash
rainbow --replay example-output.txt --palette aurora
```

### 10 // Cobalt replay

```bash
rainbow --replay example-output.txt --palette cobalt
```

## 5 intermediate recipes

### 11 // Plain replay

```bash
rainbow --replay example-output.txt --no-color
```

### 12 // Plain aurora preview

```bash
rainbow --preview --palette aurora --no-color
```

### 13 // Plain cobalt preview

```bash
rainbow --preview --palette cobalt --no-color
```

### 14 // Disable color through environment

```bash
NO_COLOR=1 rainbow --preview
```

### 15 // Check launcher

```bash
command -v rainbow
```

## 5 advanced recipes

### 16 // Count sample lines

```bash
rainbow --replay example-output.txt --no-color | wc -l
```

### 17 // Review sample headings

```bash
rainbow --replay example-output.txt --no-color | grep -F '[Example]'
```

### 18 // Review sample total

```bash
rainbow --replay example-output.txt --no-color | grep -F '[TOTAL]'
```

### 19 // Verify replay preserves sample

```bash
sha256sum example-output.txt; rainbow --replay example-output.txt --no-color; sha256sum example-output.txt
```

### 20 // Replay your own report

```bash
rainbow --replay "$HOME/Documents/example-output.txt" --palette cobalt
```

## 🧪 Actual isolated first-run test

```text
SCARLETVOID // COLOR PREVIEW // NO NETWORK REQUESTS
Palette: prism
[TOTAL] 446 unique records (illustrative)
```

The preview exited successfully under Linux. Its sample records and totals are illustrative, not live results. No network or research-file writes are made by preview mode.

## Output and troubleshooting

Preview and replay print to the terminal. Replay reads but does not modify the input report. If colors are missing, check terminal ANSI support and the NO_COLOR setting. If the file cannot be found, check its path. Live research is not standalone: the original add-on requires a separate compatible intel.py engine that is not included in this archive. The live mode also creates a new transcript; do not assume no-save behavior.

## 🔐 Preservation

Original ZIP SHA-256: `c5d277124c47efdf467fa91f2fd1a0f3118dca73f4464a18107d302d3ae73bbb`. No original files or live servers changed.

[Tool Vault](../TOOL_VAULT.md) · [Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md)
