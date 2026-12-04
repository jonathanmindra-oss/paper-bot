# Coin tracker

Updated 2026-12-04 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4850 (each once, at first sight)
- Scam filter: 3495 pass, 1355 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 813 | 807 | -6% | -9% | 761 | -33% | -36% | 618 | -47% | -64% | 34% of 811 | +71% |
| jup_trend | 1998 | 1990 | -10% | -1% | 1944 | -14% | -3% | 1823 | -17% | -5% | 10% of 1990 | +46908% |
| soltracker | 2168 | 2142 | -12% | -50% | 2020 | -21% | -59% | 1691 | -39% | -63% | 13% of 2145 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4850 | 4810 | -11% | -8% | 4600 | -19% | -32% | 4017 | -29% | -47% | 15% of 4817 | +19889% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1355 | 1349 | -5% | -2% | 1301 | -26% | -11% | 1170 | -28% | -22% | 17% of 1350 | +70117% |
| pass | 3495 | 3461 | -13% | -13% | 3299 | -16% | -38% | 2847 | -30% | -51% | 14% of 3467 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2740 | 2713 | -13% | -48% | 2553 | -24% | -59% | 2131 | -41% | -64% | 15% of 2717 | +117% |
| yes | 2110 | 2097 | -8% | -0% | 2047 | -12% | -2% | 1886 | -16% | -4% | 14% of 2100 | +44549% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2838 | 2806 | -11% | -40% | 2642 | -22% | -56% | 2180 | -40% | -62% | 18% of 2813 | +114% |
| yes | 1998 | 1990 | -10% | -1% | 1944 | -14% | -3% | 1823 | -17% | -5% | 10% of 1990 | +46908% |
