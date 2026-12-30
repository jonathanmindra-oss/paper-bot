# Coin tracker

Updated 2026-12-30 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20337 (each once, at first sight)
- Scam filter: 13875 pass, 6462 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5255 | 5253 | -18% | -10% | 5238 | -32% | -39% | 5121 | -35% | -56% | 23% of 5253 | +18182% |
| soltracker | 14172 | 14143 | -20% | -51% | 14055 | -33% | -60% | 13655 | -37% | -64% | 16% of 14150 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20337 | 20303 | -18% | -44% | 20201 | -32% | -58% | 19689 | -36% | -63% | 18% of 20314 | +4787% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6462 | 6451 | -15% | -40% | 6406 | -40% | -61% | 6218 | -43% | -65% | 23% of 6455 | +14318% |
| pass | 13875 | 13852 | -20% | -44% | 13795 | -29% | -56% | 13471 | -32% | -62% | 16% of 13859 | +360% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15802 | 15771 | -21% | -51% | 15681 | -35% | -61% | 15253 | -38% | -65% | 17% of 15779 | +99% |
| yes | 4535 | 4532 | -11% | -2% | 4520 | -24% | -11% | 4436 | -28% | -21% | 24% of 4535 | +21054% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15056 | 15024 | -18% | -48% | 14937 | -33% | -59% | 14542 | -36% | -63% | 17% of 15035 | +99% |
| yes | 5255 | 5253 | -18% | -10% | 5238 | -32% | -39% | 5121 | -35% | -56% | 23% of 5253 | +18182% |
