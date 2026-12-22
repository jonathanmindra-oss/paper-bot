# Coin tracker

Updated 2026-12-22 07:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15309 (each once, at first sight)
- Scam filter: 10739 pass, 4570 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4251 | 4244 | -17% | -5% | 4218 | -28% | -20% | 4127 | -31% | -33% | 20% of 4244 | +21660% |
| soltracker | 10086 | 10059 | -18% | -51% | 9966 | -31% | -60% | 9575 | -33% | -64% | 16% of 10066 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15309 | 15272 | -17% | -40% | 15156 | -29% | -56% | 14681 | -32% | -62% | 18% of 15283 | +6102% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4570 | 4556 | -12% | -32% | 4512 | -37% | -60% | 4358 | -39% | -65% | 23% of 4560 | +20285% |
| pass | 10739 | 10716 | -19% | -42% | 10644 | -26% | -55% | 10323 | -30% | -60% | 16% of 10723 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11461 | 11434 | -19% | -51% | 11333 | -32% | -61% | 10918 | -35% | -65% | 17% of 11442 | +104% |
| yes | 3848 | 3838 | -10% | -1% | 3823 | -22% | -7% | 3763 | -26% | -14% | 23% of 3841 | +23887% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11032 | 11002 | -17% | -48% | 10912 | -30% | -59% | 10528 | -33% | -63% | 18% of 11013 | +103% |
| yes | 4251 | 4244 | -17% | -5% | 4218 | -28% | -20% | 4127 | -31% | -33% | 20% of 4244 | +21660% |
