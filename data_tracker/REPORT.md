# Coin tracker

Updated 2026-12-28 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19354 (each once, at first sight)
- Scam filter: 13254 pass, 6100 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5047 | 5040 | -18% | -9% | 4999 | -31% | -34% | 4922 | -35% | -51% | 22% of 5040 | +18290% |
| soltracker | 13386 | 13352 | -19% | -51% | 13206 | -33% | -60% | 12862 | -36% | -64% | 16% of 13359 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19354 | 19310 | -18% | -43% | 19128 | -32% | -58% | 18711 | -35% | -63% | 18% of 19321 | +4853% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6100 | 6084 | -14% | -40% | 6004 | -40% | -61% | 5849 | -42% | -65% | 23% of 6088 | +15270% |
| pass | 13254 | 13226 | -20% | -44% | 13124 | -28% | -56% | 12862 | -32% | -61% | 16% of 13233 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14969 | 14933 | -20% | -51% | 14775 | -34% | -61% | 14417 | -37% | -65% | 17% of 14941 | +100% |
| yes | 4385 | 4377 | -11% | -2% | 4353 | -24% | -10% | 4294 | -28% | -19% | 24% of 4380 | +20990% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14281 | 14244 | -18% | -49% | 14103 | -32% | -59% | 13763 | -35% | -63% | 17% of 14255 | +100% |
| yes | 5047 | 5040 | -18% | -9% | 4999 | -31% | -34% | 4922 | -35% | -51% | 22% of 5040 | +18290% |
