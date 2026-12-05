# Coin tracker

Updated 2026-12-05 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5606 (each once, at first sight)
- Scam filter: 4063 pass, 1543 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 949 | 937 | -7% | -7% | 894 | -32% | -29% | 815 | -41% | -51% | 34% of 941 | +65% |
| jup_trend | 2219 | 2210 | -10% | -1% | 2176 | -15% | -3% | 2021 | -20% | -6% | 11% of 2210 | +41911% |
| soltracker | 2578 | 2562 | -15% | -49% | 2469 | -24% | -59% | 2199 | -38% | -64% | 14% of 2565 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5606 | 5570 | -12% | -10% | 5405 | -21% | -35% | 4906 | -30% | -51% | 16% of 5577 | +16930% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1543 | 1534 | -6% | -2% | 1499 | -27% | -15% | 1367 | -29% | -33% | 17% of 1535 | +60821% |
| pass | 4063 | 4036 | -14% | -16% | 3906 | -18% | -41% | 3539 | -30% | -52% | 15% of 4042 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3255 | 3235 | -16% | -47% | 3106 | -27% | -59% | 2776 | -39% | -64% | 16% of 3239 | +109% |
| yes | 2351 | 2335 | -7% | -0% | 2299 | -13% | -3% | 2130 | -18% | -6% | 15% of 2338 | +39670% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3373 | 3346 | -13% | -40% | 3215 | -24% | -56% | 2871 | -37% | -62% | 19% of 3353 | +106% |
| yes | 2219 | 2210 | -10% | -1% | 2176 | -15% | -3% | 2021 | -20% | -6% | 11% of 2210 | +41911% |
