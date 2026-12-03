# Coin tracker

Updated 2026-12-03 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4046 (each once, at first sight)
- Scam filter: 2871 pass, 1175 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 626 | 611 | -5% | -19% | 579 | -39% | -54% | 410 | -49% | -69% | 33% of 615 | +85% |
| jup_trend | 1826 | 1821 | -9% | -0% | 1758 | -11% | -2% | 1554 | -15% | -3% | 9% of 1821 | +51866% |
| soltracker | 1709 | 1681 | -11% | -51% | 1560 | -19% | -60% | 1236 | -34% | -63% | 12% of 1682 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4046 | 3998 | -9% | -7% | 3783 | -17% | -27% | 3106 | -26% | -39% | 13% of 4003 | +24165% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1175 | 1170 | -2% | -1% | 1124 | -25% | -8% | 932 | -24% | -13% | 16% of 1170 | +81148% |
| pass | 2871 | 2828 | -12% | -11% | 2659 | -14% | -34% | 2174 | -26% | -46% | 13% of 2833 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2152 | 2117 | -12% | -50% | 1972 | -24% | -60% | 1540 | -38% | -65% | 15% of 2119 | +118% |
| yes | 1894 | 1881 | -6% | -0% | 1811 | -10% | -2% | 1566 | -13% | -3% | 12% of 1884 | +50349% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2206 | 2163 | -10% | -46% | 2025 | -22% | -58% | 1552 | -36% | -63% | 17% of 2168 | +117% |
| yes | 1826 | 1821 | -9% | -0% | 1758 | -11% | -2% | 1554 | -15% | -3% | 9% of 1821 | +51866% |
