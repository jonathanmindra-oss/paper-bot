# Coin tracker

Updated 2026-12-16 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11786 (each once, at first sight)
- Scam filter: 8450 pass, 3336 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3589 | 3584 | -15% | -3% | 3572 | -26% | -12% | 3464 | -29% | -20% | 18% of 3584 | +25561% |
| soltracker | 7184 | 7159 | -18% | -51% | 7077 | -29% | -61% | 6683 | -37% | -65% | 16% of 7165 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11786 | 11752 | -16% | -35% | 11658 | -28% | -55% | 11162 | -34% | -60% | 18% of 11762 | +7902% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3336 | 3323 | -10% | -20% | 3291 | -38% | -58% | 3112 | -40% | -64% | 23% of 3326 | +27775% |
| pass | 8450 | 8429 | -19% | -38% | 8367 | -24% | -54% | 8050 | -32% | -59% | 16% of 8436 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8385 | 8357 | -19% | -51% | 8272 | -31% | -61% | 7848 | -38% | -65% | 17% of 8364 | +104% |
| yes | 3401 | 3395 | -9% | -1% | 3386 | -20% | -5% | 3314 | -25% | -11% | 21% of 3398 | +26959% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8171 | 8142 | -17% | -47% | 8060 | -29% | -58% | 7672 | -37% | -63% | 18% of 8152 | +104% |
| yes | 3589 | 3584 | -15% | -3% | 3572 | -26% | -12% | 3464 | -29% | -20% | 18% of 3584 | +25561% |
