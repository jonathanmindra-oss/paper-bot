# Coin tracker

Updated 2026-12-23 03:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15908 (each once, at first sight)
- Scam filter: 11117 pass, 4791 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4377 | 4371 | -17% | -5% | 4327 | -28% | -23% | 4229 | -32% | -36% | 21% of 4371 | +21117% |
| soltracker | 10567 | 10529 | -18% | -51% | 10404 | -30% | -60% | 10027 | -33% | -64% | 16% of 10536 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15908 | 15860 | -17% | -41% | 15694 | -29% | -56% | 15225 | -33% | -62% | 18% of 15871 | +5897% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4791 | 4774 | -13% | -36% | 4707 | -37% | -60% | 4541 | -39% | -65% | 23% of 4778 | +19452% |
| pass | 11117 | 11086 | -19% | -42% | 10987 | -25% | -55% | 10684 | -30% | -61% | 16% of 11093 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11968 | 11926 | -19% | -51% | 11794 | -31% | -61% | 11396 | -35% | -65% | 17% of 11934 | +105% |
| yes | 3940 | 3934 | -10% | -1% | 3900 | -22% | -7% | 3829 | -26% | -15% | 23% of 3937 | +23417% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11505 | 11463 | -17% | -48% | 11341 | -29% | -59% | 10970 | -33% | -63% | 17% of 11474 | +105% |
| yes | 4377 | 4371 | -17% | -5% | 4327 | -28% | -23% | 4229 | -32% | -36% | 21% of 4371 | +21117% |
