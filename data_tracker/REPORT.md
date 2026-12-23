# Coin tracker

Updated 2026-12-23 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16244 (each once, at first sight)
- Scam filter: 11332 pass, 4912 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4434 | 4431 | -17% | -5% | 4403 | -29% | -24% | 4291 | -32% | -37% | 20% of 4431 | +20754% |
| soltracker | 10847 | 10802 | -18% | -51% | 10698 | -31% | -60% | 10308 | -33% | -64% | 16% of 10809 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16244 | 16192 | -17% | -41% | 16060 | -30% | -57% | 15563 | -33% | -62% | 18% of 16203 | +5765% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4912 | 4890 | -12% | -36% | 4835 | -38% | -60% | 4661 | -39% | -65% | 23% of 4894 | +18939% |
| pass | 11332 | 11302 | -19% | -43% | 11225 | -26% | -55% | 10902 | -30% | -61% | 16% of 11309 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12270 | 12223 | -19% | -51% | 12109 | -32% | -61% | 11694 | -35% | -65% | 17% of 12231 | +105% |
| yes | 3974 | 3969 | -10% | -1% | 3951 | -23% | -8% | 3869 | -26% | -15% | 23% of 3972 | +23116% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11784 | 11735 | -17% | -48% | 11631 | -30% | -59% | 11246 | -33% | -63% | 17% of 11746 | +104% |
| yes | 4434 | 4431 | -17% | -5% | 4403 | -29% | -24% | 4291 | -32% | -37% | 20% of 4431 | +20754% |
