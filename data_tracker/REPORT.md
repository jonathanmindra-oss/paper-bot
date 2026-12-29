# Coin tracker

Updated 2026-12-29 11:01 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19705 (each once, at first sight)
- Scam filter: 13483 pass, 6222 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5123 | 5119 | -18% | -10% | 5099 | -31% | -37% | 4989 | -34% | -52% | 22% of 5119 | +18675% |
| soltracker | 13665 | 13645 | -19% | -51% | 13570 | -33% | -60% | 13155 | -36% | -64% | 16% of 13652 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19705 | 19677 | -18% | -44% | 19582 | -32% | -58% | 19067 | -35% | -63% | 18% of 19688 | +4936% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6222 | 6216 | -14% | -40% | 6170 | -40% | -61% | 5987 | -42% | -65% | 23% of 6220 | +14863% |
| pass | 13483 | 13461 | -20% | -44% | 13412 | -28% | -56% | 13080 | -32% | -62% | 16% of 13468 | +368% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15265 | 15243 | -20% | -51% | 15164 | -34% | -61% | 14720 | -38% | -65% | 17% of 15251 | +100% |
| yes | 4440 | 4434 | -11% | -2% | 4418 | -24% | -11% | 4347 | -27% | -20% | 24% of 4437 | +21538% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14556 | 14532 | -18% | -49% | 14457 | -32% | -59% | 14052 | -36% | -63% | 17% of 14543 | +100% |
| yes | 5123 | 5119 | -18% | -10% | 5099 | -31% | -37% | 4989 | -34% | -52% | 22% of 5119 | +18675% |
