# Coin tracker

Updated 2026-12-04 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4417 (each once, at first sight)
- Scam filter: 3166 pass, 1251 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 704 | 686 | -5% | -12% | 654 | -35% | -45% | 504 | -50% | -70% | 34% of 690 | +78% |
| jup_trend | 1916 | 1913 | -9% | -1% | 1882 | -13% | -2% | 1709 | -16% | -4% | 9% of 1913 | +48452% |
| soltracker | 1917 | 1909 | -11% | -51% | 1821 | -18% | -60% | 1440 | -37% | -63% | 13% of 1910 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4417 | 4388 | -10% | -7% | 4238 | -17% | -31% | 3543 | -28% | -43% | 14% of 4393 | +21583% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1251 | 1250 | -3% | -1% | 1219 | -25% | -9% | 1055 | -27% | -17% | 16% of 1250 | +74827% |
| pass | 3166 | 3138 | -12% | -12% | 3019 | -14% | -37% | 2488 | -28% | -48% | 14% of 3143 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2412 | 2397 | -12% | -49% | 2285 | -23% | -60% | 1806 | -40% | -65% | 15% of 2399 | +122% |
| yes | 2005 | 1991 | -7% | -0% | 1953 | -11% | -2% | 1737 | -15% | -4% | 13% of 1994 | +46692% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2487 | 2461 | -10% | -44% | 2342 | -21% | -57% | 1834 | -39% | -63% | 18% of 2466 | +120% |
| yes | 1916 | 1913 | -9% | -1% | 1882 | -13% | -2% | 1709 | -16% | -4% | 9% of 1913 | +48452% |
