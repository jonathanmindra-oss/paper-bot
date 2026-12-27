# Coin tracker

Updated 2026-12-27 02:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18340 (each once, at first sight)
- Scam filter: 12637 pass, 5703 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4850 | 4842 | -18% | -8% | 4808 | -30% | -32% | 4735 | -34% | -47% | 22% of 4842 | +19014% |
| soltracker | 12551 | 12523 | -19% | -51% | 12414 | -33% | -60% | 12048 | -35% | -64% | 16% of 12530 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18340 | 18300 | -18% | -43% | 18158 | -31% | -57% | 17729 | -34% | -62% | 18% of 18311 | +5109% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5703 | 5692 | -14% | -39% | 5647 | -39% | -61% | 5494 | -41% | -65% | 23% of 5696 | +16231% |
| pass | 12637 | 12608 | -20% | -44% | 12511 | -28% | -56% | 12235 | -31% | -61% | 16% of 12615 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14084 | 14052 | -20% | -51% | 13931 | -34% | -61% | 13550 | -37% | -65% | 17% of 14060 | +102% |
| yes | 4256 | 4248 | -11% | -2% | 4227 | -23% | -9% | 4179 | -27% | -19% | 24% of 4251 | +21613% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13464 | 13432 | -18% | -49% | 13324 | -32% | -59% | 12968 | -35% | -63% | 17% of 13443 | +102% |
| yes | 4850 | 4842 | -18% | -8% | 4808 | -30% | -32% | 4735 | -34% | -47% | 22% of 4842 | +19014% |
