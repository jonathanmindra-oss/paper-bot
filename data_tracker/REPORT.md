# Coin tracker

Updated 2026-12-05 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5195 (each once, at first sight)
- Scam filter: 3757 pass, 1438 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 854 | 848 | -6% | -7% | 836 | -32% | -31% | 696 | -42% | -54% | 35% of 852 | +67% |
| jup_trend | 2116 | 2114 | -10% | -1% | 2082 | -16% | -3% | 1916 | -18% | -6% | 11% of 2114 | +43801% |
| soltracker | 2356 | 2341 | -13% | -50% | 2278 | -24% | -59% | 1917 | -37% | -64% | 14% of 2344 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5195 | 5172 | -11% | -9% | 5066 | -21% | -34% | 4409 | -29% | -49% | 16% of 5179 | +18057% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1438 | 1434 | -5% | -2% | 1411 | -27% | -15% | 1250 | -30% | -26% | 17% of 1435 | +64608% |
| pass | 3757 | 3738 | -14% | -15% | 3655 | -18% | -41% | 3159 | -28% | -51% | 15% of 3744 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2965 | 2948 | -15% | -48% | 2873 | -27% | -59% | 2411 | -39% | -64% | 16% of 2952 | +110% |
| yes | 2230 | 2224 | -7% | -0% | 2193 | -13% | -3% | 1998 | -16% | -5% | 15% of 2227 | +41586% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3065 | 3044 | -12% | -40% | 2970 | -24% | -56% | 2479 | -37% | -62% | 19% of 3051 | +108% |
| yes | 2116 | 2114 | -10% | -1% | 2082 | -16% | -3% | 1916 | -18% | -6% | 11% of 2114 | +43801% |
