# Coin tracker

Updated 2026-12-12 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9275 (each once, at first sight)
- Scam filter: 6839 pass, 2436 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3095 | 3091 | -14% | -2% | 3053 | -22% | -8% | 2960 | -26% | -14% | 16% of 3091 | +29895% |
| soltracker | 5145 | 5127 | -17% | -49% | 5030 | -30% | -60% | 4714 | -34% | -64% | 15% of 5130 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9275 | 9249 | -15% | -26% | 9115 | -27% | -51% | 8711 | -31% | -57% | 18% of 9256 | +10077% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2436 | 2435 | -7% | -6% | 2400 | -34% | -50% | 2291 | -35% | -58% | 23% of 2436 | +38041% |
| pass | 6839 | 6814 | -18% | -32% | 6715 | -24% | -51% | 6420 | -30% | -57% | 16% of 6820 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6234 | 6213 | -18% | -49% | 6110 | -31% | -60% | 5768 | -35% | -65% | 17% of 6217 | +101% |
| yes | 3041 | 3036 | -8% | -1% | 3005 | -18% | -4% | 2943 | -23% | -9% | 20% of 3039 | +30367% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6154 | 6132 | -15% | -43% | 6036 | -29% | -57% | 5725 | -33% | -62% | 19% of 6139 | +99% |
| yes | 3095 | 3091 | -14% | -2% | 3053 | -22% | -8% | 2960 | -26% | -14% | 16% of 3091 | +29895% |
