# Coin tracker

Updated 2026-12-07 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6778 (each once, at first sight)
- Scam filter: 4937 pass, 1841 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1109 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2473 | 2467 | -11% | -1% | 2424 | -16% | -4% | 2315 | -19% | -7% | 13% of 2467 | +37631% |
| soltracker | 3231 | 3212 | -15% | -48% | 3106 | -28% | -60% | 2858 | -40% | -64% | 15% of 3215 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6778 | 6749 | -13% | -13% | 6602 | -24% | -41% | 6123 | -31% | -52% | 17% of 6756 | +13876% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1841 | 1838 | -5% | -2% | 1803 | -31% | -26% | 1704 | -33% | -41% | 20% of 1839 | +50593% |
| pass | 4937 | 4911 | -15% | -20% | 4799 | -21% | -44% | 4419 | -31% | -53% | 17% of 4917 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4145 | 4123 | -16% | -46% | 4009 | -29% | -58% | 3655 | -39% | -64% | 17% of 4127 | +104% |
| yes | 2633 | 2626 | -7% | -0% | 2593 | -15% | -3% | 2468 | -19% | -6% | 18% of 2629 | +35179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4291 | 4268 | -13% | -38% | 4164 | -28% | -56% | 3794 | -39% | -62% | 20% of 4275 | +100% |
| yes | 2473 | 2467 | -11% | -1% | 2424 | -16% | -4% | 2315 | -19% | -7% | 13% of 2467 | +37631% |
