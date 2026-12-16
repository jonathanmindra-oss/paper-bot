# Coin tracker

Updated 2026-12-16 11:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11826 (each once, at first sight)
- Scam filter: 8475 pass, 3351 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3594 | 3592 | -15% | -3% | 3580 | -25% | -12% | 3470 | -29% | -20% | 18% of 3592 | +25505% |
| soltracker | 7220 | 7201 | -18% | -51% | 7115 | -29% | -61% | 6719 | -37% | -65% | 16% of 7207 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11826 | 11801 | -16% | -35% | 11704 | -27% | -55% | 11204 | -34% | -60% | 18% of 11811 | +7872% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3351 | 3344 | -10% | -21% | 3310 | -38% | -58% | 3125 | -40% | -64% | 23% of 3347 | +27616% |
| pass | 8475 | 8457 | -19% | -38% | 8394 | -23% | -54% | 8079 | -32% | -59% | 16% of 8464 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8422 | 8402 | -19% | -51% | 8313 | -30% | -61% | 7887 | -38% | -65% | 17% of 8409 | +104% |
| yes | 3404 | 3399 | -9% | -1% | 3391 | -20% | -5% | 3317 | -25% | -11% | 21% of 3402 | +26920% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8206 | 8183 | -17% | -47% | 8098 | -28% | -58% | 7708 | -36% | -63% | 18% of 8193 | +104% |
| yes | 3594 | 3592 | -15% | -3% | 3580 | -25% | -12% | 3470 | -29% | -20% | 18% of 3592 | +25505% |
