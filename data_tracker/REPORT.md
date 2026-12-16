# Coin tracker

Updated 2026-12-16 09:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11796 (each once, at first sight)
- Scam filter: 8455 pass, 3341 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3590 | 3586 | -15% | -3% | 3574 | -25% | -12% | 3464 | -29% | -20% | 18% of 3586 | +25548% |
| soltracker | 7193 | 7167 | -18% | -51% | 7089 | -30% | -61% | 6693 | -37% | -65% | 16% of 7173 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11796 | 11762 | -16% | -35% | 11672 | -28% | -55% | 11172 | -34% | -60% | 18% of 11772 | +7893% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3341 | 3329 | -10% | -20% | 3298 | -38% | -58% | 3114 | -40% | -64% | 23% of 3332 | +27716% |
| pass | 8455 | 8433 | -19% | -38% | 8374 | -24% | -54% | 8058 | -32% | -59% | 16% of 8440 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8394 | 8366 | -19% | -51% | 8285 | -31% | -61% | 7858 | -38% | -65% | 17% of 8373 | +104% |
| yes | 3402 | 3396 | -9% | -1% | 3387 | -20% | -5% | 3314 | -25% | -11% | 21% of 3399 | +26951% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8180 | 8150 | -17% | -47% | 8072 | -29% | -58% | 7682 | -37% | -63% | 18% of 8160 | +104% |
| yes | 3590 | 3586 | -15% | -3% | 3574 | -25% | -12% | 3464 | -29% | -20% | 18% of 3586 | +25548% |
