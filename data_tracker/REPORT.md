# Coin tracker

Updated 2026-12-16 07:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11761 (each once, at first sight)
- Scam filter: 8435 pass, 3326 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3583 | 3581 | -15% | -3% | 3564 | -25% | -12% | 3459 | -29% | -20% | 18% of 3581 | +25619% |
| soltracker | 7165 | 7139 | -18% | -51% | 7061 | -29% | -61% | 6664 | -37% | -65% | 16% of 7145 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11761 | 11729 | -16% | -35% | 11634 | -28% | -55% | 11138 | -34% | -60% | 18% of 11739 | +7919% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3326 | 3317 | -10% | -20% | 3284 | -38% | -58% | 3103 | -40% | -64% | 23% of 3320 | +27833% |
| pass | 8435 | 8412 | -19% | -38% | 8350 | -24% | -54% | 8035 | -32% | -59% | 16% of 8419 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8364 | 8337 | -19% | -51% | 8253 | -31% | -61% | 7828 | -38% | -65% | 17% of 8344 | +104% |
| yes | 3397 | 3392 | -9% | -1% | 3381 | -20% | -5% | 3310 | -25% | -11% | 21% of 3395 | +26999% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8152 | 8122 | -17% | -47% | 8044 | -29% | -58% | 7653 | -36% | -63% | 19% of 8132 | +104% |
| yes | 3583 | 3581 | -15% | -3% | 3564 | -25% | -12% | 3459 | -29% | -20% | 18% of 3581 | +25619% |
