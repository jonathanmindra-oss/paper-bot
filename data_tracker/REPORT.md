# Coin tracker

Updated 2026-12-09 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7477 (each once, at first sight)
- Scam filter: 5486 pass, 1991 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2667 | 2655 | -12% | -1% | 2624 | -19% | -5% | 2527 | -22% | -9% | 14% of 2655 | +34769% |
| soltracker | 3747 | 3731 | -17% | -48% | 3610 | -29% | -59% | 3339 | -39% | -63% | 15% of 3734 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7477 | 7445 | -14% | -17% | 7294 | -25% | -45% | 6932 | -32% | -53% | 18% of 7452 | +12567% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1991 | 1984 | -7% | -3% | 1946 | -32% | -30% | 1869 | -32% | -47% | 21% of 1985 | +46884% |
| pass | 5486 | 5461 | -17% | -24% | 5348 | -23% | -47% | 5063 | -32% | -54% | 17% of 5467 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4716 | 4695 | -18% | -47% | 4569 | -30% | -58% | 4271 | -39% | -63% | 17% of 4699 | +99% |
| yes | 2761 | 2750 | -8% | -0% | 2725 | -17% | -3% | 2661 | -21% | -7% | 19% of 2753 | +33479% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4796 | 4776 | -15% | -39% | 4656 | -29% | -55% | 4391 | -38% | -61% | 20% of 4783 | +97% |
| yes | 2667 | 2655 | -12% | -1% | 2624 | -19% | -5% | 2527 | -22% | -9% | 14% of 2655 | +34769% |
