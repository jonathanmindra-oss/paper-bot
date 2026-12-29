# Coin tracker

Updated 2026-12-29 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20017 (each once, at first sight)
- Scam filter: 13664 pass, 6353 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5186 | 5180 | -18% | -10% | 5142 | -31% | -37% | 5061 | -35% | -54% | 22% of 5180 | +18519% |
| soltracker | 13918 | 13881 | -19% | -51% | 13737 | -33% | -60% | 13410 | -36% | -64% | 16% of 13888 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20017 | 19970 | -18% | -44% | 19792 | -32% | -58% | 19386 | -36% | -63% | 18% of 19981 | +4884% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6353 | 6334 | -14% | -40% | 6259 | -40% | -61% | 6110 | -43% | -65% | 23% of 6338 | +14652% |
| pass | 13664 | 13636 | -20% | -44% | 13533 | -28% | -56% | 13276 | -32% | -61% | 16% of 13643 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15528 | 15492 | -20% | -51% | 15343 | -34% | -61% | 14997 | -38% | -65% | 17% of 15500 | +100% |
| yes | 4489 | 4478 | -11% | -2% | 4449 | -24% | -11% | 4389 | -27% | -20% | 24% of 4481 | +21389% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14805 | 14764 | -18% | -49% | 14624 | -32% | -59% | 14299 | -36% | -63% | 17% of 14775 | +100% |
| yes | 5186 | 5180 | -18% | -10% | 5142 | -31% | -37% | 5061 | -35% | -54% | 22% of 5180 | +18519% |
