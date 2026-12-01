# Art Vault New-Only Converter

## ☣️ INSTALL THE NEW-ONLY CONVERTER

Convert new local artwork into WebP copies while retaining originals.

> **GLITCHBYTE PHANTOM LABS // GUEST EDITION** · One-word launcher: `artvault`

**Windows:** use Ubuntu WSL (native Windows untested). In administrator PowerShell, if needed, run `wsl --install -d Ubuntu`, complete setup, then open Ubuntu. Linux prerequisites: `sudo apt install git python3 python3-pil`.

### 📦 EASY FOUR (HQ shared-source equivalent)

```bash
git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git
cd glitchbyte-phantom-labs
sh scripts/install-guest-local.sh artvault
export PATH="$HOME/.local/bin:$PATH"; artvault --help
```

### 📋 One paste (fresh checkout)

```bash
git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git && (cd glitchbyte-phantom-labs && sh scripts/install-guest-local.sh artvault) && export PATH="$HOME/.local/bin:$PATH"
```

Existing checkout? Run the installer from its root, without cloning again. Existing launchers are never overwritten. Keep the checkout in place. If the command is not found in a new terminal, run `export PATH="$HOME/.local/bin:$PATH"`.

### ⚡ START // One-word launcher and help

```bash
artvault --help
```

### 🎮 HOW TO USE // First run

Create the input and output folders named in the recipe, then put a copy of a picture in the input folder. Run the conversion recipe below. Open the output folder to find the WebP copy. The original remains unchanged. The history remembers handled pictures, so do not delete it just to repeat a conversion.


### 🌱 01 // Read conversion options

Displays supported settings.

```bash
artvault --help
```

### 🧬 02 // Convert new artwork in the default folders

Processes new images from the default input folder.

```bash
artvault --source "$HOME/Desktop/GlitchByte-To-Upload" --dest "$HOME/Desktop/GlitchByte-Upload-Ready"
```

### ⚡ 03 // Initialize a separate example history

Records existing input images without converting them.

```bash
artvault --source "$HOME/Pictures/GuestInput" --dest "$HOME/Pictures/GuestOutput" --history "$HOME/artvault-guest-history.json" --remember-existing
```

### ☣️ 04 // Process newly added example artwork

After adding a new image, creates its WebP copy.

```bash
artvault --source "$HOME/Pictures/GuestInput" --dest "$HOME/Pictures/GuestOutput" --history "$HOME/artvault-guest-history.json"
```

### 💎 05 // Use a second independent output collection

Uses a separate output and history so collections remain independent.

```bash
artvault --source "$HOME/Pictures/GuestInput" --dest "$HOME/Pictures/GuestOutput2" --history "$HOME/artvault-guest-history2.json"
```

### 💾 Output and help

Creates WebP copies and remembers handled images. Create the selected input/output folders first and use copies. Recipe 3 records existing images without converting; add a new image before recipe 4. No uploads. These examples are derived from the documented CLI. The new launcher and WSL execution have not been independently runtime-tested. Existing engine and artwork are unchanged. No new versioned ZIP is certified.

### 🛠 Troubleshooting

- Missing command: run `export PATH="$HOME/.local/bin:$PATH"` and retry.
- Existing launcher: keep it intact; the installer intentionally refuses replacement.
- Missing input folder: choose an existing folder you own. For image examples, create the input and output folders before running.
- Missing reports: check the printed output paths and your chosen output folder.
- Press Ctrl+C to stop a running terminal task.

[Tool Vault](../TOOL_VAULT.md) · [Guest directory](../ETERNAL_GUEST_HEXCODEX.md)

---

## 📚 Original technical reference

**Offline new-image processing**

[Python source](../../tools/glitchbyte-art-vault-converter/glitchbyte_art_new_only_v2.py) · [Tool Vault](../TOOL_VAULT.md)

## COPY & PASTE BUILD RECIPE

Install or update a local Git checkout and use these offline, non-destructive tests. The script is not run during the syntax check.

```bash
# INSTALL: clone into a new working directory if needed
git clone https://github.com/Hellfire13666/glitchbyte-phantom-labs.git
cd glitchbyte-phantom-labs

# BUILD / TEST: syntax only, with no image or website processing
python3 -B -m py_compile tools/glitchbyte-art-vault-converter/glitchbyte_art_new_only_v2.py

# RUN: inspect this source's actual supported command-line options first
python3 -B -c 'from pathlib import Path; p=Path("tools/glitchbyte-art-vault-converter/glitchbyte_art_new_only_v2.py"); print("Source:", p, "exists:", p.is_file())'
```

## Run and find output

Consult [the original tool documentation](../../tools/glitchbyte-art-vault-converter/README.md) for executable usage, prerequisites, destination directories and files. This page does not assume a particular CLI flag or claim a real conversion or remote fetch was tested. Work on copies of pictures where relevant.

## Troubleshoot

If the syntax check fails, confirm the checkout is complete and `python3` is available. Review the specific script's help and usage before running any operation. No credentials are required for this offline syntax-only recipe.

## Easy-save terminal output

The optional [Phantom Easy Save guide](../EASY_SAVE_ALL_TOOLS.md) explains how to save program output. Its wrapper accepts `-o` or `--o` **before** the `--` separator. These options belong to the wrapper, not necessarily to this tool. For example, with the documented runner installed:

```bash
SAVER="$HOME/PhantomLabsLaunchers/easy-save/phantom_easy_save.py"
python3 "$SAVER" --o art_vault_new_only_syntax.txt -- python3 -B -m py_compile tools/glitchbyte-art-vault-converter/glitchbyte_art_new_only_v2.py
```

Syntax checks normally print nothing on success. For a meaningful saved report, consult the original tool's supported usage and pass its actual command after `--`. The wrapper cannot create images or structured reports that the tool itself does not output.
