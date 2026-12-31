# Coin tracker

Updated 2026-12-31 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20979 (each once, at first sight)
- Scam filter: 14308 pass, 6671 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5410 | 5403 | -18% | -12% | 5380 | -32% | -42% | 5269 | -35% | -59% | 23% of 5403 | +17704% |
| soltracker | 14667 | 14643 | -19% | -51% | 14557 | -33% | -60% | 14216 | -37% | -64% | 15% of 14650 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20979 | 20944 | -18% | -44% | 20837 | -32% | -58% | 20391 | -36% | -63% | 18% of 20955 | +4644% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6671 | 6657 | -15% | -41% | 6613 | -40% | -60% | 6480 | -43% | -65% | 23% of 6661 | +13873% |
| pass | 14308 | 14287 | -20% | -44% | 14224 | -28% | -56% | 13911 | -33% | -62% | 16% of 14294 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16334 | 16307 | -20% | -51% | 16218 | -34% | -60% | 15851 | -38% | -65% | 17% of 16315 | +99% |
| yes | 4645 | 4637 | -11% | -2% | 4619 | -25% | -12% | 4540 | -27% | -22% | 25% of 4640 | +20605% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15543 | 15515 | -18% | -48% | 15431 | -32% | -58% | 15096 | -36% | -63% | 17% of 15526 | +99% |
| yes | 5410 | 5403 | -18% | -12% | 5380 | -32% | -42% | 5269 | -35% | -59% | 23% of 5403 | +17704% |
