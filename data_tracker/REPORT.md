# Coin tracker

Updated 2026-12-07 12:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6600 (each once, at first sight)
- Scam filter: 4797 pass, 1803 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1232 | -9% | -6% | 1176 | -33% | -31% | 1052 | -40% | -50% | 35% of 1236 | +66% |
| jup_trend | 2420 | 2416 | -11% | -1% | 2399 | -16% | -3% | 2268 | -18% | -7% | 12% of 2416 | +38023% |
| soltracker | 3104 | 3101 | -15% | -49% | 3062 | -28% | -60% | 2754 | -39% | -64% | 15% of 3104 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6600 | 6583 | -12% | -12% | 6473 | -24% | -41% | 5924 | -30% | -52% | 18% of 6590 | +14151% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1803 | 1799 | -5% | -2% | 1775 | -31% | -25% | 1642 | -32% | -39% | 20% of 1800 | +51389% |
| pass | 4797 | 4784 | -15% | -19% | 4698 | -21% | -44% | 4282 | -30% | -53% | 17% of 4790 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4007 | 3997 | -16% | -46% | 3914 | -29% | -59% | 3504 | -39% | -64% | 17% of 4001 | +105% |
| yes | 2593 | 2586 | -7% | -0% | 2559 | -15% | -3% | 2420 | -18% | -6% | 18% of 2589 | +35646% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4166 | 4153 | -13% | -38% | 4060 | -28% | -56% | 3642 | -38% | -61% | 21% of 4160 | +102% |
| yes | 2420 | 2416 | -11% | -1% | 2399 | -16% | -3% | 2268 | -18% | -7% | 12% of 2416 | +38023% |
