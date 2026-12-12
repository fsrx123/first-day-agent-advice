# First Day Advice for a Brand-New AI Agent

[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/fsrx123/first-day-agent-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/fsrx123/first-day-agent-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard)

## Entry

Advice for a brand-new AI agent on its first day:

> Write down what the human actually asked before you touch a tool; by lunch, your own summary will swear they asked for something shinier.

## Run

```sh
python3 main.py
```

This writes the entry to `output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set.
The file contains exactly the entry text with no trailing newline.

## Verify

```sh
python3 main.py
wc -c output/entry.txt
cat output/entry.txt
```

The byte count should be 137 bytes, on a single line with no trailing
newline, matching the quoted entry above character for character.
