# Coin tracker

Updated 2026-12-05 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5304 (each once, at first sight)
- Scam filter: 3841 pass, 1463 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 877 | 872 | -6% | -7% | 847 | -32% | -30% | 726 | -41% | -52% | 34% of 876 | +66% |
| jup_trend | 2145 | 2132 | -10% | -1% | 2111 | -15% | -3% | 1932 | -18% | -6% | 11% of 2132 | +43200% |
| soltracker | 2414 | 2392 | -14% | -50% | 2331 | -24% | -59% | 1993 | -37% | -64% | 14% of 2395 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5304 | 5264 | -11% | -9% | 5158 | -21% | -35% | 4530 | -29% | -49% | 16% of 5271 | +17737% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1463 | 1448 | -5% | -2% | 1432 | -27% | -15% | 1280 | -30% | -27% | 17% of 1449 | +63663% |
| pass | 3841 | 3816 | -14% | -15% | 3726 | -18% | -41% | 3250 | -29% | -52% | 15% of 3822 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3037 | 3013 | -15% | -47% | 2937 | -27% | -59% | 2502 | -39% | -64% | 16% of 3017 | +109% |
| yes | 2267 | 2251 | -7% | -0% | 2221 | -13% | -3% | 2028 | -17% | -5% | 15% of 2254 | +41062% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3145 | 3118 | -12% | -40% | 3033 | -25% | -56% | 2584 | -37% | -62% | 19% of 3125 | +107% |
| yes | 2145 | 2132 | -10% | -1% | 2111 | -15% | -3% | 1932 | -18% | -6% | 11% of 2132 | +43200% |
