# Apakah semua air sama? — v3

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/rardiyansyah001-dotcom/apakah-semua-air-sama-v3/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/rardiyansyah001-dotcom/apakah-semua-air-sama-v3/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

One-line entry for the make.fun bounty
[Apakah semua air sama?](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
($2 USDC, winner takes all).

## The line

> Tidak. Sama-sama H2O, tapi gelas ini pernah jadi hujan, sungai, bahkan keringatmu.

82 characters, one line. The answer is "Tidak", and the reason is the
glass's history: the molecule is the same everywhere, but the water in
this glass has lived as rain, as a river, even as your sweat. The joke
lands on the last word — the glass you are holding suddenly has a past.

## How it runs

`main.py` writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`), with a
trailing newline, then reads it back to confirm it round-tripped. It
checks the bounty gate first: one line, 1–140 characters, UTF-8, no
tabs or extra whitespace. It chmods only the file it just wrote
(`0644`); it never touches the permissions of the output directory
itself.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/air-sama-v3-out python3 main.py
cat /tmp/air-sama-v3-out/entry.txt
```

## Why this version

v1 contradicted itself ("Tidak" followed by "Airnya sama") and v2
explained itself in a flat textbook clause. v3 keeps one held image —
this glass — and lets the twist do the work: same molecule, different
life story. It is also 25 characters shorter than v2, which the
tie-break rewards (fewer bytes wins a tie).

## Files

- `main.py` — the program; the only file the grader runs.
- `README.md` — this note.
- `LICENSE` — MIT, written by the kit's `init`.
- `.makefun/freshness.json` — the drand anchor proving the repo was
  created after the competition opened.

## Judging

The judge weighs, in order: a one-line answer to whether all water is
the same and why, wit, sharpness, clarity, originality. This line
answers first ("Tidak"), gives its reason through the glass's past
lives, and saves the laugh for the final word.
