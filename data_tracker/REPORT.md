# Coin tracker

Updated 2026-12-15 21:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11483 (each once, at first sight)
- Scam filter: 8249 pass, 3234 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3523 | 3511 | -15% | -2% | 3483 | -25% | -11% | 3405 | -29% | -19% | 18% of 3511 | +26213% |
| soltracker | 6943 | 6917 | -18% | -51% | 6798 | -32% | -61% | 6458 | -37% | -65% | 16% of 6921 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11483 | 11442 | -16% | -34% | 11296 | -29% | -55% | 10879 | -34% | -60% | 18% of 11450 | +8149% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3234 | 3220 | -10% | -19% | 3162 | -38% | -58% | 3013 | -40% | -63% | 23% of 3221 | +28900% |
| pass | 8249 | 8222 | -18% | -37% | 8134 | -26% | -54% | 7866 | -31% | -59% | 16% of 8229 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8130 | 8100 | -19% | -51% | 7971 | -33% | -61% | 7612 | -38% | -65% | 17% of 8105 | +99% |
| yes | 3353 | 3342 | -8% | -1% | 3325 | -20% | -5% | 3267 | -24% | -11% | 21% of 3345 | +27452% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7934 | 7905 | -16% | -47% | 7787 | -31% | -58% | 7448 | -36% | -63% | 18% of 7913 | +99% |
| yes | 3523 | 3511 | -15% | -2% | 3483 | -25% | -11% | 3405 | -29% | -19% | 18% of 3511 | +26213% |
