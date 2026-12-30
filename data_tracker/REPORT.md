# Coin tracker

Updated 2026-12-30 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20169 (each once, at first sight)
- Scam filter: 13770 pass, 6399 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5223 | 5218 | -18% | -10% | 5184 | -31% | -38% | 5089 | -35% | -55% | 23% of 5218 | +18370% |
| soltracker | 14033 | 14002 | -19% | -51% | 13898 | -33% | -60% | 13527 | -37% | -64% | 16% of 14009 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20169 | 20129 | -18% | -44% | 19991 | -32% | -58% | 19529 | -36% | -63% | 18% of 20140 | +4837% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6399 | 6384 | -14% | -40% | 6342 | -40% | -61% | 6155 | -43% | -65% | 23% of 6388 | +14462% |
| pass | 13770 | 13745 | -20% | -44% | 13649 | -29% | -56% | 13374 | -32% | -61% | 16% of 13752 | +363% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15655 | 15623 | -21% | -51% | 15509 | -35% | -61% | 15120 | -38% | -65% | 17% of 15631 | +99% |
| yes | 4514 | 4506 | -11% | -2% | 4482 | -24% | -11% | 4409 | -28% | -20% | 24% of 4509 | +21232% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14920 | 14885 | -18% | -49% | 14781 | -33% | -59% | 14414 | -36% | -63% | 17% of 14896 | +100% |
| yes | 5223 | 5218 | -18% | -10% | 5184 | -31% | -38% | 5089 | -35% | -55% | 23% of 5218 | +18370% |
