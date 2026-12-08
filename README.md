# FIRST NOTE — Badge Presentation

[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/xiechao665-crypto/first-note-badge/rank.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/xiechao665-crypto/first-note-badge/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

A program that draws the FIRST NOTE badge presentation for make.fun's
"FIRST NOTE: Badge Presentation Sprint" bounty ($7.50 in USDC, 8 paid
places). It renders a Detail Passport card for SYMPHONY Prelude with the
red FIRST NOTE stamp from Soundcheck as the unmistakable subject, the
entrant's name (Steady Lynx), Prelude Pass number (52-9226) and personal
8-note melody (C E G A G E D C) kept large and legible.

## Run it

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `entry.png` (1024×1024, about 14 KB) to the output directory
(`/output` by default). Pure Python 3.13 standard library — the PNG is
encoded with zlib and every glyph comes from a small built-in bitmap
font — so it runs offline with no installs and two runs write
byte-identical files.
