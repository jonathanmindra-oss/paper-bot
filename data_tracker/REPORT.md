# Coin tracker

Updated 2026-12-02 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2885 (each once, at first sight)
- Scam filter: 2006 pass, 879 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 369 | 357 | -16% | -28% | 321 | -42% | -55% | 223 | -50% | -66% | 32% of 361 | +61% |
| jup_trend | 1485 | 1467 | -7% | -0% | 1429 | -10% | -2% | 1173 | -10% | -1% | 7% of 1467 | +63795% |
| soltracker | 1119 | 1095 | -13% | -47% | 988 | -6% | -58% | 704 | -39% | -62% | 12% of 1095 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2885 | 2832 | -10% | -3% | 2662 | -11% | -12% | 2043 | -23% | -17% | 12% of 2836 | +34301% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 879 | 866 | -4% | -1% | 805 | -16% | -3% | 656 | -18% | -4% | 14% of 866 | +113263% |
| pass | 2006 | 1966 | -13% | -7% | 1857 | -8% | -20% | 1387 | -25% | -28% | 10% of 1970 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1387 | 1357 | -15% | -48% | 1226 | -14% | -60% | 868 | -42% | -64% | 14% of 1358 | +120% |
| yes | 1498 | 1475 | -5% | -0% | 1436 | -8% | -1% | 1175 | -8% | -1% | 9% of 1478 | +63484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1400 | 1365 | -12% | -44% | 1233 | -12% | -57% | 870 | -40% | -62% | 16% of 1369 | +119% |
| yes | 1485 | 1467 | -7% | -0% | 1429 | -10% | -2% | 1173 | -10% | -1% | 7% of 1467 | +63795% |
