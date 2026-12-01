<!-- GLITCHBYTE-UPLOAD-DOOR:START -->
<div align="right"><a href="https://github.com/Hellfire13666/glitchbyte-phantom-labs/upload/main"><img alt="UPLOAD FILES" src="https://img.shields.io/badge/UPLOAD-FILES-FF8B1F?style=flat-square&logo=github&logoColor=white"></a></div>
<!-- GLITCHBYTE-UPLOAD-DOOR:END -->

# ✦ SCREAMFRAME // PIXEL AUTOPSY STUDIO

<!-- GLITCHBYTE-ART-COVER:START -->

![SCREAMFRAME | GlitchByte Phantom Labs official artwork](../../artwork/tool-covers/15_screamframe.png)

<!-- GLITCHBYTE-ART-COVER:END -->

## ☣️ INSTALL THE PIXEL AUTOPSY STUDIO

Inspect local screenshots, find duplicates and generate a visual report.

> **GLITCHBYTE PHANTOM LABS // GUEST EDITION** · One-word launcher: `screamframe`

**Windows:** use Ubuntu WSL (native Windows untested). In administrator PowerShell, if needed, run `wsl --install -d Ubuntu`, complete setup, then open Ubuntu. Linux prerequisites: `sudo apt install git python3 python3-pil`.

### 📦 EASY FOUR

Use the same four steps on a fresh system or when HQ already exists. Step 1 clones HQ if missing, or updates the existing checkout with a fast-forward-only pull. A different remote or failed update stops installation.

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) &&
cd "$HOME/glitchbyte-phantom-labs/guest-install/screamframe" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" screamframe --help
```

### 📋 ONE PASTE INSTALL

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) && (cd "$HOME/glitchbyte-phantom-labs/guest-install/screamframe" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
screamframe --help
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. The installer protects existing launchers; if one already exists, do not delete it to force installation. Keep the HQ checkout. If Git refuses an update, preserve local changes and resolve the Git error before retrying.  Fresh-system runtime testing is still pending.

### 🎮 HOW TO USE // First run

Start with `screamframe --demo`. This creates sample pictures and checks them for duplicate or similar content. Next, run the Pictures-folder recipe below using a folder you own. Read the HTML and JSON paths printed in the terminal. Open the HTML report manually in your browser. Your original pictures are not changed.


## 🌱 Beginner recipes

### 🌱 01 // Read the actual command options

Prints supported options without processing images.

```bash
screamframe --help
```

### 🧬 02 // Run the synthetic image demonstration

Creates and analyzes synthetic example images.

```bash
screamframe --demo
```

### ⚡ 03 // Choose a dedicated demo report folder

Writes the demo reports to a dedicated folder.

```bash
screamframe --demo --out "$HOME/ScreamframeGuestReports"
```

### ☣️ 04 // Inspect your own Pictures directory

Reads local images and creates HTML and JSON reports.

```bash
screamframe --folder "$HOME/Pictures" --out "$HOME/ScreamframeGuestReports"
```

### 💎 05 // Include local image previews

Adds image previews to reports; keep these reports private.

```bash
screamframe --folder "$HOME/Pictures" --previews --out "$HOME/ScreamframeGuestReports"
```

## 🌱 More beginner recipes

### 🌱 06 // Demo 1

Inspect synthetic images with distance 0 and a maximum of 4 images. Includes local thumbnails. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 0 --max-images 4 --previews --out "$HOME/ScreamframeGuestReports"
```

### 🌱 07 // Demo 2

Inspect synthetic images with distance 1 and a maximum of 4 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 1 --max-images 4 --out "$HOME/ScreamframeGuestReports"
```

### 🌱 08 // Demo 3

Inspect synthetic images with distance 2 and a maximum of 4 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 2 --max-images 4 --out "$HOME/ScreamframeGuestReports"
```

### 🌱 09 // Demo 4

Inspect synthetic images with distance 3 and a maximum of 8 images. Includes local thumbnails. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 3 --max-images 8 --previews --out "$HOME/ScreamframeGuestReports"
```

### 🌱 10 // Demo 5

Inspect synthetic images with distance 4 and a maximum of 8 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 4 --max-images 8 --out "$HOME/ScreamframeGuestReports"
```

## 🧬 Intermediate recipes

### 🧬 11 // Similarity exercise 6

