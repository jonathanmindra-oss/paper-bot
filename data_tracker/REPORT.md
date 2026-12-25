# Coin tracker

Updated 2026-12-25 06:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17244 (each once, at first sight)
- Scam filter: 11923 pass, 5321 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4634 | 4630 | -17% | -6% | 4610 | -30% | -28% | 4520 | -33% | -42% | 21% of 4630 | +19827% |
| soltracker | 11654 | 11629 | -18% | -51% | 11547 | -32% | -60% | 11182 | -34% | -64% | 16% of 11636 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17244 | 17211 | -17% | -43% | 17109 | -30% | -57% | 16657 | -33% | -62% | 18% of 17222 | +5417% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5321 | 5307 | -13% | -38% | 5256 | -39% | -61% | 5082 | -40% | -65% | 23% of 5311 | +17431% |
| pass | 11923 | 11904 | -19% | -44% | 11853 | -27% | -56% | 11575 | -30% | -61% | 16% of 11911 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13129 | 13102 | -19% | -51% | 13020 | -33% | -61% | 12625 | -35% | -65% | 17% of 13110 | +104% |
| yes | 4115 | 4109 | -10% | -2% | 4089 | -23% | -8% | 4032 | -26% | -17% | 23% of 4112 | +22339% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12584 | 12555 | -17% | -49% | 12473 | -31% | -59% | 12111 | -33% | -63% | 17% of 12566 | +104% |
| yes | 4634 | 4630 | -17% | -6% | 4610 | -30% | -28% | 4520 | -33% | -42% | 21% of 4630 | +19827% |
