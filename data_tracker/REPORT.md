# Coin tracker

Updated 2026-12-08 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6930 (each once, at first sight)
- Scam filter: 5060 pass, 1870 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1132 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2525 | 2517 | -11% | -1% | 2472 | -17% | -4% | 2369 | -20% | -8% | 13% of 2517 | +36903% |
| soltracker | 3335 | 3313 | -15% | -48% | 3221 | -28% | -59% | 2970 | -40% | -64% | 15% of 3316 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6930 | 6897 | -13% | -14% | 6763 | -24% | -42% | 6308 | -32% | -52% | 18% of 6904 | +13548% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1870 | 1863 | -5% | -2% | 1839 | -31% | -27% | 1747 | -33% | -43% | 20% of 1864 | +49605% |
| pass | 5060 | 5034 | -15% | -21% | 4924 | -21% | -45% | 4561 | -31% | -54% | 17% of 5040 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4266 | 4241 | -16% | -46% | 4134 | -29% | -58% | 3794 | -40% | -64% | 17% of 4245 | +103% |
| yes | 2664 | 2656 | -7% | -0% | 2629 | -16% | -3% | 2514 | -20% | -7% | 19% of 2659 | +34700% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4391 | 4366 | -14% | -38% | 4277 | -28% | -55% | 3925 | -39% | -61% | 20% of 4373 | +100% |
| yes | 2525 | 2517 | -11% | -1% | 2472 | -17% | -4% | 2369 | -20% | -8% | 13% of 2517 | +36903% |
