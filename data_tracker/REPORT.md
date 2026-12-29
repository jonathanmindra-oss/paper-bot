# Coin tracker

Updated 2026-12-29 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19496 (each once, at first sight)
- Scam filter: 13351 pass, 6145 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5085 | 5076 | -18% | -10% | 5040 | -31% | -35% | 4949 | -35% | -52% | 22% of 5076 | +18892% |
| soltracker | 13494 | 13463 | -19% | -51% | 13354 | -33% | -60% | 12982 | -36% | -64% | 16% of 13470 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19496 | 19452 | -18% | -44% | 19312 | -32% | -58% | 18856 | -35% | -63% | 18% of 19463 | +5004% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6145 | 6128 | -14% | -40% | 6084 | -40% | -61% | 5907 | -42% | -65% | 23% of 6132 | +15071% |
| pass | 13351 | 13324 | -20% | -44% | 13228 | -28% | -56% | 12949 | -32% | -61% | 16% of 13331 | +372% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15088 | 15054 | -20% | -51% | 14935 | -34% | -61% | 14541 | -38% | -65% | 17% of 15062 | +100% |
| yes | 4408 | 4398 | -11% | -2% | 4377 | -24% | -10% | 4315 | -28% | -19% | 24% of 4401 | +21739% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14385 | 14350 | -18% | -49% | 14246 | -32% | -59% | 13881 | -35% | -63% | 17% of 14361 | +101% |
| yes | 5085 | 5076 | -18% | -10% | 5040 | -31% | -35% | 4949 | -35% | -52% | 22% of 5076 | +18892% |
