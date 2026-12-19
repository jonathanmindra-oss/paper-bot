# Coin tracker

Updated 2026-12-19 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13837 (each once, at first sight)
- Scam filter: 9777 pass, 4060 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3978 | 3966 | -16% | -3% | 3945 | -27% | -15% | 3873 | -32% | -27% | 19% of 3966 | +23153% |
| soltracker | 8866 | 8828 | -18% | -51% | 8719 | -31% | -60% | 8454 | -36% | -64% | 16% of 8835 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13837 | 13784 | -17% | -38% | 13654 | -29% | -56% | 13319 | -34% | -61% | 18% of 13795 | +6761% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4060 | 4036 | -11% | -30% | 3986 | -39% | -60% | 3858 | -41% | -65% | 23% of 4040 | +22944% |
| pass | 9777 | 9748 | -19% | -40% | 9668 | -25% | -55% | 9461 | -31% | -60% | 16% of 9755 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10166 | 10124 | -19% | -51% | 10006 | -32% | -61% | 9723 | -37% | -65% | 17% of 10132 | +103% |
| yes | 3671 | 3660 | -9% | -1% | 3648 | -22% | -6% | 3596 | -26% | -13% | 22% of 3663 | +25029% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9833 | 9792 | -17% | -48% | 9683 | -30% | -59% | 9420 | -35% | -63% | 18% of 9803 | +103% |
| yes | 3978 | 3966 | -16% | -3% | 3945 | -27% | -15% | 3873 | -32% | -27% | 19% of 3966 | +23153% |
