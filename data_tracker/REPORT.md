# Coin tracker

Updated 2026-12-17 01:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12237 (each once, at first sight)
- Scam filter: 8734 pass, 3503 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3676 | 3666 | -15% | -3% | 3632 | -26% | -12% | 3558 | -30% | -21% | 18% of 3666 | +25141% |
| soltracker | 7551 | 7515 | -18% | -51% | 7400 | -30% | -61% | 7047 | -35% | -65% | 16% of 7521 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12237 | 12187 | -16% | -36% | 12039 | -28% | -55% | 11614 | -33% | -60% | 18% of 12197 | +7655% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3503 | 3488 | -10% | -23% | 3436 | -39% | -59% | 3277 | -41% | -64% | 23% of 3491 | +26606% |
| pass | 8734 | 8699 | -19% | -39% | 8603 | -24% | -54% | 8337 | -30% | -59% | 16% of 8706 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8776 | 8738 | -19% | -51% | 8610 | -31% | -61% | 8238 | -36% | -65% | 17% of 8745 | +103% |
| yes | 3461 | 3449 | -9% | -1% | 3429 | -20% | -5% | 3376 | -25% | -12% | 22% of 3452 | +26622% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8535 | 8495 | -17% | -47% | 8381 | -29% | -59% | 8030 | -35% | -63% | 18% of 8505 | +103% |
| yes | 3676 | 3666 | -15% | -3% | 3632 | -26% | -12% | 3558 | -30% | -21% | 18% of 3666 | +25141% |
