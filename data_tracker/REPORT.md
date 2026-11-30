# Coin tracker

Updated 2026-11-30 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 951 (each once, at first sight)
- Scam filter: 612 pass, 339 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 77 | 71 | -22% | -19% | 37 | -31% | -24% | 0 | - | - | 27% of 73 | +55% |
| jup_trend | 654 | 624 | -1% | -0% | 404 | -3% | -1% | 0 | - | - | 1% of 624 | +225571% |
| soltracker | 232 | 213 | -4% | -36% | 124 | -12% | -50% | 0 | - | - | 12% of 213 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 951 | 896 | -3% | -1% | 558 | -7% | -2% | 0 | - | - | 5% of 898 | +163340% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 339 | 324 | +3% | -0% | 206 | -2% | -1% | 0 | - | - | 9% of 324 | +442404% |
| pass | 612 | 572 | -7% | -1% | 352 | -10% | -3% | 0 | - | - | 3% of 574 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 282 | 257 | -11% | -38% | 146 | -18% | -52% | 0 | - | - | 12% of 258 | +88% |
| yes | 669 | 639 | +0% | -0% | 412 | -3% | -1% | 0 | - | - | 2% of 640 | +221192% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 297 | 272 | -8% | -33% | 154 | -16% | -48% | 0 | - | - | 16% of 274 | +87% |
| yes | 654 | 624 | -1% | -0% | 404 | -3% | -1% | 0 | - | - | 1% of 624 | +225571% |
