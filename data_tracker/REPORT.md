# Coin tracker

Updated 2026-12-30 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20534 (each once, at first sight)
- Scam filter: 14008 pass, 6526 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5303 | 5293 | -18% | -11% | 5263 | -31% | -40% | 5167 | -35% | -56% | 23% of 5293 | +18096% |
| soltracker | 14322 | 14287 | -20% | -51% | 14199 | -34% | -60% | 13859 | -37% | -64% | 16% of 14294 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20534 | 20485 | -18% | -44% | 20368 | -32% | -58% | 19936 | -36% | -63% | 18% of 20496 | +4748% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6526 | 6512 | -15% | -41% | 6473 | -40% | -61% | 6318 | -43% | -65% | 23% of 6516 | +14171% |
| pass | 14008 | 13973 | -20% | -44% | 13895 | -29% | -56% | 13618 | -32% | -62% | 16% of 13980 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15968 | 15930 | -21% | -51% | 15832 | -35% | -61% | 15467 | -38% | -65% | 17% of 15938 | +99% |
| yes | 4566 | 4555 | -11% | -2% | 4536 | -24% | -12% | 4469 | -27% | -21% | 24% of 4558 | +20981% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15205 | 15166 | -19% | -48% | 15079 | -33% | -59% | 14743 | -36% | -63% | 17% of 15177 | +99% |
| yes | 5303 | 5293 | -18% | -11% | 5263 | -31% | -40% | 5167 | -35% | -56% | 23% of 5293 | +18096% |
