# Coin tracker

Updated 2026-12-23 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16317 (each once, at first sight)
- Scam filter: 11374 pass, 4943 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4449 | 4441 | -17% | -5% | 4410 | -29% | -24% | 4305 | -32% | -37% | 21% of 4441 | +20722% |
| soltracker | 10906 | 10870 | -17% | -51% | 10740 | -31% | -60% | 10385 | -33% | -64% | 16% of 10877 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16317 | 16270 | -17% | -41% | 16109 | -30% | -57% | 15653 | -33% | -62% | 18% of 16281 | +5747% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4943 | 4924 | -12% | -36% | 4852 | -38% | -60% | 4693 | -39% | -65% | 23% of 4928 | +18873% |
| pass | 11374 | 11346 | -18% | -43% | 11257 | -26% | -55% | 10960 | -30% | -61% | 16% of 11353 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12330 | 12292 | -19% | -51% | 12155 | -32% | -61% | 11773 | -35% | -65% | 17% of 12300 | +105% |
| yes | 3987 | 3978 | -10% | -1% | 3954 | -23% | -8% | 3880 | -26% | -16% | 23% of 3981 | +23098% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11842 | 11803 | -16% | -48% | 11673 | -30% | -59% | 11322 | -33% | -63% | 17% of 11814 | +104% |
| yes | 4449 | 4441 | -17% | -5% | 4410 | -29% | -24% | 4305 | -32% | -37% | 21% of 4441 | +20722% |
