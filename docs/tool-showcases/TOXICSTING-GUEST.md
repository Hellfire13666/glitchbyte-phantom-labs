# 🦂 TOXICSTING // VENOM SIGNAL

## INSTALL THE TOXICSTING DECK

**Edition:** 1.0 · [Phantom Labs HQ](https://github.com/Hellfire13666/glitchbyte-phantom-labs)

Ordinary public keyword research; this is the word-search edition, not a username tool.

> **GLITCHBYTE // GUEST HEXCODEX** · One-word launch: `toxicsting`.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Use Ubuntu in WSL on Windows. If needed, install it from administrator PowerShell with `wsl --install -d Ubuntu`, complete setup and open Ubuntu. Native Windows execution has not been tested.

```bash
sudo apt update && sudo apt install -y git python3
```

### 📦 EASY FOUR

Use the same four steps on a fresh system or when HQ already exists. Step 1 clones HQ if missing, or updates the existing checkout with a fast-forward-only pull. A different remote or failed update stops installation.

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) &&
cd "$HOME/glitchbyte-phantom-labs/guest-install/toxicsting" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" toxicsting
```

### 📋 ONE PASTE INSTALL

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) && (cd "$HOME/glitchbyte-phantom-labs/guest-install/toxicsting" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
toxicsting
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. The installer protects existing launchers; if one already exists, do not delete it to force installation. Keep the HQ checkout. If Git refuses an update, preserve local changes and resolve the Git error before retrying.  Fresh-system runtime testing is still pending.

### 🎮 HOW TO USE

Enter a topic using a recipe. Read titles and links; verify the pages yourself. Enter advances, p returns to the previous page and q finishes. The recipes use --no-save; normal exports may write JSON and TXT under ~/.local/share/toxicsting/sessions/.

## Twenty easy recipes // Beginner practice

### 01 // Astronomy

```bash
toxicsting astronomy --depth 1 --no-save
```

### 02 // Gardening

```bash
toxicsting 'container gardening' --depth 1 --no-save
```

### 03 // Library history

```bash
toxicsting 'history of libraries' --depth 1 --no-save
```

### 04 // Read descriptions

```bash
toxicsting 'public domain books' --depth 1 --details --no-save
```

### 05 // Smaller reading pages

```bash
toxicsting 'watercolor techniques' --depth 1 --page-size 10 --no-save
```

## 🌱 More beginner recipes

### 06 // Solar system

Search for educational reading about solar system. Read the titles and choose a relevant source. No session export is requested.

```bash
toxicsting 'Solar system' --depth 1 --no-save
```

### 07 // Ancient libraries

Search for educational reading about ancient libraries. Read the titles and choose a relevant source. No session export is requested.

```bash
toxicsting 'Ancient libraries' --depth 1 --no-save
```

### 08 // Botanical illustration

Search for educational reading about botanical illustration. Read the titles and choose a relevant source. No session export is requested.

```bash
toxicsting 'Botanical illustration' --depth 1 --no-save
```

### 09 // History of printing

Search for educational reading about history of printing. Read the titles and choose a relevant source. No session export is requested.

```bash
toxicsting 'History of printing' --depth 1 --no-save
```

### 10 // Classical music

Search for educational reading about classical music. Read the titles and choose a relevant source. No session export is requested.

```bash
toxicsting 'Classical music' --depth 1 --no-save
```

## 🧬 Intermediate reading practice

### 11 // Ocean currents

Search for educational reading about ocean currents. Compare the descriptions and check the original publisher. No session export is requested.

```bash
toxicsting 'Ocean currents' --depth 1 --no-save --details
```

### 12 // Public domain poetry

Search for educational reading about public domain poetry. Compare the descriptions and check the original publisher. No session export is requested.

```bash
toxicsting 'Public domain poetry' --depth 1 --no-save --details
```

### 13 // Watercolor painting

Search for educational reading about watercolor painting. Compare the descriptions and check the original publisher. No session export is requested.

```bash
toxicsting 'Watercolor painting' --depth 1 --no-save --details
```

### 14 // History of photography

Search for educational reading about history of photography. Compare the descriptions and check the original publisher. No session export is requested.

```bash
toxicsting 'History of photography' --depth 1 --no-save --details
```

### 15 // Geology basics

Search for educational reading about geology basics. Compare the descriptions and check the original publisher. No session export is requested.

```bash
toxicsting 'Geology basics' --depth 1 --no-save --details
```

## 🔥 Independent research practice

### 16 // Traditional weaving

Search for educational reading about traditional weaving. Compare two relevant sources and note any differences in coverage. No session export is requested.

```bash
toxicsting 'Traditional weaving' --depth 1 --no-save --page-size 10
```

### 17 // History of mathematics

Search for educational reading about history of mathematics. Compare two relevant sources and note any differences in coverage. No session export is requested.

```bash
toxicsting 'History of mathematics' --depth 1 --no-save --page-size 10
```

### 18 // Bird migration

Search for educational reading about bird migration. Compare two relevant sources and note any differences in coverage. No session export is requested.

```bash
toxicsting 'Bird migration' --depth 1 --no-save --page-size 10
```

### 19 // Museum collections

Search for educational reading about museum collections. Compare two relevant sources and note any differences in coverage. No session export is requested.

```bash
toxicsting 'Museum collections' --depth 1 --no-save --page-size 10
```

### 20 // Renewable energy

Search for educational reading about renewable energy. Compare two relevant sources and note any differences in coverage. No session export is requested.

```bash
toxicsting 'Renewable energy' --depth 1 --no-save --page-size 10
```

## 🧪 Real first-run test

Selected actual output lines (temporary local paths omitted):

```text
TOXICSTING keyword web research. No handle/profile lookups.
--depth {1,2,3}
--no-save             Do not save session files
```

Original installer and launcher help exited successfully in an isolated Linux HOME. Live recipe results were not tested.

## ☣ Before installing

Git and Python 3 are required. Existing launchers must be preserved. Do not delete a research vault to force installation. No new Python packages are required for these documented commands.

## 🛠 Troubleshooting

- Command not found: run `export PATH="$HOME/.local/bin:$PATH"`.
- Existing installation: preserve it. Do not overwrite it with this recipe.
- Provider unavailable: live results depend on external services; failure or zero results is not proof that information does not exist.

## 🔐 Preservation

SHA-256 of the inspected original ZIP: `1b7469a50db040b574d0389bd45c773ea800d21c34a154e6d66dc8f4ad65b208`. Original package and source remain unchanged. The source and installer are now committed. Fresh-system runtime testing and WSL verification are pending.

[Tool Vault](../TOOL_VAULT.md) · [Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md)
