# Coin tracker

Updated 2026-12-26 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17978 (each once, at first sight)
- Scam filter: 12396 pass, 5582 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4775 | 4771 | -17% | -7% | 4758 | -30% | -31% | 4660 | -34% | -45% | 22% of 4771 | +19213% |
| soltracker | 12259 | 12228 | -19% | -51% | 12141 | -32% | -60% | 11787 | -35% | -64% | 16% of 12235 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17978 | 17940 | -17% | -43% | 17843 | -31% | -57% | 17399 | -34% | -62% | 18% of 17951 | +5198% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5582 | 5571 | -13% | -39% | 5538 | -39% | -61% | 5373 | -41% | -65% | 23% of 5575 | +16548% |
| pass | 12396 | 12369 | -19% | -44% | 12305 | -27% | -56% | 12026 | -31% | -61% | 16% of 12376 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13767 | 13734 | -20% | -51% | 13645 | -33% | -61% | 13270 | -36% | -65% | 17% of 13742 | +103% |
| yes | 4211 | 4206 | -10% | -2% | 4198 | -23% | -9% | 4129 | -27% | -18% | 23% of 4209 | +21761% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13177 | 13143 | -17% | -49% | 13059 | -31% | -59% | 12713 | -34% | -63% | 17% of 13154 | +103% |
| yes | 4775 | 4771 | -17% | -7% | 4758 | -30% | -31% | 4660 | -34% | -45% | 22% of 4771 | +19213% |
