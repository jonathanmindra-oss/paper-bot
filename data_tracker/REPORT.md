# Coin tracker

Updated 2026-12-06 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5732 (each once, at first sight)
- Scam filter: 4147 pass, 1585 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 988 | 969 | -8% | -8% | 934 | -32% | -29% | 837 | -40% | -49% | 34% of 973 | +65% |
| jup_trend | 2238 | 2234 | -10% | -1% | 2202 | -16% | -3% | 2083 | -20% | -6% | 11% of 2234 | +41417% |
| soltracker | 2649 | 2629 | -15% | -49% | 2547 | -25% | -59% | 2278 | -38% | -64% | 14% of 2632 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5732 | 5690 | -12% | -10% | 5544 | -21% | -36% | 5068 | -30% | -51% | 16% of 5697 | +16507% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1585 | 1571 | -5% | -2% | 1527 | -28% | -17% | 1411 | -30% | -31% | 17% of 1572 | +59708% |
| pass | 4147 | 4119 | -15% | -17% | 4017 | -19% | -42% | 3657 | -30% | -52% | 16% of 4125 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3352 | 3320 | -16% | -47% | 3215 | -27% | -59% | 2875 | -39% | -64% | 17% of 3324 | +107% |
| yes | 2380 | 2370 | -7% | -0% | 2329 | -13% | -3% | 2193 | -18% | -6% | 15% of 2373 | +39160% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3480 | 3442 | -13% | -40% | 3328 | -25% | -56% | 2971 | -37% | -62% | 19% of 3449 | +105% |
| yes | 2238 | 2234 | -10% | -1% | 2202 | -16% | -3% | 2083 | -20% | -6% | 11% of 2234 | +41417% |
