# Coin tracker

Updated 2026-12-04 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4157 (each once, at first sight)
- Scam filter: 2955 pass, 1202 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 641 | 630 | -5% | -18% | 598 | -38% | -52% | 438 | -50% | -70% | 34% of 634 | +83% |
| jup_trend | 1856 | 1848 | -9% | -0% | 1793 | -12% | -2% | 1590 | -16% | -4% | 9% of 1848 | +50855% |
| soltracker | 1777 | 1751 | -11% | -51% | 1628 | -20% | -60% | 1297 | -35% | -63% | 12% of 1752 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4157 | 4112 | -10% | -7% | 3905 | -18% | -28% | 3225 | -27% | -41% | 14% of 4117 | +23413% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1202 | 1191 | -3% | -1% | 1148 | -25% | -9% | 962 | -25% | -15% | 15% of 1191 | +79452% |
| pass | 2955 | 2921 | -12% | -11% | 2757 | -15% | -36% | 2263 | -27% | -47% | 13% of 2926 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2232 | 2201 | -12% | -50% | 2052 | -24% | -60% | 1624 | -39% | -65% | 15% of 2203 | +117% |
| yes | 1925 | 1911 | -6% | -0% | 1853 | -11% | -2% | 1601 | -14% | -3% | 12% of 1914 | +49210% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2287 | 2250 | -10% | -45% | 2098 | -23% | -58% | 1635 | -37% | -63% | 17% of 2255 | +116% |
| yes | 1856 | 1848 | -9% | -0% | 1793 | -12% | -2% | 1590 | -16% | -4% | 9% of 1848 | +50855% |
