# Coin tracker

Updated 2026-12-15 07:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11144 (each once, at first sight)
- Scam filter: 8040 pass, 3104 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3459 | 3454 | -14% | -2% | 3432 | -25% | -10% | 3331 | -28% | -18% | 18% of 3454 | +26602% |
| soltracker | 6666 | 6644 | -19% | -51% | 6555 | -31% | -60% | 6173 | -36% | -65% | 16% of 6648 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11144 | 11113 | -16% | -33% | 11003 | -29% | -54% | 10522 | -33% | -60% | 18% of 11121 | +8365% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3104 | 3095 | -11% | -17% | 3053 | -37% | -57% | 2885 | -39% | -63% | 23% of 3096 | +29929% |
| pass | 8040 | 8018 | -19% | -37% | 7950 | -25% | -54% | 7637 | -31% | -59% | 16% of 8025 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7831 | 7806 | -20% | -51% | 7715 | -32% | -61% | 7309 | -37% | -65% | 17% of 7811 | +101% |
| yes | 3313 | 3307 | -8% | -1% | 3288 | -20% | -5% | 3213 | -24% | -11% | 21% of 3310 | +27761% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7659 | 7633 | -17% | -46% | 7545 | -30% | -58% | 7165 | -35% | -63% | 19% of 7641 | +100% |
| yes | 3459 | 3454 | -14% | -2% | 3432 | -25% | -10% | 3331 | -28% | -18% | 18% of 3454 | +26602% |
