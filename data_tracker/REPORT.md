# Coin tracker

Updated 2026-12-31 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20954 (each once, at first sight)
- Scam filter: 14293 pass, 6661 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5402 | 5398 | -18% | -12% | 5376 | -32% | -42% | 5266 | -35% | -59% | 23% of 5398 | +17717% |
| soltracker | 14650 | 14624 | -19% | -51% | 14542 | -33% | -60% | 14200 | -37% | -64% | 15% of 14631 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20954 | 20920 | -18% | -44% | 20818 | -32% | -58% | 20372 | -36% | -63% | 18% of 20931 | +4648% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6661 | 6648 | -15% | -41% | 6607 | -40% | -60% | 6474 | -43% | -65% | 23% of 6652 | +13885% |
| pass | 14293 | 14272 | -20% | -44% | 14211 | -28% | -56% | 13898 | -33% | -62% | 16% of 14279 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16314 | 16286 | -20% | -51% | 16202 | -34% | -60% | 15834 | -38% | -65% | 17% of 16294 | +99% |
| yes | 4640 | 4634 | -11% | -2% | 4616 | -25% | -12% | 4538 | -27% | -22% | 25% of 4637 | +20618% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15526 | 15496 | -18% | -48% | 15416 | -32% | -58% | 15080 | -36% | -63% | 17% of 15507 | +99% |
| yes | 5402 | 5398 | -18% | -12% | 5376 | -32% | -42% | 5266 | -35% | -59% | 23% of 5398 | +17717% |
