# Coin tracker

Updated 2026-12-31 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20741 (each once, at first sight)
- Scam filter: 14157 pass, 6584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5357 | 5354 | -18% | -12% | 5319 | -31% | -41% | 5225 | -35% | -58% | 23% of 5354 | +17907% |
| soltracker | 14479 | 14452 | -20% | -51% | 14358 | -34% | -60% | 14037 | -37% | -64% | 16% of 14459 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20741 | 20707 | -19% | -44% | 20581 | -32% | -58% | 20170 | -36% | -63% | 18% of 20718 | +4700% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6584 | 6573 | -15% | -41% | 6540 | -40% | -60% | 6398 | -43% | -65% | 23% of 6577 | +14027% |
| pass | 14157 | 14134 | -20% | -44% | 14041 | -29% | -56% | 13772 | -33% | -62% | 16% of 14141 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16134 | 16108 | -21% | -51% | 16005 | -35% | -60% | 15657 | -38% | -65% | 17% of 16116 | +98% |
| yes | 4607 | 4599 | -11% | -2% | 4576 | -24% | -12% | 4513 | -28% | -21% | 25% of 4602 | +20798% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15358 | 15327 | -19% | -48% | 15236 | -33% | -58% | 14919 | -36% | -63% | 17% of 15338 | +98% |
| yes | 5357 | 5354 | -18% | -12% | 5319 | -31% | -41% | 5225 | -35% | -58% | 23% of 5354 | +17907% |
