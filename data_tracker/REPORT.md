# Coin tracker

Updated 2026-12-23 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15916 (each once, at first sight)
- Scam filter: 11122 pass, 4794 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4378 | 4375 | -17% | -5% | 4329 | -28% | -23% | 4231 | -32% | -36% | 21% of 4375 | +21107% |
| soltracker | 10574 | 10546 | -18% | -51% | 10421 | -30% | -60% | 10027 | -33% | -64% | 16% of 10553 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15916 | 15881 | -17% | -41% | 15712 | -29% | -56% | 15227 | -33% | -62% | 18% of 15892 | +5890% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4794 | 4784 | -13% | -36% | 4717 | -38% | -60% | 4541 | -39% | -65% | 23% of 4788 | +19411% |
| pass | 11122 | 11097 | -19% | -42% | 10995 | -25% | -55% | 10686 | -30% | -61% | 16% of 11104 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11976 | 11945 | -19% | -51% | 11811 | -31% | -61% | 11397 | -35% | -65% | 17% of 11953 | +105% |
| yes | 3940 | 3936 | -10% | -1% | 3901 | -22% | -7% | 3830 | -26% | -15% | 23% of 3939 | +23411% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11512 | 11480 | -17% | -48% | 11357 | -29% | -59% | 10970 | -33% | -63% | 17% of 11491 | +105% |
| yes | 4378 | 4375 | -17% | -5% | 4329 | -28% | -23% | 4231 | -32% | -36% | 21% of 4375 | +21107% |
