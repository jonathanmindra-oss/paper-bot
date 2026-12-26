# Coin tracker

Updated 2026-12-26 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17978 (each once, at first sight)
- Scam filter: 12396 pass, 5582 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4775 | 4773 | -17% | -7% | 4758 | -30% | -31% | 4661 | -34% | -45% | 22% of 4773 | +19213% |
| soltracker | 12259 | 12243 | -19% | -51% | 12152 | -32% | -60% | 11787 | -35% | -64% | 16% of 12250 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17978 | 17956 | -17% | -43% | 17854 | -31% | -57% | 17400 | -34% | -62% | 18% of 17967 | +5195% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5582 | 5575 | -13% | -39% | 5542 | -39% | -61% | 5373 | -41% | -65% | 23% of 5579 | +16536% |
| pass | 12396 | 12381 | -19% | -44% | 12312 | -27% | -56% | 12027 | -31% | -61% | 16% of 12388 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13767 | 13749 | -20% | -51% | 13656 | -33% | -61% | 13270 | -36% | -65% | 17% of 13757 | +103% |
| yes | 4211 | 4207 | -10% | -2% | 4198 | -23% | -9% | 4130 | -27% | -18% | 23% of 4210 | +21761% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13177 | 13157 | -17% | -49% | 13070 | -31% | -59% | 12713 | -34% | -63% | 17% of 13168 | +103% |
| yes | 4775 | 4773 | -17% | -7% | 4758 | -30% | -31% | 4661 | -34% | -45% | 22% of 4773 | +19213% |
