# Coin tracker

Updated 2026-12-26 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17992 (each once, at first sight)
- Scam filter: 12406 pass, 5586 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4776 | 4774 | -17% | -7% | 4759 | -30% | -31% | 4663 | -34% | -45% | 22% of 4774 | +19209% |
| soltracker | 12272 | 12243 | -19% | -51% | 12152 | -32% | -60% | 11799 | -35% | -64% | 16% of 12250 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17992 | 17957 | -17% | -43% | 17855 | -31% | -57% | 17414 | -34% | -62% | 18% of 17968 | +5194% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5586 | 5575 | -13% | -39% | 5542 | -39% | -61% | 5376 | -41% | -65% | 23% of 5579 | +16536% |
| pass | 12406 | 12382 | -19% | -44% | 12313 | -27% | -56% | 12038 | -31% | -61% | 16% of 12389 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13780 | 13750 | -20% | -51% | 13656 | -33% | -61% | 13284 | -36% | -65% | 17% of 13758 | +103% |
| yes | 4212 | 4207 | -10% | -2% | 4199 | -23% | -9% | 4130 | -27% | -18% | 23% of 4210 | +21756% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13190 | 13157 | -17% | -49% | 13070 | -31% | -59% | 12725 | -34% | -63% | 17% of 13168 | +103% |
| yes | 4776 | 4774 | -17% | -7% | 4759 | -30% | -31% | 4663 | -34% | -45% | 22% of 4774 | +19209% |
