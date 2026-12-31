# Coin tracker

Updated 2026-12-31 08:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20848 (each once, at first sight)
- Scam filter: 14231 pass, 6617 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5382 | 5376 | -18% | -12% | 5355 | -32% | -42% | 5249 | -35% | -58% | 23% of 5376 | +17787% |
| soltracker | 14562 | 14540 | -19% | -51% | 14467 | -34% | -60% | 14126 | -37% | -64% | 16% of 14547 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20848 | 20816 | -18% | -44% | 20723 | -32% | -58% | 20282 | -36% | -63% | 18% of 20827 | +4668% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6617 | 6607 | -15% | -40% | 6577 | -40% | -60% | 6443 | -43% | -65% | 23% of 6611 | +13948% |
| pass | 14231 | 14209 | -20% | -44% | 14146 | -29% | -56% | 13839 | -32% | -62% | 16% of 14216 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16225 | 16200 | -20% | -51% | 16122 | -35% | -60% | 15754 | -38% | -65% | 17% of 16208 | +98% |
| yes | 4623 | 4616 | -11% | -2% | 4601 | -24% | -12% | 4528 | -27% | -22% | 25% of 4619 | +20685% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15440 | 15414 | -18% | -48% | 15342 | -33% | -58% | 15007 | -36% | -63% | 17% of 15425 | +98% |
| yes | 5382 | 5376 | -18% | -12% | 5355 | -32% | -42% | 5249 | -35% | -58% | 23% of 5376 | +17787% |
