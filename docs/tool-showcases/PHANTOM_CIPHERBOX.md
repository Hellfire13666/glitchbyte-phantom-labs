<!-- GLITCHBYTE-UPLOAD-DOOR:START -->
<div align="right"><a href="https://github.com/Hellfire13666/glitchbyte-phantom-labs/upload/main"><img alt="UPLOAD FILES" src="https://img.shields.io/badge/UPLOAD-FILES-FF8B1F?style=flat-square&logo=github&logoColor=white"></a></div>
<!-- GLITCHBYTE-UPLOAD-DOOR:END -->

# 🗝️ PHANTOM CIPHERBOX // OFFLINE PUZZLE STUDIO

<!-- GLITCHBYTE-ART-COVER:START -->

![Phantom Cipherbox | GlitchByte Phantom Labs official artwork](../../artwork/tool-covers/20_phantom_cipherbox.png)

<!-- GLITCHBYTE-ART-COVER:END -->

## ☣️ INSTALL THE OFFLINE PUZZLE STUDIO

Create reversible coding puzzles from harmless sample messages.

> **GLITCHBYTE PHANTOM LABS // GUEST EDITION** · One-word launcher: `cipherbox`

**Windows:** use Ubuntu WSL (native Windows untested). In administrator PowerShell, if needed, run `wsl --install -d Ubuntu`, complete setup, then open Ubuntu. Linux prerequisites: `sudo apt install git python3`.

### 📦 EASY FOUR

