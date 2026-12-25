# Coin tracker

Updated 2026-12-25 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17375 (each once, at first sight)
- Scam filter: 12012 pass, 5363 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4652 | 4647 | -17% | -6% | 4634 | -30% | -29% | 4541 | -33% | -43% | 21% of 4647 | +19724% |
| soltracker | 11767 | 11739 | -18% | -51% | 11649 | -32% | -60% | 11276 | -34% | -64% | 16% of 11746 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17375 | 17338 | -17% | -43% | 17235 | -30% | -57% | 16770 | -33% | -62% | 18% of 17349 | +5378% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5363 | 5350 | -13% | -38% | 5317 | -39% | -60% | 5128 | -40% | -65% | 23% of 5354 | +17233% |
| pass | 12012 | 11988 | -19% | -44% | 11918 | -27% | -56% | 11642 | -30% | -61% | 16% of 11995 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13249 | 13218 | -19% | -51% | 13123 | -33% | -61% | 12725 | -35% | -65% | 17% of 13226 | +104% |
| yes | 4126 | 4120 | -10% | -2% | 4112 | -23% | -9% | 4045 | -26% | -17% | 23% of 4123 | +22215% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12697 | 12665 | -17% | -49% | 12575 | -31% | -59% | 12203 | -33% | -63% | 17% of 12676 | +104% |
| yes | 4652 | 4647 | -17% | -6% | 4634 | -30% | -29% | 4541 | -33% | -43% | 21% of 4647 | +19724% |
