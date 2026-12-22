# Coin tracker

Updated 2026-12-22 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15781 (each once, at first sight)
- Scam filter: 11040 pass, 4741 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4352 | 4337 | -17% | -5% | 4291 | -28% | -21% | 4207 | -32% | -35% | 21% of 4337 | +21293% |
| soltracker | 10464 | 10441 | -18% | -51% | 10326 | -30% | -60% | 9946 | -33% | -64% | 16% of 10448 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15781 | 15739 | -17% | -41% | 15581 | -29% | -56% | 15126 | -33% | -62% | 18% of 15750 | +5939% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4741 | 4727 | -12% | -35% | 4669 | -37% | -60% | 4506 | -39% | -65% | 23% of 4731 | +19609% |
| pass | 11040 | 11012 | -19% | -42% | 10912 | -25% | -55% | 10620 | -30% | -61% | 16% of 11019 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11859 | 11832 | -19% | -51% | 11712 | -31% | -61% | 11313 | -35% | -65% | 17% of 11840 | +105% |
| yes | 3922 | 3907 | -10% | -1% | 3869 | -22% | -7% | 3813 | -26% | -15% | 23% of 3910 | +23603% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11403 | 11376 | -17% | -48% | 11264 | -29% | -59% | 10893 | -33% | -63% | 17% of 11387 | +105% |
| yes | 4352 | 4337 | -17% | -5% | 4291 | -28% | -21% | 4207 | -32% | -35% | 21% of 4337 | +21293% |
