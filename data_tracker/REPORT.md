# Coin tracker

Updated 2026-12-13 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9870 (each once, at first sight)
- Scam filter: 7232 pass, 2638 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3228 | 3223 | -15% | -2% | 3185 | -23% | -9% | 3095 | -27% | -15% | 17% of 3223 | +28659% |
| soltracker | 5614 | 5582 | -17% | -50% | 5452 | -30% | -60% | 5135 | -35% | -64% | 15% of 5585 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9870 | 9829 | -15% | -29% | 9662 | -28% | -53% | 9261 | -32% | -58% | 18% of 9836 | +9513% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2638 | 2620 | -8% | -8% | 2559 | -35% | -53% | 2435 | -36% | -60% | 23% of 2621 | +35688% |
| pass | 7232 | 7209 | -18% | -34% | 7103 | -25% | -52% | 6826 | -31% | -58% | 17% of 7215 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6741 | 6707 | -18% | -49% | 6568 | -32% | -60% | 6223 | -36% | -65% | 17% of 6711 | +102% |
| yes | 3129 | 3122 | -8% | -1% | 3094 | -19% | -4% | 3038 | -23% | -10% | 21% of 3125 | +29496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6616 | 6580 | -16% | -44% | 6451 | -30% | -58% | 6140 | -35% | -62% | 19% of 6587 | +101% |
| yes | 3228 | 3223 | -15% | -2% | 3185 | -23% | -9% | 3095 | -27% | -15% | 17% of 3223 | +28659% |
