# Coin tracker

Updated 2026-12-01 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1807 (each once, at first sight)
- Scam filter: 1212 pass, 595 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 171 | 163 | -26% | -34% | 138 | -47% | -61% | 43 | -44% | -63% | 29% of 165 | +56% |
| jup_trend | 1072 | 1063 | -4% | -0% | 988 | -8% | -1% | 493 | -4% | +0% | 4% of 1063 | +92249% |
| soltracker | 601 | 588 | -20% | -45% | 530 | -33% | -59% | 141 | -20% | -61% | 12% of 588 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1807 | 1777 | -11% | -1% | 1621 | -19% | -5% | 669 | -10% | -2% | 9% of 1779 | +56252% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 595 | 589 | -3% | -0% | 539 | -13% | -1% | 238 | -3% | -0% | 11% of 589 | +169109% |
| pass | 1212 | 1188 | -15% | -3% | 1082 | -21% | -9% | 431 | -14% | -7% | 8% of 1190 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 733 | 717 | -24% | -49% | 630 | -36% | -60% | 167 | -26% | -62% | 14% of 718 | +68% |
| yes | 1074 | 1060 | -2% | -0% | 991 | -7% | -1% | 502 | -5% | +0% | 5% of 1061 | +91969% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 735 | 714 | -21% | -44% | 633 | -35% | -58% | 176 | -25% | -61% | 16% of 716 | +67% |
| yes | 1072 | 1063 | -4% | -0% | 988 | -8% | -1% | 493 | -4% | +0% | 4% of 1063 | +92249% |
