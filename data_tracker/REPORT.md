# Coin tracker

Updated 2026-12-06 01:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5675 (each once, at first sight)
- Scam filter: 4113 pass, 1562 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 969 | 955 | -8% | -7% | 918 | -31% | -29% | 829 | -40% | -50% | 34% of 959 | +65% |
| jup_trend | 2231 | 2226 | -10% | -1% | 2189 | -15% | -3% | 2073 | -19% | -6% | 11% of 2226 | +41662% |
| soltracker | 2617 | 2604 | -15% | -49% | 2523 | -25% | -59% | 2247 | -37% | -64% | 14% of 2607 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5675 | 5644 | -12% | -10% | 5493 | -21% | -36% | 5019 | -30% | -50% | 16% of 5651 | +16660% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1562 | 1555 | -6% | -2% | 1517 | -28% | -16% | 1404 | -29% | -31% | 17% of 1556 | +60101% |
| pass | 4113 | 4089 | -15% | -17% | 3976 | -19% | -42% | 3615 | -30% | -52% | 16% of 4095 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3308 | 3287 | -16% | -47% | 3180 | -27% | -59% | 2837 | -39% | -64% | 17% of 3291 | +107% |
| yes | 2367 | 2357 | -7% | -0% | 2313 | -13% | -2% | 2182 | -17% | -6% | 15% of 2360 | +39431% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3430 | 3404 | -13% | -40% | 3290 | -25% | -56% | 2932 | -37% | -61% | 19% of 3411 | +105% |
| yes | 2231 | 2226 | -10% | -1% | 2189 | -15% | -3% | 2073 | -19% | -6% | 11% of 2226 | +41662% |
