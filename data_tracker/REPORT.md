# Coin tracker

Updated 2026-12-24 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16531 (each once, at first sight)
- Scam filter: 11504 pass, 5027 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4497 | 4493 | -17% | -6% | 4447 | -29% | -25% | 4364 | -32% | -40% | 21% of 4493 | +20551% |
| soltracker | 11074 | 11032 | -18% | -51% | 10885 | -31% | -60% | 10506 | -33% | -64% | 16% of 11039 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16531 | 16481 | -17% | -42% | 16290 | -30% | -57% | 15830 | -33% | -62% | 18% of 16492 | +5685% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5027 | 5004 | -13% | -36% | 4929 | -38% | -60% | 4760 | -39% | -65% | 23% of 5008 | +18580% |
| pass | 11504 | 11477 | -19% | -43% | 11361 | -26% | -56% | 11070 | -30% | -61% | 16% of 11484 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12512 | 12466 | -19% | -51% | 12308 | -32% | -61% | 11902 | -35% | -65% | 17% of 12474 | +105% |
| yes | 4019 | 4015 | -10% | -1% | 3982 | -22% | -8% | 3928 | -26% | -16% | 23% of 4018 | +22937% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12008 | 11962 | -17% | -48% | 11817 | -30% | -59% | 11440 | -33% | -63% | 17% of 11973 | +105% |
| yes | 4497 | 4493 | -17% | -6% | 4447 | -29% | -25% | 4364 | -32% | -40% | 21% of 4493 | +20551% |
