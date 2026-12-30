# Coin tracker

Updated 2026-12-30 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20399 (each once, at first sight)
- Scam filter: 13916 pass, 6483 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5269 | 5264 | -18% | -11% | 5249 | -31% | -40% | 5138 | -35% | -56% | 23% of 5264 | +18144% |
| soltracker | 14220 | 14197 | -20% | -51% | 14119 | -33% | -60% | 13713 | -37% | -64% | 16% of 14204 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20399 | 20367 | -18% | -44% | 20275 | -32% | -58% | 19764 | -36% | -63% | 18% of 20378 | +4770% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6483 | 6473 | -15% | -40% | 6439 | -40% | -61% | 6243 | -43% | -65% | 23% of 6477 | +14245% |
| pass | 13916 | 13894 | -20% | -44% | 13836 | -29% | -56% | 13521 | -32% | -61% | 16% of 13901 | +359% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15856 | 15830 | -21% | -51% | 15747 | -35% | -61% | 15319 | -38% | -65% | 17% of 15838 | +99% |
| yes | 4543 | 4537 | -11% | -2% | 4528 | -24% | -12% | 4445 | -27% | -21% | 24% of 4540 | +21018% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15104 | 15077 | -19% | -49% | 15000 | -33% | -59% | 14600 | -36% | -63% | 17% of 15088 | +99% |
| yes | 5269 | 5264 | -18% | -11% | 5249 | -31% | -40% | 5138 | -35% | -56% | 23% of 5264 | +18144% |
