# Coin tracker

Updated 2026-12-27 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18493 (each once, at first sight)
- Scam filter: 12734 pass, 5759 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4879 | 4877 | -18% | -8% | 4864 | -30% | -33% | 4764 | -34% | -47% | 22% of 4877 | +18795% |
| soltracker | 12679 | 12658 | -19% | -51% | 12590 | -32% | -60% | 12193 | -35% | -64% | 16% of 12665 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18493 | 18466 | -18% | -43% | 18387 | -31% | -57% | 17900 | -35% | -62% | 18% of 18477 | +5046% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5759 | 5748 | -14% | -39% | 5719 | -40% | -61% | 5555 | -41% | -65% | 23% of 5752 | +16027% |
| pass | 12734 | 12718 | -20% | -44% | 12668 | -28% | -56% | 12345 | -32% | -61% | 16% of 12725 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14221 | 14199 | -20% | -51% | 14127 | -34% | -61% | 13698 | -37% | -65% | 17% of 14207 | +102% |
| yes | 4272 | 4267 | -11% | -2% | 4260 | -23% | -10% | 4202 | -27% | -19% | 24% of 4270 | +21446% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13588 | 13563 | -18% | -49% | 13497 | -32% | -59% | 13110 | -35% | -63% | 17% of 13574 | +102% |
| yes | 4879 | 4877 | -18% | -8% | 4864 | -30% | -33% | 4764 | -34% | -47% | 22% of 4877 | +18795% |
