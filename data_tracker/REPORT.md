# Coin tracker

Updated 2026-12-11 18:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9047 (each once, at first sight)
- Scam filter: 6664 pass, 2383 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3035 | 3029 | -14% | -2% | 3006 | -22% | -7% | 2872 | -25% | -12% | 16% of 3029 | +30361% |
| soltracker | 4974 | 4951 | -17% | -49% | 4858 | -29% | -60% | 4519 | -33% | -64% | 15% of 4954 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9047 | 9014 | -15% | -25% | 8898 | -26% | -51% | 8436 | -30% | -57% | 18% of 9021 | +10320% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2383 | 2377 | -7% | -6% | 2345 | -33% | -47% | 2234 | -35% | -57% | 22% of 2378 | +38929% |
| pass | 6664 | 6637 | -17% | -32% | 6553 | -24% | -51% | 6202 | -29% | -57% | 16% of 6643 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6051 | 6025 | -18% | -49% | 5923 | -30% | -60% | 5547 | -34% | -65% | 17% of 6029 | +101% |
| yes | 2996 | 2989 | -8% | -1% | 2975 | -18% | -4% | 2889 | -22% | -9% | 20% of 2992 | +30672% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5986 | 5959 | -15% | -42% | 5866 | -28% | -57% | 5538 | -33% | -62% | 19% of 5966 | +100% |
| yes | 3035 | 3029 | -14% | -2% | 3006 | -22% | -7% | 2872 | -25% | -12% | 16% of 3029 | +30361% |
