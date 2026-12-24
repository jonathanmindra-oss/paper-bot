# Coin tracker

Updated 2026-12-24 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17043 (each once, at first sight)
- Scam filter: 11805 pass, 5238 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4590 | 4583 | -17% | -6% | 4555 | -29% | -27% | 4459 | -33% | -41% | 21% of 4583 | +20065% |
| soltracker | 11496 | 11458 | -18% | -51% | 11318 | -31% | -60% | 10954 | -34% | -64% | 16% of 11465 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17043 | 16994 | -17% | -42% | 16826 | -30% | -57% | 16371 | -33% | -62% | 18% of 17005 | +5507% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5238 | 5221 | -13% | -38% | 5152 | -38% | -60% | 4971 | -40% | -65% | 23% of 5225 | +17780% |
| pass | 11805 | 11773 | -19% | -43% | 11674 | -26% | -56% | 11400 | -30% | -61% | 16% of 11780 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12963 | 12921 | -19% | -51% | 12771 | -32% | -61% | 12380 | -35% | -65% | 17% of 12929 | +104% |
| yes | 4080 | 4073 | -10% | -2% | 4055 | -23% | -8% | 3991 | -26% | -17% | 23% of 4076 | +22526% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12427 | 12385 | -17% | -49% | 12245 | -30% | -59% | 11886 | -33% | -63% | 17% of 12396 | +104% |
| yes | 4590 | 4583 | -17% | -6% | 4555 | -29% | -27% | 4459 | -33% | -41% | 21% of 4583 | +20065% |
