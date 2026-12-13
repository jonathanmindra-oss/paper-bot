# Coin tracker

Updated 2026-12-13 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10264 (each once, at first sight)
- Scam filter: 7489 pass, 2775 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3295 | 3294 | -15% | -2% | 3273 | -24% | -9% | 3188 | -28% | -17% | 17% of 3294 | +27890% |
| soltracker | 5946 | 5916 | -17% | -51% | 5800 | -32% | -60% | 5463 | -35% | -65% | 16% of 5919 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10264 | 10230 | -15% | -30% | 10095 | -28% | -53% | 9676 | -32% | -59% | 18% of 10237 | +9108% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2775 | 2765 | -9% | -11% | 2714 | -36% | -55% | 2566 | -37% | -61% | 23% of 2766 | +33656% |
| pass | 7489 | 7465 | -18% | -35% | 7381 | -26% | -53% | 7110 | -31% | -58% | 17% of 7471 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7078 | 7047 | -19% | -50% | 6929 | -33% | -61% | 6579 | -36% | -65% | 17% of 7051 | +101% |
| yes | 3186 | 3183 | -8% | -1% | 3166 | -19% | -4% | 3097 | -24% | -10% | 21% of 3186 | +28827% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6943 | 6910 | -16% | -45% | 6796 | -31% | -58% | 6462 | -35% | -62% | 19% of 6917 | +100% |
| yes | 3295 | 3294 | -15% | -2% | 3273 | -24% | -9% | 3188 | -28% | -17% | 17% of 3294 | +27890% |
