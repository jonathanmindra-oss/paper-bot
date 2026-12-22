# Coin tracker

Updated 2026-12-22 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15308 (each once, at first sight)
- Scam filter: 10738 pass, 4570 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4250 | 4241 | -17% | -5% | 4216 | -28% | -20% | 4127 | -31% | -33% | 20% of 4241 | +21670% |
| soltracker | 10086 | 10059 | -18% | -51% | 9966 | -31% | -60% | 9575 | -33% | -64% | 16% of 10066 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15308 | 15269 | -17% | -40% | 15154 | -29% | -56% | 14681 | -32% | -62% | 18% of 15280 | +6102% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4570 | 4556 | -12% | -32% | 4511 | -37% | -60% | 4358 | -39% | -65% | 23% of 4560 | +20290% |
| pass | 10738 | 10713 | -19% | -42% | 10643 | -26% | -55% | 10323 | -30% | -60% | 16% of 10720 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11461 | 11433 | -19% | -51% | 11333 | -32% | -61% | 10918 | -35% | -65% | 17% of 11441 | +104% |
| yes | 3847 | 3836 | -10% | -1% | 3821 | -22% | -7% | 3763 | -26% | -14% | 23% of 3839 | +23899% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11032 | 11002 | -17% | -48% | 10912 | -30% | -59% | 10528 | -33% | -63% | 18% of 11013 | +103% |
| yes | 4250 | 4241 | -17% | -5% | 4216 | -28% | -20% | 4127 | -31% | -33% | 20% of 4241 | +21670% |
