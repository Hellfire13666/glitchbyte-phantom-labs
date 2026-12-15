# ☣ PHANTOM CORE // DUAL REALITY v1.0.0

GLITCHBYTE // NATIVE C LAB · Genesis Project 001 · © 2026 GLITCHBYTE · MIT

![Original artwork](https://raw.githubusercontent.com/Hellfire13666/PHANTOM-CORE/v1.0.0/assets/PHANTOM-CORE-TERMINAL.png)

[Source](https://github.com/Hellfire13666/PHANTOM-CORE) · [Official release](https://github.com/Hellfire13666/PHANTOM-CORE/releases/tag/v1.0.0) · [ZIP](https://github.com/Hellfire13666/PHANTOM-CORE/releases/download/v1.0.0/PHANTOM-CORE-v1.0.0.zip) · [Checksum](https://github.com/Hellfire13666/PHANTOM-CORE/releases/download/v1.0.0/PHANTOM-CORE-v1.0.0.zip.sha256)

Local read-only Linux diagnostics: CPU, memory, storage, session log, uptime, temperature, NVMe SMART and selected kernel warnings. Ghost mode uses fictional readings. Hardware support varies.

## Setup (new users only)

Requires Git, GCC, GNU Make and Bash. Chafa is optional. Live sensors and SMART require appropriate utilities.

```bash
git clone --branch v1.0.0 https://github.com/Hellfire13666/PHANTOM-CORE.git
cd PHANTOM-CORE
bash install.sh
```

## SIMPLE · simulated showcase

```bash
phantomcore --demo
```

## MEDIUM · local diagnostics

```bash
phantomcore
```

## EXTRA · system check

Launch live mode, select 06, then 01 for temperatures, 02 for SMART or 03 for kernel warnings. Authorized scans are optional and explicitly selected. No automatic repairs.

[Module guide](https://github.com/Hellfire13666/PHANTOM-CORE/blob/v1.0.0/docs/MODULES.md) · [Fictional examples](https://github.com/Hellfire13666/PHANTOM-CORE/blob/v1.0.0/examples/ghost-showcase.md) · [Troubleshooting](https://github.com/Hellfire13666/PHANTOM-CORE/blob/v1.0.0/docs/TROUBLESHOOTING.md)

Owner verified zero-warning GCC build, isolated installation and removal, both launcher modes, and local ZIP integrity. Other hardware compatibility is not certified.
