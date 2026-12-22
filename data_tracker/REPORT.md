# Coin tracker

Updated 2026-12-22 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15194 (each once, at first sight)
- Scam filter: 10668 pass, 4526 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4225 | 4220 | -17% | -5% | 4178 | -28% | -19% | 4104 | -31% | -32% | 20% of 4220 | +21866% |
| soltracker | 9994 | 9964 | -18% | -51% | 9839 | -30% | -60% | 9496 | -33% | -64% | 16% of 9971 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15194 | 15156 | -17% | -40% | 14992 | -29% | -56% | 14583 | -32% | -62% | 18% of 15167 | +6168% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4526 | 4512 | -12% | -32% | 4461 | -37% | -60% | 4326 | -38% | -65% | 23% of 4516 | +20517% |
| pass | 10668 | 10644 | -19% | -41% | 10531 | -26% | -55% | 10257 | -29% | -60% | 16% of 10651 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11363 | 11331 | -19% | -51% | 11198 | -32% | -61% | 10832 | -34% | -65% | 17% of 11339 | +104% |
| yes | 3831 | 3825 | -10% | -1% | 3794 | -22% | -7% | 3751 | -26% | -14% | 23% of 3828 | +24068% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10943 | 10910 | -17% | -48% | 10788 | -30% | -59% | 10453 | -32% | -63% | 18% of 10921 | +104% |
| yes | 4225 | 4220 | -17% | -5% | 4178 | -28% | -19% | 4104 | -31% | -32% | 20% of 4220 | +21866% |
