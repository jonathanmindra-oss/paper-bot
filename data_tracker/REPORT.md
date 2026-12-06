# Coin tracker

Updated 2026-12-06 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6056 (each once, at first sight)
- Scam filter: 4372 pass, 1684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1095 | 1083 | -9% | -9% | 1035 | -34% | -32% | 896 | -39% | -47% | 35% of 1087 | +66% |
| jup_trend | 2293 | 2288 | -10% | -1% | 2266 | -16% | -3% | 2177 | -20% | -6% | 11% of 2288 | +40249% |
| soltracker | 2824 | 2807 | -15% | -49% | 2748 | -26% | -60% | 2474 | -38% | -64% | 15% of 2810 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6056 | 6026 | -12% | -11% | 5900 | -23% | -39% | 5413 | -30% | -51% | 17% of 6033 | +15517% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1684 | 1676 | -6% | -2% | 1635 | -29% | -21% | 1500 | -30% | -31% | 19% of 1677 | +55775% |
| pass | 4372 | 4350 | -15% | -19% | 4265 | -20% | -43% | 3913 | -30% | -52% | 16% of 4356 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3605 | 3582 | -16% | -47% | 3482 | -29% | -59% | 3113 | -39% | -64% | 17% of 3586 | +106% |
| yes | 2451 | 2444 | -7% | -0% | 2418 | -14% | -3% | 2300 | -17% | -6% | 17% of 2447 | +37722% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3749 | 3724 | -14% | -40% | 3620 | -27% | -56% | 3222 | -37% | -61% | 20% of 3731 | +103% |
| yes | 2293 | 2288 | -10% | -1% | 2266 | -16% | -3% | 2177 | -20% | -6% | 11% of 2288 | +40249% |
