# Coin tracker

Updated 2026-12-17 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12797 (each once, at first sight)
- Scam filter: 9115 pass, 3682 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3789 | 3779 | -16% | -3% | 3735 | -26% | -13% | 3665 | -30% | -23% | 19% of 3779 | +24450% |
| soltracker | 8004 | 7963 | -18% | -51% | 7856 | -30% | -61% | 7503 | -36% | -65% | 16% of 7970 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12797 | 12743 | -17% | -37% | 12592 | -28% | -56% | 12174 | -34% | -61% | 18% of 12754 | +7323% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3682 | 3668 | -11% | -27% | 3631 | -38% | -60% | 3484 | -41% | -65% | 23% of 3672 | +25178% |
| pass | 9115 | 9075 | -19% | -39% | 8961 | -24% | -55% | 8690 | -31% | -60% | 16% of 9082 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9250 | 9208 | -20% | -51% | 9090 | -31% | -61% | 8726 | -37% | -65% | 17% of 9216 | +104% |
| yes | 3547 | 3535 | -10% | -1% | 3502 | -21% | -6% | 3448 | -25% | -12% | 22% of 3538 | +26068% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8982 | 8938 | -17% | -48% | 8831 | -29% | -59% | 8483 | -35% | -63% | 18% of 8949 | +104% |
| yes | 3789 | 3779 | -16% | -3% | 3735 | -26% | -13% | 3665 | -30% | -23% | 19% of 3779 | +24450% |
