# Coin tracker

Updated 2026-12-11 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9078 (each once, at first sight)
- Scam filter: 6688 pass, 2390 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3041 | 3035 | -14% | -2% | 3009 | -22% | -7% | 2881 | -25% | -12% | 16% of 3035 | +30330% |
| soltracker | 4999 | 4983 | -16% | -49% | 4885 | -29% | -60% | 4545 | -33% | -64% | 15% of 4986 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9078 | 9052 | -15% | -25% | 8928 | -26% | -51% | 8471 | -30% | -57% | 18% of 9059 | +10286% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2390 | 2386 | -7% | -6% | 2350 | -33% | -48% | 2243 | -35% | -57% | 22% of 2387 | +38846% |
| pass | 6688 | 6666 | -17% | -32% | 6578 | -24% | -51% | 6228 | -29% | -57% | 16% of 6672 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6078 | 6059 | -18% | -48% | 5950 | -30% | -60% | 5576 | -34% | -65% | 17% of 6063 | +101% |
| yes | 3000 | 2993 | -8% | -1% | 2978 | -18% | -4% | 2895 | -22% | -9% | 20% of 2996 | +30642% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6011 | 5991 | -15% | -42% | 5893 | -28% | -57% | 5564 | -33% | -62% | 19% of 5998 | +100% |
| yes | 3041 | 3035 | -14% | -2% | 3009 | -22% | -7% | 2881 | -25% | -12% | 16% of 3035 | +30330% |
