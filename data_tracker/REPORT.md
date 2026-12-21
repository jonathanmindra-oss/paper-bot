# Coin tracker

Updated 2026-12-21 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14968 (each once, at first sight)
- Scam filter: 10513 pass, 4455 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4172 | 4165 | -17% | -4% | 4139 | -28% | -18% | 4068 | -32% | -31% | 20% of 4165 | +22072% |
| soltracker | 9817 | 9773 | -18% | -51% | 9655 | -30% | -60% | 9320 | -33% | -64% | 16% of 9780 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14968 | 14914 | -17% | -39% | 14773 | -29% | -56% | 14372 | -32% | -61% | 18% of 14925 | +6257% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4455 | 4436 | -11% | -32% | 4389 | -37% | -60% | 4244 | -38% | -65% | 23% of 4440 | +20852% |
| pass | 10513 | 10478 | -19% | -41% | 10384 | -26% | -55% | 10128 | -30% | -60% | 16% of 10485 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11176 | 11128 | -19% | -51% | 11001 | -31% | -61% | 10648 | -34% | -65% | 17% of 11136 | +104% |
| yes | 3792 | 3786 | -10% | -1% | 3772 | -22% | -7% | 3724 | -27% | -14% | 23% of 3789 | +24208% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10770 | 10723 | -17% | -48% | 10608 | -30% | -59% | 10278 | -32% | -63% | 18% of 10734 | +104% |
| yes | 4172 | 4165 | -17% | -4% | 4139 | -28% | -18% | 4068 | -32% | -31% | 20% of 4165 | +22072% |
