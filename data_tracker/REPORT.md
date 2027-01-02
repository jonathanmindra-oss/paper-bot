# Coin tracker

Updated 2027-01-02 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22245 (each once, at first sight)
- Scam filter: 15200 pass, 7045 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5696 | 5688 | -18% | -13% | 5661 | -32% | -46% | 5564 | -36% | -63% | 24% of 5688 | +16830% |
| soltracker | 15661 | 15612 | -19% | -50% | 15491 | -32% | -59% | 15136 | -37% | -63% | 15% of 15619 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22245 | 22185 | -18% | -43% | 22037 | -32% | -57% | 21594 | -36% | -63% | 19% of 22196 | +4396% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7045 | 7029 | -15% | -40% | 6980 | -40% | -60% | 6827 | -43% | -65% | 23% of 7033 | +13147% |
| pass | 15200 | 15156 | -19% | -44% | 15057 | -28% | -56% | 14767 | -33% | -62% | 17% of 15163 | +338% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17397 | 17345 | -20% | -50% | 17216 | -34% | -60% | 16844 | -38% | -64% | 17% of 17353 | +98% |
| yes | 4848 | 4840 | -11% | -2% | 4821 | -25% | -13% | 4750 | -28% | -25% | 26% of 4843 | +19746% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16514 | 16462 | -18% | -48% | 16341 | -32% | -58% | 16004 | -36% | -63% | 17% of 16473 | +98% |
| yes | 5696 | 5688 | -18% | -13% | 5661 | -32% | -46% | 5564 | -36% | -63% | 24% of 5688 | +16830% |
