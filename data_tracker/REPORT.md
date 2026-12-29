# Coin tracker

Updated 2026-12-29 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19732 (each once, at first sight)
- Scam filter: 13500 pass, 6232 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5128 | 5124 | -18% | -10% | 5104 | -31% | -37% | 4992 | -34% | -53% | 22% of 5124 | +18656% |
| soltracker | 13687 | 13658 | -19% | -51% | 13595 | -33% | -60% | 13180 | -36% | -64% | 16% of 13665 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19732 | 19695 | -18% | -43% | 19612 | -32% | -58% | 19095 | -35% | -63% | 18% of 19706 | +4929% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6232 | 6218 | -14% | -40% | 6189 | -40% | -61% | 5997 | -42% | -65% | 23% of 6222 | +14817% |
| pass | 13500 | 13477 | -20% | -44% | 13423 | -28% | -56% | 13098 | -32% | -62% | 16% of 13484 | +368% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15289 | 15257 | -20% | -51% | 15189 | -34% | -61% | 14747 | -38% | -65% | 17% of 15265 | +100% |
| yes | 4443 | 4438 | -11% | -2% | 4423 | -24% | -11% | 4348 | -27% | -20% | 24% of 4441 | +21514% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14578 | 14545 | -18% | -49% | 14482 | -32% | -59% | 14077 | -36% | -63% | 17% of 14556 | +100% |
| yes | 5128 | 5124 | -18% | -10% | 5104 | -31% | -37% | 4992 | -34% | -53% | 22% of 5124 | +18656% |