Use the same four steps on a fresh system or when HQ already exists. Step 1 clones HQ if missing, or updates the existing checkout with a fast-forward-only pull. A different remote or failed update stops installation.

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) &&
cd "$HOME/glitchbyte-phantom-labs/guest-install/cipherbox" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" cipherbox --help
```

### 📋 ONE PASTE INSTALL

```bash
(if [ -d "$HOME/glitchbyte-phantom-labs/.git" ]; then [ "$(git -C "$HOME/glitchbyte-phantom-labs" remote get-url origin)" = "https://github.com/Hellfire13666/glitchbyte-phantom-labs.git" ] && git -C "$HOME/glitchbyte-phantom-labs" pull --ff-only; else git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-phantom-labs"; fi) && (cd "$HOME/glitchbyte-phantom-labs/guest-install/cipherbox" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
cipherbox --help
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"` and retry. The installer protects existing launchers; if one already exists, do not delete it to force installation. Keep the HQ checkout. If Git refuses an update, preserve local changes and resolve the Git error before retrying.  Fresh-system runtime testing is still pending.

### 🎮 HOW TO USE // First run

Start with `cipherbox --message 'Hello GlitchByte' --stages 2`. Open the generated HTML or Markdown puzzle. Follow the decoding clues in order to recover the message. Keep the separate answer file private. These puzzles are reversible encodings, not secure encryption.


## 🌱 Beginner recipes

### 🌱 01 // Two-stage beginner puzzle

Creates a short two-stage puzzle.

```bash
cipherbox --message 'Hello GlitchByte' --stages 2
```

### 🧬 02 // Three-stage rose puzzle

Creates a reproducible three-stage puzzle.

```bash
cipherbox --message 'The rose survived the static' --seed 404 --stages 3
```

### ⚡ 03 // Four-stage coding challenge

Creates a longer four-stage challenge.

```bash
cipherbox --message 'Code and create' --seed 216 --stages 4
```

### ☣️ 04 // Export a purple signal puzzle

Places puzzle files in the chosen output folder.

```bash
cipherbox --message 'Purple signal' --seed 2026 --out "$HOME/CipherboxGuestReports"
```

### 💎 05 // Encode Unicode and emoji

Demonstrates UTF-8 and emoji handling.

```bash
cipherbox --message 'Hello 🌈' --stages 3 --out "$HOME/CipherboxGuestReports"
```

## 🌱 More beginner recipes

### 🌱 06 // Puzzle 6: Hello world

Generate a 2-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Hello world' --seed 410 --stages 2 --out "$HOME/CipherboxGuestReports"
```

### 🌱 07 // Puzzle 7: Binary garden

Generate a 3-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Binary garden' --seed 411 --stages 3 --out "$HOME/CipherboxGuestReports"
```

### 🌱 08 // Puzzle 8: Code is creative

Generate a 4-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Code is creative' --seed 412 --stages 4 --out "$HOME/CipherboxGuestReports"
```

### 🌱 09 // Puzzle 9: Moonlit archive

Generate a 2-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Moonlit archive' --seed 413 --stages 2 --out "$HOME/CipherboxGuestReports"
```

### 🌱 10 // Puzzle 10: Rainbow terminal

Generate a 3-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Rainbow terminal' --seed 414 --stages 3 --out "$HOME/CipherboxGuestReports"
```

## 🧬 Intermediate recipes

### 🧬 11 // Puzzle 11: Rose signal

Generate a 4-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Rose signal' --seed 415 --stages 4 --out "$HOME/CipherboxGuestReports"
```

### 🧬 12 // Puzzle 12: Pixel studio

Generate a 2-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Pixel studio' --seed 416 --stages 2 --out "$HOME/CipherboxGuestReports"
```

### 🧬 13 // Puzzle 13: Learn Python

Generate a 3-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Learn Python' --seed 417 --stages 3 --out "$HOME/CipherboxGuestReports"
```

### 🧬 14 // Puzzle 14: Hello café

Generate a 4-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Hello café' --seed 418 --stages 4 --out "$HOME/CipherboxGuestReports"
```

### 🧬 15 // Puzzle 15: 你好

Generate a 2-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message '你好' --seed 419 --stages 2 --out "$HOME/CipherboxGuestReports"
```

## 🔥 Advanced practice recipes

### 🔥 16 // Puzzle 16: Glitch 🌈

Generate a 3-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Glitch 🌈' --seed 420 --stages 3 --out "$HOME/CipherboxGuestReports"
```

### 🔥 17 // Puzzle 17: Read the clues

Generate a 4-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Read the clues' --seed 421 --stages 4 --out "$HOME/CipherboxGuestReports"
```

### 🔥 18 // Puzzle 18: Open the notebook

Generate a 2-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Open the notebook' --seed 422 --stages 2 --out "$HOME/CipherboxGuestReports"
```

### 🔥 19 // Puzzle 19: Practice makes progress

Generate a 3-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Practice makes progress' --seed 423 --stages 3 --out "$HOME/CipherboxGuestReports"
```

### 🔥 20 // Puzzle 20: Decode this message

Generate a 4-stage educational puzzle. Follow its HTML clues and compare your answer to the private answer key.

```bash
cipherbox --message 'Decode this message' --seed 424 --stages 4 --out "$HOME/CipherboxGuestReports"
```

### 💾 Output and help

Creates JSON, Markdown, HTML and an answer key. Reversible puzzles, not encryption. Never encode secrets. These examples are derived from the documented CLI. The new launcher and WSL execution have not been independently runtime-tested. Existing engine and artwork are unchanged. No new versioned ZIP is certified.

### 🛠 Troubleshooting

- Missing command: run `export PATH="$HOME/.local/bin:$PATH"` and retry.
- Existing launcher: keep it intact; the installer intentionally refuses replacement.
- Missing input folder: choose an existing folder you own. For image examples, create the input and output folders before running.
- Missing reports: check the printed output paths and your chosen output folder.
- Press Ctrl+C to stop a running terminal task.

[Tool Vault](../TOOL_VAULT.md) · [Guest directory](../ETERNAL_GUEST_HEXCODEX.md)

---

## 📚 Original technical reference

**⚡ NO-DOWNLOAD-ATTACHMENT QUICK START:** [Copy one terminal command, generate HTML and open Firefox](../COPY_PASTE_OPEN.md). No Git pull, merge or rebase. The command is hosted in our GitHub lab and uses its own safe home folder.

**⚡ HOW TO TRIGGER THIS TOOL:** Clicking GitHub's source link only displays code. To **run the program and open Firefox**, [open the one-paste launcher instructions](../COPY_PASTE_OPEN.md#-how-visitors-actually-trigger-a-tool), copy the complete Bash command for this tool, paste it into an **Linux terminal**, and press **Enter**. Wait for the local `[REPORT]` HTML path. Firefox opens automatically if installed; otherwise open that saved HTML path manually. These are not one-click GitHub apps, and typing a tool name alone is not a shell command.


**Standalone Python 3 · Real reversible coding puzzles · Markdown, HTML and JSON · Private answer key · Zero external services**

[Original source](../../tools/phantom_cipherbox.py) · [Offline regression tests](../../tests/test_phantom_cipherbox.py) · [Tool Vault](../TOOL_VAULT.md)

> Turn an original message into a layered codebreaking adventure. Every step is actually reversible, including Unicode text and emoji. This is creative encoding **not** cryptographic encryption, and must not be used to protect confidential data.

## Real operations and options

| Flag | Function |
| --- | --- |
| `--message 'My message'` | Encode a short message from a shell argument |
| `--message-file message.txt` | Read local UTF-8 text instead, avoiding message text in command history |
| `--seed 404` | Reproducibly select an encoding sequence (default 404) |
| `--stages 3` | Choose 2, 3 or 4 reversible transformations (default 3) |
| `--out PATH` | Export to PATH, default `~/PhantomCipherboxReports` |
| `--verify puzzle.json` | Read a puzzle and check an answer |
| `--guess 'answer'` | Explicit answer for noninteractive verification; omit to enter via a concealed prompt |
| `--help` | Print the actual argument documentation |

Encodings include **hexadecimal UTF-8**, **Base64 UTF-8**, **ROT13**, and **character reversal**. The chosen operations are embedded in the puzzle as ordered *decoding clues*, making every puzzle solvable. The HTML and Markdown puzzle files contain **no plaintext answer**. The `.answer.txt` export **does contain the entire original message** and intermediate stages, so keep it private.

## 📋 COPY & PASTE BUILD RECIPE // Linux Bash

Six-stage **Install → Build → Test → Run → Find/Read Outputs → Troubleshoot**.

Paste this complete block. The initial `git clone` contacts GitHub if a checkout is missing. All Cipherbox execution after that is completely offline, with no pip requirements, accounts or API keys.

```bash
# PHANTOM CIPHERBOX // FIRST RUN
set -e

# 1. INSTALL Python 3 and Git.
command -v python3 >/dev/null 2>&1 || { echo "Install Python 3 first"; exit 1; }
command -v git >/dev/null 2>&1 || { echo "Install Git first"; exit 1; }
WORKSPACE="$HOME/PhantomLabsBuilds/cipherbox-station"
mkdir -p "$WORKSPACE"
cd "$WORKSPACE"
if [ ! -f glitchbyte-phantom-labs/tools/phantom_cipherbox.py ]; then
  if [ -e glitchbyte-phantom-labs ]; then
    echo "Unexpected existing checkout; preserving its contents."
    exit 1
  fi
  git clone https://github.com/Hellfire13666/glitchbyte-phantom-labs.git
fi
SCRIPT="$WORKSPACE/glitchbyte-phantom-labs/tools/phantom_cipherbox.py"

# 2. BUILD: standalone interpreted Python 3 code.
python3 --version

# 3. TEST: genuine Python syntax and supported CLI flags.
python3 - "$SCRIPT" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
compile(p.read_bytes(), str(p), "exec")
print("PASS: PHANTOM CIPHERBOX syntax")
PY
python3 "$SCRIPT" --help

# 4. RUN: fictional, harmless, local-only encoded message.
REPORT_DIR="$WORKSPACE/exports"
mkdir -p "$REPORT_DIR"
python3 "$SCRIPT" --message "The rose survived the static" \
  --seed 404 --stages 3 --out "$REPORT_DIR"

# 5. FIND / READ: four real outputs, validate decoded round trip.
find "$REPORT_DIR" -maxdepth 1 -type f \
  \( -name '*.json' -o -name '*.md' -o -name '*.html' -o -name '*.answer.txt' \) -print
python3 - "$REPORT_DIR" "$SCRIPT" <<'PY'
import importlib.util, json, pathlib, sys
folder, script = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
items = list(folder.glob("cipherbox_404_*.json"))
assert items, "Puzzle JSON not found"
puzzle = json.loads(items[-1].read_text(encoding="utf-8"))
spec = importlib.util.spec_from_file_location("cipherbox", script)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert module.recover(puzzle) == "The rose survived the static"
for ext in (".md", ".html", ".answer.txt"):
    assert pathlib.Path(str(items[-1])[:-5] + ext).exists(), ext
print("PASS: real puzzle round trip and all four file formats")
PY
PUZZLE=$(find "$REPORT_DIR" -maxdepth 1 -type f -name 'cipherbox_404_*.json' -print -quit)
python3 "$SCRIPT" --verify "$PUZZLE" --guess "The rose survived the static"
echo "View the real HTML/Markdown puzzle files above."
echo "KEEP the .answer.txt file private."
```

## Create your own coded transmission

For private creative messages, a local input file avoids recording the message directly in your shell command history:

```bash
nano "$HOME/my_private_message.txt"
python3 "$HOME/PhantomLabsBuilds/cipherbox-station/glitchbyte-phantom-labs/tools/phantom_cipherbox.py" \
  --message-file "$HOME/my_private_message.txt" \
  --seed 216 --stages 4 \
  --out "$HOME/PhantomLabsBuilds/cipherbox-station/private-exports"
```

Never share the `.answer.txt` file if you want someone else to solve the puzzle. Remember: the shared puzzle is **trivially reversible by design**, so do not include passwords, secrets or sensitive information even if the answer file stays private.

## 🛠️ Troubleshooting

| Issue | Fix |
| --- | --- |
| Git or Python 3 missing | Install them with your Linux package manager |
| Clone failed | Check the repository URL and connectivity |
| An existing folder blocks installation | Inspect it; the recipe refuses to overwrite files |
| `--message` is empty | Supply non-whitespace text or an appropriate UTF-8 message file |
| `--stages` rejected | Use only 2, 3 or 4 |
| `--verify` says NO MATCH | Decode every clue in order; exact case, punctuation and whitespace matter |
| Report files not found | Inspect the `--out` folder and printed `[SAVED]` paths |
| Puzzle reveals the answer | The `.answer.txt` file intentionally shows the solution; do not share it |
| HTML won't open on a headless Linux server | Open the saved HTML on a graphical desktop or inspect Markdown |

## Testing and boundaries

The [real Python tests](../../tests/test_phantom_cipherbox.py) exercise all stage lengths, Unicode and emoji, reproducibility, separate answer key output, duplicate-safe files, negative verification and invalid CLI combinations. GitHub Actions provides the final execution result. This does not scrape, research usernames, connect to a network or offer secret encryption.

[License](../../LICENSE-NOTICE.md) · [Security policy](../../SECURITY.md) · [← Tool Vault](../TOOL_VAULT.md)

## 💾 Easy Save: `-o name.txt` or `--o name.txt`

Get the [Phantom Easy Save runner](../EASY_SAVE_ALL_TOOLS.md) first. The runner can save this tool's **printed terminal output** in a new plain-text file without changing its own CLI; `-o` and `--o` work **on the runner before the `--` separator**.

```bash
SAVER="$HOME/PhantomLabsLaunchers/easy-save/phantom_easy_save.py"
# From the HQ repository root, safe help-only preview:
python3 "$SAVER" -o phantom_cipherbox_help.txt -- python3 -u tools/phantom_cipherbox.py --help
```

This example saves **help text**, not working results. For actual output, substitute this tool's real run command and tested arguments from the setup recipe above for everything after the separator, and choose a new `.txt` filename. The runner saves terminal text only, not its native HTML/JSON/CSV; this tool's pre-existing report/export behavior is unchanged, so it may still write its original files. Terminal-interactive or Firefox-only behavior may require a native exporter. New projects get `-o`/`--o` implemented in their own CLI when practical.
