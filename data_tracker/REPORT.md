# Coin tracker

Updated 2026-12-05 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5411 (each once, at first sight)
- Scam filter: 3911 pass, 1500 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 898 | 888 | -6% | -7% | 864 | -31% | -29% | 786 | -41% | -52% | 34% of 892 | +65% |
| jup_trend | 2176 | 2164 | -10% | -1% | 2127 | -16% | -3% | 1956 | -19% | -6% | 11% of 2164 | +42876% |
| soltracker | 2471 | 2454 | -14% | -50% | 2371 | -24% | -59% | 2069 | -37% | -64% | 14% of 2457 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5411 | 5373 | -12% | -9% | 5231 | -21% | -35% | 4683 | -29% | -50% | 16% of 5380 | +17490% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1500 | 1487 | -5% | -2% | 1442 | -27% | -15% | 1321 | -29% | -31% | 17% of 1488 | +63222% |
| pass | 3911 | 3886 | -14% | -15% | 3789 | -18% | -41% | 3362 | -29% | -52% | 15% of 3892 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3109 | 3088 | -15% | -48% | 2988 | -27% | -59% | 2619 | -39% | -64% | 16% of 3092 | +109% |
| yes | 2302 | 2285 | -7% | -0% | 2243 | -13% | -3% | 2064 | -17% | -6% | 15% of 2288 | +40660% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3221 | 3195 | -12% | -40% | 3090 | -24% | -56% | 2713 | -37% | -62% | 19% of 3202 | +107% |
| yes | 2176 | 2164 | -10% | -1% | 2127 | -16% | -3% | 1956 | -19% | -6% | 11% of 2164 | +42876% |
