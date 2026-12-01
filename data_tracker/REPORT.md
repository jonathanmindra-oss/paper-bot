# Coin tracker

Updated 2026-12-01 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1836 (each once, at first sight)
- Scam filter: 1229 pass, 607 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 182 | 169 | -25% | -28% | 143 | -47% | -60% | 50 | -48% | -65% | 29% of 171 | +54% |
| jup_trend | 1080 | 1074 | -4% | -0% | 996 | -8% | -1% | 551 | -4% | +0% | 4% of 1074 | +91508% |
| soltracker | 613 | 601 | -21% | -45% | 545 | -34% | -59% | 173 | -25% | -61% | 12% of 601 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1836 | 1807 | -11% | -1% | 1649 | -19% | -5% | 765 | -11% | -3% | 9% of 1809 | +55297% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 607 | 596 | -4% | -0% | 547 | -13% | -1% | 270 | -6% | -0% | 11% of 596 | +166636% |
| pass | 1229 | 1211 | -15% | -3% | 1102 | -22% | -10% | 495 | -14% | -7% | 8% of 1213 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 749 | 732 | -24% | -49% | 650 | -37% | -60% | 203 | -29% | -62% | 14% of 733 | +66% |
| yes | 1087 | 1075 | -2% | -0% | 999 | -7% | -1% | 562 | -5% | +0% | 5% of 1076 | +91233% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 756 | 733 | -21% | -44% | 653 | -36% | -58% | 214 | -29% | -61% | 16% of 735 | +66% |
| yes | 1080 | 1074 | -4% | -0% | 996 | -8% | -1% | 551 | -4% | +0% | 4% of 1074 | +91508% |
