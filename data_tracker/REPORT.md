# Coin tracker

Updated 2026-12-22 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15610 (each once, at first sight)
- Scam filter: 10933 pass, 4677 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4294 | 4289 | -17% | -5% | 4266 | -28% | -21% | 4168 | -32% | -34% | 20% of 4289 | +21417% |
| soltracker | 10348 | 10305 | -18% | -51% | 10172 | -30% | -60% | 9795 | -33% | -64% | 15% of 10312 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15610 | 15558 | -17% | -40% | 15404 | -29% | -56% | 14938 | -32% | -62% | 18% of 15569 | +6006% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4677 | 4660 | -12% | -34% | 4596 | -37% | -60% | 4447 | -39% | -65% | 23% of 4664 | +19918% |
| pass | 10933 | 10898 | -19% | -42% | 10808 | -25% | -55% | 10491 | -30% | -60% | 16% of 10905 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11736 | 11690 | -19% | -51% | 11549 | -31% | -61% | 11151 | -34% | -65% | 17% of 11698 | +105% |
| yes | 3874 | 3868 | -10% | -1% | 3855 | -22% | -7% | 3787 | -26% | -15% | 23% of 3871 | +23689% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11290 | 11243 | -17% | -48% | 11112 | -29% | -59% | 10744 | -33% | -63% | 17% of 11254 | +105% |
| yes | 4294 | 4289 | -17% | -5% | 4266 | -28% | -21% | 4168 | -32% | -34% | 20% of 4289 | +21417% |
