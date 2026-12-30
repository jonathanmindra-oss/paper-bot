# Coin tracker

Updated 2026-12-30 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20198 (each once, at first sight)
- Scam filter: 13793 pass, 6405 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5235 | 5229 | -18% | -10% | 5194 | -31% | -38% | 5095 | -35% | -55% | 23% of 5229 | +18335% |
| soltracker | 14051 | 14034 | -19% | -51% | 13935 | -33% | -60% | 13547 | -37% | -64% | 16% of 14041 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20198 | 20171 | -18% | -44% | 20038 | -32% | -58% | 19555 | -36% | -63% | 18% of 20182 | +4826% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6405 | 6398 | -14% | -40% | 6355 | -40% | -61% | 6163 | -43% | -65% | 23% of 6402 | +14433% |
| pass | 13793 | 13773 | -20% | -44% | 13683 | -28% | -56% | 13392 | -32% | -61% | 16% of 13780 | +362% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15677 | 15655 | -21% | -51% | 15547 | -35% | -61% | 15141 | -38% | -65% | 17% of 15663 | +99% |
| yes | 4521 | 4516 | -11% | -2% | 4491 | -24% | -11% | 4414 | -27% | -20% | 24% of 4519 | +21190% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14937 | 14916 | -18% | -49% | 14818 | -32% | -59% | 14434 | -36% | -63% | 17% of 14927 | +100% |
| yes | 5235 | 5229 | -18% | -10% | 5194 | -31% | -38% | 5095 | -35% | -55% | 23% of 5229 | +18335% |
