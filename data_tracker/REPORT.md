# Coin tracker

Updated 2026-11-30 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 952 (each once, at first sight)
- Scam filter: 613 pass, 339 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 77 | 71 | -22% | -19% | 37 | -31% | -24% | 0 | - | - | 27% of 73 | +55% |
| jup_trend | 655 | 631 | -1% | -0% | 405 | -3% | -1% | 0 | - | - | 1% of 631 | +225014% |
| soltracker | 232 | 213 | -4% | -36% | 124 | -12% | -50% | 0 | - | - | 12% of 213 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 952 | 903 | -3% | -1% | 559 | -7% | -2% | 0 | - | - | 5% of 905 | +163048% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 339 | 326 | +3% | -0% | 206 | -2% | -1% | 0 | - | - | 9% of 326 | +442404% |
| pass | 613 | 577 | -7% | -1% | 353 | -10% | -2% | 0 | - | - | 3% of 579 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 282 | 258 | -11% | -39% | 146 | -18% | -52% | 0 | - | - | 12% of 259 | +88% |
| yes | 670 | 645 | +0% | -0% | 413 | -3% | -1% | 0 | - | - | 2% of 646 | +220656% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 297 | 272 | -8% | -33% | 154 | -16% | -48% | 0 | - | - | 16% of 274 | +87% |
| yes | 655 | 631 | -1% | -0% | 405 | -3% | -1% | 0 | - | - | 1% of 631 | +225014% |
