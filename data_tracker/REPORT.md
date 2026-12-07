# Coin tracker

Updated 2026-12-07 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6610 (each once, at first sight)
- Scam filter: 4806 pass, 1804 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1183 | -32% | -30% | 1057 | -40% | -50% | 35% of 1242 | +65% |
| jup_trend | 2426 | 2420 | -11% | -1% | 2401 | -16% | -3% | 2275 | -18% | -7% | 12% of 2420 | +37991% |
| soltracker | 3108 | 3101 | -15% | -49% | 3079 | -28% | -60% | 2777 | -39% | -64% | 15% of 3104 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6610 | 6593 | -12% | -12% | 6499 | -24% | -41% | 5958 | -31% | -52% | 18% of 6600 | +14095% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1804 | 1802 | -5% | -2% | 1780 | -31% | -25% | 1654 | -32% | -39% | 20% of 1803 | +51245% |
| pass | 4806 | 4791 | -15% | -19% | 4719 | -21% | -44% | 4304 | -30% | -53% | 17% of 4797 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4013 | 4003 | -16% | -46% | 3935 | -29% | -59% | 3534 | -39% | -64% | 17% of 4007 | +105% |
| yes | 2597 | 2590 | -7% | -0% | 2564 | -15% | -3% | 2424 | -19% | -6% | 18% of 2593 | +35577% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4170 | 4159 | -13% | -38% | 4084 | -28% | -56% | 3669 | -38% | -61% | 21% of 4166 | +101% |
| yes | 2426 | 2420 | -11% | -1% | 2401 | -16% | -3% | 2275 | -18% | -7% | 12% of 2420 | +37991% |
