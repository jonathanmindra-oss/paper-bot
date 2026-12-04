# Coin tracker

Updated 2026-12-04 00:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4168 (each once, at first sight)
- Scam filter: 2964 pass, 1204 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 641 | 632 | -5% | -18% | 598 | -38% | -52% | 440 | -50% | -70% | 34% of 636 | +83% |
| jup_trend | 1858 | 1848 | -9% | -0% | 1794 | -12% | -2% | 1591 | -16% | -4% | 9% of 1848 | +50827% |
| soltracker | 1786 | 1762 | -11% | -51% | 1628 | -20% | -60% | 1308 | -35% | -63% | 12% of 1763 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4168 | 4125 | -10% | -7% | 3906 | -18% | -29% | 3238 | -27% | -41% | 14% of 4130 | +23407% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1204 | 1196 | -2% | -1% | 1149 | -25% | -9% | 965 | -25% | -15% | 16% of 1196 | +79383% |
| pass | 2964 | 2929 | -13% | -11% | 2757 | -15% | -36% | 2273 | -27% | -47% | 13% of 2934 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2241 | 2214 | -12% | -50% | 2052 | -24% | -60% | 1635 | -39% | -65% | 15% of 2216 | +117% |
| yes | 1927 | 1911 | -6% | -0% | 1854 | -11% | -2% | 1603 | -14% | -3% | 12% of 1914 | +49184% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2296 | 2263 | -10% | -45% | 2098 | -23% | -58% | 1647 | -37% | -63% | 17% of 2268 | +116% |
| yes | 1858 | 1848 | -9% | -0% | 1794 | -12% | -2% | 1591 | -16% | -4% | 9% of 1848 | +50827% |
