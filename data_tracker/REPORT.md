# Coin tracker

Updated 2026-12-20 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14330 (each once, at first sight)
- Scam filter: 10102 pass, 4228 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4059 | 4056 | -16% | -4% | 4039 | -28% | -17% | 3957 | -32% | -29% | 20% of 4056 | +22615% |
| soltracker | 9282 | 9246 | -19% | -51% | 9147 | -30% | -60% | 8780 | -35% | -64% | 16% of 9253 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14330 | 14287 | -17% | -39% | 14172 | -29% | -56% | 13727 | -34% | -61% | 18% of 14298 | +6518% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4228 | 4218 | -12% | -31% | 4177 | -36% | -60% | 4015 | -41% | -64% | 23% of 4222 | +21904% |
| pass | 10102 | 10069 | -19% | -40% | 9995 | -26% | -55% | 9712 | -31% | -60% | 16% of 10076 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10605 | 10566 | -20% | -51% | 10462 | -31% | -61% | 10073 | -36% | -65% | 17% of 10574 | +104% |
| yes | 3725 | 3721 | -10% | -1% | 3710 | -22% | -6% | 3654 | -26% | -14% | 22% of 3724 | +24611% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10245 | 10205 | -17% | -48% | 10107 | -29% | -59% | 9744 | -35% | -63% | 18% of 10216 | +104% |
| yes | 4059 | 4056 | -16% | -4% | 4039 | -28% | -17% | 3957 | -32% | -29% | 20% of 4056 | +22615% |
