# Coin tracker

Updated 2026-12-25 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17566 (each once, at first sight)
- Scam filter: 12121 pass, 5445 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4689 | 4685 | -17% | -7% | 4658 | -29% | -29% | 4581 | -33% | -44% | 21% of 4685 | +19623% |
| soltracker | 11923 | 11893 | -18% | -51% | 11778 | -32% | -60% | 11425 | -34% | -64% | 16% of 11900 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17566 | 17529 | -17% | -43% | 17388 | -31% | -57% | 16959 | -34% | -62% | 18% of 17540 | +5332% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5445 | 5433 | -13% | -38% | 5369 | -39% | -60% | 5201 | -40% | -65% | 23% of 5437 | +17067% |
| pass | 12121 | 12096 | -19% | -44% | 12019 | -27% | -56% | 11758 | -31% | -61% | 16% of 12103 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13416 | 13382 | -19% | -51% | 13261 | -33% | -61% | 12887 | -36% | -65% | 17% of 13390 | +104% |
| yes | 4150 | 4147 | -10% | -2% | 4127 | -23% | -9% | 4072 | -27% | -18% | 23% of 4150 | +22134% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12851 | 12818 | -17% | -49% | 12704 | -31% | -59% | 12352 | -34% | -63% | 17% of 12829 | +104% |
| yes | 4689 | 4685 | -17% | -7% | 4658 | -29% | -29% | 4581 | -33% | -44% | 21% of 4685 | +19623% |
