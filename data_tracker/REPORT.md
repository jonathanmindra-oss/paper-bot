# Coin tracker

Updated 2026-12-26 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18186 (each once, at first sight)
- Scam filter: 12525 pass, 5661 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4810 | 4801 | -17% | -7% | 4775 | -30% | -31% | 4696 | -34% | -46% | 22% of 4801 | +19145% |
| soltracker | 12436 | 12398 | -19% | -51% | 12267 | -32% | -60% | 11945 | -35% | -64% | 16% of 12405 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18186 | 18137 | -18% | -43% | 17982 | -31% | -57% | 17590 | -34% | -62% | 18% of 18148 | +5158% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5661 | 5644 | -13% | -39% | 5582 | -39% | -61% | 5452 | -41% | -65% | 23% of 5648 | +16418% |
| pass | 12525 | 12493 | -19% | -44% | 12400 | -27% | -56% | 12138 | -31% | -61% | 16% of 12500 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13955 | 13912 | -20% | -51% | 13774 | -33% | -61% | 13439 | -37% | -65% | 17% of 13920 | +102% |
| yes | 4231 | 4225 | -10% | -2% | 4208 | -23% | -9% | 4151 | -27% | -18% | 23% of 4228 | +21710% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13350 | 13310 | -18% | -49% | 13181 | -31% | -59% | 12868 | -34% | -63% | 17% of 13321 | +102% |
| yes | 4810 | 4801 | -17% | -7% | 4775 | -30% | -31% | 4696 | -34% | -46% | 22% of 4801 | +19145% |
