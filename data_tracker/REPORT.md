# Coin tracker

Updated 2026-12-04 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4338 (each once, at first sight)
- Scam filter: 3104 pass, 1234 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 678 | 665 | -5% | -14% | 633 | -36% | -48% | 484 | -51% | -70% | 34% of 669 | +80% |
| jup_trend | 1906 | 1900 | -9% | -0% | 1851 | -13% | -2% | 1657 | -16% | -4% | 9% of 1900 | +49263% |
| soltracker | 1874 | 1853 | -11% | -51% | 1763 | -21% | -59% | 1395 | -36% | -63% | 13% of 1854 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4338 | 4298 | -10% | -7% | 4130 | -19% | -31% | 3429 | -28% | -43% | 14% of 4303 | +22143% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1234 | 1231 | -3% | -1% | 1197 | -25% | -9% | 1014 | -26% | -16% | 16% of 1231 | +76202% |
| pass | 3104 | 3067 | -12% | -12% | 2933 | -16% | -37% | 2415 | -28% | -48% | 13% of 3072 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2354 | 2326 | -12% | -50% | 2217 | -25% | -60% | 1752 | -40% | -65% | 15% of 2328 | +119% |
| yes | 1984 | 1972 | -7% | -0% | 1913 | -11% | -2% | 1677 | -15% | -4% | 13% of 1975 | +47668% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2418 | 2384 | -10% | -45% | 2265 | -23% | -57% | 1772 | -39% | -63% | 18% of 2389 | +117% |
| yes | 1906 | 1900 | -9% | -0% | 1851 | -13% | -2% | 1657 | -16% | -4% | 9% of 1900 | +49263% |
