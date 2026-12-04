# Coin tracker

Updated 2026-12-04 21:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4858 (each once, at first sight)
- Scam filter: 3501 pass, 1357 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 813 | 807 | -6% | -9% | 765 | -33% | -36% | 619 | -47% | -64% | 34% of 811 | +71% |
| jup_trend | 1999 | 1993 | -10% | -1% | 1948 | -14% | -3% | 1824 | -17% | -5% | 10% of 1993 | +46811% |
| soltracker | 2175 | 2152 | -12% | -50% | 2034 | -21% | -59% | 1709 | -39% | -63% | 13% of 2155 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4858 | 4823 | -11% | -8% | 4621 | -19% | -33% | 4037 | -29% | -47% | 15% of 4830 | +19799% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1357 | 1352 | -5% | -2% | 1307 | -26% | -11% | 1172 | -28% | -22% | 17% of 1353 | +69795% |
| pass | 3501 | 3471 | -13% | -13% | 3314 | -16% | -38% | 2865 | -30% | -51% | 14% of 3477 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2747 | 2722 | -13% | -48% | 2571 | -24% | -59% | 2150 | -41% | -64% | 15% of 2726 | +116% |
| yes | 2111 | 2101 | -7% | -0% | 2050 | -12% | -2% | 1887 | -16% | -4% | 14% of 2104 | +44484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2845 | 2816 | -11% | -40% | 2659 | -22% | -56% | 2199 | -40% | -62% | 18% of 2823 | +113% |
| yes | 1999 | 1993 | -10% | -1% | 1948 | -14% | -3% | 1824 | -17% | -5% | 10% of 1993 | +46811% |
