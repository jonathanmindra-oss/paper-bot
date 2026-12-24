# Coin tracker

Updated 2026-12-24 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16755 (each once, at first sight)
- Scam filter: 11634 pass, 5121 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4533 | 4529 | -17% | -6% | 4516 | -29% | -26% | 4405 | -33% | -40% | 21% of 4529 | +20238% |
| soltracker | 11264 | 11249 | -18% | -51% | 11167 | -31% | -60% | 10709 | -33% | -64% | 16% of 11256 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16755 | 16732 | -17% | -42% | 16639 | -30% | -57% | 16073 | -33% | -62% | 18% of 16743 | +5568% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5121 | 5110 | -13% | -37% | 5069 | -38% | -60% | 4841 | -39% | -65% | 23% of 5114 | +18070% |
| pass | 11634 | 11622 | -19% | -43% | 11570 | -26% | -56% | 11232 | -30% | -61% | 16% of 11629 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12712 | 12695 | -19% | -51% | 12610 | -32% | -61% | 12121 | -35% | -65% | 17% of 12703 | +105% |
| yes | 4043 | 4037 | -10% | -1% | 4029 | -23% | -8% | 3952 | -26% | -17% | 23% of 4040 | +22670% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12196 | 12177 | -17% | -49% | 12097 | -30% | -59% | 11642 | -33% | -63% | 17% of 12188 | +105% |
| yes | 4533 | 4529 | -17% | -6% | 4516 | -29% | -26% | 4405 | -33% | -40% | 21% of 4529 | +20238% |
