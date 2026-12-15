# Coin tracker

Updated 2026-12-15 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11323 (each once, at first sight)
- Scam filter: 8150 pass, 3173 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3488 | 3482 | -14% | -2% | 3466 | -25% | -10% | 3368 | -29% | -18% | 18% of 3482 | +26341% |
| soltracker | 6816 | 6796 | -19% | -51% | 6703 | -32% | -61% | 6316 | -36% | -65% | 16% of 6800 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11323 | 11293 | -16% | -34% | 11184 | -29% | -54% | 10701 | -33% | -60% | 18% of 11301 | +8230% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3173 | 3161 | -11% | -18% | 3117 | -38% | -58% | 2948 | -39% | -63% | 23% of 3162 | +29317% |
| pass | 8150 | 8132 | -19% | -37% | 8067 | -26% | -54% | 7753 | -31% | -59% | 16% of 8139 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7992 | 7969 | -20% | -51% | 7869 | -33% | -61% | 7461 | -37% | -65% | 17% of 7974 | +100% |
| yes | 3331 | 3324 | -8% | -1% | 3315 | -20% | -5% | 3240 | -24% | -11% | 21% of 3327 | +27535% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7809 | 7785 | -17% | -46% | 7692 | -31% | -58% | 7307 | -36% | -63% | 18% of 7793 | +99% |
| yes | 3488 | 3482 | -14% | -2% | 3466 | -25% | -10% | 3368 | -29% | -18% | 18% of 3482 | +26341% |
