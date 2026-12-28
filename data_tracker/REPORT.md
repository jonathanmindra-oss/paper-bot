# Coin tracker

Updated 2026-12-28 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19285 (each once, at first sight)
- Scam filter: 13207 pass, 6078 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5032 | 5025 | -18% | -9% | 4990 | -31% | -34% | 4909 | -35% | -51% | 22% of 5025 | +18323% |
| soltracker | 13330 | 13306 | -19% | -51% | 13165 | -33% | -60% | 12802 | -36% | -64% | 16% of 13313 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19285 | 19251 | -18% | -43% | 19078 | -32% | -58% | 18641 | -35% | -63% | 18% of 19262 | +4866% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6078 | 6066 | -14% | -40% | 5990 | -40% | -61% | 5814 | -42% | -65% | 23% of 6070 | +15306% |
| pass | 13207 | 13185 | -20% | -44% | 13088 | -28% | -56% | 12827 | -32% | -61% | 16% of 13192 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14911 | 14885 | -20% | -51% | 14731 | -34% | -61% | 14354 | -37% | -65% | 17% of 14893 | +100% |
| yes | 4374 | 4366 | -11% | -2% | 4347 | -23% | -10% | 4287 | -28% | -19% | 24% of 4369 | +21019% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14227 | 14200 | -18% | -49% | 14062 | -32% | -59% | 13706 | -35% | -63% | 17% of 14211 | +100% |
| yes | 5032 | 5025 | -18% | -9% | 4990 | -31% | -34% | 4909 | -35% | -51% | 22% of 5025 | +18323% |
