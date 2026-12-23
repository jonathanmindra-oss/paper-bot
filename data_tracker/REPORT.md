# Coin tracker

Updated 2026-12-23 07:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15971 (each once, at first sight)
- Scam filter: 11167 pass, 4804 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4386 | 4383 | -17% | -5% | 4361 | -29% | -24% | 4251 | -32% | -36% | 21% of 4383 | +20953% |
| soltracker | 10622 | 10605 | -18% | -51% | 10505 | -30% | -60% | 10082 | -34% | -64% | 16% of 10612 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15971 | 15947 | -17% | -41% | 15826 | -29% | -57% | 15301 | -33% | -62% | 18% of 15958 | +5849% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4804 | 4798 | -13% | -36% | 4759 | -38% | -60% | 4567 | -39% | -65% | 23% of 4802 | +19240% |
| pass | 11167 | 11149 | -19% | -42% | 11067 | -26% | -55% | 10734 | -30% | -61% | 16% of 11156 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12027 | 12007 | -19% | -51% | 11901 | -32% | -61% | 11456 | -35% | -65% | 17% of 12015 | +105% |
| yes | 3944 | 3940 | -10% | -1% | 3925 | -22% | -8% | 3845 | -26% | -15% | 23% of 3943 | +23268% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11559 | 11538 | -17% | -48% | 11439 | -30% | -59% | 11024 | -33% | -63% | 17% of 11549 | +105% |
| yes | 4386 | 4383 | -17% | -5% | 4361 | -29% | -24% | 4251 | -32% | -36% | 21% of 4383 | +20953% |
