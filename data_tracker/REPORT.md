# Coin tracker

Updated 2026-12-17 08:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12395 (each once, at first sight)
- Scam filter: 8831 pass, 3564 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3701 | 3697 | -15% | -3% | 3682 | -26% | -13% | 3586 | -30% | -21% | 19% of 3697 | +24801% |
| soltracker | 7686 | 7661 | -18% | -51% | 7559 | -30% | -61% | 7169 | -35% | -65% | 16% of 7667 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12395 | 12363 | -16% | -36% | 12247 | -28% | -55% | 11764 | -33% | -61% | 18% of 12373 | +7527% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3564 | 3552 | -11% | -25% | 3505 | -38% | -60% | 3329 | -40% | -64% | 23% of 3555 | +26086% |
| pass | 8831 | 8811 | -19% | -39% | 8742 | -24% | -54% | 8435 | -30% | -59% | 16% of 8818 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8914 | 8888 | -19% | -51% | 8784 | -31% | -61% | 8368 | -36% | -65% | 17% of 8895 | +103% |
| yes | 3481 | 3475 | -9% | -1% | 3463 | -21% | -5% | 3396 | -25% | -12% | 22% of 3478 | +26362% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8668 | 8640 | -17% | -47% | 8539 | -29% | -59% | 8152 | -34% | -63% | 18% of 8650 | +103% |
| yes | 3701 | 3697 | -15% | -3% | 3682 | -26% | -13% | 3586 | -30% | -21% | 19% of 3697 | +24801% |
