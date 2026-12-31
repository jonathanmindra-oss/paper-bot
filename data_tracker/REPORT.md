# Coin tracker

Updated 2026-12-31 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21107 (each once, at first sight)
- Scam filter: 14401 pass, 6706 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5448 | 5439 | -19% | -12% | 5410 | -32% | -43% | 5313 | -35% | -59% | 23% of 5439 | +17607% |
| soltracker | 14758 | 14734 | -19% | -50% | 14651 | -33% | -59% | 14338 | -37% | -64% | 15% of 14741 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21107 | 21070 | -18% | -44% | 20959 | -32% | -58% | 20556 | -36% | -63% | 18% of 21081 | +4617% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6706 | 6693 | -15% | -41% | 6662 | -40% | -60% | 6534 | -43% | -65% | 23% of 6697 | +13771% |
| pass | 14401 | 14377 | -20% | -44% | 14297 | -28% | -56% | 14022 | -33% | -62% | 16% of 14384 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16435 | 16409 | -20% | -51% | 16317 | -34% | -60% | 15984 | -38% | -65% | 17% of 16417 | +99% |
| yes | 4672 | 4661 | -11% | -2% | 4642 | -24% | -12% | 4572 | -27% | -22% | 25% of 4664 | +20503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15633 | 15605 | -18% | -48% | 15523 | -32% | -58% | 15217 | -36% | -63% | 17% of 15616 | +99% |
| yes | 5448 | 5439 | -19% | -12% | 5410 | -32% | -43% | 5313 | -35% | -59% | 23% of 5439 | +17607% |
