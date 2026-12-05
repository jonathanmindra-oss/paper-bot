# Coin tracker

Updated 2026-12-05 06:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5164 (each once, at first sight)
- Scam filter: 3731 pass, 1433 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 851 | 842 | -6% | -7% | 828 | -32% | -32% | 679 | -43% | -57% | 34% of 846 | +68% |
| jup_trend | 2111 | 2098 | -10% | -1% | 2071 | -15% | -3% | 1908 | -18% | -5% | 11% of 2098 | +44034% |
| soltracker | 2333 | 2320 | -13% | -50% | 2247 | -23% | -59% | 1892 | -37% | -64% | 14% of 2323 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5164 | 5129 | -11% | -9% | 5016 | -20% | -34% | 4359 | -28% | -49% | 16% of 5136 | +18236% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1433 | 1425 | -5% | -2% | 1403 | -27% | -15% | 1239 | -29% | -26% | 17% of 1426 | +64976% |
| pass | 3731 | 3704 | -14% | -15% | 3613 | -18% | -40% | 3120 | -28% | -51% | 15% of 3710 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2940 | 2926 | -15% | -48% | 2836 | -26% | -59% | 2375 | -39% | -64% | 16% of 2930 | +110% |
| yes | 2224 | 2203 | -7% | -0% | 2180 | -13% | -3% | 1984 | -16% | -5% | 15% of 2206 | +41834% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3039 | 3017 | -12% | -41% | 2931 | -24% | -56% | 2437 | -37% | -62% | 19% of 3024 | +108% |
| yes | 2111 | 2098 | -10% | -1% | 2071 | -15% | -3% | 1908 | -18% | -5% | 11% of 2098 | +44034% |
