# Coin tracker

Updated 2026-12-31 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20955 (each once, at first sight)
- Scam filter: 14294 pass, 6661 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5403 | 5399 | -18% | -12% | 5376 | -32% | -42% | 5268 | -35% | -59% | 23% of 5399 | +17717% |
| soltracker | 14650 | 14624 | -19% | -51% | 14542 | -33% | -60% | 14207 | -37% | -64% | 15% of 14631 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20955 | 20921 | -18% | -44% | 20818 | -32% | -58% | 20381 | -36% | -63% | 18% of 20932 | +4648% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6661 | 6648 | -15% | -41% | 6607 | -40% | -60% | 6477 | -43% | -65% | 23% of 6652 | +13885% |
| pass | 14294 | 14273 | -20% | -44% | 14211 | -28% | -56% | 13904 | -33% | -62% | 16% of 14280 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16315 | 16286 | -20% | -51% | 16202 | -34% | -60% | 15842 | -38% | -65% | 17% of 16294 | +99% |
| yes | 4640 | 4635 | -11% | -2% | 4616 | -25% | -12% | 4539 | -27% | -22% | 25% of 4638 | +20618% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15526 | 15496 | -18% | -48% | 15416 | -32% | -58% | 15087 | -36% | -63% | 17% of 15507 | +99% |
| yes | 5403 | 5399 | -18% | -12% | 5376 | -32% | -42% | 5268 | -35% | -59% | 23% of 5399 | +17717% |
