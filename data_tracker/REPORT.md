# Coin tracker

Updated 2026-12-21 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14605 (each once, at first sight)
- Scam filter: 10274 pass, 4331 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4108 | 4103 | -16% | -4% | 4078 | -27% | -18% | 4017 | -32% | -30% | 20% of 4103 | +22401% |
| soltracker | 9510 | 9482 | -18% | -51% | 9372 | -30% | -60% | 9021 | -34% | -64% | 16% of 9489 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14605 | 14568 | -17% | -39% | 14433 | -29% | -56% | 14024 | -33% | -61% | 18% of 14579 | +6402% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4331 | 4322 | -11% | -31% | 4264 | -37% | -60% | 4121 | -38% | -65% | 23% of 4326 | +21459% |
| pass | 10274 | 10246 | -19% | -41% | 10169 | -26% | -55% | 9903 | -31% | -60% | 16% of 10253 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10848 | 10818 | -19% | -51% | 10703 | -31% | -61% | 10334 | -36% | -65% | 17% of 10826 | +104% |
| yes | 3757 | 3750 | -10% | -1% | 3730 | -22% | -6% | 3690 | -27% | -14% | 23% of 3753 | +24480% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10471 | 10439 | -17% | -48% | 10329 | -29% | -59% | 9981 | -34% | -63% | 18% of 10450 | +104% |
| yes | 4108 | 4103 | -16% | -4% | 4078 | -27% | -18% | 4017 | -32% | -30% | 20% of 4103 | +22401% |