Inspect synthetic images with distance 5 and a maximum of 8 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 5 --max-images 8 --out "$HOME/ScreamframeGuestReports"
```

### 🧬 12 // Similarity exercise 7

Inspect synthetic images with distance 0 and a maximum of 12 images. Includes local thumbnails. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 0 --max-images 12 --previews --out "$HOME/ScreamframeGuestReports"
```

### 🧬 13 // Similarity exercise 8

Inspect synthetic images with distance 1 and a maximum of 12 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 1 --max-images 12 --out "$HOME/ScreamframeGuestReports"
```

### 🧬 14 // Similarity exercise 9

Inspect synthetic images with distance 2 and a maximum of 12 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 2 --max-images 12 --out "$HOME/ScreamframeGuestReports"
```

### 🧬 15 // Similarity exercise 10

Inspect synthetic images with distance 3 and a maximum of 20 images. Includes local thumbnails. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 3 --max-images 20 --previews --out "$HOME/ScreamframeGuestReports"
```

## 🔥 Advanced practice recipes

### 🔥 16 // Bounded image exercise 11

Inspect synthetic images with distance 4 and a maximum of 20 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 4 --max-images 20 --out "$HOME/ScreamframeGuestReports"
```

### 🔥 17 // Bounded image exercise 12

Inspect synthetic images with distance 5 and a maximum of 20 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 5 --max-images 20 --out "$HOME/ScreamframeGuestReports"
```

### 🔥 18 // Bounded image exercise 13

Inspect synthetic images with distance 0 and a maximum of 30 images. Includes local thumbnails. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 0 --max-images 30 --previews --out "$HOME/ScreamframeGuestReports"
```

### 🔥 19 // Bounded image exercise 14

