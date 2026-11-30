# Coin tracker

Updated 2026-11-30 13:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 944 (each once, at first sight)
- Scam filter: 607 pass, 337 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 75 | 70 | -22% | -19% | 37 | -31% | -24% | 0 | - | - | 25% of 72 | +55% |
| jup_trend | 649 | 614 | -1% | -0% | 395 | -3% | -1% | 0 | - | - | 1% of 614 | +230709% |
| soltracker | 232 | 213 | -4% | -36% | 115 | -11% | -52% | 0 | - | - | 11% of 213 | +98% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 944 | 885 | -3% | -1% | 541 | -7% | -2% | 0 | - | - | 5% of 887 | +168472% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 337 | 322 | +3% | -0% | 201 | -2% | -1% | 0 | - | - | 8% of 322 | +453410% |
| pass | 607 | 563 | -7% | -1% | 340 | -9% | -2% | 0 | - | - | 3% of 565 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 280 | 255 | -11% | -40% | 137 | -17% | -53% | 0 | - | - | 12% of 256 | +92% |
| yes | 664 | 630 | +0% | -0% | 404 | -3% | -1% | 0 | - | - | 2% of 631 | +225571% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 295 | 271 | -8% | -33% | 146 | -15% | -48% | 0 | - | - | 15% of 273 | +90% |
| yes | 649 | 614 | -1% | -0% | 395 | -3% | -1% | 0 | - | - | 1% of 614 | +230709% |
