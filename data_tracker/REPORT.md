# Coin tracker

Updated 2026-12-11 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8797 (each once, at first sight)
- Scam filter: 6485 pass, 2312 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2977 | 2970 | -14% | -2% | 2925 | -21% | -7% | 2806 | -25% | -11% | 15% of 2970 | +31199% |
| soltracker | 4781 | 4755 | -17% | -49% | 4651 | -29% | -60% | 4264 | -32% | -64% | 15% of 4758 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8797 | 8762 | -15% | -24% | 8617 | -26% | -50% | 8120 | -29% | -56% | 18% of 8769 | +10653% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2312 | 2303 | -7% | -5% | 2276 | -33% | -45% | 2165 | -34% | -56% | 22% of 2304 | +40105% |
| pass | 6485 | 6459 | -18% | -31% | 6341 | -23% | -51% | 5955 | -28% | -56% | 16% of 6465 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5843 | 5815 | -18% | -48% | 5694 | -30% | -60% | 5275 | -33% | -64% | 17% of 5819 | +100% |
| yes | 2954 | 2947 | -8% | -1% | 2923 | -18% | -4% | 2845 | -22% | -9% | 20% of 2950 | +31216% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5794 | 5766 | -15% | -42% | 5666 | -28% | -57% | 5288 | -32% | -62% | 19% of 5773 | +99% |
| yes | 2977 | 2970 | -14% | -2% | 2925 | -21% | -7% | 2806 | -25% | -11% | 15% of 2970 | +31199% |
