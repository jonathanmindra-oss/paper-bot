# Coin tracker

Updated 2026-12-25 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17551 (each once, at first sight)
- Scam filter: 12111 pass, 5440 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4685 | 4681 | -17% | -7% | 4654 | -29% | -29% | 4578 | -33% | -44% | 21% of 4681 | +19640% |
| soltracker | 11911 | 11881 | -18% | -51% | 11768 | -32% | -60% | 11425 | -34% | -64% | 16% of 11888 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17551 | 17513 | -17% | -43% | 17374 | -30% | -57% | 16956 | -34% | -62% | 18% of 17524 | +5336% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5440 | 5428 | -13% | -38% | 5361 | -39% | -60% | 5200 | -40% | -65% | 23% of 5432 | +17092% |
| pass | 12111 | 12085 | -19% | -44% | 12013 | -27% | -56% | 11756 | -31% | -61% | 16% of 12092 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13401 | 13369 | -19% | -51% | 13250 | -33% | -61% | 12885 | -36% | -65% | 17% of 13377 | +104% |
| yes | 4150 | 4144 | -10% | -2% | 4124 | -23% | -9% | 4071 | -27% | -18% | 23% of 4147 | +22150% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12840 | 12806 | -17% | -49% | 12694 | -31% | -59% | 12352 | -34% | -63% | 17% of 12817 | +104% |
| yes | 4685 | 4681 | -17% | -7% | 4654 | -29% | -29% | 4578 | -33% | -44% | 21% of 4681 | +19640% |
