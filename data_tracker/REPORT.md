# Coin tracker

Updated 2026-12-30 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20245 (each once, at first sight)
- Scam filter: 13824 pass, 6421 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5243 | 5242 | -18% | -10% | 5213 | -31% | -38% | 5106 | -35% | -56% | 23% of 5242 | +18268% |
| soltracker | 14091 | 14077 | -19% | -51% | 13989 | -33% | -60% | 13596 | -37% | -64% | 16% of 14084 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20245 | 20226 | -18% | -44% | 20111 | -32% | -58% | 19615 | -36% | -63% | 18% of 20237 | +4808% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6421 | 6416 | -14% | -40% | 6379 | -40% | -61% | 6191 | -43% | -65% | 23% of 6420 | +14379% |
| pass | 13824 | 13810 | -20% | -44% | 13732 | -29% | -56% | 13424 | -32% | -61% | 16% of 13817 | +361% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15719 | 15704 | -21% | -51% | 15610 | -35% | -61% | 15191 | -38% | -65% | 17% of 15712 | +99% |
| yes | 4526 | 4522 | -11% | -2% | 4501 | -24% | -11% | 4424 | -27% | -21% | 24% of 4525 | +21143% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14976 | 14958 | -18% | -48% | 14872 | -33% | -59% | 14483 | -36% | -63% | 17% of 14969 | +99% |
| yes | 5243 | 5242 | -18% | -10% | 5213 | -31% | -38% | 5106 | -35% | -56% | 23% of 5242 | +18268% |
