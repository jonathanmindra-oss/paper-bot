# Coin tracker

Updated 2027-01-02 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21968 (each once, at first sight)
- Scam filter: 15015 pass, 6953 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5649 | 5644 | -18% | -13% | 5627 | -32% | -46% | 5513 | -36% | -62% | 24% of 5644 | +16931% |
| soltracker | 15430 | 15403 | -19% | -50% | 15322 | -33% | -59% | 14932 | -37% | -64% | 15% of 15410 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21968 | 21932 | -18% | -43% | 21836 | -32% | -57% | 21340 | -36% | -63% | 19% of 21943 | +4435% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6953 | 6937 | -15% | -40% | 6900 | -40% | -60% | 6770 | -43% | -65% | 23% of 6941 | +13298% |
| pass | 15015 | 14995 | -20% | -44% | 14936 | -28% | -56% | 14570 | -33% | -62% | 17% of 15002 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17150 | 17121 | -20% | -51% | 17039 | -34% | -60% | 16626 | -38% | -64% | 17% of 17129 | +97% |
| yes | 4818 | 4811 | -11% | -2% | 4797 | -25% | -13% | 4714 | -28% | -25% | 26% of 4814 | +19844% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 35 | +30% |
| no | 16284 | 16253 | -18% | -48% | 16183 | -32% | -58% | 15801 | -36% | -63% | 17% of 16264 | +98% |
| yes | 5649 | 5644 | -18% | -13% | 5627 | -32% | -46% | 5513 | -36% | -62% | 24% of 5644 | +16931% |
