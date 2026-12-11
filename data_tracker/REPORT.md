# Coin tracker

Updated 2026-12-11 14:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8959 (each once, at first sight)
- Scam filter: 6602 pass, 2357 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3014 | 3010 | -14% | -2% | 2989 | -22% | -7% | 2838 | -25% | -12% | 16% of 3010 | +30532% |
| soltracker | 4907 | 4884 | -16% | -49% | 4817 | -29% | -60% | 4433 | -33% | -64% | 15% of 4887 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8959 | 8928 | -15% | -25% | 8840 | -26% | -51% | 8319 | -30% | -57% | 18% of 8935 | +10387% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2357 | 2350 | -7% | -6% | 2329 | -34% | -47% | 2207 | -34% | -57% | 22% of 2351 | +39195% |
| pass | 6602 | 6578 | -17% | -32% | 6511 | -23% | -51% | 6112 | -28% | -56% | 16% of 6584 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5975 | 5949 | -18% | -49% | 5879 | -30% | -60% | 5454 | -34% | -64% | 17% of 5953 | +101% |
| yes | 2984 | 2979 | -8% | -1% | 2961 | -18% | -4% | 2865 | -22% | -9% | 20% of 2982 | +30817% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5919 | 5892 | -15% | -42% | 5825 | -28% | -57% | 5455 | -33% | -62% | 19% of 5899 | +100% |
| yes | 3014 | 3010 | -14% | -2% | 2989 | -22% | -7% | 2838 | -25% | -12% | 16% of 3010 | +30532% |
