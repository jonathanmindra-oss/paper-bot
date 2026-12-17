# Coin tracker

Updated 2026-12-17 13:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12484 (each once, at first sight)
- Scam filter: 8891 pass, 3593 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3714 | 3710 | -15% | -3% | 3698 | -26% | -13% | 3606 | -30% | -22% | 19% of 3710 | +24694% |
| soltracker | 7764 | 7743 | -18% | -51% | 7663 | -30% | -61% | 7259 | -35% | -65% | 16% of 7750 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12484 | 12455 | -16% | -36% | 12366 | -28% | -55% | 11873 | -33% | -61% | 18% of 12466 | +7455% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3593 | 3584 | -11% | -25% | 3552 | -38% | -60% | 3371 | -40% | -64% | 23% of 3588 | +25742% |
| pass | 8891 | 8871 | -19% | -39% | 8814 | -24% | -54% | 8502 | -30% | -59% | 16% of 8878 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8994 | 8971 | -19% | -51% | 8890 | -31% | -61% | 8462 | -36% | -65% | 17% of 8979 | +103% |
| yes | 3490 | 3484 | -9% | -1% | 3476 | -21% | -5% | 3411 | -25% | -12% | 22% of 3487 | +26263% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8744 | 8719 | -17% | -47% | 8642 | -29% | -59% | 8241 | -35% | -63% | 18% of 8730 | +103% |
| yes | 3714 | 3710 | -15% | -3% | 3698 | -26% | -13% | 3606 | -30% | -22% | 19% of 3710 | +24694% |
