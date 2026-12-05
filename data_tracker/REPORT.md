# Coin tracker

Updated 2026-12-05 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5485 (each once, at first sight)
- Scam filter: 3969 pass, 1516 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 921 | 907 | -7% | -7% | 873 | -31% | -28% | 798 | -41% | -51% | 34% of 911 | +65% |
| jup_trend | 2188 | 2180 | -10% | -1% | 2145 | -15% | -3% | 1976 | -19% | -6% | 11% of 2180 | +42516% |
| soltracker | 2513 | 2485 | -14% | -50% | 2412 | -24% | -59% | 2120 | -37% | -64% | 14% of 2488 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5485 | 5436 | -12% | -9% | 5298 | -21% | -35% | 4766 | -29% | -50% | 16% of 5443 | +17270% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1516 | 1504 | -5% | -2% | 1462 | -27% | -15% | 1338 | -30% | -31% | 17% of 1505 | +62358% |
| pass | 3969 | 3932 | -14% | -16% | 3836 | -18% | -41% | 3428 | -29% | -52% | 15% of 3938 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3169 | 3132 | -15% | -48% | 3034 | -27% | -59% | 2681 | -39% | -64% | 16% of 3136 | +109% |
| yes | 2316 | 2304 | -7% | -0% | 2264 | -13% | -3% | 2085 | -17% | -6% | 15% of 2307 | +40283% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3283 | 3242 | -13% | -40% | 3139 | -25% | -56% | 2776 | -37% | -62% | 19% of 3249 | +106% |
| yes | 2188 | 2180 | -10% | -1% | 2145 | -15% | -3% | 1976 | -19% | -6% | 11% of 2180 | +42516% |
