# Coin tracker

Updated 2026-12-05 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5623 (each once, at first sight)
- Scam filter: 4074 pass, 1549 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 951 | 944 | -8% | -7% | 896 | -32% | -29% | 819 | -40% | -50% | 34% of 948 | +65% |
| jup_trend | 2222 | 2212 | -10% | -1% | 2177 | -15% | -3% | 2057 | -19% | -6% | 11% of 2212 | +41892% |
| soltracker | 2591 | 2562 | -15% | -49% | 2474 | -24% | -59% | 2212 | -38% | -64% | 14% of 2565 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5623 | 5579 | -12% | -10% | 5413 | -21% | -35% | 4959 | -30% | -50% | 16% of 5586 | +16905% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1549 | 1537 | -6% | -2% | 1500 | -27% | -15% | 1392 | -29% | -31% | 17% of 1538 | +60781% |
| pass | 4074 | 4042 | -14% | -16% | 3913 | -18% | -41% | 3567 | -30% | -52% | 15% of 4048 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3268 | 3237 | -16% | -47% | 3113 | -27% | -59% | 2792 | -39% | -64% | 16% of 3241 | +109% |
| yes | 2355 | 2342 | -7% | -0% | 2300 | -13% | -3% | 2167 | -18% | -6% | 15% of 2345 | +39653% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3387 | 3353 | -13% | -40% | 3222 | -25% | -56% | 2888 | -37% | -62% | 19% of 3360 | +106% |
| yes | 2222 | 2212 | -10% | -1% | 2177 | -15% | -3% | 2057 | -19% | -6% | 11% of 2212 | +41892% |
