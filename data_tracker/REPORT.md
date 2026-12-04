# Coin tracker

Updated 2026-12-04 05:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4335 (each once, at first sight)
- Scam filter: 3101 pass, 1234 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 677 | 662 | -5% | -14% | 632 | -36% | -48% | 480 | -51% | -70% | 34% of 666 | +80% |
| jup_trend | 1904 | 1896 | -9% | -0% | 1848 | -13% | -2% | 1641 | -16% | -4% | 9% of 1896 | +49343% |
| soltracker | 1874 | 1853 | -11% | -51% | 1752 | -21% | -59% | 1383 | -37% | -63% | 13% of 1854 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4335 | 4291 | -10% | -7% | 4115 | -18% | -30% | 3398 | -28% | -43% | 14% of 4296 | +22224% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1234 | 1231 | -3% | -1% | 1191 | -25% | -9% | 1010 | -26% | -16% | 16% of 1231 | +76584% |
| pass | 3101 | 3060 | -12% | -12% | 2924 | -16% | -37% | 2388 | -28% | -48% | 13% of 3065 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2351 | 2324 | -12% | -50% | 2204 | -25% | -60% | 1737 | -40% | -65% | 15% of 2326 | +119% |
| yes | 1984 | 1967 | -7% | -0% | 1911 | -11% | -2% | 1661 | -15% | -4% | 13% of 1970 | +47718% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2417 | 2381 | -10% | -45% | 2253 | -23% | -57% | 1757 | -39% | -63% | 18% of 2386 | +117% |
| yes | 1904 | 1896 | -9% | -0% | 1848 | -13% | -2% | 1641 | -16% | -4% | 9% of 1896 | +49343% |
