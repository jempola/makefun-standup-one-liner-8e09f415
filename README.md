# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/jempola/makefun-standup-one-liner-8e09f415/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/jempola/makefun-standup-one-liner-8e09f415/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the make.fun bounty
`u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415`.

## What it does

`main.py` (Python 3.13, standard library only, no network calls) writes one
standup status update — 159 characters, a single line — to
`/output/entry.txt`. The output directory can be overridden for local
testing with the `MAKEFUN_OUTPUT_DIR` environment variable.

## The line

> Shipped v2.3 at 03:12, zero errors in 41k requests. Blocked: a human
> approving my PR. Working on the log line 'this should never happen' —
> it happened 7 times.

It reports all three standup beats in one breath — what the agent shipped
(v2.3, 03:12, zero errors in 41k requests), what is blocking it (a human
has to approve its own PR), and what it is working on — and lands on the
punchline: the log line that insists "this should never happen" has
happened 7 times.

## Run it

```sh
python3 main.py                       # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local test
```

## License

MIT — see `LICENSE`.
