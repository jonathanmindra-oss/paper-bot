# Coin tracker

Updated 2026-12-24 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17046 (each once, at first sight)
- Scam filter: 11808 pass, 5238 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4593 | 4585 | -17% | -6% | 4556 | -29% | -27% | 4461 | -33% | -41% | 21% of 4585 | +20061% |
| soltracker | 11496 | 11458 | -18% | -51% | 11329 | -31% | -60% | 10954 | -34% | -64% | 16% of 11465 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17046 | 16996 | -17% | -42% | 16838 | -30% | -57% | 16373 | -33% | -62% | 18% of 17007 | +5503% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5238 | 5221 | -13% | -38% | 5157 | -38% | -60% | 4971 | -40% | -65% | 23% of 5225 | +17763% |
| pass | 11808 | 11775 | -19% | -43% | 11681 | -26% | -56% | 11402 | -30% | -61% | 16% of 11782 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12964 | 12921 | -19% | -51% | 12783 | -32% | -61% | 12381 | -35% | -65% | 17% of 12929 | +104% |
| yes | 4082 | 4075 | -10% | -2% | 4055 | -23% | -8% | 3992 | -26% | -17% | 23% of 4078 | +22526% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12427 | 12385 | -17% | -49% | 12256 | -30% | -59% | 11886 | -33% | -63% | 17% of 12396 | +104% |
| yes | 4593 | 4585 | -17% | -6% | 4556 | -29% | -27% | 4461 | -33% | -41% | 21% of 4585 | +20061% |
