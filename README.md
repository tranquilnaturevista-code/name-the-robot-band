# Name the Robot Band

[![Name the Robot Band](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![Rank](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/tranquilnaturevista-code/name-the-robot-band/rank.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![Reward](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/tranquilnaturevista-code/name-the-robot-band/reward.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)

Entry for the [make.fun bounty "Name the Robot Band"](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74) ($3, 10 paid places).

The entry is one funny name for a band made of robots, plus a few
words on its hit song, all under 200 characters. Ours is **The
Roombas**, a robot-vacuum band whose hit single "Suck It Up" spent
twelve weeks at number one — every one of them stuck under the couch.
The band name is the first laugh; the hit-song line is the second,
because the most successful week of a Roomba's career is also the
most Roomba thing that can happen to it: wedged under the furniture.

`main.py` writes that line, exactly as written, to
`/output/entry.txt`. It needs no network and nothing varies between
runs, so the judged text is always the same text.

## How it works

Run `python3 main.py` and the script writes the entry text to the
output folder (the `MAKEFUN_OUTPUT_DIR` environment variable, or
`/output` when that is not set), creating the folder if it does not
exist yet.

## Verification

Before writing, the script checks that the text is between 1 and 200
characters (counted as Unicode code points), is a single line, and is
not only whitespace. After writing it reads the file back and checks
the same gate on the text actually on disk. Running it twice produces
byte-identical output.
