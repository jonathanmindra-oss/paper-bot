# Coin tracker

Updated 2026-12-31 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21168 (each once, at first sight)
- Scam filter: 14448 pass, 6720 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5470 | 5459 | -19% | -12% | 5425 | -32% | -43% | 5335 | -35% | -60% | 24% of 5459 | +17558% |
| soltracker | 14797 | 14776 | -19% | -50% | 14703 | -33% | -59% | 14400 | -37% | -64% | 15% of 14783 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21168 | 21132 | -18% | -44% | 21025 | -32% | -58% | 20636 | -36% | -63% | 19% of 21143 | +4603% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6720 | 6709 | -15% | -41% | 6682 | -40% | -60% | 6559 | -43% | -65% | 23% of 6713 | +13730% |
| pass | 14448 | 14423 | -20% | -44% | 14343 | -28% | -56% | 14077 | -33% | -62% | 17% of 14430 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16479 | 16453 | -20% | -51% | 16372 | -34% | -60% | 16052 | -38% | -65% | 17% of 16461 | +99% |
| yes | 4689 | 4679 | -12% | -2% | 4653 | -24% | -12% | 4584 | -27% | -23% | 25% of 4682 | +20455% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15672 | 15647 | -18% | -48% | 15574 | -32% | -58% | 15275 | -36% | -63% | 17% of 15658 | +99% |
| yes | 5470 | 5459 | -19% | -12% | 5425 | -32% | -43% | 5335 | -35% | -60% | 24% of 5459 | +17558% |
