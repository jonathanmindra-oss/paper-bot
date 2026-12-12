# Coin tracker

Updated 2026-12-12 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9221 (each once, at first sight)
- Scam filter: 6795 pass, 2426 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3080 | 3073 | -14% | -2% | 3035 | -22% | -7% | 2932 | -26% | -13% | 16% of 3073 | +30071% |
| soltracker | 5106 | 5086 | -17% | -49% | 4972 | -29% | -60% | 4672 | -34% | -64% | 15% of 5089 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9221 | 9190 | -15% | -26% | 9041 | -27% | -51% | 8644 | -31% | -57% | 18% of 9197 | +10159% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2426 | 2416 | -7% | -6% | 2382 | -34% | -49% | 2278 | -35% | -58% | 23% of 2417 | +38327% |
| pass | 6795 | 6774 | -17% | -32% | 6659 | -24% | -51% | 6366 | -29% | -57% | 16% of 6780 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6189 | 6168 | -18% | -49% | 6048 | -31% | -60% | 5718 | -35% | -65% | 17% of 6172 | +101% |
| yes | 3032 | 3022 | -8% | -1% | 2993 | -18% | -4% | 2926 | -23% | -9% | 20% of 3025 | +30489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6115 | 6091 | -15% | -43% | 5980 | -29% | -57% | 5686 | -33% | -62% | 19% of 6098 | +100% |
| yes | 3080 | 3073 | -14% | -2% | 3035 | -22% | -7% | 2932 | -26% | -13% | 16% of 3073 | +30071% |
