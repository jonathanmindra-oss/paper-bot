# Coin tracker

Updated 2026-12-29 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19491 (each once, at first sight)
- Scam filter: 13347 pass, 6144 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5080 | 5074 | -18% | -9% | 5038 | -31% | -35% | 4946 | -35% | -51% | 22% of 5074 | +18900% |
| soltracker | 13494 | 13463 | -19% | -51% | 13340 | -33% | -60% | 12973 | -36% | -64% | 16% of 13470 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19491 | 19450 | -18% | -44% | 19296 | -32% | -58% | 18845 | -35% | -63% | 18% of 19461 | +5008% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6144 | 6127 | -14% | -40% | 6078 | -40% | -61% | 5900 | -42% | -65% | 23% of 6131 | +15086% |
| pass | 13347 | 13323 | -20% | -44% | 13218 | -28% | -56% | 12945 | -32% | -61% | 16% of 13330 | +372% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15087 | 15053 | -20% | -51% | 14921 | -34% | -61% | 14532 | -38% | -65% | 17% of 15061 | +100% |
| yes | 4404 | 4397 | -11% | -2% | 4375 | -24% | -10% | 4313 | -28% | -19% | 24% of 4400 | +21749% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14385 | 14350 | -18% | -49% | 14232 | -32% | -59% | 13873 | -35% | -63% | 17% of 14361 | +100% |
| yes | 5080 | 5074 | -18% | -9% | 5038 | -31% | -35% | 4946 | -35% | -51% | 22% of 5074 | +18900% |
