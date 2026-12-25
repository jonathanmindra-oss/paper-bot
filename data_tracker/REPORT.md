# Coin tracker

Updated 2026-12-25 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17507 (each once, at first sight)
- Scam filter: 12082 pass, 5425 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4680 | 4672 | -17% | -6% | 4645 | -29% | -29% | 4565 | -33% | -43% | 21% of 4672 | +19678% |
| soltracker | 11872 | 11837 | -18% | -51% | 11731 | -32% | -60% | 11378 | -34% | -64% | 16% of 11844 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17507 | 17461 | -17% | -43% | 17328 | -30% | -57% | 16896 | -33% | -62% | 18% of 17472 | +5350% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5425 | 5404 | -13% | -38% | 5345 | -39% | -60% | 5178 | -40% | -65% | 23% of 5408 | +17143% |
| pass | 12082 | 12057 | -19% | -44% | 11983 | -27% | -56% | 11718 | -31% | -61% | 16% of 12064 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13361 | 13324 | -19% | -51% | 13209 | -33% | -61% | 12833 | -36% | -65% | 17% of 13332 | +104% |
| yes | 4146 | 4137 | -10% | -2% | 4119 | -23% | -9% | 4063 | -27% | -17% | 23% of 4140 | +22177% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12801 | 12763 | -17% | -49% | 12657 | -31% | -59% | 12305 | -34% | -63% | 17% of 12774 | +104% |
| yes | 4680 | 4672 | -17% | -6% | 4645 | -29% | -29% | 4565 | -33% | -43% | 21% of 4672 | +19678% |
