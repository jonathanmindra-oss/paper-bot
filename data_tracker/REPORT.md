# Coin tracker

Updated 2026-12-05 06:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5163 (each once, at first sight)
- Scam filter: 3730 pass, 1433 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 851 | 841 | -6% | -7% | 828 | -32% | -32% | 677 | -43% | -57% | 34% of 845 | +68% |
| jup_trend | 2110 | 2098 | -10% | -1% | 2070 | -15% | -3% | 1908 | -18% | -5% | 11% of 2098 | +44055% |
| soltracker | 2333 | 2320 | -13% | -50% | 2232 | -23% | -59% | 1879 | -36% | -64% | 14% of 2323 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5163 | 5128 | -11% | -9% | 5001 | -20% | -34% | 4344 | -28% | -49% | 16% of 5135 | +18291% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1433 | 1425 | -5% | -2% | 1399 | -27% | -14% | 1237 | -29% | -26% | 17% of 1426 | +65162% |
| pass | 3730 | 3703 | -14% | -15% | 3602 | -18% | -40% | 3107 | -28% | -51% | 15% of 3709 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2940 | 2926 | -15% | -48% | 2821 | -26% | -59% | 2360 | -39% | -64% | 16% of 2930 | +111% |
| yes | 2223 | 2202 | -7% | -0% | 2180 | -13% | -3% | 1984 | -16% | -5% | 15% of 2205 | +41834% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3039 | 3016 | -12% | -41% | 2917 | -24% | -56% | 2422 | -37% | -62% | 19% of 3023 | +108% |
| yes | 2110 | 2098 | -10% | -1% | 2070 | -15% | -3% | 1908 | -18% | -5% | 11% of 2098 | +44055% |
