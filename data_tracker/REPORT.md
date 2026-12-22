# Coin tracker

Updated 2026-12-22 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15740 (each once, at first sight)
- Scam filter: 11012 pass, 4728 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4334 | 4324 | -17% | -5% | 4286 | -28% | -21% | 4197 | -32% | -35% | 21% of 4324 | +21318% |
| soltracker | 10440 | 10402 | -18% | -51% | 10271 | -30% | -60% | 9905 | -33% | -64% | 16% of 10409 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15740 | 15689 | -17% | -41% | 15522 | -29% | -56% | 15076 | -33% | -62% | 18% of 15700 | +5961% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4728 | 4705 | -12% | -35% | 4641 | -37% | -60% | 4488 | -39% | -65% | 23% of 4709 | +19727% |
| pass | 11012 | 10984 | -19% | -42% | 10881 | -25% | -55% | 10588 | -30% | -60% | 16% of 10991 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11832 | 11792 | -19% | -51% | 11655 | -31% | -61% | 11269 | -35% | -65% | 17% of 11800 | +105% |
| yes | 3908 | 3897 | -10% | -1% | 3867 | -22% | -7% | 3807 | -26% | -15% | 23% of 3900 | +23615% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11380 | 11339 | -17% | -48% | 11210 | -29% | -59% | 10853 | -33% | -63% | 17% of 11350 | +105% |
| yes | 4334 | 4324 | -17% | -5% | 4286 | -28% | -21% | 4197 | -32% | -35% | 21% of 4324 | +21318% |
