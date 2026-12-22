# Coin tracker

Updated 2026-12-22 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15442 (each once, at first sight)
- Scam filter: 10830 pass, 4612 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4270 | 4266 | -17% | -5% | 4252 | -28% | -20% | 4143 | -32% | -33% | 20% of 4266 | +21488% |
| soltracker | 10203 | 10177 | -18% | -51% | 10091 | -31% | -60% | 9686 | -33% | -64% | 16% of 10184 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15442 | 15409 | -17% | -40% | 15311 | -29% | -56% | 14807 | -32% | -62% | 18% of 15420 | +6041% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4612 | 4600 | -12% | -33% | 4571 | -37% | -60% | 4404 | -38% | -65% | 23% of 4604 | +20027% |
| pass | 10830 | 10809 | -19% | -42% | 10740 | -26% | -55% | 10403 | -29% | -60% | 16% of 10816 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11582 | 11554 | -19% | -51% | 11465 | -32% | -61% | 11032 | -34% | -65% | 17% of 11562 | +104% |
| yes | 3860 | 3855 | -10% | -1% | 3846 | -22% | -7% | 3775 | -26% | -14% | 23% of 3858 | +23744% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11146 | 11117 | -17% | -48% | 11033 | -30% | -59% | 10638 | -32% | -63% | 17% of 11128 | +104% |
| yes | 4270 | 4266 | -17% | -5% | 4252 | -28% | -20% | 4143 | -32% | -33% | 20% of 4266 | +21488% |
