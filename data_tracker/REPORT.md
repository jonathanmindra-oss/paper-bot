# Coin tracker

Updated 2026-12-12 05:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9324 (each once, at first sight)
- Scam filter: 6876 pass, 2448 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3105 | 3103 | -14% | -2% | 3072 | -22% | -8% | 2975 | -27% | -14% | 16% of 3103 | +29710% |
| soltracker | 5185 | 5167 | -17% | -49% | 5079 | -30% | -60% | 4769 | -34% | -64% | 15% of 5170 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9324 | 9300 | -15% | -26% | 9182 | -27% | -51% | 8780 | -31% | -58% | 18% of 9307 | +10004% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2448 | 2443 | -7% | -6% | 2411 | -34% | -50% | 2310 | -35% | -58% | 23% of 2444 | +37868% |
| pass | 6876 | 6857 | -18% | -33% | 6771 | -24% | -52% | 6470 | -30% | -57% | 16% of 6863 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6275 | 6256 | -18% | -49% | 6161 | -31% | -60% | 5830 | -35% | -65% | 17% of 6260 | +101% |
| yes | 3049 | 3044 | -8% | -1% | 3021 | -18% | -4% | 2950 | -23% | -9% | 20% of 3047 | +30207% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6193 | 6171 | -15% | -43% | 6084 | -29% | -57% | 5779 | -34% | -62% | 19% of 6178 | +99% |
| yes | 3105 | 3103 | -14% | -2% | 3072 | -22% | -8% | 2975 | -27% | -14% | 16% of 3103 | +29710% |
