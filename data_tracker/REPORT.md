# Coin tracker

Updated 2026-12-22 23:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15755 (each once, at first sight)
- Scam filter: 11024 pass, 4731 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4342 | 4331 | -17% | -5% | 4288 | -28% | -21% | 4204 | -32% | -35% | 21% of 4331 | +21308% |
| soltracker | 10448 | 10419 | -18% | -51% | 10290 | -30% | -60% | 9933 | -33% | -64% | 16% of 10426 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15755 | 15712 | -17% | -41% | 15543 | -29% | -56% | 15110 | -33% | -62% | 18% of 15723 | +5953% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4731 | 4717 | -12% | -35% | 4651 | -37% | -60% | 4500 | -39% | -65% | 23% of 4721 | +19684% |
| pass | 11024 | 10995 | -19% | -42% | 10892 | -25% | -55% | 10610 | -30% | -61% | 16% of 11002 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11842 | 11810 | -19% | -51% | 11675 | -31% | -61% | 11299 | -35% | -65% | 17% of 11818 | +105% |
| yes | 3913 | 3902 | -10% | -1% | 3868 | -22% | -7% | 3811 | -26% | -15% | 23% of 3905 | +23609% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11387 | 11355 | -17% | -48% | 11229 | -29% | -59% | 10880 | -33% | -63% | 17% of 11366 | +105% |
| yes | 4342 | 4331 | -17% | -5% | 4288 | -28% | -21% | 4204 | -32% | -35% | 21% of 4331 | +21308% |
