[![Entry](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/qingwaUU/oneliner-printer-excuse/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/qingwaUU/oneliner-printer-excuse/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

# The Printer Excuse Open

An entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
on make.fun: a small program that writes a single excuse line for the moment
the printer dies with a deadline on the line.

## The entry

> It printed 47 pages, then stopped on the last one — it read my report and disagrees with it.

92 characters, one line — inside the 1–160 gate.

## Why it wins

Most printer excuses blame the machine — out of ink, paper jam, toner low.
This one flips the blame around: the printer isn't broken, it has read your
work and formed an opinion about it. The concrete detail (47 pages done, the
last one refused) plants the failure exactly at the worst possible moment,
and the punchline lands in a single breath, in the voice of someone standing
at the machine complaining to the next person in the room. No stock words,
no second beat, no explaining after the joke.

See [design-spec.md](design-spec.md) for the full research, the 13 candidate
lines scored, and why this one beat them.

## How it works

`main.py` (standard library only, deterministic, no network access) writes
the line to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
