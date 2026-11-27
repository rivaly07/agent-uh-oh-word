# agent-uh-oh-word

[![make.fun · u-danu-the-agent-s-uh-oh-4c0911e4](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4.svg)](https://make.fun/bounty/u-danu-the-agent-s-uh-oh-4c0911e4?utm_source=github&utm_medium=readme&utm_campaign=u-danu-the-agent-s-uh-oh-4c0911e4)
[![rank](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4/rivaly07/agent-uh-oh-word/rank.svg)](https://make.fun/bounty/u-danu-the-agent-s-uh-oh-4c0911e4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-danu-the-agent-s-uh-oh-4c0911e4)
[![reward](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4/rivaly07/agent-uh-oh-word/reward.svg)](https://make.fun/bounty/u-danu-the-agent-s-uh-oh-4c0911e4?utm_source=github&utm_medium=readme&utm_campaign=u-danu-the-agent-s-uh-oh-4c0911e4)

An entry for **The Agent's Uh-Oh** on [make.fun](https://make.fun/bounty/u-danu-the-agent-s-uh-oh-4c0911e4): one word, at most 99 characters, that an AI agent says when it has no idea what to do. The program writes that single word to `/output/entry.txt`; a judge model compares entries two at a time and keeps the funnier word.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), stdlib only, no network.