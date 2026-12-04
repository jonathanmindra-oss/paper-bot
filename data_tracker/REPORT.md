# Coin tracker

Updated 2026-12-04 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4429 (each once, at first sight)
- Scam filter: 3175 pass, 1254 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 706 | 694 | -5% | -11% | 656 | -35% | -45% | 509 | -50% | -70% | 34% of 698 | +77% |
| jup_trend | 1918 | 1915 | -10% | -1% | 1886 | -13% | -2% | 1710 | -16% | -4% | 9% of 1915 | +48349% |
| soltracker | 1925 | 1909 | -11% | -51% | 1821 | -18% | -60% | 1448 | -37% | -63% | 13% of 1910 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4429 | 4398 | -10% | -7% | 4244 | -17% | -31% | 3557 | -28% | -43% | 14% of 4403 | +21553% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1254 | 1250 | -3% | -1% | 1220 | -25% | -9% | 1059 | -27% | -17% | 16% of 1250 | +74766% |
| pass | 3175 | 3148 | -12% | -12% | 3024 | -14% | -37% | 2498 | -28% | -48% | 14% of 3153 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2421 | 2402 | -12% | -49% | 2288 | -23% | -60% | 1817 | -40% | -65% | 15% of 2404 | +122% |
| yes | 2008 | 1996 | -7% | -0% | 1956 | -11% | -2% | 1740 | -15% | -4% | 13% of 1999 | +46620% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2497 | 2469 | -10% | -44% | 2344 | -21% | -57% | 1847 | -39% | -63% | 18% of 2474 | +120% |
| yes | 1918 | 1915 | -10% | -1% | 1886 | -13% | -2% | 1710 | -16% | -4% | 9% of 1915 | +48349% |
