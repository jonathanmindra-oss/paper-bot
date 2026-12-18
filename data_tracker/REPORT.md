# Coin tracker

Updated 2026-12-18 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13053 (each once, at first sight)
- Scam filter: 9286 pass, 3767 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3832 | 3828 | -16% | -3% | 3809 | -27% | -14% | 3703 | -31% | -24% | 19% of 3828 | +23976% |
| soltracker | 8220 | 8181 | -19% | -51% | 8093 | -30% | -61% | 7691 | -36% | -65% | 16% of 8188 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13053 | 13006 | -17% | -38% | 12901 | -29% | -56% | 12397 | -34% | -61% | 18% of 13017 | +7149% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3767 | 3752 | -12% | -28% | 3714 | -39% | -60% | 3563 | -41% | -65% | 23% of 3756 | +24617% |
| pass | 9286 | 9254 | -19% | -40% | 9187 | -25% | -55% | 8834 | -31% | -60% | 16% of 9261 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9477 | 9435 | -20% | -51% | 9342 | -32% | -61% | 8918 | -37% | -65% | 17% of 9443 | +103% |
| yes | 3576 | 3571 | -10% | -1% | 3559 | -22% | -6% | 3479 | -26% | -12% | 22% of 3574 | +25652% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9195 | 9152 | -18% | -48% | 9066 | -30% | -59% | 8668 | -35% | -63% | 18% of 9163 | +102% |
| yes | 3832 | 3828 | -16% | -3% | 3809 | -27% | -14% | 3703 | -31% | -24% | 19% of 3828 | +23976% |
