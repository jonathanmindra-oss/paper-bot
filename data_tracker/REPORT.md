# Coin tracker

Updated 2026-12-05 02:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5052 (each once, at first sight)
- Scam filter: 3644 pass, 1408 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 836 | 829 | -6% | -8% | 804 | -33% | -35% | 649 | -45% | -61% | 34% of 833 | +69% |
| jup_trend | 2076 | 2073 | -10% | -1% | 1986 | -15% | -3% | 1871 | -17% | -5% | 10% of 2073 | +45916% |
| soltracker | 2270 | 2246 | -13% | -50% | 2143 | -22% | -59% | 1806 | -35% | -64% | 13% of 2249 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5052 | 5018 | -11% | -8% | 4804 | -20% | -34% | 4208 | -28% | -48% | 15% of 5025 | +19039% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1408 | 1404 | -5% | -2% | 1347 | -27% | -15% | 1212 | -29% | -25% | 17% of 1405 | +67674% |
| pass | 3644 | 3614 | -13% | -14% | 3457 | -17% | -40% | 2996 | -27% | -51% | 15% of 3620 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2864 | 2836 | -14% | -48% | 2711 | -25% | -59% | 2266 | -38% | -64% | 16% of 2840 | +113% |
| yes | 2188 | 2182 | -7% | -0% | 2093 | -13% | -2% | 1942 | -16% | -5% | 14% of 2185 | +43570% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2962 | 2931 | -12% | -40% | 2804 | -23% | -56% | 2323 | -37% | -62% | 19% of 2938 | +110% |
| yes | 2076 | 2073 | -10% | -1% | 1986 | -15% | -3% | 1871 | -17% | -5% | 10% of 2073 | +45916% |
