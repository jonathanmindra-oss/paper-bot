# Coin tracker

Updated 2026-12-16 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11598 (each once, at first sight)
- Scam filter: 8326 pass, 3272 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3555 | 3543 | -15% | -2% | 3501 | -25% | -11% | 3424 | -29% | -19% | 18% of 3543 | +26079% |
| soltracker | 7030 | 6996 | -18% | -51% | 6870 | -32% | -61% | 6534 | -37% | -65% | 16% of 7000 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11598 | 11549 | -16% | -34% | 11386 | -29% | -55% | 10974 | -34% | -60% | 18% of 11557 | +8086% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3272 | 3258 | -10% | -19% | 3203 | -38% | -58% | 3046 | -40% | -63% | 23% of 3259 | +28534% |
| pass | 8326 | 8291 | -18% | -38% | 8183 | -26% | -54% | 7928 | -31% | -59% | 16% of 8298 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8222 | 8185 | -19% | -51% | 8048 | -33% | -61% | 7691 | -38% | -65% | 17% of 8190 | +100% |
| yes | 3376 | 3364 | -8% | -1% | 3338 | -20% | -5% | 3283 | -24% | -11% | 21% of 3367 | +27346% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8017 | 7980 | -16% | -47% | 7859 | -31% | -58% | 7524 | -36% | -63% | 18% of 7988 | +100% |
| yes | 3555 | 3543 | -15% | -2% | 3501 | -25% | -11% | 3424 | -29% | -19% | 18% of 3543 | +26079% |
