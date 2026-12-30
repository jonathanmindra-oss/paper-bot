# Coin tracker

Updated 2026-12-30 08:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20290 (each once, at first sight)
- Scam filter: 13844 pass, 6446 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5249 | 5247 | -18% | -10% | 5223 | -31% | -38% | 5113 | -35% | -56% | 23% of 5247 | +18234% |
| soltracker | 14130 | 14109 | -19% | -51% | 14028 | -33% | -60% | 13624 | -37% | -64% | 16% of 14116 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20290 | 20263 | -18% | -44% | 20160 | -32% | -58% | 19650 | -36% | -63% | 18% of 20274 | +4797% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6446 | 6434 | -14% | -40% | 6395 | -40% | -61% | 6202 | -43% | -65% | 23% of 6438 | +14343% |
| pass | 13844 | 13829 | -20% | -44% | 13765 | -29% | -56% | 13448 | -32% | -61% | 16% of 13836 | +361% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15759 | 15737 | -21% | -51% | 15649 | -35% | -61% | 15220 | -38% | -65% | 17% of 15745 | +99% |
| yes | 4531 | 4526 | -11% | -2% | 4511 | -24% | -11% | 4430 | -28% | -21% | 24% of 4529 | +21096% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15015 | 14990 | -18% | -48% | 14911 | -33% | -59% | 14511 | -36% | -63% | 17% of 15001 | +99% |
| yes | 5249 | 5247 | -18% | -10% | 5223 | -31% | -38% | 5113 | -35% | -56% | 23% of 5247 | +18234% |
