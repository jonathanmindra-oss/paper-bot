# Coin tracker

Updated 2026-12-26 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17967 (each once, at first sight)
- Scam filter: 12388 pass, 5579 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4773 | 4769 | -17% | -7% | 4756 | -30% | -31% | 4656 | -34% | -45% | 22% of 4769 | +19221% |
| soltracker | 12250 | 12217 | -18% | -51% | 12126 | -32% | -60% | 11769 | -35% | -64% | 16% of 12224 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17967 | 17928 | -17% | -43% | 17827 | -31% | -57% | 17377 | -34% | -62% | 18% of 17939 | +5202% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5579 | 5564 | -13% | -39% | 5530 | -39% | -61% | 5362 | -41% | -65% | 23% of 5568 | +16572% |
| pass | 12388 | 12364 | -19% | -44% | 12297 | -27% | -56% | 12015 | -31% | -61% | 16% of 12371 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13757 | 13723 | -20% | -51% | 13630 | -33% | -61% | 13251 | -36% | -65% | 17% of 13731 | +103% |
| yes | 4210 | 4205 | -10% | -2% | 4197 | -23% | -9% | 4126 | -27% | -18% | 23% of 4208 | +21767% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13168 | 13133 | -17% | -49% | 13045 | -31% | -59% | 12695 | -34% | -63% | 17% of 13144 | +103% |
| yes | 4773 | 4769 | -17% | -7% | 4756 | -30% | -31% | 4656 | -34% | -45% | 22% of 4769 | +19221% |
