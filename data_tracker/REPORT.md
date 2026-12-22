# Coin tracker

Updated 2026-12-22 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15241 (each once, at first sight)
- Scam filter: 10696 pass, 4545 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4231 | 4229 | -17% | -5% | 4192 | -28% | -19% | 4114 | -31% | -33% | 20% of 4229 | +21793% |
| soltracker | 10037 | 10016 | -18% | -51% | 9890 | -30% | -60% | 9527 | -33% | -64% | 16% of 10023 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15241 | 15214 | -17% | -40% | 15056 | -29% | -56% | 14622 | -32% | -62% | 18% of 15225 | +6141% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4545 | 4539 | -12% | -32% | 4482 | -37% | -60% | 4334 | -39% | -65% | 23% of 4543 | +20421% |
| pass | 10696 | 10675 | -19% | -41% | 10574 | -26% | -55% | 10288 | -30% | -60% | 16% of 10682 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11408 | 11385 | -19% | -51% | 11254 | -32% | -61% | 10866 | -34% | -65% | 17% of 11393 | +104% |
| yes | 3833 | 3829 | -10% | -1% | 3802 | -22% | -7% | 3756 | -26% | -14% | 23% of 3832 | +24017% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10984 | 10959 | -17% | -48% | 10838 | -30% | -59% | 10482 | -33% | -63% | 18% of 10970 | +104% |
| yes | 4231 | 4229 | -17% | -5% | 4192 | -28% | -19% | 4114 | -31% | -33% | 20% of 4229 | +21793% |
