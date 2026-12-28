# Coin tracker

Updated 2026-12-28 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19284 (each once, at first sight)
- Scam filter: 13206 pass, 6078 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5031 | 5022 | -18% | -9% | 4990 | -31% | -34% | 4908 | -35% | -51% | 22% of 5022 | +18323% |
| soltracker | 13330 | 13284 | -19% | -51% | 13165 | -33% | -60% | 12802 | -36% | -64% | 16% of 13291 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19284 | 19228 | -18% | -44% | 19078 | -32% | -58% | 18640 | -35% | -63% | 18% of 19239 | +4866% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6078 | 6052 | -14% | -40% | 5990 | -40% | -61% | 5814 | -42% | -65% | 23% of 6056 | +15306% |
| pass | 13206 | 13176 | -20% | -44% | 13088 | -28% | -56% | 12826 | -32% | -61% | 16% of 13183 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14911 | 14863 | -20% | -51% | 14731 | -34% | -61% | 14353 | -37% | -65% | 17% of 14871 | +100% |
| yes | 4373 | 4365 | -11% | -2% | 4347 | -23% | -10% | 4287 | -28% | -19% | 24% of 4368 | +21019% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14227 | 14180 | -18% | -49% | 14062 | -32% | -59% | 13706 | -35% | -63% | 17% of 14191 | +100% |
| yes | 5031 | 5022 | -18% | -9% | 4990 | -31% | -34% | 4908 | -35% | -51% | 22% of 5022 | +18323% |
