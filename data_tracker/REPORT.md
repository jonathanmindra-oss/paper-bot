# Coin tracker

Updated 2026-12-15 06:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11114 (each once, at first sight)
- Scam filter: 8020 pass, 3094 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3454 | 3447 | -14% | -2% | 3426 | -25% | -10% | 3326 | -28% | -18% | 18% of 3447 | +26648% |
| soltracker | 6641 | 6633 | -19% | -51% | 6533 | -31% | -61% | 6154 | -36% | -65% | 16% of 6637 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11114 | 11095 | -16% | -33% | 10975 | -29% | -54% | 10499 | -33% | -60% | 18% of 11103 | +8385% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3094 | 3087 | -11% | -17% | 3046 | -37% | -57% | 2872 | -39% | -63% | 23% of 3088 | +29998% |
| pass | 8020 | 8008 | -19% | -37% | 7929 | -25% | -54% | 7627 | -31% | -59% | 16% of 8015 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7804 | 7794 | -20% | -51% | 7691 | -32% | -61% | 7288 | -37% | -65% | 17% of 7799 | +101% |
| yes | 3310 | 3301 | -8% | -1% | 3284 | -20% | -5% | 3211 | -24% | -11% | 21% of 3304 | +27794% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7634 | 7622 | -17% | -46% | 7523 | -30% | -58% | 7147 | -35% | -63% | 19% of 7630 | +100% |
| yes | 3454 | 3447 | -14% | -2% | 3426 | -25% | -10% | 3326 | -28% | -18% | 18% of 3447 | +26648% |
