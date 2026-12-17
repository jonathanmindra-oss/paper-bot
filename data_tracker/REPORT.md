# Coin tracker

Updated 2026-12-17 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12373 (each once, at first sight)
- Scam filter: 8818 pass, 3555 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3697 | 3695 | -15% | -3% | 3678 | -26% | -13% | 3583 | -30% | -21% | 19% of 3695 | +24828% |
| soltracker | 7667 | 7642 | -18% | -51% | 7550 | -30% | -61% | 7152 | -35% | -65% | 16% of 7648 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12373 | 12342 | -16% | -36% | 12234 | -28% | -55% | 11744 | -33% | -60% | 18% of 12352 | +7535% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3555 | 3547 | -11% | -25% | 3501 | -38% | -60% | 3319 | -40% | -64% | 23% of 3550 | +26115% |
| pass | 8818 | 8795 | -19% | -39% | 8733 | -24% | -54% | 8425 | -30% | -59% | 16% of 8802 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8895 | 8868 | -19% | -51% | 8774 | -31% | -61% | 8350 | -36% | -65% | 17% of 8875 | +103% |
| yes | 3478 | 3474 | -9% | -1% | 3460 | -21% | -5% | 3394 | -25% | -12% | 22% of 3477 | +26384% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8650 | 8621 | -17% | -47% | 8530 | -29% | -59% | 8135 | -34% | -63% | 18% of 8631 | +103% |
| yes | 3697 | 3695 | -15% | -3% | 3678 | -26% | -13% | 3583 | -30% | -21% | 19% of 3695 | +24828% |
