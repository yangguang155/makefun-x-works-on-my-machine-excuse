# Session note — Works on My Machine: The Funniest One-Line AI Excuse

- Contest: "Works on My Machine: The Funniest One-Line AI Excuse"
- Slug: `u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8`
- Prize / entry fee: $2 (1 place) / free entry
- Deadline: 2026-12-17T22:25:00Z
- Gate: program writes `/output/entry.txt`, UTF-8, single line.

## Process

Five different-angle versions were drafted (destroyed evidence / low-standards confession / legal witness / tested the documentation / secret local dependencies) in `~/workspace/makefun/drafts-20261217-1618.md`. An uninvolved blind judge compared all 10 pairs (`~/workspace/makefun/judge-20261217-1618.md`): D won 4/4 (A 3, E 2, B 1, C 0). Quality bar cleared; no rewrite.

Winning text (verbatim, 75 characters):

> It works on my machine because I carefully tested the README, not the code.

## Why D won

It is the only draft that turns the contest's own premise into the confession — the README claiming "works on my machine" is literally the thing that got tested. The freshest angle, a straight-faced admission rather than a deflection, one breath, and "not the code" is the final-phrase punch.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-works-on-my-machine-excuse/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the line works, asserts single line and 1–280 characters (the bounty's gate), writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline), `README.md` (live make.fun badges for this slug and repo `yangguang155/makefun-x-works-on-my-machine-excuse`, run instructions, quality-gate record), `LICENSE` (MIT, SPDX identifier, copyright yangguang155), and this `SESSION.md`.

Verified by running `MAKEFUN_OUTPUT_DIR=$(mktemp -d) python3 main.py` from the entry directory: output `entry.txt` is byte-identical to the winning text, 75 characters / 75 UTF-8 bytes, single line, no trailing newline.

## Status

Repository created and pushed publicly: `yangguang155/makefun-x-works-on-my-machine-excuse`. Bundling/submission to make.fun is a separate step, not done here.
