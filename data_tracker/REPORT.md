# Coin tracker

Updated 2026-12-11 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8880 (each once, at first sight)
- Scam filter: 6541 pass, 2339 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3000 | 2991 | -14% | -2% | 2966 | -22% | -7% | 2824 | -24% | -12% | 15% of 2991 | +30769% |
| soltracker | 4842 | 4825 | -17% | -49% | 4747 | -29% | -60% | 4348 | -32% | -64% | 15% of 4828 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8880 | 8850 | -15% | -25% | 8750 | -26% | -51% | 8221 | -30% | -56% | 18% of 8857 | +10492% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2339 | 2331 | -7% | -6% | 2299 | -34% | -47% | 2186 | -34% | -56% | 22% of 2332 | +39705% |
| pass | 6541 | 6519 | -17% | -31% | 6451 | -23% | -51% | 6035 | -28% | -56% | 16% of 6525 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5905 | 5887 | -18% | -48% | 5804 | -30% | -60% | 5363 | -34% | -64% | 17% of 5891 | +100% |
| yes | 2975 | 2963 | -8% | -1% | 2946 | -18% | -4% | 2858 | -22% | -9% | 20% of 2966 | +30973% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5854 | 5833 | -15% | -42% | 5758 | -28% | -57% | 5371 | -32% | -62% | 19% of 5840 | +99% |
| yes | 3000 | 2991 | -14% | -2% | 2966 | -22% | -7% | 2824 | -24% | -12% | 15% of 2991 | +30769% |
