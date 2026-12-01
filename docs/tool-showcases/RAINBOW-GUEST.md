# 🌈 RAINBOW // SCARLETVOID TERMINAL ADD-ON v0.3

## INSTALL THE COLOR DECK

**Purpose:** Read colorful local terminal previews and replay existing text reports without changing the original files.

> **GLITCHBYTE // GUEST HEXCODEX** · Offline preview and replay.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Windows guests use Ubuntu in WSL. If needed, run `wsl --install -d Ubuntu` in administrator PowerShell, finish setup and open Ubuntu. Native Windows is untested.

```bash
sudo apt update && sudo apt install -y python3 bash unzip
```

Original archive: `SCARLETVOID-RAINBOW-TERMINAL-ADDON-v0.3.zip`. No public ZIP download is certified here.

### 📦 EASY FOUR

From the directory containing the original ZIP:

```bash
unzip -n SCARLETVOID-RAINBOW-TERMINAL-ADDON-v0.3.zip
cd SCARLETVOID-RAINBOW-TERMINAL-ADDON-v0.3
alias rainbow='python3 "$PWD/rainbow.py"'
rainbow --preview
```

The alias is for this Bash session only; keep the current directory unchanged when using it. The original build contains no permanent one-word installer.

### One paste

```bash
unzip -n SCARLETVOID-RAINBOW-TERMINAL-ADDON-v0.3.zip && cd SCARLETVOID-RAINBOW-TERMINAL-ADDON-v0.3 && python3 rainbow.py --preview
```

### 🎮 HOW TO USE

Run the preview from the extracted folder. Choose a palette to change the colors. Replay an existing text report to view it without fetching new records or modifying it. A terminal that supports ANSI colors is required for the visual effect.

## Five beginner recipes

### 01 // Prism

```bash
python3 rainbow.py --preview
```

### 02 // Aurora

```bash
python3 rainbow.py --preview --palette aurora
```

### 03 // Cobalt

```bash
python3 rainbow.py --preview --palette cobalt
```

### 04 // Plain text preview

```bash
python3 rainbow.py --preview --no-color
```

### 05 // Replay your own report

Replace the filename with an existing text report you own.

```bash
python3 rainbow.py --replay "$HOME/Documents/example-output.txt" --palette cobalt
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
