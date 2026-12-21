# Coin tracker

Updated 2026-12-21 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15081 (each once, at first sight)
- Scam filter: 10590 pass, 4491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4194 | 4186 | -17% | -4% | 4153 | -28% | -19% | 4084 | -32% | -32% | 20% of 4186 | +21998% |
| soltracker | 9909 | 9867 | -18% | -51% | 9727 | -30% | -60% | 9404 | -33% | -64% | 16% of 9874 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15081 | 15027 | -17% | -40% | 14856 | -29% | -56% | 14471 | -32% | -61% | 18% of 15038 | +6223% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4491 | 4472 | -12% | -32% | 4415 | -37% | -60% | 4280 | -38% | -65% | 23% of 4476 | +20730% |
| pass | 10590 | 10555 | -19% | -41% | 10441 | -26% | -55% | 10191 | -30% | -60% | 16% of 10562 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11274 | 11228 | -19% | -51% | 11077 | -31% | -61% | 10736 | -34% | -65% | 17% of 11236 | +104% |
| yes | 3807 | 3799 | -10% | -1% | 3779 | -22% | -7% | 3735 | -27% | -14% | 23% of 3802 | +24163% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10861 | 10815 | -17% | -48% | 10677 | -30% | -59% | 10361 | -32% | -63% | 18% of 10826 | +104% |
| yes | 4194 | 4186 | -17% | -4% | 4153 | -28% | -19% | 4084 | -32% | -32% | 20% of 4186 | +21998% |
