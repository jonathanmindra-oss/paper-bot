# Coin tracker

Updated 2026-12-22 09:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15354 (each once, at first sight)
- Scam filter: 10767 pass, 4587 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4255 | 4253 | -17% | -5% | 4228 | -28% | -20% | 4132 | -31% | -33% | 20% of 4253 | +21609% |
| soltracker | 10128 | 10098 | -18% | -51% | 10018 | -31% | -60% | 9599 | -33% | -64% | 16% of 10105 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15354 | 15319 | -17% | -40% | 15215 | -29% | -56% | 14710 | -32% | -62% | 18% of 15330 | +6079% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4587 | 4573 | -12% | -32% | 4539 | -37% | -60% | 4370 | -39% | -65% | 23% of 4577 | +20167% |
| pass | 10767 | 10746 | -19% | -42% | 10676 | -26% | -55% | 10340 | -30% | -60% | 16% of 10753 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11504 | 11472 | -19% | -51% | 11386 | -32% | -61% | 10942 | -35% | -65% | 17% of 11480 | +104% |
| yes | 3850 | 3847 | -10% | -1% | 3829 | -22% | -7% | 3768 | -26% | -14% | 23% of 3850 | +23849% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11073 | 11040 | -17% | -48% | 10961 | -30% | -59% | 10552 | -33% | -63% | 18% of 11051 | +104% |
| yes | 4255 | 4253 | -17% | -5% | 4228 | -28% | -20% | 4132 | -31% | -33% | 20% of 4253 | +21609% |
