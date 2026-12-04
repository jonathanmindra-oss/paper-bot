# Coin tracker

Updated 2026-12-04 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4427 (each once, at first sight)
- Scam filter: 3174 pass, 1253 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 705 | 690 | -5% | -11% | 654 | -35% | -45% | 506 | -50% | -70% | 34% of 694 | +78% |
| jup_trend | 1917 | 1913 | -9% | -1% | 1882 | -13% | -2% | 1710 | -16% | -4% | 9% of 1913 | +48452% |
| soltracker | 1925 | 1909 | -11% | -51% | 1821 | -18% | -60% | 1440 | -37% | -63% | 13% of 1910 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4427 | 4392 | -10% | -7% | 4238 | -17% | -31% | 3546 | -28% | -43% | 14% of 4397 | +21583% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1253 | 1250 | -3% | -1% | 1219 | -25% | -9% | 1056 | -26% | -17% | 16% of 1250 | +74827% |
| pass | 3174 | 3142 | -12% | -12% | 3019 | -14% | -37% | 2490 | -28% | -48% | 14% of 3147 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2420 | 2400 | -12% | -49% | 2285 | -23% | -60% | 1807 | -40% | -65% | 15% of 2402 | +122% |
| yes | 2007 | 1992 | -7% | -0% | 1953 | -11% | -2% | 1739 | -15% | -4% | 13% of 1995 | +46692% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2496 | 2465 | -10% | -44% | 2342 | -21% | -57% | 1836 | -39% | -63% | 18% of 2470 | +120% |
| yes | 1917 | 1913 | -9% | -1% | 1882 | -13% | -2% | 1710 | -16% | -4% | 9% of 1913 | +48452% |
