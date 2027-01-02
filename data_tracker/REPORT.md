# Coin tracker

Updated 2027-01-02 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21866 (each once, at first sight)
- Scam filter: 14956 pass, 6910 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5632 | 5627 | -19% | -13% | 5590 | -32% | -45% | 5492 | -36% | -62% | 24% of 5627 | +17043% |
| soltracker | 15343 | 15320 | -19% | -50% | 15212 | -33% | -59% | 14868 | -37% | -64% | 15% of 15327 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21866 | 21834 | -18% | -43% | 21693 | -32% | -57% | 21255 | -36% | -63% | 18% of 21845 | +4464% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6910 | 6900 | -15% | -40% | 6856 | -40% | -60% | 6752 | -43% | -65% | 23% of 6904 | +13383% |
| pass | 14956 | 14934 | -20% | -44% | 14837 | -28% | -56% | 14503 | -33% | -62% | 16% of 14941 | +341% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17063 | 17037 | -20% | -51% | 16925 | -34% | -60% | 16554 | -38% | -64% | 16% of 17045 | +98% |
| yes | 4803 | 4797 | -11% | -2% | 4768 | -25% | -13% | 4701 | -28% | -25% | 26% of 4800 | +19964% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16208 | 16181 | -18% | -48% | 16077 | -32% | -58% | 15737 | -36% | -63% | 17% of 16192 | +98% |
| yes | 5632 | 5627 | -19% | -13% | 5590 | -32% | -45% | 5492 | -36% | -62% | 24% of 5627 | +17043% |