Inspect synthetic images with distance 1 and a maximum of 30 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 1 --max-images 30 --out "$HOME/ScreamframeGuestReports"
```

### 🔥 20 // Bounded image exercise 15

Inspect synthetic images with distance 2 and a maximum of 30 images. No thumbnails requested. Compare the visual matches; similarity is not proof of identical content.

```bash
screamframe --demo --distance 2 --max-images 30 --out "$HOME/ScreamframeGuestReports"
```

### 💾 Output and help

Creates HTML and JSON reports; demo makes synthetic images. Use a folder you own; previews embed image pixels. Pillow is required. These examples are derived from the documented CLI. The new launcher and WSL execution have not been independently runtime-tested. Existing engine and artwork are unchanged. No new versioned ZIP is certified.

### 🛠 Troubleshooting

- Missing command: run `export PATH="$HOME/.local/bin:$PATH"` and retry.
- Existing launcher: keep it intact; the installer intentionally refuses replacement.
- Missing input folder: choose an existing folder you own. For image examples, create the input and output folders before running.
- Missing reports: check the printed output paths and your chosen output folder.
- Press Ctrl+C to stop a running terminal task.

[Tool Vault](../TOOL_VAULT.md) · [Guest directory](../ETERNAL_GUEST_HEXCODEX.md)

---

## 📚 Original technical reference

**New, independent GlitchByte Phantom Labs offline image-investigation workstation.**

[Python 3 source](../../tools/screamframe-pixel-autopsy/screamframe_pixel_autopsy.py) · [Project README and tested Linux recipe](../../tools/screamframe-pixel-autopsy/README.md) · [Offline tests](../../tools/screamframe-pixel-autopsy/tests/test_screamframe_pixel_autopsy.py) · [Synthetic sample](../../tools/screamframe-pixel-autopsy/examples/screamframe_synthetic_fixture.json)

## What it does

Collects metadata for your **own local image files** without sending their pixels anywhere: original dimensions, file type detected from image bytes, SHA-256 digests, limited EXIF timestamp, 64-bit difference hashes, and extension mismatches. Finds byte-for-byte duplicates and approximate visual echo pairs at an adjustable threshold. Exports a locally searchable HTML dashboard and machine-readable JSON. Any reported similarity is **a screening clue, not proof**.

The original dark-and-lime HTML identity uses midnight charcoal, radioactive lime, signal orange, restrained terminal typography and visual thumbnail cards. No external stylesheet, tracking pixel, remote font, or hosted javascript.

## 📋 COPY & PASTE BUILD RECIPE // LINUX

This builds an independent folder, never resets or merges an existing project. `apt`, `git clone`, and `pip install` are the only setup steps requiring network access.

```bash
sudo apt-get update && sudo apt-get install -y python3 python3-venv python3-pip git
STATION="$HOME/PhantomLabsBuilds/screamframe-pixel-studio"
mkdir -p "$STATION"
cd "$STATION"
if [ ! -d glitchbyte-phantom-labs ]; then git clone https://github.com/Hellfire13666/glitchbyte-phantom-labs.git; fi
cd glitchbyte-phantom-labs
python3 -m venv "$STATION/.screamframe-venv"
"$STATION/.screamframe-venv/bin/python" -m pip install -r tools/screamframe-pixel-autopsy/requirements.txt
SCRIPT="$STATION/glitchbyte-phantom-labs/tools/screamframe-pixel-autopsy/screamframe_pixel_autopsy.py"
"$STATION/.screamframe-venv/bin/python" -m py_compile "$SCRIPT"
"$STATION/.screamframe-venv/bin/python" -m unittest discover -s tools/screamframe-pixel-autopsy/tests -v
"$STATION/.screamframe-venv/bin/python" "$SCRIPT" --demo --out "$STATION/screamframe-reports" --open-browser
```

The demo creates four **synthetic** images, computes real image hashes, detects duplicates/similarities/format discrepancy, and prints the local report paths. If no graphical browser is present, open the printed `[REPORT]` manually.

## Analyze screenshots from a chosen folder

```bash
PY="$HOME/PhantomLabsBuilds/screamframe-pixel-studio/.screamframe-venv/bin/python"
SCRIPT="$HOME/PhantomLabsBuilds/screamframe-pixel-studio/glitchbyte-phantom-labs/tools/screamframe-pixel-autopsy/screamframe_pixel_autopsy.py"
"$PY" "$SCRIPT" --folder "$HOME/Pictures/Screenshots" --previews --open-browser
```

That sample location must exist on your device; replace it with a folder you own. Omit `--previews` to avoid embedding private image pixels into the HTML report.

## Verify the real reports

The demo should print a fresh `screamframe_echo_*.html` and matching `.json` file. From a shell:

```bash
find "$HOME/PhantomLabsBuilds/screamframe-pixel-studio/screamframe-reports" -maxdepth 1 -type f \( -name 'screamframe_echo_*.html' -o -name 'screamframe_echo_*.json' \)
```

Tested locally with Python 3 and Pillow 12.3.0: 8 dedicated unit tests passed, compilation succeeded, and the synthetic demo produced 4 inspected images / 1 identical set / 2 visual pairs / 1 format mismatch / 0 skips. GitHub Actions / Linux CI, external screenshot quality, and long-running scans have not been separately certified by those local tests.

**Boundaries:** no networking, no OCR, no file modification or deletion, no proof of forgery, limited metadata extraction. EXIF fields are untrusted. Scan avoids symlinks, limits size and pixel count, caps total files, and skips its report folder. Reports still contain filenames, hashes, timestamps and optionally thumbnails, so keep them private.

## Troubleshoot

- **Pillow missing:** Activate the project venv and install `requirements.txt`.
- **Folder not found:** Replace the screenshot path with a real folder that your user can read.
- **Firefox did not open:** Open the `[REPORT]` path shown in the terminal manually.
- **No near matches:** dHash is an approximate visual signal; increase `--distance` cautiously, knowing false positives can rise.
- **Reports contain private filenames or previews:** Keep reports local, and omit `--previews` to avoid embedding pixels.

[License notice](../../LICENSE-NOTICE.md) · [Security guide](../../SECURITY.md)

## 💾 Easy Save: `-o name.txt` or `--o name.txt`

First install the shared [Phantom Easy Save runner](../EASY_SAVE_ALL_TOOLS.md). It saves what this existing tool **prints in the terminal**, not its hidden data or structured files. Both `-o` and `--o` work **on the runner** before the `--` separator:

```bash
SAVER="$HOME/PhantomLabsLaunchers/easy-save/phantom_easy_save.py"
# From your HQ repository checkout root:
python3 "$SAVER" --o screamframe_help.txt -- python3 -u tools/screamframe-pixel-autopsy/screamframe_pixel_autopsy.py --help
```

This non-network first test saves **help text**, not research results. Replace the `--help` after the separator with the real run arguments documented elsewhere on this page to save actual printed outcomes. Choose a new output filename each time, because it won't overwrite an existing file. **Legacy exports are unchanged**: the wrapper doesn't disable this tool's own HTML/JSON/CSV/report saving, supply browser interfaces, or produce a clean structured export. For interactive tools or graphics prefer their native options. Future builds implement native `-o` / `--o` when appropriate.
