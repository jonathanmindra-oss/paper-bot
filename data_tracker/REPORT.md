# Coin tracker

Updated 2026-12-21 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15040 (each once, at first sight)
- Scam filter: 10563 pass, 4477 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4188 | 4177 | -17% | -4% | 4149 | -28% | -19% | 4078 | -32% | -32% | 20% of 4177 | +22019% |
| soltracker | 9874 | 9837 | -18% | -51% | 9714 | -30% | -60% | 9373 | -33% | -64% | 16% of 9844 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15040 | 14989 | -17% | -40% | 14840 | -29% | -56% | 14434 | -32% | -61% | 18% of 15000 | +6230% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4477 | 4460 | -11% | -32% | 4412 | -37% | -60% | 4265 | -38% | -65% | 23% of 4464 | +20744% |
| pass | 10563 | 10529 | -19% | -41% | 10428 | -26% | -55% | 10169 | -30% | -60% | 16% of 10536 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11236 | 11196 | -19% | -51% | 11063 | -31% | -61% | 10704 | -34% | -65% | 17% of 11204 | +104% |
| yes | 3804 | 3793 | -10% | -1% | 3777 | -22% | -7% | 3730 | -27% | -14% | 23% of 3796 | +24176% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10826 | 10786 | -17% | -48% | 10665 | -30% | -59% | 10330 | -32% | -63% | 18% of 10797 | +104% |
| yes | 4188 | 4177 | -17% | -4% | 4149 | -28% | -19% | 4078 | -32% | -32% | 20% of 4177 | +22019% |
