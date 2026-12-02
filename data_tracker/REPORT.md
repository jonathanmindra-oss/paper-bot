# Coin tracker

Updated 2026-12-02 06:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2580 (each once, at first sight)
- Scam filter: 1793 pass, 787 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 312 | 309 | -22% | -28% | 276 | -41% | -53% | 155 | -50% | -68% | 30% of 311 | +60% |
| jup_trend | 1406 | 1397 | -7% | -0% | 1332 | -9% | -2% | 1051 | -9% | -0% | 6% of 1397 | +68438% |
| soltracker | 936 | 922 | -14% | -46% | 845 | -35% | -58% | 576 | -35% | -62% | 12% of 922 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2580 | 2555 | -10% | -3% | 2387 | -20% | -10% | 1745 | -20% | -12% | 11% of 2557 | +38225% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 787 | 781 | -2% | -0% | 733 | -16% | -2% | 575 | -17% | -2% | 13% of 781 | +124376% |
| pass | 1793 | 1774 | -14% | -6% | 1654 | -23% | -19% | 1170 | -22% | -23% | 10% of 1776 | +45% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1166 | 1150 | -18% | -48% | 1053 | -37% | -60% | 697 | -40% | -64% | 15% of 1151 | +80% |
| yes | 1414 | 1405 | -5% | -0% | 1334 | -7% | -1% | 1048 | -7% | -0% | 7% of 1406 | +68334% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1174 | 1158 | -14% | -43% | 1055 | -35% | -57% | 694 | -37% | -62% | 16% of 1160 | +79% |
| yes | 1406 | 1397 | -7% | -0% | 1332 | -9% | -2% | 1051 | -9% | -0% | 6% of 1397 | +68438% |
