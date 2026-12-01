# Coin tracker

Updated 2026-12-01 08:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1802 (each once, at first sight)
- Scam filter: 1208 pass, 594 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 170 | 162 | -26% | -34% | 138 | -47% | -61% | 43 | -44% | -63% | 29% of 164 | +56% |
| jup_trend | 1068 | 1063 | -4% | -0% | 988 | -8% | -1% | 490 | -5% | +0% | 4% of 1063 | +92249% |
| soltracker | 601 | 588 | -20% | -45% | 530 | -33% | -59% | 141 | -20% | -61% | 12% of 588 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1802 | 1776 | -11% | -1% | 1621 | -19% | -5% | 666 | -10% | -3% | 9% of 1778 | +56252% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 594 | 588 | -3% | -0% | 539 | -13% | -1% | 236 | -3% | -0% | 11% of 588 | +169109% |
| pass | 1208 | 1188 | -15% | -3% | 1082 | -21% | -9% | 430 | -14% | -7% | 8% of 1190 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 733 | 716 | -24% | -48% | 630 | -36% | -60% | 167 | -26% | -62% | 14% of 717 | +68% |
| yes | 1069 | 1060 | -2% | -0% | 991 | -7% | -1% | 499 | -5% | +0% | 5% of 1061 | +91969% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 734 | 713 | -21% | -44% | 633 | -35% | -58% | 176 | -25% | -61% | 16% of 715 | +67% |
| yes | 1068 | 1063 | -4% | -0% | 988 | -8% | -1% | 490 | -5% | +0% | 4% of 1063 | +92249% |
