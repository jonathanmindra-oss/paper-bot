# Coin tracker

Updated 2026-12-21 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15000 (each once, at first sight)
- Scam filter: 10536 pass, 4464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4177 | 4172 | -17% | -4% | 4146 | -28% | -19% | 4074 | -32% | -31% | 20% of 4172 | +22035% |
| soltracker | 9844 | 9810 | -18% | -51% | 9690 | -30% | -60% | 9345 | -33% | -64% | 16% of 9817 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15000 | 14957 | -17% | -39% | 14814 | -29% | -56% | 14403 | -32% | -61% | 18% of 14968 | +6240% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4464 | 4451 | -11% | -32% | 4404 | -37% | -60% | 4253 | -38% | -65% | 23% of 4455 | +20781% |
| pass | 10536 | 10506 | -19% | -41% | 10410 | -26% | -55% | 10150 | -30% | -60% | 16% of 10513 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11204 | 11168 | -19% | -51% | 11038 | -31% | -61% | 10675 | -34% | -65% | 17% of 11176 | +104% |
| yes | 3796 | 3789 | -10% | -1% | 3776 | -22% | -7% | 3728 | -27% | -14% | 23% of 3792 | +24183% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10797 | 10759 | -17% | -48% | 10642 | -30% | -59% | 10303 | -32% | -63% | 18% of 10770 | +104% |
| yes | 4177 | 4172 | -17% | -4% | 4146 | -28% | -19% | 4074 | -32% | -31% | 20% of 4172 | +22035% |
