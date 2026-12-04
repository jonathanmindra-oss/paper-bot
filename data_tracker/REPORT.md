# Coin tracker

Updated 2026-12-04 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4248 (each once, at first sight)
- Scam filter: 3028 pass, 1220 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 660 | 652 | -5% | -15% | 617 | -37% | -50% | 460 | -51% | -70% | 34% of 656 | +81% |
| jup_trend | 1886 | 1876 | -9% | -0% | 1822 | -12% | -2% | 1610 | -16% | -4% | 9% of 1876 | +50046% |
| soltracker | 1821 | 1805 | -10% | -51% | 1691 | -21% | -59% | 1343 | -36% | -63% | 12% of 1806 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4248 | 4215 | -9% | -7% | 4015 | -18% | -30% | 3308 | -27% | -42% | 14% of 4220 | +22774% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1220 | 1213 | -3% | -1% | 1170 | -25% | -9% | 981 | -26% | -15% | 16% of 1213 | +77958% |
| pass | 3028 | 3002 | -12% | -11% | 2845 | -16% | -36% | 2327 | -28% | -48% | 13% of 3007 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2289 | 2268 | -12% | -50% | 2130 | -25% | -60% | 1684 | -39% | -65% | 15% of 2270 | +117% |
| yes | 1959 | 1947 | -7% | -0% | 1885 | -11% | -2% | 1624 | -15% | -3% | 13% of 1950 | +48375% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2348 | 2325 | -10% | -45% | 2179 | -23% | -57% | 1698 | -38% | -63% | 18% of 2330 | +115% |
| yes | 1886 | 1876 | -9% | -0% | 1822 | -12% | -2% | 1610 | -16% | -4% | 9% of 1876 | +50046% |
