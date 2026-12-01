# Coin tracker

Updated 2026-12-01 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2274 (each once, at first sight)
- Scam filter: 1562 pass, 712 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 268 | 257 | -19% | -25% | 217 | -46% | -55% | 121 | -51% | -68% | 28% of 259 | +56% |
| jup_trend | 1262 | 1248 | -7% | -0% | 1166 | -10% | -1% | 902 | -6% | -0% | 5% of 1248 | +78169% |
| soltracker | 807 | 796 | -19% | -46% | 704 | -36% | -59% | 432 | -37% | -61% | 12% of 796 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2274 | 2238 | -12% | -2% | 2031 | -21% | -7% | 1423 | -18% | -8% | 10% of 2240 | +44906% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 712 | 704 | -4% | -0% | 654 | -15% | -2% | 485 | -13% | -1% | 12% of 704 | +139381% |
| pass | 1562 | 1534 | -15% | -5% | 1377 | -24% | -13% | 938 | -21% | -14% | 9% of 1536 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1006 | 989 | -21% | -47% | 862 | -39% | -60% | 514 | -40% | -63% | 13% of 990 | +70% |
| yes | 1268 | 1249 | -5% | -0% | 1169 | -8% | -1% | 909 | -6% | -0% | 7% of 1250 | +77967% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1012 | 990 | -18% | -42% | 865 | -37% | -58% | 521 | -39% | -61% | 15% of 992 | +68% |
| yes | 1262 | 1248 | -7% | -0% | 1166 | -10% | -1% | 902 | -6% | -0% | 5% of 1248 | +78169% |
