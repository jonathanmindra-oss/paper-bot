# Coin tracker

Updated 2026-12-21 02:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14592 (each once, at first sight)
- Scam filter: 10263 pass, 4329 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4105 | 4103 | -16% | -4% | 4076 | -27% | -18% | 4013 | -32% | -30% | 20% of 4103 | +22412% |
| soltracker | 9500 | 9473 | -18% | -51% | 9356 | -30% | -60% | 9011 | -34% | -64% | 16% of 9480 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14592 | 14559 | -17% | -39% | 14415 | -29% | -56% | 14010 | -33% | -61% | 18% of 14570 | +6410% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4329 | 4319 | -11% | -31% | 4257 | -37% | -60% | 4115 | -38% | -65% | 23% of 4323 | +21494% |
| pass | 10263 | 10240 | -19% | -41% | 10158 | -26% | -55% | 9895 | -31% | -60% | 16% of 10247 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10838 | 10809 | -19% | -51% | 10687 | -31% | -61% | 10323 | -36% | -65% | 17% of 10817 | +104% |
| yes | 3754 | 3750 | -10% | -1% | 3728 | -22% | -6% | 3687 | -27% | -14% | 23% of 3753 | +24493% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10461 | 10430 | -17% | -48% | 10313 | -30% | -59% | 9971 | -34% | -63% | 18% of 10441 | +104% |
| yes | 4105 | 4103 | -16% | -4% | 4076 | -27% | -18% | 4013 | -32% | -30% | 20% of 4103 | +22412% |
