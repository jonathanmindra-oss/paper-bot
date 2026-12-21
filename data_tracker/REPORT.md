# Coin tracker

Updated 2026-12-21 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15001 (each once, at first sight)
- Scam filter: 10536 pass, 4465 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4178 | 4173 | -17% | -4% | 4146 | -28% | -19% | 4075 | -32% | -31% | 20% of 4173 | +22035% |
| soltracker | 9844 | 9810 | -18% | -51% | 9690 | -30% | -60% | 9357 | -33% | -64% | 16% of 9817 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15001 | 14958 | -17% | -40% | 14814 | -29% | -56% | 14415 | -32% | -61% | 18% of 14969 | +6240% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4465 | 4451 | -11% | -32% | 4404 | -37% | -60% | 4258 | -38% | -65% | 23% of 4455 | +20781% |
| pass | 10536 | 10507 | -19% | -41% | 10410 | -26% | -55% | 10157 | -30% | -60% | 16% of 10514 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11204 | 11168 | -19% | -51% | 11038 | -31% | -61% | 10687 | -34% | -65% | 17% of 11176 | +104% |
| yes | 3797 | 3790 | -10% | -1% | 3776 | -22% | -7% | 3728 | -27% | -14% | 23% of 3793 | +24183% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10797 | 10759 | -17% | -48% | 10642 | -30% | -59% | 10314 | -32% | -63% | 18% of 10770 | +104% |
| yes | 4178 | 4173 | -17% | -4% | 4146 | -28% | -19% | 4075 | -32% | -31% | 20% of 4173 | +22035% |
