# Coin tracker

Updated 2027-01-01 06:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21306 (each once, at first sight)
- Scam filter: 14540 pass, 6766 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5504 | 5502 | -19% | -13% | 5481 | -32% | -44% | 5373 | -36% | -61% | 24% of 5502 | +17379% |
| soltracker | 14903 | 14879 | -19% | -50% | 14818 | -33% | -59% | 14522 | -37% | -64% | 15% of 14886 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21306 | 21276 | -18% | -44% | 21195 | -32% | -58% | 20795 | -36% | -63% | 19% of 21287 | +4566% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6766 | 6757 | -15% | -40% | 6725 | -40% | -60% | 6597 | -43% | -65% | 23% of 6761 | +13643% |
| pass | 14540 | 14519 | -20% | -44% | 14470 | -29% | -56% | 14198 | -33% | -62% | 17% of 14526 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16593 | 16567 | -20% | -51% | 16500 | -35% | -60% | 16181 | -38% | -65% | 17% of 16575 | +98% |
| yes | 4713 | 4709 | -12% | -2% | 4695 | -25% | -13% | 4614 | -28% | -23% | 25% of 4712 | +20273% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15776 | 15748 | -18% | -48% | 15688 | -32% | -58% | 15396 | -36% | -63% | 17% of 15759 | +98% |
| yes | 5504 | 5502 | -19% | -13% | 5481 | -32% | -44% | 5373 | -36% | -61% | 24% of 5502 | +17379% |
