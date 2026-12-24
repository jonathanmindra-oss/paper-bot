# Coin tracker

Updated 2026-12-24 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16549 (each once, at first sight)
- Scam filter: 11514 pass, 5035 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4499 | 4496 | -17% | -6% | 4450 | -29% | -25% | 4369 | -32% | -40% | 21% of 4496 | +20537% |
| soltracker | 11090 | 11057 | -18% | -51% | 10901 | -31% | -60% | 10521 | -34% | -64% | 16% of 11064 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16549 | 16509 | -17% | -42% | 16309 | -30% | -57% | 15850 | -33% | -62% | 18% of 16520 | +5679% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5035 | 5020 | -13% | -36% | 4940 | -38% | -60% | 4771 | -39% | -65% | 23% of 5024 | +18539% |
| pass | 11514 | 11489 | -19% | -43% | 11369 | -26% | -56% | 11079 | -30% | -61% | 16% of 11496 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12529 | 12493 | -19% | -51% | 12324 | -32% | -61% | 11918 | -35% | -65% | 17% of 12501 | +105% |
| yes | 4020 | 4016 | -10% | -1% | 3985 | -22% | -8% | 3932 | -26% | -16% | 23% of 4019 | +22920% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12024 | 11987 | -17% | -48% | 11833 | -30% | -59% | 11455 | -33% | -63% | 17% of 11998 | +105% |
| yes | 4499 | 4496 | -17% | -6% | 4450 | -29% | -25% | 4369 | -32% | -40% | 21% of 4496 | +20537% |
