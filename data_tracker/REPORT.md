# Coin tracker

Updated 2026-12-15 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11576 (each once, at first sight)
- Scam filter: 8308 pass, 3268 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3548 | 3537 | -15% | -2% | 3495 | -25% | -11% | 3423 | -29% | -19% | 18% of 3537 | +26123% |
| soltracker | 7015 | 6980 | -18% | -51% | 6858 | -32% | -61% | 6522 | -37% | -65% | 16% of 6984 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11576 | 11528 | -16% | -34% | 11368 | -29% | -55% | 10961 | -34% | -60% | 18% of 11536 | +8098% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3268 | 3248 | -10% | -19% | 3194 | -38% | -58% | 3039 | -40% | -63% | 23% of 3249 | +28612% |
| pass | 8308 | 8280 | -18% | -38% | 8174 | -26% | -54% | 7922 | -31% | -59% | 16% of 8287 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8205 | 8169 | -19% | -51% | 8036 | -33% | -61% | 7680 | -38% | -65% | 17% of 8174 | +99% |
| yes | 3371 | 3359 | -8% | -1% | 3332 | -20% | -5% | 3281 | -24% | -11% | 21% of 3362 | +27395% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8002 | 7965 | -16% | -47% | 7847 | -31% | -58% | 7512 | -36% | -63% | 18% of 7973 | +99% |
| yes | 3548 | 3537 | -15% | -2% | 3495 | -25% | -11% | 3423 | -29% | -19% | 18% of 3537 | +26123% |
