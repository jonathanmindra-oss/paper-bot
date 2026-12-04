# Coin tracker

Updated 2026-12-04 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4861 (each once, at first sight)
- Scam filter: 3503 pass, 1358 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 813 | 809 | -6% | -9% | 768 | -33% | -36% | 620 | -47% | -64% | 34% of 813 | +71% |
| jup_trend | 2002 | 1994 | -10% | -1% | 1949 | -14% | -3% | 1826 | -17% | -5% | 10% of 1994 | +46787% |
| soltracker | 2175 | 2152 | -12% | -50% | 2034 | -21% | -59% | 1709 | -39% | -63% | 13% of 2155 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4861 | 4826 | -11% | -8% | 4625 | -19% | -33% | 4040 | -29% | -47% | 15% of 4833 | +19782% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1358 | 1352 | -5% | -2% | 1310 | -26% | -11% | 1173 | -28% | -22% | 17% of 1353 | +69636% |
| pass | 3503 | 3474 | -13% | -13% | 3315 | -16% | -38% | 2867 | -30% | -51% | 14% of 3480 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2749 | 2723 | -13% | -48% | 2572 | -24% | -59% | 2151 | -41% | -64% | 15% of 2727 | +116% |
| yes | 2112 | 2103 | -7% | -0% | 2053 | -12% | -2% | 1889 | -16% | -4% | 14% of 2106 | +44419% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2845 | 2818 | -11% | -40% | 2662 | -22% | -56% | 2200 | -40% | -62% | 18% of 2825 | +113% |
| yes | 2002 | 1994 | -10% | -1% | 1949 | -14% | -3% | 1826 | -17% | -5% | 10% of 1994 | +46787% |
