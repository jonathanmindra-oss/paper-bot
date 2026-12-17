# Coin tracker

Updated 2026-12-17 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12731 (each once, at first sight)
- Scam filter: 9064 pass, 3667 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3772 | 3758 | -16% | -3% | 3728 | -26% | -13% | 3652 | -30% | -23% | 19% of 3758 | +24495% |
| soltracker | 7954 | 7937 | -18% | -51% | 7812 | -30% | -61% | 7464 | -36% | -65% | 16% of 7944 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12731 | 12696 | -17% | -37% | 12542 | -28% | -55% | 12123 | -34% | -61% | 18% of 12707 | +7352% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3667 | 3660 | -11% | -27% | 3616 | -38% | -60% | 3462 | -41% | -64% | 23% of 3664 | +25282% |
| pass | 9064 | 9036 | -19% | -39% | 8926 | -24% | -54% | 8661 | -31% | -60% | 16% of 9043 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9200 | 9179 | -20% | -51% | 9044 | -31% | -61% | 8680 | -37% | -65% | 17% of 9187 | +104% |
| yes | 3531 | 3517 | -10% | -1% | 3498 | -21% | -6% | 3443 | -25% | -12% | 22% of 3520 | +26098% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8933 | 8912 | -17% | -48% | 8788 | -29% | -59% | 8445 | -35% | -63% | 18% of 8923 | +104% |
| yes | 3772 | 3758 | -16% | -3% | 3728 | -26% | -13% | 3652 | -30% | -23% | 19% of 3758 | +24495% |
