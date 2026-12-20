# Coin tracker

Updated 2026-12-20 17:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14348 (each once, at first sight)
- Scam filter: 10113 pass, 4235 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4061 | 4057 | -16% | -4% | 4040 | -28% | -17% | 3958 | -32% | -29% | 20% of 4057 | +22610% |
| soltracker | 9298 | 9262 | -19% | -51% | 9156 | -30% | -60% | 8795 | -35% | -64% | 16% of 9269 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14348 | 14304 | -17% | -39% | 14182 | -29% | -56% | 13743 | -34% | -61% | 18% of 14315 | +6514% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4235 | 4221 | -12% | -31% | 4182 | -36% | -60% | 4024 | -41% | -65% | 23% of 4225 | +21878% |
| pass | 10113 | 10083 | -19% | -40% | 10000 | -26% | -55% | 9719 | -31% | -60% | 16% of 10090 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10623 | 10582 | -20% | -51% | 10472 | -31% | -61% | 10089 | -37% | -65% | 17% of 10590 | +104% |
| yes | 3725 | 3722 | -10% | -1% | 3710 | -22% | -6% | 3654 | -26% | -14% | 22% of 3725 | +24611% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10261 | 10221 | -17% | -48% | 10116 | -29% | -59% | 9759 | -35% | -63% | 18% of 10232 | +104% |
| yes | 4061 | 4057 | -16% | -4% | 4040 | -28% | -17% | 3958 | -32% | -29% | 20% of 4057 | +22610% |
