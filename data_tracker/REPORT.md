# Coin tracker

Updated 2026-12-22 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15387 (each once, at first sight)
- Scam filter: 10792 pass, 4595 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4260 | 4256 | -17% | -5% | 4238 | -28% | -21% | 4134 | -31% | -33% | 20% of 4256 | +21558% |
| soltracker | 10156 | 10130 | -18% | -51% | 10040 | -31% | -60% | 9635 | -33% | -64% | 16% of 10137 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15387 | 15353 | -17% | -40% | 15247 | -29% | -56% | 14748 | -32% | -62% | 18% of 15364 | +6066% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4595 | 4586 | -12% | -32% | 4545 | -37% | -60% | 4384 | -39% | -65% | 23% of 4590 | +20141% |
| pass | 10792 | 10767 | -19% | -42% | 10702 | -26% | -55% | 10364 | -30% | -60% | 16% of 10774 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11533 | 11506 | -19% | -51% | 11413 | -32% | -61% | 10979 | -35% | -65% | 17% of 11514 | +105% |
| yes | 3854 | 3847 | -10% | -1% | 3834 | -22% | -7% | 3769 | -26% | -14% | 23% of 3850 | +23818% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11101 | 11071 | -17% | -48% | 10983 | -30% | -59% | 10588 | -33% | -63% | 18% of 11082 | +104% |
| yes | 4260 | 4256 | -17% | -5% | 4238 | -28% | -21% | 4134 | -31% | -33% | 20% of 4256 | +21558% |
