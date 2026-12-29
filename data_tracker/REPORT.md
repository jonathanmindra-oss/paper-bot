# Coin tracker

Updated 2026-12-29 16:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19853 (each once, at first sight)
- Scam filter: 13568 pass, 6285 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5148 | 5143 | -18% | -10% | 5120 | -31% | -37% | 5014 | -35% | -53% | 22% of 5143 | +18599% |
| soltracker | 13789 | 13747 | -19% | -51% | 13654 | -33% | -60% | 13274 | -36% | -64% | 16% of 13754 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19853 | 19803 | -18% | -43% | 19687 | -32% | -58% | 19210 | -35% | -63% | 18% of 19814 | +4910% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6285 | 6266 | -14% | -40% | 6217 | -40% | -61% | 6044 | -43% | -65% | 23% of 6270 | +14751% |
| pass | 13568 | 13537 | -20% | -44% | 13470 | -28% | -56% | 13166 | -32% | -61% | 16% of 13544 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15394 | 15353 | -20% | -51% | 15252 | -34% | -61% | 14850 | -38% | -65% | 17% of 15361 | +100% |
| yes | 4459 | 4450 | -11% | -2% | 4435 | -24% | -11% | 4360 | -27% | -20% | 24% of 4453 | +21456% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14679 | 14634 | -18% | -49% | 14541 | -32% | -59% | 14170 | -36% | -63% | 17% of 14645 | +100% |
| yes | 5148 | 5143 | -18% | -10% | 5120 | -31% | -37% | 5014 | -35% | -53% | 22% of 5143 | +18599% |
