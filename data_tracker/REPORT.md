# Coin tracker

Updated 2026-12-29 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20015 (each once, at first sight)
- Scam filter: 13663 pass, 6352 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5184 | 5179 | -18% | -10% | 5141 | -31% | -37% | 5057 | -35% | -54% | 22% of 5179 | +18523% |
| soltracker | 13918 | 13881 | -19% | -51% | 13737 | -33% | -60% | 13410 | -36% | -64% | 16% of 13888 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20015 | 19969 | -18% | -44% | 19791 | -32% | -58% | 19382 | -36% | -63% | 18% of 19980 | +4885% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6352 | 6334 | -14% | -40% | 6258 | -40% | -61% | 6110 | -43% | -65% | 23% of 6338 | +14655% |
| pass | 13663 | 13635 | -20% | -44% | 13533 | -28% | -56% | 13272 | -32% | -61% | 16% of 13642 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15528 | 15491 | -20% | -51% | 15343 | -34% | -61% | 14996 | -38% | -65% | 17% of 15499 | +100% |
| yes | 4487 | 4478 | -11% | -2% | 4448 | -24% | -11% | 4386 | -27% | -20% | 24% of 4481 | +21394% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14805 | 14764 | -18% | -49% | 14624 | -32% | -59% | 14299 | -36% | -63% | 17% of 14775 | +100% |
| yes | 5184 | 5179 | -18% | -10% | 5141 | -31% | -37% | 5057 | -35% | -54% | 22% of 5179 | +18523% |
