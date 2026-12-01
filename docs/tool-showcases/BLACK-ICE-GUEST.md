# 🧊 BLACK ICE // TOXIC MATRIX v6

## SIGNAL FUSION // OFFLINE CONSOLE

Nine read-only modules for exploring the bundled synthetic SQLite demonstration. No network, browser launch or database writes.

**GitHub:** https://github.com/Hellfire13666/glitchbyte-phantom-labs

> One-word launch: `blackice`. Offline demonstration; no network requests.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Windows guests use Ubuntu in WSL. In administrator PowerShell, run `wsl --install -d Ubuntu` if needed. Complete Ubuntu setup. Native Windows and WSL execution have not been verified.

Install Git and Python 3 if missing:

```bash
sudo apt update && sudo apt install -y git python3
```

### 📦 EASY FOUR

Use the same four steps on a fresh system or when HQ already exists. Step 1 clones HQ if missing, or updates the existing checkout with a fast-forward-only pull. A different remote or failed update stops installation.

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) &&
cd "$HOME/glitchbyte-phantom-labs/guest-install/blackice" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" blackice
```

### 📋 ONE PASTE INSTALL

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) && (cd "$HOME/glitchbyte-phantom-labs/guest-install/blackice" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
blackice
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. The installer protects existing launchers; if one already exists, do not delete it to force installation. Keep the HQ checkout. If Git refuses an update, preserve local changes and resolve the Git error before retrying. The installer contains the original synthetic demo package. No separate archive download is required. Fresh-system runtime testing is still pending.

## 🎮 HOW TO USE

Type a menu number, press Enter, answer any additional prompt, then press Enter to return to the cockpit. Type 00 to exit. The demo records are fictional.

## Twenty easy recipes

### 01 // Session archives

Review the synthetic saved session.

Start with `blackice`, then enter:

```text
01
```

Press Enter again to return to the menu.

### 02 // Find example links

Find URLs already stored in the demonstration database.

Start with `blackice`, then enter:

```text
02
example.org
```

Press Enter again to return to the menu.

### 03 // Archived publishers

Read the two saved source records.

Start with `blackice`, then enter:

```text
03
```

Press Enter again to return to the menu.

### 04 // Telemetry

Review the local record totals.

Start with `blackice`, then enter:

```text
04
```

Press Enter again to return to the menu.

### 05 // Integrity

Check SQLite integrity.

Start with `blackice`, then enter:

```text
05
```

Press Enter again to return to the menu.

### 06 // Inspect session one

Read session 1 and its source records.

Start with `blackice`, then enter:

```text
06
1
```

Press Enter again to return to the menu.

### 07 // Find titles

Filter saved titles by text.

Start with `blackice`, then enter:

```text
07
example
```

Press Enter again to return to the menu.

### 08 // Trace saved links

Review stored provenance.

Start with `blackice`, then enter:

```text
08
example.org
```

Press Enter again to return to the menu.

### 09 // Compare snapshots

Read shared and single-snapshot classifications.

Start with `blackice`, then enter:

```text
09
```

Press Enter again to return to the menu.

### 10 // Help

Read the available controls.

Start with `blackice`, then enter:

```text
h
```

Press Enter again to return to the menu.

### 11 // Cycle layout

Change the console layout.

Start with `blackice`, then enter:

```text
v
```

Press Enter again to return to the menu.

### 12 // Toggle contrast

Change the panel contrast.

Start with `blackice`, then enter:

```text
c
```

Press Enter again to return to the menu.

### 13 // Compact screen

Start in compact layout.

```bash
blackice --layout compact
```

### 14 // Standard screen

Start in standard layout.

```bash
blackice --layout standard
```

### 15 // Wide screen

Request wide layout.

```bash
blackice --layout wide
```

### 16 // Ultrawide screen

Request ultrawide layout; narrow terminals fall back.

```bash
blackice --layout ultrawide
```

### 17 // Normal contrast

Use the normal contrast setting.

```bash
blackice --contrast normal
```

### 18 // High contrast

Use high contrast.

```bash
blackice --contrast high
```

### 19 // Plain output

Disable ANSI colors.

```bash
blackice --no-color
```

### 20 // Compact plain output

Combine compact layout and plain output.

```bash
blackice --layout compact --no-color
```

## 🧪 Actual isolated Linux test

```text
BLACK ICE v6 // 9 MODULES × 4 WIDTHS × 2 CONTRAST MODES VERIFIED
V / C / H CONTROLS VERIFIED; DEMO DATABASE UNCHANGED
```

The original test suite and startup exited successfully. Demo telemetry: 1 session, 2 sources, 4 links, 4 provenance records. Individual recipes above describe supported controls; they were not separately executed in this session.

## Troubleshooting and output

If the display is too wide, request compact layout. If colors do not display, use plain output. All results are displayed locally; the console does not export or change the database. Keep private databases out of public repositories.

Original ZIP SHA-256: `0cf25db47c000c48182774db5a4fd60af7e2243a0170d62c38f501253f5097a8`.

[Guest directory](../ETERNAL_GUEST_HEXCODEX.md)
