# Coin tracker

Updated 2026-12-14 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10407 (each once, at first sight)
- Scam filter: 7580 pass, 2827 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3313 | 3313 | -14% | -2% | 3294 | -24% | -9% | 3224 | -28% | -17% | 17% of 3313 | +27713% |
| soltracker | 6071 | 6036 | -18% | -51% | 5917 | -32% | -60% | 5583 | -36% | -64% | 16% of 6039 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10407 | 10368 | -16% | -31% | 10231 | -29% | -54% | 9831 | -33% | -59% | 18% of 10375 | +8989% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2827 | 2813 | -9% | -12% | 2765 | -36% | -56% | 2621 | -37% | -61% | 23% of 2814 | +33037% |
| pass | 7580 | 7555 | -18% | -35% | 7466 | -26% | -53% | 7210 | -31% | -58% | 16% of 7561 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7204 | 7168 | -19% | -50% | 7048 | -33% | -61% | 6708 | -37% | -65% | 17% of 7172 | +101% |
| yes | 3203 | 3200 | -8% | -1% | 3183 | -19% | -4% | 3123 | -24% | -10% | 21% of 3203 | +28673% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7068 | 7029 | -16% | -46% | 6911 | -31% | -58% | 6581 | -35% | -62% | 19% of 7036 | +100% |
| yes | 3313 | 3313 | -14% | -2% | 3294 | -24% | -9% | 3224 | -28% | -17% | 17% of 3313 | +27713% |
