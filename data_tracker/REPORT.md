# Coin tracker

Updated 2026-12-02 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2868 (each once, at first sight)
- Scam filter: 1992 pass, 876 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 368 | 353 | -16% | -28% | 321 | -42% | -55% | 222 | -50% | -67% | 31% of 357 | +61% |
| jup_trend | 1482 | 1466 | -7% | -0% | 1429 | -10% | -2% | 1172 | -10% | -1% | 7% of 1466 | +63795% |
| soltracker | 1105 | 1079 | -14% | -47% | 988 | -6% | -58% | 704 | -39% | -62% | 12% of 1079 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2868 | 2813 | -10% | -3% | 2662 | -11% | -12% | 2041 | -23% | -17% | 11% of 2817 | +34301% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 876 | 858 | -4% | -1% | 805 | -16% | -3% | 655 | -18% | -4% | 14% of 858 | +113263% |
| pass | 1992 | 1955 | -12% | -7% | 1857 | -8% | -20% | 1386 | -25% | -28% | 10% of 1959 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1373 | 1339 | -15% | -48% | 1226 | -14% | -60% | 866 | -42% | -64% | 14% of 1340 | +120% |
| yes | 1495 | 1474 | -5% | -0% | 1436 | -8% | -1% | 1175 | -8% | -1% | 9% of 1477 | +63484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1386 | 1347 | -13% | -43% | 1233 | -12% | -57% | 869 | -40% | -62% | 16% of 1351 | +119% |
| yes | 1482 | 1466 | -7% | -0% | 1429 | -10% | -2% | 1172 | -10% | -1% | 7% of 1466 | +63795% |
