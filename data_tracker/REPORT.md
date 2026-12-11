# Coin tracker

Updated 2026-12-11 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8971 (each once, at first sight)
- Scam filter: 6611 pass, 2360 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3019 | 3012 | -14% | -2% | 2993 | -22% | -7% | 2841 | -25% | -12% | 16% of 3012 | +30492% |
| soltracker | 4914 | 4891 | -17% | -49% | 4826 | -29% | -60% | 4433 | -33% | -64% | 15% of 4894 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8971 | 8937 | -15% | -25% | 8853 | -26% | -51% | 8322 | -30% | -57% | 18% of 8944 | +10372% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2360 | 2351 | -7% | -6% | 2331 | -34% | -47% | 2208 | -34% | -57% | 22% of 2352 | +39161% |
| pass | 6611 | 6586 | -17% | -32% | 6522 | -23% | -51% | 6114 | -28% | -56% | 16% of 6592 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5984 | 5957 | -18% | -49% | 5888 | -30% | -60% | 5455 | -34% | -64% | 17% of 5961 | +101% |
| yes | 2987 | 2980 | -8% | -1% | 2965 | -18% | -4% | 2867 | -22% | -9% | 20% of 2983 | +30775% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5926 | 5899 | -15% | -42% | 5834 | -28% | -57% | 5455 | -33% | -62% | 19% of 5906 | +100% |
| yes | 3019 | 3012 | -14% | -2% | 2993 | -22% | -7% | 2841 | -25% | -12% | 16% of 3012 | +30492% |
