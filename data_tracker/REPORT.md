# Coin tracker

Updated 2026-12-19 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13840 (each once, at first sight)
- Scam filter: 9779 pass, 4061 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3981 | 3969 | -16% | -3% | 3946 | -27% | -15% | 3876 | -32% | -27% | 20% of 3969 | +23148% |
| soltracker | 8866 | 8828 | -18% | -51% | 8719 | -31% | -60% | 8466 | -36% | -64% | 16% of 8835 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13840 | 13787 | -17% | -38% | 13655 | -29% | -56% | 13334 | -34% | -61% | 18% of 13798 | +6761% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4061 | 4037 | -11% | -30% | 3986 | -39% | -60% | 3868 | -41% | -65% | 23% of 4041 | +22944% |
| pass | 9779 | 9750 | -19% | -40% | 9669 | -25% | -55% | 9466 | -31% | -60% | 16% of 9757 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10167 | 10125 | -19% | -51% | 10006 | -32% | -61% | 9736 | -37% | -65% | 17% of 10133 | +103% |
| yes | 3673 | 3662 | -9% | -1% | 3649 | -22% | -6% | 3598 | -26% | -13% | 22% of 3665 | +25022% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9833 | 9792 | -17% | -48% | 9683 | -30% | -59% | 9432 | -35% | -63% | 18% of 9803 | +103% |
| yes | 3981 | 3969 | -16% | -3% | 3946 | -27% | -15% | 3876 | -32% | -27% | 20% of 3969 | +23148% |
