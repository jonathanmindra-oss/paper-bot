# Coin tracker

Updated 2026-12-28 23:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19452 (each once, at first sight)
- Scam filter: 13324 pass, 6128 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5071 | 5067 | -18% | -9% | 5026 | -31% | -35% | 4939 | -35% | -51% | 22% of 5067 | +18945% |
| soltracker | 13463 | 13434 | -19% | -51% | 13308 | -33% | -60% | 12952 | -36% | -64% | 16% of 13441 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19452 | 19415 | -18% | -44% | 19254 | -32% | -58% | 18818 | -35% | -63% | 18% of 19426 | +5019% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6128 | 6118 | -14% | -40% | 6066 | -40% | -61% | 5887 | -42% | -65% | 23% of 6122 | +15115% |
| pass | 13324 | 13297 | -20% | -44% | 13188 | -28% | -56% | 12931 | -32% | -61% | 16% of 13304 | +373% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15053 | 15023 | -20% | -51% | 14887 | -34% | -61% | 14510 | -38% | -65% | 17% of 15031 | +100% |
| yes | 4399 | 4392 | -11% | -2% | 4367 | -23% | -10% | 4308 | -28% | -19% | 24% of 4395 | +21789% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14355 | 14322 | -18% | -49% | 14202 | -32% | -59% | 13853 | -35% | -63% | 17% of 14333 | +100% |
| yes | 5071 | 5067 | -18% | -9% | 5026 | -31% | -35% | 4939 | -35% | -51% | 22% of 5067 | +18945% |
