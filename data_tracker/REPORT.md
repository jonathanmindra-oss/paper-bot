# Coin tracker

Updated 2026-12-16 12:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11847 (each once, at first sight)
- Scam filter: 8484 pass, 3363 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3598 | 3594 | -15% | -3% | 3581 | -25% | -12% | 3472 | -29% | -20% | 18% of 3594 | +25498% |
| soltracker | 7237 | 7214 | -18% | -51% | 7135 | -29% | -61% | 6741 | -37% | -65% | 16% of 7220 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11847 | 11816 | -16% | -35% | 11725 | -27% | -55% | 11228 | -34% | -60% | 18% of 11826 | +7858% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3363 | 3348 | -10% | -21% | 3316 | -38% | -58% | 3134 | -40% | -64% | 23% of 3351 | +27566% |
| pass | 8484 | 8468 | -19% | -38% | 8409 | -23% | -54% | 8094 | -32% | -59% | 16% of 8475 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8440 | 8415 | -19% | -51% | 8333 | -30% | -61% | 7910 | -38% | -65% | 17% of 8422 | +104% |
| yes | 3407 | 3401 | -9% | -1% | 3392 | -20% | -5% | 3318 | -25% | -11% | 21% of 3404 | +26912% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8223 | 8196 | -17% | -47% | 8118 | -28% | -58% | 7730 | -36% | -63% | 18% of 8206 | +104% |
| yes | 3598 | 3594 | -15% | -3% | 3581 | -25% | -12% | 3472 | -29% | -20% | 18% of 3594 | +25498% |
