# Coin tracker

Updated 2026-12-28 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19138 (each once, at first sight)
- Scam filter: 13130 pass, 6008 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5000 | 4993 | -18% | -9% | 4980 | -30% | -34% | 4887 | -35% | -50% | 22% of 4993 | +18360% |
| soltracker | 13211 | 13191 | -19% | -51% | 13101 | -33% | -60% | 12729 | -36% | -64% | 16% of 13198 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19138 | 19107 | -18% | -44% | 19004 | -32% | -58% | 18547 | -35% | -63% | 18% of 19118 | +4884% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6008 | 6000 | -14% | -40% | 5961 | -40% | -61% | 5778 | -42% | -65% | 23% of 6004 | +15380% |
| pass | 13130 | 13107 | -20% | -44% | 13043 | -28% | -56% | 12769 | -32% | -61% | 16% of 13114 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14781 | 14758 | -20% | -51% | 14664 | -34% | -61% | 14272 | -37% | -65% | 17% of 14766 | +100% |
| yes | 4357 | 4349 | -11% | -2% | 4340 | -23% | -10% | 4275 | -28% | -19% | 24% of 4352 | +21052% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14112 | 14088 | -18% | -49% | 13998 | -32% | -59% | 13634 | -35% | -63% | 17% of 14099 | +100% |
| yes | 5000 | 4993 | -18% | -9% | 4980 | -30% | -34% | 4887 | -35% | -50% | 22% of 4993 | +18360% |
