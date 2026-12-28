# Coin tracker

Updated 2026-12-28 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19356 (each once, at first sight)
- Scam filter: 13256 pass, 6100 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5049 | 5043 | -18% | -9% | 5000 | -31% | -34% | 4926 | -35% | -51% | 22% of 5043 | +18286% |
| soltracker | 13386 | 13360 | -19% | -51% | 13206 | -33% | -60% | 12862 | -36% | -64% | 16% of 13367 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19356 | 19320 | -18% | -43% | 19129 | -32% | -58% | 18715 | -35% | -63% | 18% of 19331 | +4853% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6100 | 6088 | -14% | -40% | 6004 | -40% | -61% | 5850 | -42% | -65% | 23% of 6092 | +15270% |
| pass | 13256 | 13232 | -20% | -44% | 13125 | -28% | -56% | 12865 | -32% | -61% | 16% of 13239 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14971 | 14942 | -20% | -51% | 14775 | -34% | -61% | 14420 | -37% | -65% | 17% of 14950 | +100% |
| yes | 4385 | 4378 | -11% | -2% | 4354 | -24% | -10% | 4295 | -28% | -19% | 24% of 4381 | +20985% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14281 | 14251 | -18% | -49% | 14103 | -32% | -59% | 13763 | -35% | -63% | 17% of 14262 | +100% |
| yes | 5049 | 5043 | -18% | -9% | 5000 | -31% | -34% | 4926 | -35% | -51% | 22% of 5043 | +18286% |
