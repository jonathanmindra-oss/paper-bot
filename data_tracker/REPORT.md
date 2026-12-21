# Coin tracker

Updated 2026-12-21 07:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14707 (each once, at first sight)
- Scam filter: 10337 pass, 4370 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4129 | 4127 | -16% | -4% | 4103 | -27% | -18% | 4034 | -32% | -30% | 20% of 4127 | +22265% |
| soltracker | 9595 | 9572 | -18% | -51% | 9484 | -30% | -60% | 9091 | -32% | -64% | 16% of 9579 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14707 | 14678 | -17% | -39% | 14570 | -29% | -56% | 14111 | -32% | -61% | 18% of 14689 | +6343% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4370 | 4357 | -11% | -31% | 4322 | -37% | -60% | 4154 | -38% | -65% | 23% of 4361 | +21173% |
| pass | 10337 | 10321 | -19% | -41% | 10248 | -25% | -55% | 9957 | -29% | -60% | 16% of 10328 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10939 | 10915 | -19% | -51% | 10820 | -31% | -61% | 10406 | -34% | -65% | 17% of 10923 | +104% |
| yes | 3768 | 3763 | -10% | -1% | 3750 | -22% | -7% | 3705 | -27% | -14% | 23% of 3766 | +24350% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10552 | 10525 | -17% | -48% | 10441 | -29% | -59% | 10051 | -32% | -63% | 18% of 10536 | +104% |
| yes | 4129 | 4127 | -16% | -4% | 4103 | -27% | -18% | 4034 | -32% | -30% | 20% of 4127 | +22265% |
