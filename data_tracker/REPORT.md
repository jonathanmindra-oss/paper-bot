# Coin tracker

Updated 2026-12-23 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16416 (each once, at first sight)
- Scam filter: 11430 pass, 4986 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4471 | 4462 | -17% | -6% | 4431 | -28% | -24% | 4335 | -32% | -38% | 21% of 4462 | +20625% |
| soltracker | 10983 | 10951 | -18% | -51% | 10804 | -31% | -60% | 10436 | -33% | -64% | 16% of 10958 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16416 | 16371 | -17% | -41% | 16194 | -30% | -57% | 15733 | -33% | -62% | 18% of 16382 | +5718% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4986 | 4970 | -12% | -36% | 4890 | -38% | -60% | 4725 | -39% | -65% | 23% of 4974 | +18728% |
| pass | 11430 | 11401 | -18% | -43% | 11304 | -26% | -56% | 11008 | -30% | -61% | 16% of 11408 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12412 | 12378 | -19% | -51% | 12225 | -32% | -61% | 11827 | -35% | -65% | 17% of 12386 | +105% |
| yes | 4004 | 3993 | -10% | -1% | 3969 | -22% | -8% | 3906 | -26% | -16% | 23% of 3996 | +23012% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11919 | 11883 | -17% | -48% | 11737 | -30% | -59% | 11372 | -33% | -63% | 17% of 11894 | +104% |
| yes | 4471 | 4462 | -17% | -6% | 4431 | -28% | -24% | 4335 | -32% | -38% | 21% of 4462 | +20625% |
