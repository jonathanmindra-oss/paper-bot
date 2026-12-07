# Coin tracker

Updated 2026-12-07 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6612 (each once, at first sight)
- Scam filter: 4808 pass, 1804 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1184 | -32% | -30% | 1058 | -40% | -50% | 35% of 1242 | +65% |
| jup_trend | 2428 | 2423 | -11% | -1% | 2401 | -16% | -3% | 2276 | -18% | -7% | 12% of 2423 | +37991% |
| soltracker | 3108 | 3101 | -15% | -49% | 3079 | -28% | -60% | 2777 | -39% | -64% | 15% of 3104 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6612 | 6596 | -12% | -12% | 6500 | -24% | -41% | 5960 | -31% | -52% | 18% of 6603 | +14093% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1804 | 1803 | -5% | -2% | 1780 | -31% | -25% | 1655 | -32% | -40% | 20% of 1804 | +51245% |
| pass | 4808 | 4793 | -15% | -19% | 4720 | -21% | -44% | 4305 | -30% | -53% | 17% of 4799 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4014 | 4003 | -16% | -46% | 3936 | -29% | -59% | 3535 | -39% | -64% | 17% of 4007 | +105% |
| yes | 2598 | 2593 | -7% | -0% | 2564 | -15% | -3% | 2425 | -19% | -6% | 18% of 2596 | +35577% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4170 | 4159 | -13% | -38% | 4085 | -28% | -56% | 3670 | -38% | -61% | 21% of 4166 | +101% |
| yes | 2428 | 2423 | -11% | -1% | 2401 | -16% | -3% | 2276 | -18% | -7% | 12% of 2423 | +37991% |
