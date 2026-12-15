# Coin tracker

Updated 2026-12-15 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11168 (each once, at first sight)
- Scam filter: 8055 pass, 3113 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3464 | 3462 | -14% | -2% | 3437 | -25% | -10% | 3336 | -28% | -18% | 18% of 3462 | +26563% |
| soltracker | 6685 | 6670 | -19% | -51% | 6595 | -31% | -61% | 6201 | -36% | -65% | 16% of 6674 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11168 | 11147 | -17% | -33% | 11048 | -29% | -54% | 10554 | -33% | -60% | 18% of 11155 | +8331% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3113 | 3105 | -11% | -17% | 3066 | -37% | -57% | 2896 | -39% | -63% | 23% of 3106 | +29803% |
| pass | 8055 | 8042 | -19% | -37% | 7982 | -25% | -54% | 7658 | -31% | -59% | 16% of 8049 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7851 | 7835 | -20% | -51% | 7755 | -32% | -61% | 7339 | -37% | -65% | 17% of 7840 | +100% |
| yes | 3317 | 3312 | -8% | -1% | 3293 | -20% | -5% | 3215 | -24% | -11% | 21% of 3315 | +27719% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7678 | 7659 | -17% | -46% | 7585 | -30% | -58% | 7192 | -35% | -63% | 19% of 7667 | +100% |
| yes | 3464 | 3462 | -14% | -2% | 3437 | -25% | -10% | 3336 | -28% | -18% | 18% of 3462 | +26563% |
