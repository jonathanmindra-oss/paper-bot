# Coin tracker

Updated 2026-12-26 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17889 (each once, at first sight)
- Scam filter: 12334 pass, 5555 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4762 | 4759 | -17% | -7% | 4743 | -30% | -31% | 4642 | -34% | -44% | 21% of 4759 | +19273% |
| soltracker | 12180 | 12150 | -18% | -51% | 12063 | -32% | -60% | 11714 | -35% | -64% | 16% of 12157 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17889 | 17853 | -17% | -43% | 17751 | -31% | -57% | 17308 | -34% | -62% | 18% of 17864 | +5224% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5555 | 5542 | -13% | -38% | 5501 | -39% | -61% | 5342 | -40% | -65% | 23% of 5546 | +16659% |
| pass | 12334 | 12311 | -19% | -44% | 12250 | -27% | -56% | 11966 | -31% | -61% | 16% of 12318 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13686 | 13654 | -19% | -51% | 13564 | -33% | -61% | 13191 | -36% | -65% | 17% of 13662 | +103% |
| yes | 4203 | 4199 | -10% | -2% | 4187 | -23% | -9% | 4117 | -27% | -18% | 23% of 4202 | +21818% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13101 | 13068 | -17% | -49% | 12982 | -31% | -59% | 12640 | -34% | -63% | 17% of 13079 | +103% |
| yes | 4762 | 4759 | -17% | -7% | 4743 | -30% | -31% | 4642 | -34% | -44% | 21% of 4759 | +19273% |
