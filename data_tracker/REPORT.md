# Coin tracker

Updated 2026-12-22 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15224 (each once, at first sight)
- Scam filter: 10681 pass, 4543 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4228 | 4224 | -17% | -5% | 4186 | -28% | -19% | 4107 | -31% | -32% | 20% of 4224 | +21825% |
| soltracker | 10023 | 9987 | -18% | -51% | 9853 | -30% | -60% | 9506 | -33% | -64% | 16% of 9994 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15224 | 15182 | -17% | -40% | 15013 | -29% | -56% | 14596 | -32% | -62% | 18% of 15193 | +6159% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4543 | 4522 | -12% | -32% | 4466 | -37% | -60% | 4327 | -38% | -65% | 23% of 4526 | +20494% |
| pass | 10681 | 10660 | -19% | -41% | 10547 | -26% | -55% | 10269 | -29% | -60% | 16% of 10667 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11392 | 11355 | -19% | -51% | 11214 | -32% | -61% | 10843 | -34% | -65% | 17% of 11363 | +104% |
| yes | 3832 | 3827 | -10% | -1% | 3799 | -22% | -7% | 3753 | -26% | -14% | 23% of 3830 | +24036% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10970 | 10932 | -17% | -48% | 10801 | -30% | -59% | 10463 | -32% | -63% | 18% of 10943 | +104% |
| yes | 4228 | 4224 | -17% | -5% | 4186 | -28% | -19% | 4107 | -31% | -32% | 20% of 4224 | +21825% |
