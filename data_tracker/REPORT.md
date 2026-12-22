# Coin tracker

Updated 2026-12-22 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15234 (each once, at first sight)
- Scam filter: 10690 pass, 4544 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4230 | 4228 | -17% | -5% | 4190 | -28% | -19% | 4112 | -31% | -33% | 20% of 4228 | +21804% |
| soltracker | 10031 | 10006 | -18% | -51% | 9890 | -30% | -60% | 9517 | -33% | -64% | 16% of 10013 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15234 | 15203 | -17% | -40% | 15054 | -29% | -56% | 14611 | -32% | -62% | 18% of 15214 | +6142% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4544 | 4535 | -12% | -32% | 4482 | -37% | -60% | 4331 | -39% | -65% | 23% of 4539 | +20421% |
| pass | 10690 | 10668 | -19% | -41% | 10572 | -26% | -55% | 10280 | -29% | -60% | 16% of 10675 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11401 | 11374 | -19% | -51% | 11252 | -32% | -61% | 10856 | -34% | -65% | 17% of 11382 | +104% |
| yes | 3833 | 3829 | -10% | -1% | 3802 | -22% | -7% | 3755 | -26% | -14% | 23% of 3832 | +24017% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10978 | 10949 | -17% | -48% | 10838 | -30% | -59% | 10473 | -33% | -63% | 18% of 10960 | +104% |
| yes | 4230 | 4228 | -17% | -5% | 4190 | -28% | -19% | 4112 | -31% | -33% | 20% of 4228 | +21804% |
