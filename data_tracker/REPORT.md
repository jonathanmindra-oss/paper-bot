# Coin tracker

Updated 2026-12-26 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18062 (each once, at first sight)
- Scam filter: 12450 pass, 5612 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4786 | 4781 | -17% | -7% | 4764 | -30% | -31% | 4674 | -34% | -45% | 22% of 4781 | +19189% |
| soltracker | 12332 | 12289 | -19% | -51% | 12192 | -32% | -60% | 11855 | -35% | -64% | 16% of 12296 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18062 | 18010 | -18% | -43% | 17899 | -31% | -57% | 17481 | -34% | -62% | 18% of 18021 | +5182% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5612 | 5587 | -13% | -39% | 5554 | -39% | -61% | 5414 | -41% | -65% | 23% of 5591 | +16501% |
| pass | 12450 | 12423 | -19% | -44% | 12345 | -27% | -56% | 12067 | -31% | -61% | 16% of 12430 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13843 | 13797 | -20% | -51% | 13697 | -33% | -61% | 13342 | -36% | -65% | 17% of 13805 | +103% |
| yes | 4219 | 4213 | -11% | -2% | 4202 | -23% | -9% | 4139 | -27% | -18% | 23% of 4216 | +21741% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13250 | 13203 | -18% | -49% | 13109 | -31% | -59% | 12781 | -34% | -63% | 17% of 13214 | +103% |
| yes | 4786 | 4781 | -17% | -7% | 4764 | -30% | -31% | 4674 | -34% | -45% | 22% of 4781 | +19189% |
