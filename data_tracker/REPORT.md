# Coin tracker

Updated 2026-12-23 01:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15838 (each once, at first sight)
- Scam filter: 11075 pass, 4763 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4364 | 4355 | -17% | -5% | 4301 | -28% | -22% | 4222 | -32% | -35% | 21% of 4355 | +21244% |
| soltracker | 10510 | 10475 | -18% | -51% | 10368 | -30% | -60% | 9980 | -33% | -64% | 16% of 10482 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15838 | 15790 | -17% | -41% | 15633 | -29% | -56% | 15173 | -33% | -62% | 18% of 15801 | +5920% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4763 | 4748 | -12% | -35% | 4683 | -37% | -60% | 4519 | -39% | -65% | 23% of 4752 | +19551% |
| pass | 11075 | 11042 | -19% | -42% | 10950 | -25% | -55% | 10654 | -30% | -61% | 16% of 11049 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11907 | 11869 | -19% | -51% | 11756 | -31% | -61% | 11347 | -35% | -65% | 17% of 11877 | +105% |
| yes | 3931 | 3921 | -10% | -1% | 3877 | -22% | -7% | 3826 | -26% | -15% | 23% of 3924 | +23555% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11448 | 11409 | -17% | -48% | 11306 | -29% | -59% | 10925 | -33% | -63% | 17% of 11420 | +105% |
| yes | 4364 | 4355 | -17% | -5% | 4301 | -28% | -22% | 4222 | -32% | -35% | 21% of 4355 | +21244% |
