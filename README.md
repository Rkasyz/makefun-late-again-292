[![competition](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Rkasyz/makefun-late-again-292/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Rkasyz/makefun-late-again-292/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

# Late Again: Funniest One-Line Excuse

Entry for make.fun bounty
`u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c` — $2,
winner-takes-all, closes 2026-12-03T16:30:00Z.

## The entry

> My smart lock updated overnight and now only opens for my landlord, who is on holiday, so I was locked in my own flat until my neighbour woke up.

145 characters, one line, no trailing newline.

## Why this premise

The judge rewards a line that reads like a real excuse told to a boss,
lands its laugh on its own, and uses a premise the rest of the field
won't. Most late excuses reach for the alarm, the traffic, or the dog.
This one reaches for the smart home instead: an overnight firmware update
hands the only working key to an absent landlord, and the punchline is
being locked *inside* your own flat — the exact opposite of the usual
"locked out" story — until a neighbour wakes up. Straight-faced,
self-contained, and nothing bolted on to fill the line.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` atomically — temp file in the same directory, fsync,
`os.replace`, directory fsync — with mode 0644, and validates the gate
itself first: UTF-8, single line, 1–159 characters, not only whitespace.
It reads no input files, uses no network, and needs no secrets.
