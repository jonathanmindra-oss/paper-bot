# Coin tracker

Updated 2026-12-25 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17221 (each once, at first sight)
- Scam filter: 11910 pass, 5311 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4629 | 4626 | -17% | -6% | 4605 | -30% | -28% | 4515 | -33% | -42% | 21% of 4626 | +19848% |
| soltracker | 11636 | 11615 | -18% | -51% | 11522 | -31% | -60% | 11156 | -34% | -64% | 16% of 11622 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17221 | 17193 | -17% | -42% | 17079 | -30% | -57% | 16627 | -33% | -62% | 18% of 17204 | +5427% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5311 | 5299 | -13% | -38% | 5248 | -39% | -61% | 5064 | -40% | -65% | 23% of 5303 | +17457% |
| pass | 11910 | 11894 | -19% | -44% | 11831 | -27% | -56% | 11563 | -30% | -61% | 16% of 11901 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13110 | 13089 | -19% | -51% | 12993 | -33% | -61% | 12598 | -35% | -65% | 17% of 13097 | +104% |
| yes | 4111 | 4104 | -10% | -2% | 4086 | -23% | -8% | 4029 | -26% | -17% | 23% of 4107 | +22355% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12566 | 12541 | -17% | -49% | 12448 | -31% | -59% | 12086 | -33% | -63% | 17% of 12552 | +104% |
| yes | 4629 | 4626 | -17% | -6% | 4605 | -30% | -28% | 4515 | -33% | -42% | 21% of 4626 | +19848% |
