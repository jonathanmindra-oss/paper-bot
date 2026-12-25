# Coin tracker

Updated 2026-12-25 10:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17324 (each once, at first sight)
- Scam filter: 11976 pass, 5348 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4642 | 4640 | -17% | -6% | 4627 | -30% | -29% | 4528 | -33% | -43% | 21% of 4640 | +19754% |
| soltracker | 11726 | 11700 | -18% | -51% | 11617 | -31% | -60% | 11244 | -34% | -64% | 16% of 11707 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17324 | 17292 | -17% | -43% | 17196 | -30% | -57% | 16726 | -33% | -62% | 18% of 17303 | +5390% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5348 | 5338 | -13% | -38% | 5299 | -39% | -60% | 5106 | -40% | -65% | 23% of 5342 | +17291% |
| pass | 11976 | 11954 | -19% | -44% | 11897 | -27% | -56% | 11620 | -30% | -61% | 16% of 11961 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13204 | 13176 | -19% | -51% | 13091 | -33% | -61% | 12690 | -35% | -65% | 17% of 13184 | +104% |
| yes | 4120 | 4116 | -10% | -2% | 4105 | -23% | -8% | 4036 | -26% | -17% | 23% of 4119 | +22252% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12656 | 12626 | -17% | -49% | 12543 | -31% | -59% | 12172 | -33% | -63% | 17% of 12637 | +104% |
| yes | 4642 | 4640 | -17% | -6% | 4627 | -30% | -29% | 4528 | -33% | -43% | 21% of 4640 | +19754% |
