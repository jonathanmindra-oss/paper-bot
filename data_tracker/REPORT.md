# Coin tracker

Updated 2026-11-30 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 881 (each once, at first sight)
- Scam filter: 562 pass, 319 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 70 | 56 | -24% | -18% | 31 | -31% | -19% | 0 | - | - | 28% of 58 | +58% |
| jup_trend | 609 | 573 | -1% | -0% | 354 | -3% | -1% | 0 | - | - | 1% of 573 | +257429% |
| soltracker | 213 | 198 | -3% | -35% | 99 | -3% | -46% | 0 | - | - | 11% of 198 | +99% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 881 | 818 | -3% | -0% | 479 | -4% | -1% | 0 | - | - | 5% of 820 | +190274% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 319 | 296 | +4% | -0% | 178 | +1% | -1% | 0 | - | - | 8% of 296 | +511989% |
| pass | 562 | 522 | -7% | -1% | 301 | -8% | -2% | 0 | - | - | 3% of 524 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 255 | 231 | -9% | -37% | 117 | -11% | -49% | 0 | - | - | 12% of 232 | +92% |
| yes | 626 | 587 | -0% | -0% | 362 | -2% | -1% | 0 | - | - | 2% of 588 | +251742% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 272 | 245 | -8% | -32% | 125 | -9% | -36% | 0 | - | - | 15% of 247 | +91% |
| yes | 609 | 573 | -1% | -0% | 354 | -3% | -1% | 0 | - | - | 1% of 573 | +257429% |
