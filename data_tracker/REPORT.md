# Coin tracker

Updated 2027-01-01 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21624 (each once, at first sight)
- Scam filter: 14788 pass, 6836 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5572 | 5561 | -19% | -13% | 5528 | -32% | -45% | 5448 | -36% | -62% | 24% of 5561 | +17233% |
| soltracker | 15154 | 15133 | -19% | -50% | 15000 | -33% | -59% | 14754 | -37% | -64% | 15% of 15140 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21624 | 21588 | -18% | -43% | 21422 | -32% | -57% | 21099 | -36% | -63% | 18% of 21599 | +4519% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6836 | 6825 | -15% | -40% | 6786 | -40% | -60% | 6703 | -43% | -65% | 23% of 6829 | +13521% |
| pass | 14788 | 14763 | -20% | -44% | 14636 | -28% | -56% | 14396 | -33% | -62% | 16% of 14770 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16864 | 16841 | -20% | -51% | 16700 | -34% | -60% | 16430 | -39% | -64% | 17% of 16849 | +98% |
| yes | 4760 | 4747 | -11% | -2% | 4722 | -25% | -13% | 4669 | -28% | -24% | 25% of 4750 | +20157% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16026 | 16001 | -18% | -48% | 15868 | -32% | -58% | 15625 | -36% | -63% | 17% of 16012 | +98% |
| yes | 5572 | 5561 | -19% | -13% | 5528 | -32% | -45% | 5448 | -36% | -62% | 24% of 5561 | +17233% |
