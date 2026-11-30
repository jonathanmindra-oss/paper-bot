# Coin tracker

Updated 2026-11-30 19:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1288 (each once, at first sight)
- Scam filter: 843 pass, 445 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 106 | 98 | -27% | -21% | 73 | -43% | -49% | 0 | - | - | 29% of 100 | +55% |
| jup_trend | 835 | 796 | -2% | -0% | 646 | -4% | -1% | 0 | - | - | 1% of 796 | +141073% |
| soltracker | 367 | 347 | -16% | -44% | 223 | -26% | -58% | 0 | - | - | 11% of 347 | +84% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1288 | 1223 | -7% | -1% | 930 | -12% | -3% | 0 | - | - | 6% of 1225 | +98016% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 445 | 423 | +1% | -0% | 334 | -9% | -1% | 0 | - | - | 9% of 423 | +272876% |
| pass | 843 | 800 | -11% | -2% | 596 | -14% | -4% | 0 | - | - | 5% of 802 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 435 | 411 | -20% | -46% | 270 | -31% | -59% | 0 | - | - | 12% of 412 | +76% |
| yes | 853 | 812 | -1% | -0% | 660 | -5% | -1% | 0 | - | - | 3% of 813 | +138083% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 453 | 427 | -17% | -42% | 284 | -30% | -57% | 0 | - | - | 15% of 429 | +78% |
| yes | 835 | 796 | -2% | -0% | 646 | -4% | -1% | 0 | - | - | 1% of 796 | +141073% |
