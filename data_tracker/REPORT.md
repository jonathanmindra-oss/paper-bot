# Coin tracker

Updated 2026-12-04 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4666 (each once, at first sight)
- Scam filter: 3348 pass, 1318 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 789 | 761 | -6% | -9% | 710 | -32% | -37% | 585 | -48% | -67% | 34% of 765 | +73% |
| jup_trend | 1954 | 1944 | -10% | -1% | 1921 | -14% | -3% | 1759 | -16% | -4% | 10% of 1944 | +47469% |
| soltracker | 2049 | 2019 | -12% | -50% | 1946 | -20% | -59% | 1572 | -39% | -64% | 13% of 2020 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4666 | 4599 | -10% | -7% | 4457 | -18% | -31% | 3802 | -29% | -45% | 15% of 4604 | +20525% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1318 | 1301 | -4% | -1% | 1262 | -26% | -10% | 1124 | -28% | -21% | 16% of 1301 | +72281% |
| pass | 3348 | 3298 | -13% | -12% | 3195 | -15% | -37% | 2678 | -29% | -50% | 14% of 3303 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2599 | 2552 | -13% | -48% | 2447 | -24% | -60% | 1987 | -41% | -65% | 15% of 2554 | +119% |
| yes | 2067 | 2047 | -7% | -0% | 2010 | -12% | -2% | 1815 | -15% | -4% | 14% of 2050 | +45368% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2698 | 2641 | -11% | -42% | 2522 | -21% | -57% | 2043 | -40% | -63% | 18% of 2646 | +116% |
| yes | 1954 | 1944 | -10% | -1% | 1921 | -14% | -3% | 1759 | -16% | -4% | 10% of 1944 | +47469% |
