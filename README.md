# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Joppy26/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Joppy26/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Bounty: https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

## Approach

The entry is a single bug-report subject line:

> All our files disappeared after I clicked 'Delete all' to check if it would ask twice

The reporter is plainly at fault: they clicked "Delete all" as an experiment, expecting a second confirmation that never came. The situation needs no technical background to understand, the blunder is clear from the line alone, and the punchline turns on the final words, "ask twice".

`main.py` is deterministic. It writes the line, plus a trailing newline, as UTF-8 to `entry.txt` in `MAKEFUN_OUTPUT_DIR` when that variable is set, otherwise to `/output` when writable, otherwise to `./output`.

## Run

```bash
python3 main.py
```

## License

MIT
