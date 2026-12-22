<!-- GLITCHBYTE-UPLOAD-DOOR:START -->
<div align="right"><a href="https://github.com/Hellfire13666/glitchbyte-phantom-labs/upload/main"><img alt="UPLOAD FILES" src="https://img.shields.io/badge/UPLOAD-FILES-FF8B1F?style=flat-square&logo=github&logoColor=white"></a></div>
<!-- GLITCHBYTE-UPLOAD-DOOR:END -->

# 👻 ROSIEGLITCHBYTE DOMAIN PHANTOM // TOOL SPOTLIGHT

<!-- GLITCHBYTE-ART-COVER:START -->

![Domain Phantom | GlitchByte Phantom Labs official artwork](../../artwork/tool-covers/04_domain_phantom.png)

<!-- GLITCHBYTE-ART-COVER:END -->

**Search Edition · Python 3 · Standard library**

[Python source](../../tools/rosieglitchbyte_domain_phantom.py) · [Tool Vault](../TOOL_VAULT.md)

## 📋 COPY & PASTE BUILD RECIPE // Linux Bash

This first-run check opens and closes the menu offline after cloning.

```bash
# PHANTOM LABS // DOMAIN PHANTOM first-run recipe
set -e
command -v python3
command -v git
if [ ! -d glitchbyte-phantom-labs ]; then
  git clone https://github.com/Hellfire13666/glitchbyte-phantom-labs.git
fi
cd glitchbyte-phantom-labs
python3 tools/rosieglitchbyte_domain_phantom.py --help
printf '00\n' | python3 tools/rosieglitchbyte_domain_phantom.py
```

## Run from the repository root

```bash
python3 tools/rosieglitchbyte_domain_phantom.py
```

Choose **1** for all sources or **2–5** for Google News, Wikipedia, Crossref or Internet Archive respectively. Enter a topic such as **Missouri weather news**. The selected providers receive your query. Results appear in the terminal with titles, URLs and available dates and descriptions. The program opens no browser and writes no reports or exports.

Use **N** and **P** to page through 100 results at a time, **Enter** for a new search or **00** to exit. Duplicate titles and links are filtered. Result counts and relevance depend on provider coverage.

## Troubleshooting

If a source times out, other sources can still return results. Select News alone for current events. If you see a domain prompt or export menu, check whether you are running an older copy.

## Project notes

**December 21, 2026 · AI screw-up again** — The first Search Edition printed search links and included an unwanted export option. [The fix](https://github.com/Hellfire13666/glitchbyte-phantom-labs/commit/2475fef4cfb7eb728be3a80d52e29fd7efc2c9c3) displays results directly in the terminal, 100 per page, without saving or exporting them. The “Missouri weather news” test returned 723 unique results across eight pages. Live counts vary.
