# Coin tracker

Updated 2026-12-04 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4905 (each once, at first sight)
- Scam filter: 3540 pass, 1365 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 818 | 809 | -6% | -9% | 786 | -33% | -36% | 624 | -46% | -64% | 34% of 813 | +70% |
| jup_trend | 2015 | 1999 | -11% | -1% | 1956 | -14% | -3% | 1836 | -16% | -5% | 10% of 1999 | +46620% |
| soltracker | 2201 | 2172 | -12% | -50% | 2069 | -21% | -59% | 1733 | -39% | -64% | 13% of 2175 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4905 | 4851 | -11% | -8% | 4683 | -19% | -33% | 4077 | -29% | -47% | 15% of 4858 | +19537% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1365 | 1356 | -5% | -2% | 1321 | -26% | -12% | 1184 | -29% | -22% | 17% of 1357 | +69057% |
| pass | 3540 | 3495 | -13% | -13% | 3362 | -16% | -38% | 2893 | -29% | -51% | 14% of 3501 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2779 | 2743 | -14% | -48% | 2619 | -24% | -59% | 2179 | -41% | -64% | 15% of 2747 | +115% |
| yes | 2126 | 2108 | -7% | -0% | 2064 | -12% | -2% | 1898 | -15% | -4% | 14% of 2111 | +44182% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2876 | 2838 | -11% | -40% | 2713 | -22% | -56% | 2227 | -39% | -63% | 18% of 2845 | +112% |
| yes | 2015 | 1999 | -11% | -1% | 1956 | -14% | -3% | 1836 | -16% | -5% | 10% of 1999 | +46620% |
