# Coin tracker

Updated 2026-12-22 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15569 (each once, at first sight)
- Scam filter: 10905 pass, 4664 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4289 | 4283 | -17% | -5% | 4262 | -28% | -21% | 4162 | -32% | -34% | 20% of 4283 | +21437% |
| soltracker | 10312 | 10269 | -18% | -51% | 10163 | -31% | -60% | 9767 | -33% | -64% | 15% of 10276 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15569 | 15517 | -17% | -40% | 15391 | -29% | -56% | 14905 | -32% | -62% | 18% of 15528 | +6011% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4664 | 4641 | -12% | -34% | 4593 | -37% | -60% | 4436 | -39% | -65% | 23% of 4645 | +19931% |
| pass | 10905 | 10876 | -19% | -42% | 10798 | -26% | -55% | 10469 | -30% | -60% | 16% of 10883 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11698 | 11651 | -19% | -51% | 11539 | -32% | -61% | 11120 | -34% | -65% | 17% of 11659 | +104% |
| yes | 3871 | 3866 | -10% | -1% | 3852 | -22% | -7% | 3785 | -26% | -15% | 23% of 3869 | +23707% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11254 | 11208 | -17% | -48% | 11103 | -30% | -59% | 10717 | -32% | -63% | 17% of 11219 | +104% |
| yes | 4289 | 4283 | -17% | -5% | 4262 | -28% | -21% | 4162 | -32% | -34% | 20% of 4283 | +21437% |
