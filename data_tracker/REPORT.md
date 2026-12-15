# Coin tracker

Updated 2026-12-15 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11146 (each once, at first sight)
- Scam filter: 8042 pass, 3104 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3461 | 3457 | -14% | -2% | 3434 | -25% | -10% | 3332 | -29% | -18% | 18% of 3457 | +26586% |
| soltracker | 6666 | 6644 | -19% | -51% | 6568 | -31% | -60% | 6183 | -36% | -65% | 16% of 6648 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11146 | 11116 | -16% | -33% | 11018 | -29% | -54% | 10533 | -33% | -60% | 18% of 11124 | +8353% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3104 | 3095 | -11% | -17% | 3059 | -37% | -57% | 2891 | -39% | -63% | 23% of 3096 | +29871% |
| pass | 8042 | 8021 | -19% | -37% | 7959 | -25% | -54% | 7642 | -31% | -59% | 16% of 8028 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7832 | 7807 | -20% | -51% | 7728 | -32% | -61% | 7319 | -37% | -65% | 17% of 7812 | +100% |
| yes | 3314 | 3309 | -8% | -1% | 3290 | -20% | -5% | 3214 | -24% | -11% | 21% of 3312 | +27744% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7659 | 7633 | -17% | -46% | 7558 | -30% | -58% | 7175 | -35% | -63% | 19% of 7641 | +100% |
| yes | 3461 | 3457 | -14% | -2% | 3434 | -25% | -10% | 3332 | -29% | -18% | 18% of 3457 | +26586% |
