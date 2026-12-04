# Coin tracker

Updated 2026-12-04 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4863 (each once, at first sight)
- Scam filter: 3503 pass, 1360 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 814 | 809 | -6% | -9% | 769 | -33% | -36% | 621 | -47% | -64% | 34% of 813 | +71% |
| jup_trend | 2003 | 1995 | -10% | -1% | 1950 | -14% | -3% | 1826 | -17% | -5% | 10% of 1995 | +46763% |
| soltracker | 2175 | 2152 | -12% | -50% | 2034 | -21% | -59% | 1709 | -39% | -63% | 13% of 2155 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4863 | 4827 | -11% | -8% | 4627 | -19% | -33% | 4041 | -29% | -47% | 15% of 4834 | +19773% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1360 | 1352 | -5% | -2% | 1311 | -26% | -11% | 1174 | -28% | -22% | 17% of 1353 | +69583% |
| pass | 3503 | 3475 | -13% | -13% | 3316 | -16% | -38% | 2867 | -30% | -51% | 14% of 3481 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2750 | 2723 | -13% | -48% | 2574 | -24% | -59% | 2151 | -41% | -64% | 15% of 2727 | +116% |
| yes | 2113 | 2104 | -7% | -0% | 2053 | -12% | -2% | 1890 | -16% | -4% | 14% of 2107 | +44419% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2846 | 2818 | -11% | -40% | 2663 | -22% | -56% | 2201 | -39% | -62% | 18% of 2825 | +113% |
| yes | 2003 | 1995 | -10% | -1% | 1950 | -14% | -3% | 1826 | -17% | -5% | 10% of 1995 | +46763% |
