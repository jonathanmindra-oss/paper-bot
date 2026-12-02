# Coin tracker

Updated 2026-12-02 07:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2591 (each once, at first sight)
- Scam filter: 1802 pass, 789 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 313 | 310 | -22% | -29% | 278 | -42% | -54% | 159 | -50% | -67% | 30% of 312 | +60% |
| jup_trend | 1411 | 1402 | -7% | -0% | 1336 | -9% | -2% | 1055 | -9% | -0% | 6% of 1402 | +68233% |
| soltracker | 941 | 928 | -13% | -46% | 857 | -35% | -59% | 576 | -35% | -62% | 12% of 928 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2591 | 2566 | -10% | -3% | 2404 | -21% | -11% | 1753 | -20% | -12% | 11% of 2568 | +37955% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 789 | 782 | -2% | -0% | 739 | -16% | -2% | 577 | -16% | -2% | 13% of 782 | +123366% |
| pass | 1802 | 1784 | -14% | -6% | 1665 | -23% | -19% | 1176 | -22% | -23% | 10% of 1786 | +45% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1171 | 1157 | -17% | -48% | 1067 | -38% | -60% | 701 | -40% | -64% | 15% of 1158 | +80% |
| yes | 1420 | 1409 | -5% | -0% | 1337 | -7% | -1% | 1052 | -7% | -0% | 7% of 1410 | +68181% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1180 | 1164 | -14% | -43% | 1068 | -35% | -58% | 698 | -38% | -62% | 16% of 1166 | +79% |
| yes | 1411 | 1402 | -7% | -0% | 1336 | -9% | -2% | 1055 | -9% | -0% | 6% of 1402 | +68233% |
