# Coin tracker

Updated 2026-12-03 13:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3690 (each once, at first sight)
- Scam filter: 2596 pass, 1094 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 552 | 535 | -4% | -27% | 492 | -44% | -60% | 341 | -47% | -68% | 32% of 539 | +89% |
| jup_trend | 1744 | 1732 | -8% | -0% | 1690 | -11% | -2% | 1450 | -13% | -2% | 9% of 1732 | +53951% |
| soltracker | 1508 | 1485 | -10% | -50% | 1412 | -16% | -59% | 1052 | -32% | -62% | 12% of 1485 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3690 | 3641 | -9% | -6% | 3484 | -16% | -24% | 2762 | -23% | -30% | 13% of 3645 | +26234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1094 | 1082 | -0% | -1% | 1034 | -23% | -7% | 844 | -21% | -10% | 16% of 1082 | +88204% |
| pass | 2596 | 2559 | -12% | -10% | 2450 | -13% | -33% | 1918 | -23% | -40% | 12% of 2563 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1907 | 1873 | -11% | -50% | 1773 | -22% | -61% | 1301 | -36% | -64% | 15% of 1874 | +125% |
| yes | 1783 | 1768 | -6% | -0% | 1711 | -10% | -2% | 1461 | -11% | -2% | 11% of 1771 | +53289% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1946 | 1909 | -9% | -46% | 1794 | -21% | -58% | 1312 | -34% | -62% | 17% of 1913 | +124% |
| yes | 1744 | 1732 | -8% | -0% | 1690 | -11% | -2% | 1450 | -13% | -2% | 9% of 1732 | +53951% |
