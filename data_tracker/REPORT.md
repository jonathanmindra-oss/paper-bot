# Coin tracker

Updated 2026-12-21 08:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14718 (each once, at first sight)
- Scam filter: 10345 pass, 4373 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4132 | 4128 | -16% | -4% | 4106 | -27% | -18% | 4034 | -32% | -30% | 20% of 4128 | +22249% |
| soltracker | 9603 | 9580 | -18% | -51% | 9505 | -30% | -60% | 9101 | -32% | -64% | 16% of 9587 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14718 | 14687 | -17% | -39% | 14594 | -29% | -56% | 14121 | -32% | -61% | 18% of 14698 | +6333% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4373 | 4361 | -11% | -31% | 4326 | -37% | -60% | 4158 | -38% | -65% | 23% of 4365 | +21154% |
| pass | 10345 | 10326 | -19% | -41% | 10268 | -26% | -55% | 9963 | -30% | -60% | 16% of 10333 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10947 | 10923 | -19% | -51% | 10842 | -31% | -61% | 10416 | -34% | -65% | 17% of 10931 | +104% |
| yes | 3771 | 3764 | -10% | -1% | 3752 | -22% | -7% | 3705 | -27% | -14% | 23% of 3767 | +24337% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10560 | 10533 | -17% | -48% | 10462 | -29% | -59% | 10061 | -32% | -63% | 18% of 10544 | +104% |
| yes | 4132 | 4128 | -16% | -4% | 4106 | -27% | -18% | 4034 | -32% | -30% | 20% of 4128 | +22249% |
