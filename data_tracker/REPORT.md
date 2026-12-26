# Coin tracker

Updated 2026-12-26 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18116 (each once, at first sight)
- Scam filter: 12480 pass, 5636 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4795 | 4792 | -17% | -7% | 4770 | -30% | -31% | 4683 | -34% | -45% | 22% of 4792 | +19165% |
| soltracker | 12379 | 12341 | -19% | -51% | 12219 | -32% | -60% | 11896 | -35% | -64% | 16% of 12348 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18116 | 18072 | -18% | -43% | 17931 | -31% | -57% | 17530 | -34% | -62% | 18% of 18083 | +5173% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5636 | 5619 | -13% | -39% | 5564 | -39% | -61% | 5434 | -41% | -65% | 23% of 5623 | +16471% |
| pass | 12480 | 12453 | -19% | -44% | 12367 | -27% | -56% | 12096 | -31% | -61% | 16% of 12460 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13891 | 13851 | -20% | -51% | 13725 | -33% | -61% | 13384 | -36% | -65% | 17% of 13859 | +103% |
| yes | 4225 | 4221 | -10% | -2% | 4206 | -23% | -9% | 4146 | -27% | -18% | 23% of 4224 | +21720% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13295 | 13254 | -18% | -49% | 13135 | -31% | -59% | 12821 | -34% | -63% | 17% of 13265 | +103% |
| yes | 4795 | 4792 | -17% | -7% | 4770 | -30% | -31% | 4683 | -34% | -45% | 22% of 4792 | +19165% |
