# Coin tracker

Updated 2026-12-13 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10355 (each once, at first sight)
- Scam filter: 7546 pass, 2809 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3307 | 3301 | -14% | -2% | 3290 | -24% | -9% | 3209 | -28% | -17% | 17% of 3301 | +27746% |
| soltracker | 6025 | 5995 | -18% | -51% | 5880 | -32% | -60% | 5549 | -35% | -64% | 16% of 5998 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10355 | 10315 | -16% | -31% | 10190 | -29% | -54% | 9782 | -33% | -59% | 18% of 10322 | +9024% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2809 | 2792 | -9% | -11% | 2745 | -36% | -55% | 2610 | -37% | -61% | 23% of 2793 | +33277% |
| pass | 7546 | 7523 | -18% | -35% | 7445 | -26% | -53% | 7172 | -31% | -58% | 17% of 7529 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7157 | 7126 | -19% | -50% | 7011 | -33% | -61% | 6671 | -37% | -65% | 17% of 7130 | +101% |
| yes | 3198 | 3189 | -8% | -1% | 3179 | -19% | -4% | 3111 | -24% | -10% | 21% of 3192 | +28709% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7022 | 6988 | -16% | -46% | 6874 | -31% | -58% | 6547 | -35% | -62% | 19% of 6995 | +100% |
| yes | 3307 | 3301 | -14% | -2% | 3290 | -24% | -9% | 3209 | -28% | -17% | 17% of 3301 | +27746% |
