# Coin tracker

Updated 2026-12-23 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16185 (each once, at first sight)
- Scam filter: 11299 pass, 4886 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4429 | 4423 | -17% | -5% | 4396 | -29% | -24% | 4283 | -32% | -36% | 21% of 4423 | +20787% |
| soltracker | 10793 | 10763 | -18% | -51% | 10664 | -30% | -60% | 10272 | -33% | -64% | 16% of 10770 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16185 | 16145 | -17% | -41% | 16019 | -30% | -57% | 15520 | -33% | -62% | 18% of 16156 | +5779% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4886 | 4865 | -12% | -36% | 4820 | -38% | -60% | 4642 | -39% | -65% | 23% of 4869 | +18998% |
| pass | 11299 | 11280 | -19% | -43% | 11199 | -26% | -55% | 10878 | -30% | -61% | 16% of 11287 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12215 | 12181 | -19% | -51% | 12073 | -32% | -61% | 11654 | -35% | -65% | 17% of 12189 | +105% |
| yes | 3970 | 3964 | -10% | -1% | 3946 | -23% | -8% | 3866 | -26% | -15% | 23% of 3967 | +23145% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11730 | 11696 | -17% | -48% | 11597 | -30% | -59% | 11211 | -33% | -63% | 17% of 11707 | +105% |
| yes | 4429 | 4423 | -17% | -5% | 4396 | -29% | -24% | 4283 | -32% | -36% | 21% of 4423 | +20787% |
