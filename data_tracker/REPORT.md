# Coin tracker

Updated 2026-12-29 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20047 (each once, at first sight)
- Scam filter: 13688 pass, 6359 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5194 | 5186 | -18% | -10% | 5145 | -31% | -37% | 5064 | -35% | -55% | 23% of 5186 | +18509% |
| soltracker | 13940 | 13911 | -19% | -51% | 13771 | -33% | -60% | 13437 | -36% | -64% | 16% of 13918 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20047 | 20006 | -18% | -44% | 19829 | -32% | -58% | 19415 | -36% | -63% | 18% of 20017 | +4875% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6359 | 6349 | -14% | -40% | 6278 | -40% | -61% | 6119 | -43% | -65% | 23% of 6353 | +14608% |
| pass | 13688 | 13657 | -20% | -44% | 13551 | -28% | -56% | 13296 | -32% | -61% | 16% of 13664 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15553 | 15520 | -20% | -51% | 15375 | -34% | -61% | 15026 | -38% | -65% | 17% of 15528 | +100% |
| yes | 4494 | 4486 | -11% | -2% | 4454 | -24% | -11% | 4389 | -27% | -20% | 24% of 4489 | +21365% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14827 | 14794 | -18% | -49% | 14658 | -32% | -59% | 14325 | -36% | -63% | 17% of 14805 | +100% |
| yes | 5194 | 5186 | -18% | -10% | 5145 | -31% | -37% | 5064 | -35% | -55% | 23% of 5186 | +18509% |
