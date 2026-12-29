# Coin tracker

Updated 2026-12-29 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19788 (each once, at first sight)
- Scam filter: 13533 pass, 6255 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5141 | 5134 | -18% | -10% | 5113 | -31% | -37% | 5001 | -34% | -53% | 22% of 5134 | +18624% |
| soltracker | 13730 | 13700 | -19% | -51% | 13623 | -33% | -60% | 13219 | -36% | -64% | 16% of 13707 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19788 | 19747 | -18% | -44% | 19649 | -32% | -58% | 19142 | -35% | -63% | 18% of 19758 | +4919% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6255 | 6239 | -14% | -40% | 6201 | -40% | -61% | 6009 | -43% | -65% | 23% of 6243 | +14789% |
| pass | 13533 | 13508 | -20% | -44% | 13448 | -28% | -56% | 13133 | -32% | -61% | 16% of 13515 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15338 | 15304 | -20% | -51% | 15219 | -34% | -61% | 14788 | -38% | -65% | 17% of 15312 | +100% |
| yes | 4450 | 4443 | -11% | -2% | 4430 | -24% | -11% | 4354 | -27% | -20% | 24% of 4446 | +21480% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14621 | 14587 | -18% | -49% | 14510 | -32% | -59% | 14115 | -36% | -63% | 17% of 14598 | +100% |
| yes | 5141 | 5134 | -18% | -10% | 5113 | -31% | -37% | 5001 | -34% | -53% | 22% of 5134 | +18624% |
