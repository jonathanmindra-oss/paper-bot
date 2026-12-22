# Coin tracker

Updated 2026-12-22 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15697 (each once, at first sight)
- Scam filter: 10988 pass, 4709 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4321 | 4308 | -17% | -5% | 4275 | -28% | -21% | 4188 | -32% | -35% | 20% of 4308 | +21372% |
| soltracker | 10409 | 10382 | -18% | -51% | 10242 | -30% | -60% | 9870 | -33% | -64% | 15% of 10389 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15697 | 15653 | -17% | -41% | 15482 | -29% | -56% | 15032 | -32% | -62% | 18% of 15664 | +5977% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4709 | 4692 | -12% | -35% | 4631 | -37% | -60% | 4474 | -39% | -65% | 23% of 4696 | +19769% |
| pass | 10988 | 10961 | -19% | -42% | 10851 | -25% | -55% | 10558 | -30% | -60% | 16% of 10968 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11799 | 11770 | -19% | -51% | 11622 | -31% | -61% | 11231 | -35% | -65% | 17% of 11778 | +106% |
| yes | 3898 | 3883 | -10% | -1% | 3860 | -22% | -7% | 3801 | -26% | -15% | 23% of 3886 | +23658% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11350 | 11319 | -17% | -48% | 11181 | -29% | -59% | 10818 | -33% | -63% | 17% of 11330 | +106% |
| yes | 4321 | 4308 | -17% | -5% | 4275 | -28% | -21% | 4188 | -32% | -35% | 20% of 4308 | +21372% |
