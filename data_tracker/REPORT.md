# Coin tracker

Updated 2026-12-12 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9223 (each once, at first sight)
- Scam filter: 6797 pass, 2426 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3082 | 3075 | -14% | -2% | 3035 | -22% | -7% | 2935 | -26% | -13% | 16% of 3075 | +30071% |
| soltracker | 5106 | 5086 | -17% | -49% | 4984 | -29% | -60% | 4672 | -34% | -64% | 15% of 5089 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9223 | 9192 | -15% | -26% | 9053 | -26% | -51% | 8647 | -31% | -57% | 18% of 9199 | +10145% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2426 | 2416 | -7% | -6% | 2386 | -34% | -49% | 2279 | -35% | -58% | 23% of 2417 | +38263% |
| pass | 6797 | 6776 | -17% | -32% | 6667 | -24% | -51% | 6368 | -29% | -57% | 16% of 6782 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6190 | 6168 | -18% | -49% | 6060 | -30% | -60% | 5718 | -35% | -65% | 17% of 6172 | +101% |
| yes | 3033 | 3024 | -8% | -1% | 2993 | -18% | -4% | 2929 | -23% | -9% | 20% of 3027 | +30489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6115 | 6091 | -15% | -43% | 5992 | -29% | -57% | 5686 | -33% | -62% | 19% of 6098 | +100% |
| yes | 3082 | 3075 | -14% | -2% | 3035 | -22% | -7% | 2935 | -26% | -13% | 16% of 3075 | +30071% |
