# Coin tracker

Updated 2026-12-23 02:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15870 (each once, at first sight)
- Scam filter: 11092 pass, 4778 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4370 | 4362 | -17% | -5% | 4311 | -28% | -22% | 4228 | -32% | -35% | 20% of 4362 | +21195% |
| soltracker | 10536 | 10503 | -18% | -51% | 10384 | -30% | -60% | 10009 | -33% | -64% | 16% of 10510 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15870 | 15825 | -17% | -41% | 15658 | -29% | -56% | 15206 | -33% | -62% | 18% of 15836 | +5910% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4778 | 4759 | -12% | -36% | 4692 | -37% | -60% | 4536 | -39% | -65% | 23% of 4763 | +19513% |
| pass | 11092 | 11066 | -19% | -42% | 10966 | -25% | -55% | 10670 | -30% | -61% | 16% of 11073 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11934 | 11899 | -19% | -51% | 11772 | -31% | -61% | 11377 | -35% | -65% | 17% of 11907 | +105% |
| yes | 3936 | 3926 | -10% | -1% | 3886 | -22% | -7% | 3829 | -26% | -15% | 23% of 3929 | +23501% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11474 | 11437 | -17% | -48% | 11321 | -29% | -59% | 10952 | -33% | -63% | 18% of 11448 | +105% |
| yes | 4370 | 4362 | -17% | -5% | 4311 | -28% | -22% | 4228 | -32% | -35% | 20% of 4362 | +21195% |
