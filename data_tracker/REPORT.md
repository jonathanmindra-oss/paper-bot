# Coin tracker

Updated 2026-12-01 22:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2291 (each once, at first sight)
- Scam filter: 1574 pass, 717 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 271 | 261 | -19% | -24% | 223 | -44% | -51% | 126 | -50% | -68% | 28% of 263 | +55% |
| jup_trend | 1269 | 1253 | -7% | -0% | 1173 | -10% | -1% | 905 | -6% | -0% | 6% of 1253 | +77703% |
| soltracker | 815 | 796 | -19% | -46% | 704 | -36% | -59% | 432 | -37% | -61% | 12% of 796 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2291 | 2247 | -12% | -2% | 2043 | -21% | -7% | 1430 | -18% | -8% | 10% of 2249 | +44642% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 717 | 706 | -4% | -0% | 656 | -15% | -1% | 488 | -13% | -1% | 12% of 706 | +138957% |
| pass | 1574 | 1541 | -15% | -5% | 1387 | -24% | -13% | 942 | -21% | -15% | 9% of 1543 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1016 | 992 | -21% | -47% | 868 | -39% | -60% | 517 | -40% | -63% | 13% of 993 | +70% |
| yes | 1275 | 1255 | -5% | -0% | 1175 | -8% | -1% | 913 | -6% | -0% | 7% of 1256 | +77569% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1022 | 994 | -18% | -42% | 870 | -36% | -58% | 525 | -39% | -61% | 15% of 996 | +68% |
| yes | 1269 | 1253 | -7% | -0% | 1173 | -10% | -1% | 905 | -6% | -0% | 6% of 1253 | +77703% |
