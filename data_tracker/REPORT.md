# Coin tracker

Updated 2026-12-08 13:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7144 (each once, at first sight)
- Scam filter: 5228 pass, 1916 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2573 | 2568 | -12% | -1% | 2553 | -18% | -4% | 2425 | -20% | -8% | 13% of 2568 | +35734% |
| soltracker | 3503 | 3484 | -16% | -48% | 3423 | -29% | -59% | 3106 | -40% | -64% | 15% of 3487 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7144 | 7116 | -13% | -15% | 7040 | -25% | -43% | 6603 | -31% | -52% | 18% of 7123 | +13017% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1916 | 1910 | -6% | -3% | 1898 | -32% | -29% | 1803 | -33% | -46% | 21% of 1911 | +48065% |
| pass | 5228 | 5206 | -16% | -22% | 5142 | -22% | -46% | 4800 | -31% | -53% | 17% of 5212 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4451 | 4431 | -17% | -46% | 4364 | -30% | -58% | 4009 | -39% | -64% | 17% of 4435 | +101% |
| yes | 2693 | 2685 | -7% | -0% | 2676 | -16% | -3% | 2594 | -20% | -7% | 19% of 2688 | +34091% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4557 | 4534 | -14% | -38% | 4473 | -28% | -55% | 4164 | -38% | -61% | 20% of 4541 | +98% |
| yes | 2573 | 2568 | -12% | -1% | 2553 | -18% | -4% | 2425 | -20% | -8% | 13% of 2568 | +35734% |
