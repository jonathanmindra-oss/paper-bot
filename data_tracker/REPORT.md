# Coin tracker

Updated 2026-12-23 00:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15801 (each once, at first sight)
- Scam filter: 11049 pass, 4752 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4355 | 4342 | -17% | -5% | 4294 | -28% | -22% | 4211 | -32% | -35% | 21% of 4342 | +21278% |
| soltracker | 10482 | 10441 | -18% | -51% | 10326 | -30% | -60% | 9954 | -33% | -64% | 16% of 10448 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15801 | 15744 | -17% | -41% | 15584 | -29% | -56% | 15138 | -33% | -62% | 18% of 15755 | +5938% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4752 | 4727 | -12% | -35% | 4669 | -37% | -60% | 4508 | -39% | -65% | 23% of 4731 | +19609% |
| pass | 11049 | 11017 | -19% | -42% | 10915 | -25% | -55% | 10630 | -30% | -61% | 16% of 11024 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11877 | 11834 | -19% | -51% | 11713 | -31% | -61% | 11321 | -35% | -65% | 17% of 11842 | +105% |
| yes | 3924 | 3910 | -10% | -1% | 3871 | -22% | -7% | 3817 | -26% | -15% | 23% of 3913 | +23591% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11420 | 11376 | -17% | -48% | 11264 | -29% | -59% | 10901 | -33% | -63% | 17% of 11387 | +105% |
| yes | 4355 | 4342 | -17% | -5% | 4294 | -28% | -22% | 4211 | -32% | -35% | 21% of 4342 | +21278% |
