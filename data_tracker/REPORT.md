# Coin tracker

Updated 2026-12-31 19:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21092 (each once, at first sight)
- Scam filter: 14391 pass, 6701 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5442 | 5437 | -19% | -12% | 5406 | -32% | -42% | 5312 | -35% | -59% | 23% of 5437 | +17620% |
| soltracker | 14749 | 14726 | -19% | -50% | 14651 | -33% | -59% | 14328 | -37% | -64% | 15% of 14733 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21092 | 21060 | -18% | -44% | 20955 | -32% | -58% | 20545 | -36% | -63% | 18% of 21071 | +4618% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6701 | 6693 | -15% | -41% | 6661 | -40% | -60% | 6531 | -43% | -65% | 23% of 6697 | +13773% |
| pass | 14391 | 14367 | -20% | -44% | 14294 | -28% | -56% | 14014 | -33% | -62% | 16% of 14374 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16425 | 16400 | -20% | -51% | 16316 | -34% | -60% | 15973 | -38% | -65% | 17% of 16408 | +99% |
| yes | 4667 | 4660 | -11% | -2% | 4639 | -24% | -12% | 4572 | -27% | -22% | 25% of 4663 | +20517% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15624 | 15597 | -18% | -48% | 15523 | -32% | -58% | 15207 | -36% | -63% | 17% of 15608 | +99% |
| yes | 5442 | 5437 | -19% | -12% | 5406 | -32% | -42% | 5312 | -35% | -59% | 23% of 5437 | +17620% |
