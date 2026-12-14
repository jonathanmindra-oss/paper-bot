# Coin tracker

Updated 2026-12-14 07:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10516 (each once, at first sight)
- Scam filter: 7637 pass, 2879 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3329 | 3325 | -14% | -2% | 3313 | -24% | -9% | 3247 | -28% | -18% | 17% of 3325 | +27554% |
| soltracker | 6165 | 6129 | -18% | -51% | 6056 | -32% | -61% | 5687 | -36% | -65% | 16% of 6132 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10516 | 10473 | -16% | -31% | 10388 | -29% | -54% | 9957 | -33% | -59% | 18% of 10480 | +8854% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2879 | 2856 | -9% | -13% | 2820 | -37% | -56% | 2670 | -38% | -62% | 23% of 2857 | +32395% |
| pass | 7637 | 7617 | -18% | -36% | 7568 | -26% | -53% | 7287 | -31% | -59% | 16% of 7623 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7302 | 7262 | -19% | -50% | 7188 | -33% | -61% | 6815 | -37% | -65% | 17% of 7266 | +101% |
| yes | 3214 | 3211 | -8% | -1% | 3200 | -19% | -4% | 3142 | -24% | -10% | 21% of 3214 | +28522% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7161 | 7122 | -16% | -46% | 7049 | -31% | -58% | 6684 | -35% | -63% | 19% of 7129 | +100% |
| yes | 3329 | 3325 | -14% | -2% | 3313 | -24% | -9% | 3247 | -28% | -18% | 17% of 3325 | +27554% |
