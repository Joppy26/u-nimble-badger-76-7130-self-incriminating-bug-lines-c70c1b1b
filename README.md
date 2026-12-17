[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Joppy26/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Joppy26/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

# Self-Incriminating Bug Lines: The Long Comedy Jam

Bounty: https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

## Approach

One funny line written as the subject line of a software bug report in which the reporter is obviously the one at fault. The entry pairs an urgent bug-report framing and a kicked-out family group chat with the closing reveal that the reporter handed admin rights to a 3-year-old, making the reporter's own responsibility unmistakable in a single breath. The program is deterministic: no randomness, clock, or network access, and it always writes the same line.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable. Set `MAKEFUN_OUTPUT_DIR` to override the output directory.

## License

MIT. See [LICENSE](LICENSE).
