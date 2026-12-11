# Coin tracker

Updated 2026-12-11 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9200 (each once, at first sight)
- Scam filter: 6783 pass, 2417 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3076 | 3069 | -14% | -2% | 3031 | -22% | -7% | 2925 | -26% | -13% | 16% of 3069 | +30111% |
| soltracker | 5089 | 5064 | -17% | -49% | 4963 | -29% | -60% | 4651 | -33% | -64% | 15% of 5067 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9200 | 9164 | -15% | -26% | 9028 | -26% | -51% | 8617 | -31% | -57% | 18% of 9171 | +10173% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2417 | 2408 | -7% | -6% | 2379 | -34% | -49% | 2276 | -35% | -58% | 23% of 2409 | +38375% |
| pass | 6783 | 6756 | -17% | -32% | 6649 | -24% | -51% | 6341 | -29% | -57% | 16% of 6762 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6172 | 6145 | -18% | -49% | 6037 | -30% | -60% | 5694 | -35% | -65% | 17% of 6149 | +101% |
| yes | 3028 | 3019 | -8% | -1% | 2991 | -18% | -4% | 2923 | -23% | -9% | 20% of 3022 | +30509% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6098 | 6069 | -15% | -43% | 5971 | -29% | -57% | 5666 | -33% | -62% | 19% of 6076 | +99% |
| yes | 3076 | 3069 | -14% | -2% | 3031 | -22% | -7% | 2925 | -26% | -13% | 16% of 3069 | +30111% |
