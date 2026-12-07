# Coin tracker

Updated 2026-12-07 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6581 (each once, at first sight)
- Scam filter: 4785 pass, 1796 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1231 | 1212 | -9% | -6% | 1155 | -33% | -33% | 1032 | -40% | -50% | 36% of 1216 | +67% |
| jup_trend | 2414 | 2408 | -11% | -1% | 2395 | -16% | -3% | 2265 | -20% | -7% | 12% of 2408 | +38086% |
| soltracker | 3102 | 3098 | -15% | -49% | 3038 | -28% | -60% | 2748 | -39% | -64% | 15% of 3101 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6581 | 6553 | -12% | -12% | 6425 | -24% | -41% | 5896 | -31% | -52% | 18% of 6560 | +14257% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1796 | 1788 | -5% | -2% | 1770 | -31% | -25% | 1633 | -32% | -39% | 20% of 1789 | +51534% |
| pass | 4785 | 4765 | -15% | -19% | 4655 | -21% | -45% | 4263 | -31% | -53% | 17% of 4771 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3992 | 3977 | -16% | -47% | 3878 | -29% | -59% | 3480 | -40% | -64% | 17% of 3981 | +105% |
| yes | 2589 | 2576 | -7% | -0% | 2547 | -15% | -3% | 2416 | -19% | -6% | 18% of 2579 | +35814% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4153 | 4131 | -13% | -39% | 4016 | -28% | -56% | 3617 | -38% | -61% | 21% of 4138 | +102% |
| yes | 2414 | 2408 | -11% | -1% | 2395 | -16% | -3% | 2265 | -20% | -7% | 12% of 2408 | +38086% |
