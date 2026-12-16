# Coin tracker

Updated 2026-12-16 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11610 (each once, at first sight)
- Scam filter: 8333 pass, 3277 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3556 | 3547 | -15% | -2% | 3502 | -25% | -11% | 3426 | -29% | -19% | 18% of 3547 | +26071% |
| soltracker | 7041 | 7010 | -18% | -51% | 6870 | -32% | -61% | 6534 | -37% | -65% | 16% of 7015 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11610 | 11566 | -16% | -34% | 11387 | -29% | -55% | 10976 | -34% | -60% | 18% of 11575 | +8085% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3277 | 3266 | -10% | -19% | 3203 | -38% | -58% | 3046 | -40% | -63% | 23% of 3268 | +28534% |
| pass | 8333 | 8300 | -18% | -38% | 8184 | -26% | -54% | 7930 | -31% | -59% | 16% of 8307 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8233 | 8199 | -19% | -51% | 8049 | -33% | -61% | 7692 | -38% | -65% | 17% of 8205 | +100% |
| yes | 3377 | 3367 | -8% | -1% | 3338 | -20% | -5% | 3284 | -24% | -11% | 21% of 3370 | +27346% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8028 | 7993 | -16% | -47% | 7859 | -31% | -58% | 7524 | -36% | -63% | 18% of 8002 | +100% |
| yes | 3556 | 3547 | -15% | -2% | 3502 | -25% | -11% | 3426 | -29% | -19% | 18% of 3547 | +26071% |
