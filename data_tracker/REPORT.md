# Coin tracker

Updated 2026-12-23 02:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15871 (each once, at first sight)
- Scam filter: 11093 pass, 4778 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4371 | 4364 | -17% | -5% | 4313 | -28% | -22% | 4228 | -32% | -35% | 21% of 4364 | +21185% |
| soltracker | 10536 | 10503 | -18% | -51% | 10393 | -30% | -60% | 10009 | -33% | -64% | 16% of 10510 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15871 | 15827 | -17% | -41% | 15669 | -29% | -56% | 15206 | -33% | -62% | 18% of 15838 | +5906% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4778 | 4759 | -12% | -36% | 4697 | -37% | -60% | 4536 | -39% | -65% | 23% of 4763 | +19493% |
| pass | 11093 | 11068 | -19% | -42% | 10972 | -25% | -55% | 10670 | -30% | -61% | 16% of 11075 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11934 | 11899 | -19% | -51% | 11781 | -31% | -61% | 11377 | -35% | -65% | 17% of 11907 | +105% |
| yes | 3937 | 3928 | -10% | -1% | 3888 | -22% | -7% | 3829 | -26% | -15% | 23% of 3931 | +23489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11474 | 11437 | -17% | -48% | 11330 | -29% | -59% | 10952 | -33% | -63% | 18% of 11448 | +105% |
| yes | 4371 | 4364 | -17% | -5% | 4313 | -28% | -22% | 4228 | -32% | -35% | 21% of 4364 | +21185% |
