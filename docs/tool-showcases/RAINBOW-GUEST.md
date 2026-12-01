# 🌈 RAINBOW // SCARLETVOID TERMINAL ADD-ON v0.3

## INSTALL THE COLOR DECK

**Purpose:** Read colorful local terminal previews and replay existing text reports without changing the original files.

> **GLITCHBYTE // GUEST HEXCODEX** · Offline preview and replay.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Windows guests use Ubuntu in WSL. If needed, run `wsl --install -d Ubuntu` in administrator PowerShell, finish setup and open Ubuntu. Native Windows is untested.

```bash
sudo apt update && sudo apt install -y git python3
```

### 📦 EASY FOUR

Use the same four steps on a fresh system or when HQ already exists. Step 1 clones HQ if missing, or updates the existing checkout with a fast-forward-only pull. A different remote or failed update stops installation.

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) &&
cd "$HOME/glitchbyte-phantom-labs/guest-install/rainbow" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" rainbow
```

### 📋 ONE PASTE INSTALL

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) && (cd "$HOME/glitchbyte-phantom-labs/guest-install/rainbow" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
rainbow
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. The installer protects existing launchers; if one already exists, do not delete it to force installation. Keep the HQ checkout. If Git refuses an update, preserve local changes and resolve the Git error before retrying. The separate live research engine is not included. Fresh-system runtime testing is still pending.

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
