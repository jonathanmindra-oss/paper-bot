# Coin tracker

Updated 2026-12-20 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14071 (each once, at first sight)
- Scam filter: 9934 pass, 4137 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4023 | 4022 | -16% | -4% | 3998 | -27% | -16% | 3924 | -32% | -28% | 20% of 4022 | +22847% |
| soltracker | 9058 | 9033 | -19% | -51% | 8937 | -30% | -60% | 8589 | -35% | -64% | 16% of 9040 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14071 | 14041 | -17% | -39% | 13922 | -29% | -56% | 13504 | -34% | -61% | 18% of 14052 | +6633% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4137 | 4124 | -11% | -31% | 4093 | -37% | -60% | 3924 | -41% | -65% | 23% of 4128 | +22350% |
| pass | 9934 | 9917 | -19% | -40% | 9829 | -26% | -55% | 9580 | -31% | -60% | 16% of 9924 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10373 | 10347 | -20% | -51% | 10244 | -31% | -61% | 9873 | -36% | -65% | 17% of 10355 | +104% |
| yes | 3698 | 3694 | -10% | -1% | 3678 | -22% | -6% | 3631 | -27% | -13% | 22% of 3697 | +24825% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10022 | 9993 | -17% | -48% | 9898 | -29% | -59% | 9554 | -35% | -63% | 18% of 10004 | +104% |
| yes | 4023 | 4022 | -16% | -4% | 3998 | -27% | -16% | 3924 | -32% | -28% | 20% of 4022 | +22847% |
