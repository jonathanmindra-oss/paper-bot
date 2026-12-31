# Coin tracker

Updated 2026-12-31 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20837 (each once, at first sight)
- Scam filter: 14224 pass, 6613 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5379 | 5376 | -18% | -12% | 5354 | -32% | -42% | 5249 | -35% | -58% | 23% of 5376 | +17790% |
| soltracker | 14554 | 14530 | -19% | -51% | 14454 | -34% | -60% | 14120 | -37% | -64% | 16% of 14537 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20837 | 20806 | -18% | -44% | 20709 | -32% | -58% | 20276 | -36% | -63% | 19% of 20817 | +4671% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6613 | 6603 | -15% | -41% | 6573 | -40% | -60% | 6440 | -43% | -65% | 23% of 6607 | +13957% |
| pass | 14224 | 14203 | -20% | -44% | 14136 | -29% | -56% | 13836 | -32% | -62% | 16% of 14210 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16216 | 16190 | -20% | -51% | 16110 | -35% | -60% | 15748 | -38% | -65% | 17% of 16198 | +98% |
| yes | 4621 | 4616 | -11% | -2% | 4599 | -24% | -12% | 4528 | -27% | -22% | 25% of 4619 | +20694% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15432 | 15404 | -18% | -48% | 15329 | -33% | -58% | 15001 | -36% | -63% | 17% of 15415 | +98% |
| yes | 5379 | 5376 | -18% | -12% | 5354 | -32% | -42% | 5249 | -35% | -58% | 23% of 5376 | +17790% |
