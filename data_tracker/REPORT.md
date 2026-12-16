# Coin tracker

Updated 2026-12-16 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11804 (each once, at first sight)
- Scam filter: 8459 pass, 3345 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3591 | 3589 | -15% | -3% | 3575 | -25% | -12% | 3465 | -29% | -20% | 18% of 3589 | +25541% |
| soltracker | 7200 | 7178 | -18% | -51% | 7098 | -29% | -61% | 6703 | -37% | -65% | 16% of 7184 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11804 | 11776 | -16% | -35% | 11682 | -28% | -55% | 11183 | -34% | -60% | 18% of 11786 | +7887% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3345 | 3333 | -10% | -20% | 3301 | -38% | -59% | 3117 | -40% | -64% | 23% of 3336 | +27691% |
| pass | 8459 | 8443 | -19% | -38% | 8381 | -24% | -54% | 8066 | -32% | -59% | 16% of 8450 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8402 | 8378 | -19% | -51% | 8295 | -31% | -61% | 7868 | -38% | -65% | 17% of 8385 | +104% |
| yes | 3402 | 3398 | -9% | -1% | 3387 | -20% | -5% | 3315 | -25% | -11% | 21% of 3401 | +26951% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8187 | 8161 | -17% | -47% | 8081 | -29% | -58% | 7692 | -36% | -63% | 19% of 8171 | +104% |
| yes | 3591 | 3589 | -15% | -3% | 3575 | -25% | -12% | 3465 | -29% | -20% | 18% of 3589 | +25541% |
