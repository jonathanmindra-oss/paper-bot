# Coin tracker

Updated 2026-12-22 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15667 (each once, at first sight)
- Scam filter: 10971 pass, 4696 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4311 | 4300 | -17% | -5% | 4273 | -28% | -21% | 4182 | -32% | -34% | 20% of 4300 | +21382% |
| soltracker | 10389 | 10353 | -18% | -51% | 10211 | -30% | -60% | 9840 | -33% | -64% | 15% of 10360 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15667 | 15617 | -17% | -41% | 15449 | -29% | -56% | 14997 | -32% | -62% | 18% of 15628 | +5989% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4696 | 4675 | -12% | -35% | 4616 | -37% | -60% | 4463 | -39% | -65% | 23% of 4679 | +19833% |
| pass | 10971 | 10942 | -19% | -42% | 10833 | -25% | -55% | 10534 | -30% | -60% | 16% of 10949 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11778 | 11740 | -19% | -51% | 11590 | -31% | -61% | 11200 | -35% | -65% | 17% of 11748 | +106% |
| yes | 3889 | 3877 | -10% | -1% | 3859 | -22% | -7% | 3797 | -26% | -15% | 23% of 3880 | +23664% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11330 | 11291 | -17% | -48% | 11150 | -29% | -59% | 10789 | -33% | -63% | 17% of 11302 | +105% |
| yes | 4311 | 4300 | -17% | -5% | 4273 | -28% | -21% | 4182 | -32% | -34% | 20% of 4300 | +21382% |
