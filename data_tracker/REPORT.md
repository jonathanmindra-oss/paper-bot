# Coin tracker

Updated 2026-12-04 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4919 (each once, at first sight)
- Scam filter: 3546 pass, 1373 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 819 | 810 | -6% | -9% | 789 | -33% | -36% | 626 | -46% | -64% | 34% of 814 | +70% |
| jup_trend | 2028 | 2011 | -11% | -1% | 1957 | -14% | -3% | 1840 | -16% | -5% | 10% of 2011 | +46596% |
| soltracker | 2201 | 2172 | -12% | -50% | 2069 | -21% | -59% | 1733 | -39% | -64% | 13% of 2175 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4919 | 4864 | -11% | -8% | 4687 | -19% | -33% | 4083 | -29% | -47% | 15% of 4871 | +19521% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1373 | 1360 | -5% | -2% | 1321 | -26% | -12% | 1187 | -28% | -22% | 17% of 1361 | +69057% |
| pass | 3546 | 3504 | -13% | -13% | 3366 | -16% | -38% | 2896 | -29% | -51% | 14% of 3510 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2779 | 2747 | -14% | -48% | 2621 | -24% | -59% | 2181 | -41% | -64% | 16% of 2751 | +115% |
| yes | 2140 | 2117 | -8% | -0% | 2066 | -12% | -2% | 1902 | -15% | -4% | 14% of 2120 | +44140% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2877 | 2839 | -11% | -40% | 2716 | -22% | -56% | 2229 | -39% | -63% | 18% of 2846 | +112% |
| yes | 2028 | 2011 | -11% | -1% | 1957 | -14% | -3% | 1840 | -16% | -5% | 10% of 2011 | +46596% |
