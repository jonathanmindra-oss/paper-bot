# Coin tracker

Updated 2026-12-31 18:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21071 (each once, at first sight)
- Scam filter: 14374 pass, 6697 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5437 | 5430 | -18% | -12% | 5400 | -32% | -42% | 5301 | -35% | -59% | 23% of 5430 | +17639% |
| soltracker | 14733 | 14713 | -19% | -50% | 14626 | -33% | -59% | 14305 | -37% | -64% | 15% of 14720 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21071 | 21040 | -18% | -44% | 20924 | -32% | -58% | 20511 | -36% | -63% | 18% of 21051 | +4625% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6697 | 6689 | -15% | -41% | 6648 | -40% | -60% | 6521 | -43% | -65% | 23% of 6693 | +13800% |
| pass | 14374 | 14351 | -20% | -44% | 14276 | -28% | -56% | 13990 | -33% | -62% | 16% of 14358 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16408 | 16384 | -20% | -51% | 16288 | -34% | -60% | 15951 | -38% | -65% | 17% of 16392 | +98% |
| yes | 4663 | 4656 | -11% | -2% | 4636 | -24% | -12% | 4560 | -27% | -22% | 25% of 4659 | +20530% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15608 | 15584 | -18% | -48% | 15498 | -32% | -58% | 15184 | -36% | -63% | 17% of 15595 | +99% |
| yes | 5437 | 5430 | -18% | -12% | 5400 | -32% | -42% | 5301 | -35% | -59% | 23% of 5430 | +17639% |
