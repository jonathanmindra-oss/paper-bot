# Coin tracker

Updated 2026-12-31 11:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20922 (each once, at first sight)
- Scam filter: 14274 pass, 6648 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5395 | 5392 | -18% | -12% | 5370 | -32% | -42% | 5259 | -35% | -59% | 23% of 5392 | +17737% |
| soltracker | 14625 | 14601 | -19% | -51% | 14510 | -34% | -60% | 14186 | -37% | -64% | 16% of 14608 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20922 | 20891 | -18% | -44% | 20781 | -32% | -58% | 20351 | -36% | -63% | 18% of 20902 | +4656% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6648 | 6635 | -15% | -41% | 6593 | -40% | -60% | 6466 | -43% | -65% | 23% of 6639 | +13914% |
| pass | 14274 | 14256 | -20% | -44% | 14188 | -29% | -56% | 13885 | -33% | -62% | 16% of 14263 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16287 | 16262 | -20% | -51% | 16167 | -35% | -60% | 15818 | -38% | -65% | 17% of 16270 | +98% |
| yes | 4635 | 4629 | -11% | -2% | 4614 | -25% | -12% | 4533 | -27% | -22% | 25% of 4632 | +20627% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15501 | 15473 | -18% | -48% | 15385 | -33% | -58% | 15066 | -36% | -63% | 17% of 15484 | +98% |
| yes | 5395 | 5392 | -18% | -12% | 5370 | -32% | -42% | 5259 | -35% | -59% | 23% of 5392 | +17737% |
