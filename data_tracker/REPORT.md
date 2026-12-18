# Coin tracker

Updated 2026-12-18 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13071 (each once, at first sight)
- Scam filter: 9301 pass, 3770 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3837 | 3833 | -16% | -3% | 3815 | -27% | -15% | 3704 | -31% | -24% | 19% of 3833 | +23938% |
| soltracker | 8234 | 8217 | -19% | -51% | 8119 | -30% | -61% | 7722 | -36% | -65% | 16% of 8224 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13071 | 13047 | -17% | -38% | 12933 | -29% | -56% | 12428 | -34% | -61% | 18% of 13058 | +7132% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3770 | 3764 | -12% | -29% | 3723 | -39% | -60% | 3577 | -41% | -65% | 23% of 3768 | +24558% |
| pass | 9301 | 9283 | -19% | -40% | 9210 | -25% | -55% | 8851 | -31% | -60% | 16% of 9290 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9492 | 9473 | -20% | -51% | 9371 | -32% | -61% | 8949 | -37% | -65% | 17% of 9481 | +103% |
| yes | 3579 | 3574 | -9% | -1% | 3562 | -22% | -6% | 3479 | -26% | -12% | 22% of 3577 | +25630% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9208 | 9188 | -18% | -48% | 9092 | -30% | -59% | 8698 | -36% | -63% | 18% of 9199 | +102% |
| yes | 3837 | 3833 | -16% | -3% | 3815 | -27% | -15% | 3704 | -31% | -24% | 19% of 3833 | +23938% |
