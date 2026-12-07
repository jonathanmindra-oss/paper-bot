# Coin tracker

Updated 2026-12-07 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6627 (each once, at first sight)
- Scam filter: 4820 pass, 1807 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1185 | -32% | -30% | 1061 | -40% | -50% | 35% of 1242 | +65% |
| jup_trend | 2434 | 2424 | -11% | -1% | 2402 | -16% | -4% | 2279 | -18% | -7% | 12% of 2424 | +37975% |
| soltracker | 3117 | 3103 | -15% | -49% | 3087 | -28% | -60% | 2785 | -40% | -64% | 15% of 3106 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6627 | 6599 | -12% | -12% | 6510 | -24% | -41% | 5974 | -31% | -52% | 18% of 6606 | +14071% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1807 | 1803 | -5% | -2% | 1782 | -31% | -26% | 1660 | -32% | -40% | 20% of 1804 | +51188% |
| pass | 4820 | 4796 | -15% | -19% | 4728 | -21% | -44% | 4314 | -30% | -53% | 17% of 4802 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4025 | 4006 | -15% | -46% | 3945 | -29% | -59% | 3544 | -39% | -64% | 17% of 4010 | +105% |
| yes | 2602 | 2593 | -7% | -0% | 2565 | -15% | -3% | 2430 | -19% | -6% | 18% of 2596 | +35563% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4179 | 4161 | -13% | -38% | 4094 | -28% | -56% | 3681 | -38% | -61% | 21% of 4168 | +101% |
| yes | 2434 | 2424 | -11% | -1% | 2402 | -16% | -4% | 2279 | -18% | -7% | 12% of 2424 | +37975% |
