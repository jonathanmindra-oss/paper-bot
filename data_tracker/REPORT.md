# Coin tracker

Updated 2026-12-22 10:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15375 (each once, at first sight)
- Scam filter: 10782 pass, 4593 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4257 | 4255 | -17% | -5% | 4234 | -28% | -21% | 4133 | -31% | -33% | 20% of 4255 | +21579% |
| soltracker | 10147 | 10121 | -18% | -51% | 10032 | -31% | -60% | 9626 | -33% | -64% | 16% of 10128 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15375 | 15343 | -17% | -40% | 15235 | -29% | -56% | 14738 | -32% | -62% | 18% of 15354 | +6071% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4593 | 4583 | -12% | -32% | 4542 | -37% | -60% | 4380 | -39% | -65% | 23% of 4587 | +20153% |
| pass | 10782 | 10760 | -19% | -42% | 10693 | -26% | -55% | 10358 | -30% | -60% | 16% of 10767 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11524 | 11496 | -19% | -51% | 11403 | -32% | -61% | 10969 | -35% | -65% | 17% of 11504 | +104% |
| yes | 3851 | 3847 | -10% | -1% | 3832 | -22% | -7% | 3769 | -26% | -14% | 23% of 3850 | +23831% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11092 | 11062 | -17% | -48% | 10975 | -30% | -59% | 10579 | -33% | -63% | 18% of 11073 | +104% |
| yes | 4257 | 4255 | -17% | -5% | 4234 | -28% | -21% | 4133 | -31% | -33% | 20% of 4255 | +21579% |
