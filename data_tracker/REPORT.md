# Coin tracker

Updated 2026-12-22 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15291 (each once, at first sight)
- Scam filter: 10728 pass, 4563 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4248 | 4239 | -17% | -5% | 4211 | -28% | -20% | 4123 | -31% | -33% | 20% of 4239 | +21696% |
| soltracker | 10071 | 10052 | -18% | -51% | 9953 | -31% | -60% | 9571 | -33% | -64% | 16% of 10059 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15291 | 15260 | -17% | -40% | 15137 | -29% | -56% | 14674 | -32% | -62% | 18% of 15271 | +6109% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4563 | 4554 | -12% | -32% | 4507 | -37% | -60% | 4355 | -39% | -65% | 23% of 4558 | +20308% |
| pass | 10728 | 10706 | -19% | -42% | 10630 | -26% | -55% | 10319 | -30% | -60% | 16% of 10713 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11446 | 11425 | -19% | -51% | 11320 | -32% | -61% | 10912 | -35% | -65% | 17% of 11433 | +104% |
| yes | 3845 | 3835 | -10% | -1% | 3817 | -22% | -7% | 3762 | -26% | -14% | 23% of 3838 | +23924% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11017 | 10995 | -17% | -48% | 10900 | -30% | -59% | 10525 | -33% | -63% | 18% of 11006 | +104% |
| yes | 4248 | 4239 | -17% | -5% | 4211 | -28% | -20% | 4123 | -31% | -33% | 20% of 4239 | +21696% |
