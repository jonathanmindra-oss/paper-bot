# Coin tracker

Updated 2026-12-21 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14684 (each once, at first sight)
- Scam filter: 10326 pass, 4358 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4125 | 4117 | -16% | -4% | 4100 | -27% | -18% | 4030 | -32% | -30% | 20% of 4117 | +22281% |
| soltracker | 9575 | 9546 | -18% | -51% | 9447 | -30% | -60% | 9075 | -34% | -64% | 16% of 9553 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14684 | 14644 | -17% | -39% | 14530 | -29% | -56% | 14091 | -33% | -61% | 18% of 14655 | +6361% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4358 | 4346 | -11% | -31% | 4304 | -37% | -60% | 4145 | -38% | -65% | 23% of 4350 | +21261% |
| pass | 10326 | 10298 | -19% | -41% | 10226 | -25% | -55% | 9946 | -31% | -60% | 16% of 10305 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10918 | 10886 | -19% | -51% | 10783 | -31% | -61% | 10389 | -36% | -65% | 17% of 10894 | +104% |
| yes | 3766 | 3758 | -10% | -1% | 3747 | -22% | -6% | 3702 | -27% | -14% | 23% of 3761 | +24369% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10533 | 10501 | -17% | -48% | 10404 | -29% | -59% | 10035 | -34% | -63% | 18% of 10512 | +104% |
| yes | 4125 | 4117 | -16% | -4% | 4100 | -27% | -18% | 4030 | -32% | -30% | 20% of 4117 | +22281% |
