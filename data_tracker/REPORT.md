# Coin tracker

Updated 2026-12-05 07:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5172 (each once, at first sight)
- Scam filter: 3738 pass, 1434 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 851 | 843 | -6% | -7% | 829 | -32% | -32% | 681 | -43% | -57% | 34% of 847 | +68% |
| jup_trend | 2113 | 2104 | -10% | -1% | 2073 | -15% | -3% | 1909 | -18% | -5% | 11% of 2104 | +43991% |
| soltracker | 2339 | 2325 | -14% | -50% | 2247 | -23% | -59% | 1892 | -37% | -64% | 14% of 2328 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5172 | 5141 | -11% | -9% | 5019 | -20% | -34% | 4362 | -28% | -49% | 16% of 5148 | +18226% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1434 | 1426 | -5% | -2% | 1404 | -27% | -14% | 1240 | -29% | -26% | 17% of 1427 | +64930% |
| pass | 3738 | 3715 | -14% | -15% | 3615 | -18% | -40% | 3122 | -28% | -51% | 15% of 3721 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2946 | 2930 | -15% | -48% | 2837 | -26% | -59% | 2376 | -39% | -64% | 16% of 2934 | +110% |
| yes | 2226 | 2211 | -7% | -0% | 2182 | -13% | -3% | 1986 | -16% | -5% | 15% of 2214 | +41795% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3045 | 3023 | -12% | -41% | 2932 | -24% | -56% | 2439 | -37% | -62% | 19% of 3030 | +108% |
| yes | 2113 | 2104 | -10% | -1% | 2073 | -15% | -3% | 1909 | -18% | -5% | 11% of 2104 | +43991% |
