# Coin tracker

Updated 2026-12-24 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16634 (each once, at first sight)
- Scam filter: 11567 pass, 5067 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4514 | 4511 | -17% | -6% | 4480 | -29% | -25% | 4381 | -33% | -40% | 21% of 4511 | +20400% |
| soltracker | 11160 | 11132 | -18% | -51% | 10993 | -31% | -60% | 10592 | -34% | -64% | 16% of 11139 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16634 | 16599 | -17% | -42% | 16431 | -30% | -57% | 15932 | -33% | -62% | 18% of 16610 | +5637% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5067 | 5054 | -13% | -37% | 4985 | -38% | -60% | 4797 | -39% | -65% | 23% of 5058 | +18373% |
| pass | 11567 | 11545 | -19% | -43% | 11446 | -26% | -56% | 11135 | -30% | -61% | 16% of 11552 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12603 | 12573 | -19% | -51% | 12424 | -32% | -61% | 11993 | -35% | -65% | 17% of 12581 | +105% |
| yes | 4031 | 4026 | -10% | -1% | 4007 | -23% | -8% | 3939 | -26% | -16% | 23% of 4029 | +22794% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12094 | 12062 | -17% | -48% | 11925 | -30% | -59% | 11525 | -33% | -63% | 17% of 12073 | +104% |
| yes | 4514 | 4511 | -17% | -6% | 4480 | -29% | -25% | 4381 | -33% | -40% | 21% of 4511 | +20400% |
