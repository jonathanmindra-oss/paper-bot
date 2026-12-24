# Coin tracker

Updated 2026-12-24 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16597 (each once, at first sight)
- Scam filter: 11546 pass, 5051 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4509 | 4505 | -17% | -6% | 4461 | -29% | -25% | 4377 | -33% | -40% | 21% of 4505 | +20487% |
| soltracker | 11128 | 11091 | -18% | -51% | 10953 | -31% | -60% | 10563 | -34% | -64% | 16% of 11098 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16597 | 16552 | -17% | -42% | 16372 | -30% | -57% | 15900 | -33% | -62% | 18% of 16563 | +5657% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5051 | 5034 | -13% | -36% | 4970 | -38% | -60% | 4788 | -39% | -65% | 23% of 5038 | +18428% |
| pass | 11546 | 11518 | -19% | -43% | 11402 | -26% | -56% | 11112 | -30% | -61% | 16% of 11525 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12570 | 12530 | -19% | -51% | 12380 | -32% | -61% | 11963 | -35% | -65% | 17% of 12538 | +105% |
| yes | 4027 | 4022 | -10% | -1% | 3992 | -22% | -8% | 3937 | -26% | -16% | 23% of 4025 | +22880% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12062 | 12021 | -17% | -48% | 11885 | -30% | -59% | 11497 | -33% | -63% | 17% of 12032 | +105% |
| yes | 4509 | 4505 | -17% | -6% | 4461 | -29% | -25% | 4377 | -33% | -40% | 21% of 4505 | +20487% |
