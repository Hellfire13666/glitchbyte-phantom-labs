# 🟣 DOMAININFO // PURPLE VENOM

**GLITCHBYTE PHANTOM LABS · PRIVACY PRISM · GUEST HEXCODEX**

```text
╔══════════════════════════════════════════════╗
          D O M A I N I N F O
          ◆ P U R P L E  V E N O M ◆
           MOD 02 // DOMAIN PRISM
╚══════════════════════════════════════════════╝
```

💜 Public registration · Local HTML reader · Violet reports

## 📦 EASY FOUR

Linux / Ubuntu WSL. Requires Git and Python 3. No ZIP or external Python packages. Fresh guest checkout only.

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-domaininfo" &&
cd "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" domaininfo example.com
```

## 📋 ONE PASTE

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git "$HOME/glitchbyte-guest-domaininfo" && cd "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo" && sh install.sh && PATH="$HOME/.local/bin:$PATH" domaininfo example.com
```

## ⚡ START

```bash
domaininfo
```

If needed, run `export PATH="$HOME/.local/bin:$PATH"` in a new terminal. Keep the source checkout. Existing launchers are not overwritten; use recipes 17–18 for direct execution.

## 💜 SIMPLE HOW TO

Enter a domain without https:// to read public RDAP registration dates and status. Use --html-file for a local HTML document and --report for an optional purple report. Local source is displayed as text, not executed; the domain lookup does not verify the source document's origin. Reports never overwrite an existing file. Registration requires internet; HTML input is limited to 2 MiB.

## ☣️ TWENTY GUEST RECIPES

### 🟣 01 // START

```bash
domaininfo
```

Enter example.com at the prompt.

### 🟣 02 // COMMAND CODEX

```bash
domaininfo --help
```

Show supported options.

### 🟣 03 // PURPLE VENOM

```bash
domaininfo --banner
```

Display the terminal banner.

### 🟣 04 // DOMAIN PRISM

```bash
domaininfo example.com --module 02
```

Show public registration dates and status.

### 🟣 05 // EXAMPLE ORGANIZATION

```bash
domaininfo example.org
```

Read registration for a reserved example domain.

### 💜 06 // EXAMPLE NETWORK

```bash
domaininfo example.net
```

Read registration for another reserved example domain.

### 💜 07 // HTML VIEWER

```bash
domaininfo example.com --html-file "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/sample.html"
```

Read local metadata and numbered source without executing scripts.

### 💜 08 // ACCESSIBILITY SAMPLE

```bash
domaininfo example.com --html-file "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/sample-accessibility.html"
```

Read local metadata and numbered source without executing scripts.

### 💜 09 // ARTICLE SAMPLE

```bash
domaininfo example.com --html-file "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/sample-article.html"
```

Read local metadata and numbered source without executing scripts.

### 💜 10 // REGISTRATION REPORT

```bash
domaininfo example.com --report prism-registration.html
```

Create a new local report.

### 🔮 11 // SOURCE REPORT

```bash
domaininfo example.com --html-file "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/sample.html" --report prism-1.html
```

Create a purple HTML report containing escaped local source.

### 🔮 12 // ACCESSIBILITY REPORT

```bash
domaininfo example.com --html-file "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/sample-accessibility.html" --report prism-2.html
```

Create a purple HTML report containing escaped local source.

### 🔮 13 // ARTICLE REPORT

```bash
domaininfo example.com --html-file "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/sample-article.html" --report prism-3.html
```

Create a purple HTML report containing escaped local source.

### 🔮 14 // PLAIN OUTPUT

```bash
NO_COLOR=1 domaininfo example.com
```

Suppress body ANSI colors; banner follows terminal detection.

### 🔮 15 // UPPERCASE INPUT

```bash
domaininfo EXAMPLE.COM
```

Normalize uppercase input.

### 🧬 16 // TRAILING DOT

```bash
domaininfo example.com.
```

Normalize a trailing dot.

### 🧬 17 // DIRECT HELP

```bash
python3 "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/domaininfo.py" --help
```

Read help without a launcher.

### 🧬 18 // DIRECT BANNER

```bash
python3 "$HOME/glitchbyte-guest-domaininfo/guest-install/domaininfo/domaininfo.py" --banner
```

Display guest banner directly.

### 🧬 19 // LAUNCHER CHECK

```bash
command -v domaininfo
```

Check the launcher path.

### 🧬 20 // READ REPORT

```bash
firefox prism-1.html
```

After recipe 11, manually open your report if Firefox is installed.

## 🔐 PRIVACY AND VERIFICATION

Guest edition contains Module 02 only. Module 01 is retained in the original private build. User confirmed original Module 02 registration and local source viewer on Linux. This separate GitHub guest packaging still needs runtime verification. No automatic browser launch, no automatic report saving, no private source files or credentials included. Review local HTML before sharing reports.

[Guest HEXCODEX](../ETERNAL_GUEST_HEXCODEX.md) · [Tool Vault](../TOOL_VAULT.md)
