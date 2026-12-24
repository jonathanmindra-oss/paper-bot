# Coin tracker

Updated 2026-12-24 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16581 (each once, at first sight)
- Scam filter: 11536 pass, 5045 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4508 | 4499 | -17% | -6% | 4459 | -29% | -25% | 4377 | -33% | -40% | 21% of 4499 | +20496% |
| soltracker | 11113 | 11083 | -18% | -51% | 10953 | -31% | -60% | 10549 | -34% | -64% | 16% of 11090 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16581 | 16538 | -17% | -42% | 16370 | -30% | -57% | 15886 | -33% | -62% | 18% of 16549 | +5658% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5045 | 5031 | -13% | -36% | 4970 | -38% | -60% | 4785 | -39% | -65% | 23% of 5035 | +18428% |
| pass | 11536 | 11507 | -19% | -43% | 11400 | -26% | -56% | 11101 | -30% | -61% | 16% of 11514 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12555 | 12521 | -19% | -51% | 12379 | -32% | -61% | 11949 | -35% | -65% | 17% of 12529 | +105% |
| yes | 4026 | 4017 | -10% | -1% | 3991 | -22% | -8% | 3937 | -26% | -16% | 23% of 4020 | +22886% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12047 | 12013 | -17% | -48% | 11885 | -30% | -59% | 11483 | -33% | -63% | 17% of 12024 | +105% |
| yes | 4508 | 4499 | -17% | -6% | 4459 | -29% | -25% | 4377 | -33% | -40% | 21% of 4499 | +20496% |
