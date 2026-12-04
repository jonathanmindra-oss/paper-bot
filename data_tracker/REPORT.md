# Coin tracker

Updated 2026-12-04 00:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4139 (each once, at first sight)
- Scam filter: 2940 pass, 1199 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 639 | 626 | -5% | -18% | 591 | -38% | -52% | 434 | -50% | -70% | 34% of 630 | +84% |
| jup_trend | 1854 | 1841 | -9% | -0% | 1783 | -12% | -2% | 1584 | -15% | -4% | 9% of 1841 | +51139% |
| soltracker | 1763 | 1732 | -11% | -51% | 1613 | -20% | -60% | 1280 | -35% | -63% | 12% of 1733 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4139 | 4083 | -10% | -7% | 3873 | -18% | -28% | 3199 | -26% | -41% | 14% of 4088 | +23605% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1199 | 1187 | -3% | -1% | 1138 | -25% | -8% | 954 | -25% | -14% | 15% of 1187 | +80150% |
| pass | 2940 | 2896 | -12% | -11% | 2735 | -15% | -36% | 2245 | -27% | -47% | 13% of 2901 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2220 | 2181 | -12% | -50% | 2033 | -24% | -60% | 1601 | -39% | -65% | 15% of 2183 | +118% |
| yes | 1919 | 1902 | -6% | -0% | 1840 | -11% | -2% | 1598 | -14% | -3% | 12% of 1905 | +49557% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2271 | 2228 | -10% | -46% | 2076 | -23% | -58% | 1615 | -37% | -63% | 18% of 2233 | +117% |
| yes | 1854 | 1841 | -9% | -0% | 1783 | -12% | -2% | 1584 | -15% | -4% | 9% of 1841 | +51139% |
