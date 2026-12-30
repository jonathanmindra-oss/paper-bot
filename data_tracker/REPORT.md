# Coin tracker

Updated 2026-12-30 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20631 (each once, at first sight)
- Scam filter: 14073 pass, 6558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5330 | 5324 | -18% | -11% | 5288 | -31% | -40% | 5197 | -35% | -57% | 23% of 5324 | +18011% |
| soltracker | 14396 | 14366 | -20% | -51% | 14265 | -34% | -60% | 13944 | -37% | -64% | 16% of 14373 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20631 | 20594 | -18% | -44% | 20458 | -32% | -58% | 20050 | -36% | -63% | 18% of 20605 | +4728% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6558 | 6547 | -15% | -40% | 6503 | -40% | -60% | 6360 | -43% | -65% | 23% of 6551 | +14106% |
| pass | 14073 | 14047 | -20% | -44% | 13955 | -29% | -56% | 13690 | -33% | -62% | 16% of 14054 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16047 | 16015 | -21% | -51% | 15906 | -35% | -61% | 15556 | -38% | -65% | 17% of 16023 | +99% |
| yes | 4584 | 4579 | -11% | -2% | 4552 | -24% | -12% | 4494 | -28% | -21% | 25% of 4582 | +20907% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15275 | 15244 | -19% | -48% | 15144 | -33% | -59% | 14827 | -36% | -63% | 17% of 15255 | +99% |
| yes | 5330 | 5324 | -18% | -11% | 5288 | -31% | -40% | 5197 | -35% | -57% | 23% of 5324 | +18011% |
