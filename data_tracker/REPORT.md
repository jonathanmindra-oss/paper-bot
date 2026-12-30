# Coin tracker

Updated 2026-12-30 00:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20116 (each once, at first sight)
- Scam filter: 13733 pass, 6383 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5209 | 5202 | -18% | -10% | 5161 | -31% | -37% | 5078 | -35% | -55% | 23% of 5202 | +18452% |
| soltracker | 13994 | 13961 | -19% | -51% | 13830 | -33% | -60% | 13485 | -37% | -64% | 16% of 13968 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20116 | 20072 | -18% | -44% | 19901 | -32% | -58% | 19476 | -36% | -63% | 18% of 20083 | +4858% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6383 | 6368 | -14% | -40% | 6302 | -40% | -61% | 6139 | -43% | -65% | 23% of 6372 | +14553% |
| pass | 13733 | 13704 | -20% | -44% | 13599 | -28% | -56% | 13337 | -32% | -61% | 16% of 13711 | +364% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15612 | 15575 | -20% | -51% | 15435 | -35% | -61% | 15076 | -38% | -65% | 17% of 15583 | +99% |
| yes | 4504 | 4497 | -11% | -2% | 4466 | -24% | -11% | 4400 | -27% | -20% | 24% of 4500 | +21308% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14881 | 14844 | -18% | -49% | 14714 | -32% | -59% | 14372 | -36% | -63% | 17% of 14855 | +100% |
| yes | 5209 | 5202 | -18% | -10% | 5161 | -31% | -37% | 5078 | -35% | -55% | 23% of 5202 | +18452% |
