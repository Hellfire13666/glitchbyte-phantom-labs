# Art Vault New-Only Converter

## ☣️ INSTALL THE NEW-ONLY CONVERTER

Convert new local artwork into WebP copies while retaining originals.

> **GLITCHBYTE PHANTOM LABS // GUEST EDITION** · One-word launcher: `artvault`

**Windows:** use Ubuntu WSL (native Windows untested). In administrator PowerShell, if needed, run `wsl --install -d Ubuntu`, complete setup, then open Ubuntu. Linux prerequisites: `sudo apt install git python3 python3-pil`.

### 📦 EASY FOUR

Use the same four steps on a fresh system or when HQ already exists. Step 1 clones HQ if missing, or updates the existing checkout with a fast-forward-only pull. A different remote or failed update stops installation.

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) &&
cd "$HOME/glitchbyte-phantom-labs/guest-install/artvault" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" artvault --help
```

### 📋 ONE PASTE INSTALL

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) && (cd "$HOME/glitchbyte-phantom-labs/guest-install/artvault" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
artvault --help
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. The installer protects existing launchers; if one already exists, do not delete it to force installation. Keep the HQ checkout. If Git refuses an update, preserve local changes and resolve the Git error before retrying.  Fresh-system runtime testing is still pending.

### 🎮 HOW TO USE // First run

Create the input and output folders named in the recipe, then put a copy of a picture in the input folder. Run the conversion recipe below. Open the output folder to find the WebP copy. The original remains unchanged. The history remembers handled pictures, so do not delete it just to repeat a conversion.


## 🌱 Beginner recipes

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

## 🌱 More beginner recipes

### 🌱 06 // Convert sketches in a separate collection

Create an independent sketches collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Sketches/input" "$HOME/ArtVaultGuest/Sketches/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Sketches/input" --dest "$HOME/ArtVaultGuest/Sketches/output" --history "$HOME/ArtVaultGuest/Sketches/history.json"
```

### 🌱 07 // Convert icons in a separate collection

Create an independent icons collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Icons/input" "$HOME/ArtVaultGuest/Icons/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Icons/input" --dest "$HOME/ArtVaultGuest/Icons/output" --history "$HOME/ArtVaultGuest/Icons/history.json"
```

### 🌱 08 // Convert textures in a separate collection

Create an independent textures collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Textures/input" "$HOME/ArtVaultGuest/Textures/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Textures/input" --dest "$HOME/ArtVaultGuest/Textures/output" --history "$HOME/ArtVaultGuest/Textures/history.json"
```

### 🌱 09 // Convert posters in a separate collection

Create an independent posters collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Posters/input" "$HOME/ArtVaultGuest/Posters/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Posters/input" --dest "$HOME/ArtVaultGuest/Posters/output" --history "$HOME/ArtVaultGuest/Posters/history.json"
```

### 🌱 10 // Convert banners in a separate collection

Create an independent banners collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Banners/input" "$HOME/ArtVaultGuest/Banners/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Banners/input" --dest "$HOME/ArtVaultGuest/Banners/output" --history "$HOME/ArtVaultGuest/Banners/history.json"
```

## 🧬 Intermediate recipes

### 🧬 11 // Convert mockups in a separate collection

Create an independent mockups collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Mockups/input" "$HOME/ArtVaultGuest/Mockups/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Mockups/input" --dest "$HOME/ArtVaultGuest/Mockups/output" --history "$HOME/ArtVaultGuest/Mockups/history.json"
```

### 🧬 12 // Convert photos in a separate collection

Create an independent photos collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Photos/input" "$HOME/ArtVaultGuest/Photos/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Photos/input" --dest "$HOME/ArtVaultGuest/Photos/output" --history "$HOME/ArtVaultGuest/Photos/history.json"
```

### 🧬 13 // Convert collages in a separate collection

Create an independent collages collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Collages/input" "$HOME/ArtVaultGuest/Collages/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Collages/input" --dest "$HOME/ArtVaultGuest/Collages/output" --history "$HOME/ArtVaultGuest/Collages/history.json"
```

### 🧬 14 // Convert backgrounds in a separate collection

Create an independent backgrounds collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Backgrounds/input" "$HOME/ArtVaultGuest/Backgrounds/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Backgrounds/input" --dest "$HOME/ArtVaultGuest/Backgrounds/output" --history "$HOME/ArtVaultGuest/Backgrounds/history.json"
```

### 🧬 15 // Convert logos in a separate collection

Create an independent logos collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Logos/input" "$HOME/ArtVaultGuest/Logos/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Logos/input" --dest "$HOME/ArtVaultGuest/Logos/output" --history "$HOME/ArtVaultGuest/Logos/history.json"
```

## 🔥 Advanced practice recipes

### 🔥 16 // Convert patterns in a separate collection

Create an independent patterns collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Patterns/input" "$HOME/ArtVaultGuest/Patterns/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Patterns/input" --dest "$HOME/ArtVaultGuest/Patterns/output" --history "$HOME/ArtVaultGuest/Patterns/history.json"
```

### 🔥 17 // Convert thumbnails in a separate collection

Create an independent thumbnails collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Thumbnails/input" "$HOME/ArtVaultGuest/Thumbnails/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Thumbnails/input" --dest "$HOME/ArtVaultGuest/Thumbnails/output" --history "$HOME/ArtVaultGuest/Thumbnails/history.json"
```

### 🔥 18 // Convert illustrations in a separate collection

Create an independent illustrations collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Illustrations/input" "$HOME/ArtVaultGuest/Illustrations/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Illustrations/input" --dest "$HOME/ArtVaultGuest/Illustrations/output" --history "$HOME/ArtVaultGuest/Illustrations/history.json"
```

### 🔥 19 // Convert stickers in a separate collection

Create an independent stickers collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Stickers/input" "$HOME/ArtVaultGuest/Stickers/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Stickers/input" --dest "$HOME/ArtVaultGuest/Stickers/output" --history "$HOME/ArtVaultGuest/Stickers/history.json"
```

### 🔥 20 // Convert practice in a separate collection

Create an independent practice collection. Copy an image into its input folder, run the converter line, and inspect output for WebP copies. Re-running retains its own history.

```bash
mkdir -p "$HOME/ArtVaultGuest/Practice/input" "$HOME/ArtVaultGuest/Practice/output"
# Put a copy of your image in the input folder before running the next line.
artvault --source "$HOME/ArtVaultGuest/Practice/input" --dest "$HOME/ArtVaultGuest/Practice/output" --history "$HOME/ArtVaultGuest/Practice/history.json"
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
