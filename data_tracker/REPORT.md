# Coin tracker

Updated 2026-12-31 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20929 (each once, at first sight)
- Scam filter: 14277 pass, 6652 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5396 | 5394 | -18% | -12% | 5372 | -32% | -42% | 5260 | -35% | -59% | 23% of 5394 | +17730% |
| soltracker | 14631 | 14610 | -19% | -51% | 14510 | -34% | -60% | 14186 | -37% | -64% | 15% of 14617 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20929 | 20902 | -18% | -44% | 20783 | -32% | -58% | 20352 | -36% | -63% | 18% of 20913 | +4655% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6652 | 6641 | -15% | -41% | 6593 | -40% | -60% | 6466 | -43% | -65% | 23% of 6645 | +13914% |
| pass | 14277 | 14261 | -20% | -44% | 14190 | -29% | -56% | 13886 | -33% | -62% | 16% of 14268 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16293 | 16271 | -20% | -51% | 16169 | -35% | -60% | 15819 | -38% | -65% | 17% of 16279 | +98% |
| yes | 4636 | 4631 | -11% | -2% | 4614 | -25% | -12% | 4533 | -27% | -22% | 25% of 4634 | +20627% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15507 | 15482 | -18% | -48% | 15385 | -33% | -58% | 15066 | -36% | -63% | 17% of 15493 | +98% |
| yes | 5396 | 5394 | -18% | -12% | 5372 | -32% | -42% | 5260 | -35% | -59% | 23% of 5394 | +17730% |
