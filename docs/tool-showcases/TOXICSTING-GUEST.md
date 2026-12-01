# 🦂 TOXICSTING // VENOM SIGNAL

## INSTALL THE TOXICSTING DECK

**Edition:** 1.0 · [Phantom Labs HQ](https://github.com/Hellfire13666/glitchbyte-phantom-labs)

Ordinary public keyword research; this is the word-search edition, not a username tool.

> **GLITCHBYTE // GUEST HEXCODEX** · One-word launch: `toxicsting`.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Use Ubuntu in WSL on Windows. If needed, install it from administrator PowerShell with `wsl --install -d Ubuntu`, complete setup and open Ubuntu. Native Windows execution has not been tested.

```bash
sudo apt update && sudo apt install -y python3 bash unzip
```

**Package:** `TOXICSTING-WORD-SEARCH-v1.0.zip`. This guide uses the original owner-supplied ZIP; no public package download URL is certified here. Keep the extracted folder in place.

### 📦 EASY FOUR // from your local ZIP

```bash
unzip -n "TOXICSTING-WORD-SEARCH-v1.0.zip"
cd "TOXICSTING-WORD-SEARCH-v1.0"
bash install.sh
export PATH="$HOME/.local/bin:$PATH"; toxicsting --help
```

### One paste (fresh installation, from the folder containing the ZIP)

```bash
unzip -n "TOXICSTING-WORD-SEARCH-v1.0.zip" && (cd "TOXICSTING-WORD-SEARCH-v1.0" && bash install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ Start

```bash
toxicsting --help
```

### 🎮 HOW TO USE

Enter a topic using a recipe. Read titles and links; verify the pages yourself. Enter advances, p returns to the previous page and q finishes. The recipes use --no-save; normal exports may write JSON and TXT under ~/.local/share/toxicsting/sessions/.

## Five beginner recipes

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

## 🧪 Real first-run test

Selected actual output lines (temporary local paths omitted):

```text
TOXICSTING keyword web research. No handle/profile lookups.
--depth {1,2,3}
--no-save             Do not save session files
```

Original installer and launcher help exited successfully in an isolated Linux HOME. Live recipe results were not tested.

## ☣ Before installing

Use a fresh local installation with Python 3, Bash and unzip. Existing launchers must be preserved; inspect any existing extracted folder before reuse. Do not delete a research vault to force installation. No new Python packages are required for these documented commands.

## 🛠 Troubleshooting

- Command not found: run `export PATH="$HOME/.local/bin:$PATH"`.
- ZIP missing: obtain the matching owner-approved original package; this page is not a package download.
- Existing installation: preserve it. Do not overwrite it with this recipe.
- Provider unavailable: live results depend on external services; failure or zero results is not proof that information does not exist.

## 🔐 Preservation

SHA-256 of the inspected original ZIP: `1b7469a50db040b574d0389bd45c773ea800d21c34a154e6d66dc8f4ad65b208`. Original package and source remain unchanged. WSL and public release availability are not certified.

[Tool Vault](../TOOL_VAULT.md) · [Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md)
