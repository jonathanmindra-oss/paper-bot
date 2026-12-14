# Coin tracker

Updated 2026-12-14 02:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10436 (each once, at first sight)
- Scam filter: 7596 pass, 2840 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3314 | 3313 | -14% | -2% | 3295 | -24% | -9% | 3232 | -28% | -17% | 17% of 3313 | +27704% |
| soltracker | 6099 | 6068 | -18% | -51% | 5944 | -32% | -60% | 5612 | -36% | -65% | 16% of 6071 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10436 | 10400 | -16% | -31% | 10258 | -29% | -54% | 9868 | -33% | -59% | 18% of 10407 | +8965% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2840 | 2826 | -9% | -12% | 2774 | -36% | -56% | 2638 | -37% | -61% | 23% of 2827 | +32931% |
| pass | 7596 | 7574 | -18% | -36% | 7484 | -26% | -53% | 7230 | -31% | -59% | 16% of 7580 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7232 | 7200 | -19% | -50% | 7075 | -33% | -61% | 6738 | -37% | -65% | 17% of 7204 | +101% |
| yes | 3204 | 3200 | -8% | -1% | 3183 | -19% | -4% | 3130 | -24% | -10% | 21% of 3203 | +28673% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7096 | 7061 | -16% | -46% | 6937 | -31% | -58% | 6610 | -35% | -63% | 19% of 7068 | +100% |
| yes | 3314 | 3313 | -14% | -2% | 3295 | -24% | -9% | 3232 | -28% | -17% | 17% of 3313 | +27704% |
