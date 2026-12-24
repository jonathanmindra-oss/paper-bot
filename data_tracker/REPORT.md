# Coin tracker

Updated 2026-12-24 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16552 (each once, at first sight)
- Scam filter: 11517 pass, 5035 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4502 | 4497 | -17% | -6% | 4450 | -29% | -25% | 4369 | -32% | -40% | 21% of 4497 | +20537% |
| soltracker | 11090 | 11057 | -18% | -51% | 10918 | -31% | -60% | 10532 | -34% | -64% | 16% of 11064 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16552 | 16510 | -17% | -42% | 16326 | -30% | -57% | 15861 | -33% | -62% | 18% of 16521 | +5673% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5035 | 5020 | -13% | -36% | 4949 | -38% | -60% | 4774 | -39% | -65% | 23% of 5024 | +18506% |
| pass | 11517 | 11490 | -19% | -43% | 11377 | -26% | -56% | 11087 | -30% | -61% | 16% of 11497 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12529 | 12494 | -19% | -51% | 12341 | -32% | -61% | 11929 | -35% | -65% | 17% of 12502 | +105% |
| yes | 4023 | 4016 | -10% | -1% | 3985 | -22% | -8% | 3932 | -26% | -16% | 23% of 4019 | +22920% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12024 | 11987 | -17% | -48% | 11850 | -30% | -59% | 11466 | -33% | -63% | 17% of 11998 | +105% |
| yes | 4502 | 4497 | -17% | -6% | 4450 | -29% | -25% | 4369 | -32% | -40% | 21% of 4497 | +20537% |
