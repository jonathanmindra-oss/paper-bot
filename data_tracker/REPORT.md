# Coin tracker

Updated 2026-12-27 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18477 (each once, at first sight)
- Scam filter: 12725 pass, 5752 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4877 | 4874 | -18% | -8% | 4858 | -30% | -33% | 4760 | -34% | -47% | 22% of 4874 | +18819% |
| soltracker | 12665 | 12649 | -19% | -51% | 12570 | -33% | -60% | 12176 | -35% | -64% | 16% of 12656 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18477 | 18455 | -18% | -43% | 18363 | -31% | -57% | 17879 | -35% | -62% | 18% of 18466 | +5052% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5752 | 5743 | -14% | -39% | 5711 | -40% | -61% | 5552 | -41% | -65% | 23% of 5747 | +16050% |
| pass | 12725 | 12712 | -20% | -44% | 12652 | -28% | -56% | 12327 | -32% | -61% | 16% of 12719 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14207 | 14190 | -20% | -51% | 14106 | -34% | -61% | 13680 | -37% | -65% | 17% of 14198 | +102% |
| yes | 4270 | 4265 | -11% | -2% | 4257 | -23% | -10% | 4199 | -27% | -19% | 24% of 4268 | +21461% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13574 | 13555 | -18% | -49% | 13479 | -32% | -59% | 13093 | -35% | -63% | 17% of 13566 | +102% |
| yes | 4877 | 4874 | -18% | -8% | 4858 | -30% | -33% | 4760 | -34% | -47% | 22% of 4874 | +18819% |
