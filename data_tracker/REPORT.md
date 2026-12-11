# Coin tracker

Updated 2026-12-11 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8970 (each once, at first sight)
- Scam filter: 6610 pass, 2360 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3018 | 3011 | -14% | -2% | 2991 | -22% | -7% | 2840 | -25% | -12% | 16% of 3011 | +30512% |
| soltracker | 4914 | 4891 | -17% | -49% | 4826 | -29% | -60% | 4433 | -33% | -64% | 15% of 4894 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8970 | 8936 | -15% | -25% | 8851 | -26% | -51% | 8321 | -30% | -57% | 18% of 8943 | +10374% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2360 | 2351 | -7% | -6% | 2331 | -34% | -47% | 2207 | -34% | -57% | 22% of 2352 | +39161% |
| pass | 6610 | 6585 | -17% | -32% | 6520 | -23% | -51% | 6114 | -28% | -56% | 16% of 6591 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5983 | 5956 | -18% | -49% | 5888 | -30% | -60% | 5455 | -34% | -64% | 17% of 5960 | +101% |
| yes | 2987 | 2980 | -8% | -1% | 2963 | -18% | -4% | 2866 | -22% | -9% | 20% of 2983 | +30796% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5926 | 5899 | -15% | -42% | 5834 | -28% | -57% | 5455 | -33% | -62% | 19% of 5906 | +100% |
| yes | 3018 | 3011 | -14% | -2% | 2991 | -22% | -7% | 2840 | -25% | -12% | 16% of 3011 | +30512% |
