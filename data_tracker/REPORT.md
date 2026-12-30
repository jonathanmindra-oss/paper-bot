# Coin tracker

Updated 2026-12-30 22:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20619 (each once, at first sight)
- Scam filter: 14064 pass, 6555 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5328 | 5323 | -18% | -11% | 5285 | -31% | -40% | 5195 | -35% | -57% | 23% of 5323 | +18021% |
| soltracker | 14385 | 14356 | -20% | -51% | 14251 | -34% | -60% | 13936 | -37% | -64% | 16% of 14363 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20619 | 20583 | -18% | -44% | 20441 | -32% | -58% | 20040 | -36% | -63% | 18% of 20594 | +4732% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6555 | 6541 | -15% | -40% | 6496 | -40% | -60% | 6356 | -43% | -65% | 23% of 6545 | +14121% |
| pass | 14064 | 14042 | -20% | -44% | 13945 | -29% | -56% | 13684 | -33% | -62% | 16% of 14049 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16036 | 16005 | -21% | -51% | 15892 | -35% | -61% | 15548 | -38% | -65% | 17% of 16013 | +99% |
| yes | 4583 | 4578 | -11% | -2% | 4549 | -24% | -12% | 4492 | -28% | -21% | 25% of 4581 | +20921% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15265 | 15234 | -19% | -48% | 15130 | -33% | -59% | 14819 | -36% | -63% | 17% of 15245 | +99% |
| yes | 5328 | 5323 | -18% | -11% | 5285 | -31% | -40% | 5195 | -35% | -57% | 23% of 5323 | +18021% |
