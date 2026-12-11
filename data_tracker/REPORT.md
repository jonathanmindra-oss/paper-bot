# Coin tracker

Updated 2026-12-11 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9136 (each once, at first sight)
- Scam filter: 6734 pass, 2402 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3058 | 3050 | -14% | -2% | 3021 | -22% | -7% | 2899 | -25% | -13% | 16% of 3050 | +30210% |
| soltracker | 5042 | 5017 | -17% | -49% | 4912 | -29% | -60% | 4598 | -33% | -64% | 15% of 5020 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9136 | 9100 | -15% | -25% | 8967 | -26% | -51% | 8542 | -30% | -57% | 18% of 9107 | +10241% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2402 | 2398 | -7% | -6% | 2359 | -33% | -48% | 2259 | -35% | -57% | 22% of 2399 | +38699% |
| pass | 6734 | 6702 | -17% | -32% | 6608 | -24% | -51% | 6283 | -29% | -57% | 16% of 6708 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6123 | 6096 | -18% | -49% | 5983 | -30% | -60% | 5635 | -34% | -65% | 17% of 6100 | +101% |
| yes | 3013 | 3004 | -8% | -1% | 2984 | -18% | -4% | 2907 | -23% | -9% | 20% of 3007 | +30580% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6052 | 6024 | -15% | -42% | 5920 | -28% | -57% | 5617 | -33% | -62% | 19% of 6031 | +99% |
| yes | 3058 | 3050 | -14% | -2% | 3021 | -22% | -7% | 2899 | -25% | -13% | 16% of 3050 | +30210% |
