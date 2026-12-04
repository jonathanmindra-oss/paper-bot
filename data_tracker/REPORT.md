# Coin tracker

Updated 2026-12-04 03:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4263 (each once, at first sight)
- Scam filter: 3041 pass, 1222 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 660 | 652 | -5% | -15% | 618 | -37% | -50% | 461 | -51% | -70% | 34% of 656 | +81% |
| jup_trend | 1886 | 1877 | -9% | -0% | 1824 | -12% | -2% | 1611 | -16% | -4% | 9% of 1877 | +49992% |
| soltracker | 1836 | 1815 | -10% | -51% | 1691 | -21% | -59% | 1356 | -36% | -63% | 12% of 1816 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4263 | 4226 | -9% | -7% | 4018 | -18% | -30% | 3323 | -27% | -43% | 14% of 4231 | +22757% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1222 | 1216 | -3% | -1% | 1170 | -25% | -9% | 984 | -26% | -15% | 16% of 1216 | +77958% |
| pass | 3041 | 3010 | -12% | -11% | 2848 | -16% | -36% | 2339 | -28% | -48% | 13% of 3015 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2304 | 2278 | -12% | -50% | 2132 | -25% | -60% | 1698 | -40% | -65% | 15% of 2280 | +117% |
| yes | 1959 | 1948 | -7% | -0% | 1886 | -11% | -2% | 1625 | -15% | -3% | 13% of 1951 | +48350% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2363 | 2335 | -10% | -45% | 2180 | -23% | -57% | 1712 | -38% | -63% | 18% of 2340 | +115% |
| yes | 1886 | 1877 | -9% | -0% | 1824 | -12% | -2% | 1611 | -16% | -4% | 9% of 1877 | +49992% |
