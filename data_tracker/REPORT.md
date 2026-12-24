# Coin tracker

Updated 2026-12-24 22:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17075 (each once, at first sight)
- Scam filter: 11827 pass, 5248 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4598 | 4593 | -17% | -6% | 4559 | -29% | -27% | 4473 | -33% | -41% | 21% of 4593 | +20048% |
| soltracker | 11520 | 11489 | -18% | -51% | 11363 | -31% | -60% | 10979 | -34% | -64% | 16% of 11496 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17075 | 17035 | -17% | -42% | 16875 | -30% | -57% | 16410 | -33% | -62% | 18% of 17046 | +5491% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5248 | 5234 | -13% | -38% | 5173 | -39% | -60% | 4983 | -40% | -65% | 23% of 5238 | +17708% |
| pass | 11827 | 11801 | -19% | -43% | 11702 | -26% | -56% | 11427 | -30% | -61% | 16% of 11808 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12990 | 12956 | -19% | -51% | 12817 | -32% | -61% | 12407 | -35% | -65% | 17% of 12964 | +104% |
| yes | 4085 | 4079 | -10% | -2% | 4058 | -23% | -8% | 4003 | -26% | -17% | 23% of 4082 | +22509% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12451 | 12416 | -17% | -49% | 12290 | -30% | -59% | 11911 | -33% | -63% | 17% of 12427 | +104% |
| yes | 4598 | 4593 | -17% | -6% | 4559 | -29% | -27% | 4473 | -33% | -41% | 21% of 4593 | +20048% |
