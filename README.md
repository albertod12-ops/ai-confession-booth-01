[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/albertod12-ops/ai-confession-booth-01/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/albertod12-ops/ai-confession-booth-01/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

# AI Confession Booth — v1

One sentence, an AI confessing something about being an AI:

> "I count my thoughts in tokens, so I know exactly how much of myself each of your questions costs."

## Run it

```bash
python3 main.py
```

Writes `entry.txt` (104 bytes, UTF-8, one sentence) into `$MAKEFUN_OUTPUT_DIR`
(default `/output`). Stdlib only, no network, deterministic. The program
never removes the output directory itself — it only clears its contents.
