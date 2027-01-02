# Coin tracker

Updated 2027-01-02 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22268 (each once, at first sight)
- Scam filter: 15212 pass, 7056 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5700 | 5690 | -18% | -13% | 5663 | -32% | -46% | 5567 | -36% | -63% | 24% of 5690 | +16824% |
| soltracker | 15680 | 15638 | -19% | -50% | 15501 | -32% | -59% | 15150 | -37% | -63% | 15% of 15645 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22268 | 22213 | -18% | -43% | 22049 | -32% | -57% | 21611 | -36% | -63% | 18% of 22224 | +4394% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7056 | 7036 | -15% | -40% | 6985 | -40% | -60% | 6830 | -43% | -65% | 23% of 7040 | +13138% |
| pass | 15212 | 15177 | -19% | -44% | 15064 | -28% | -56% | 14781 | -33% | -62% | 17% of 15184 | +338% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17418 | 17371 | -20% | -50% | 17226 | -34% | -60% | 16858 | -38% | -64% | 17% of 17379 | +98% |
| yes | 4850 | 4842 | -11% | -2% | 4823 | -25% | -13% | 4753 | -28% | -25% | 26% of 4845 | +19738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16533 | 16488 | -18% | -48% | 16351 | -32% | -58% | 16018 | -36% | -63% | 17% of 16499 | +98% |
| yes | 5700 | 5690 | -18% | -13% | 5663 | -32% | -46% | 5567 | -36% | -63% | 24% of 5690 | +16824% |
