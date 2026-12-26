# Coin tracker

Updated 2026-12-26 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18249 (each once, at first sight)
- Scam filter: 12571 pass, 5678 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4826 | 4816 | -17% | -7% | 4788 | -30% | -31% | 4713 | -34% | -47% | 22% of 4816 | +19093% |
| soltracker | 12483 | 12453 | -19% | -51% | 12327 | -32% | -60% | 11988 | -35% | -64% | 16% of 12460 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18249 | 18205 | -18% | -43% | 18055 | -31% | -57% | 17648 | -34% | -62% | 18% of 18216 | +5137% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5678 | 5666 | -13% | -39% | 5608 | -39% | -61% | 5468 | -41% | -65% | 23% of 5670 | +16343% |
| pass | 12571 | 12539 | -19% | -44% | 12447 | -27% | -56% | 12180 | -31% | -61% | 16% of 12546 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14008 | 13973 | -20% | -51% | 13837 | -34% | -61% | 13483 | -37% | -65% | 17% of 13981 | +102% |
| yes | 4241 | 4232 | -11% | -2% | 4218 | -23% | -9% | 4165 | -27% | -19% | 23% of 4235 | +21659% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13397 | 13363 | -18% | -49% | 13241 | -32% | -59% | 12909 | -35% | -63% | 17% of 13374 | +102% |
| yes | 4826 | 4816 | -17% | -7% | 4788 | -30% | -31% | 4713 | -34% | -47% | 22% of 4816 | +19093% |
