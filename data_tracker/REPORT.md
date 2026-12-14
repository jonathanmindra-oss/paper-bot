# Coin tracker

Updated 2026-12-14 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10539 (each once, at first sight)
- Scam filter: 7647 pass, 2892 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3332 | 3329 | -14% | -2% | 3314 | -24% | -9% | 3249 | -28% | -18% | 17% of 3329 | +27546% |
| soltracker | 6185 | 6162 | -18% | -51% | 6097 | -32% | -61% | 5699 | -36% | -65% | 16% of 6165 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10539 | 10509 | -16% | -31% | 10430 | -29% | -54% | 9971 | -33% | -59% | 18% of 10516 | +8819% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2892 | 2878 | -9% | -12% | 2839 | -37% | -56% | 2673 | -38% | -62% | 23% of 2879 | +32179% |
| pass | 7647 | 7631 | -18% | -35% | 7591 | -26% | -53% | 7298 | -31% | -59% | 16% of 7637 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7322 | 7298 | -19% | -50% | 7229 | -33% | -61% | 6828 | -37% | -65% | 17% of 7302 | +100% |
| yes | 3217 | 3211 | -8% | -1% | 3201 | -19% | -4% | 3143 | -24% | -10% | 21% of 3214 | +28513% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7181 | 7154 | -16% | -46% | 7090 | -31% | -58% | 6696 | -36% | -63% | 19% of 7161 | +100% |
| yes | 3332 | 3329 | -14% | -2% | 3314 | -24% | -9% | 3249 | -28% | -18% | 17% of 3329 | +27546% |
