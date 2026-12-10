# Coin tracker

Updated 2026-12-10 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8378 (each once, at first sight)
- Scam filter: 6158 pass, 2220 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2856 | 2846 | -13% | -1% | 2826 | -20% | -6% | 2724 | -24% | -11% | 15% of 2846 | +32290% |
| soltracker | 4471 | 4444 | -17% | -49% | 4348 | -29% | -59% | 3999 | -31% | -64% | 15% of 4447 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8378 | 8337 | -15% | -22% | 8223 | -25% | -49% | 7779 | -29% | -55% | 18% of 8344 | +11159% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2220 | 2210 | -6% | -4% | 2186 | -33% | -40% | 2078 | -33% | -54% | 22% of 2211 | +41752% |
| pass | 6158 | 6127 | -18% | -29% | 6037 | -23% | -50% | 5701 | -27% | -55% | 16% of 6133 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5498 | 5467 | -18% | -48% | 5364 | -30% | -59% | 4983 | -33% | -64% | 17% of 5471 | +100% |
| yes | 2880 | 2870 | -8% | -1% | 2859 | -17% | -3% | 2796 | -22% | -8% | 19% of 2873 | +31914% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5496 | 5465 | -15% | -41% | 5371 | -28% | -56% | 5029 | -32% | -61% | 19% of 5472 | +98% |
| yes | 2856 | 2846 | -13% | -1% | 2826 | -20% | -6% | 2724 | -24% | -11% | 15% of 2846 | +32290% |
