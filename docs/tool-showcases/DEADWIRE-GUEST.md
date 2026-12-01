# 🔴 DEADWIRE // TOXIC SIGNAL

## INSTALL THE DEADWIRE DECK

**Edition:** 1.2 · [Phantom Labs HQ](https://github.com/Hellfire13666/glitchbyte-phantom-labs)

Read public web search results about ordinary educational topics.

> **GLITCHBYTE // GUEST HEXCODEX** · One-word launch: `deadwire`.

## Guest quick start | Windows (WSL) and Ubuntu Linux

Use Ubuntu in WSL on Windows. If needed, install it from administrator PowerShell with `wsl --install -d Ubuntu`, complete setup and open Ubuntu. Native Windows execution has not been tested.

```bash
sudo apt update && sudo apt install -y python3 bash unzip
```

**Package:** `DEADWIRE-TOXIC-SIGNAL-v1.2.zip`. This guide uses the original owner-supplied ZIP; no public package download URL is certified here. Keep the extracted folder in place.

### 📦 EASY FOUR // from your local ZIP

```bash
unzip -n "DEADWIRE-TOXIC-SIGNAL-v1.2.zip"
cd "DEADWIRE-TOXIC-SIGNAL-v1.2"
bash install.sh
export PATH="$HOME/.local/bin:$PATH"; deadwire --help
```

### One paste (fresh installation, from the folder containing the ZIP)

```bash
unzip -n "DEADWIRE-TOXIC-SIGNAL-v1.2.zip" && (cd "DEADWIRE-TOXIC-SIGNAL-v1.2" && bash install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ Start

```bash
deadwire --help
```

### 🎮 HOW TO USE

Enter a topic using a recipe. Read titles and links; independently check source pages. Enter advances, p returns and q finishes. Normal sessions are stored under ~/.local/share/deadwire/sessions/; --no-save skips those files.

## Five beginner recipes

### 01 // Astronomy

```bash
deadwire astronomy --no-save
```

### 02 // Museum history

```bash
deadwire 'museum history' --no-save
```

### 03 // Public-domain books

```bash
deadwire 'public domain books' --details --no-save
```

### 04 // Ten results per reading page

```bash
deadwire 'botanical gardens' --page-size 10 --no-save
```

### 05 // Plain terminal text

```bash
deadwire 'watercolor techniques' --no-color --no-save
```

## 🧪 Real first-run test

Selected actual output lines (temporary local paths omitted):

```text
Pretty no-key web search using Mwmbl and Bing RSS. Existing installs unchanged.
--no-save             Do not write research session files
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

SHA-256 of the inspected original ZIP: `048da3d84e1934be71c31bb66065a94ef02e2951cd4b803016726b3cc02b78f8`. Original package and source remain unchanged. WSL and public release availability are not certified.

[Tool Vault](../TOOL_VAULT.md) · [Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md)
