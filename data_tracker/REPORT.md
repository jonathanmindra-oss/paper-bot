# Coin tracker

Updated 2026-11-30 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1301 (each once, at first sight)
- Scam filter: 853 pass, 448 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 107 | 100 | -26% | -20% | 75 | -42% | -39% | 0 | - | - | 28% of 102 | +53% |
| jup_trend | 847 | 808 | -2% | -0% | 655 | -4% | -1% | 0 | - | - | 1% of 808 | +139134% |
| soltracker | 367 | 347 | -16% | -44% | 232 | -27% | -58% | 0 | - | - | 11% of 347 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1301 | 1237 | -7% | -1% | 950 | -13% | -3% | 0 | - | - | 6% of 1239 | +95954% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 448 | 431 | +1% | -0% | 339 | -10% | -1% | 0 | - | - | 9% of 431 | +268855% |
| pass | 853 | 806 | -12% | -2% | 611 | -14% | -4% | 0 | - | - | 5% of 808 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 436 | 413 | -20% | -46% | 281 | -31% | -59% | 0 | - | - | 12% of 414 | +78% |
| yes | 865 | 824 | -1% | -0% | 669 | -5% | -1% | 0 | - | - | 3% of 825 | +136225% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 454 | 429 | -17% | -40% | 295 | -31% | -58% | 0 | - | - | 15% of 431 | +79% |
| yes | 847 | 808 | -2% | -0% | 655 | -4% | -1% | 0 | - | - | 1% of 808 | +139134% |
