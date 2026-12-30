# Coin tracker

Updated 2026-12-30 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20260 (each once, at first sight)
- Scam filter: 13831 pass, 6429 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5243 | 5242 | -18% | -10% | 5214 | -31% | -38% | 5108 | -35% | -56% | 23% of 5242 | +18265% |
| soltracker | 14106 | 14077 | -19% | -51% | 13996 | -33% | -60% | 13600 | -37% | -64% | 16% of 14084 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20260 | 20226 | -18% | -44% | 20119 | -32% | -58% | 19621 | -36% | -63% | 18% of 20237 | +4806% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6429 | 6416 | -14% | -40% | 6382 | -40% | -61% | 6194 | -43% | -65% | 23% of 6420 | +14372% |
| pass | 13831 | 13810 | -20% | -44% | 13737 | -29% | -56% | 13427 | -32% | -61% | 16% of 13817 | +361% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15733 | 15704 | -21% | -51% | 15617 | -35% | -61% | 15195 | -38% | -65% | 17% of 15712 | +99% |
| yes | 4527 | 4522 | -11% | -2% | 4502 | -24% | -11% | 4426 | -27% | -21% | 24% of 4525 | +21138% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14991 | 14958 | -18% | -48% | 14879 | -33% | -59% | 14487 | -36% | -63% | 17% of 14969 | +99% |
| yes | 5243 | 5242 | -18% | -10% | 5214 | -31% | -38% | 5108 | -35% | -56% | 23% of 5242 | +18265% |
