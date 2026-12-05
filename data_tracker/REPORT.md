# Coin tracker

Updated 2026-12-05 18:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5443 (each once, at first sight)
- Scam filter: 3938 pass, 1505 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 911 | 895 | -7% | -7% | 872 | -31% | -28% | 794 | -41% | -52% | 34% of 899 | +65% |
| jup_trend | 2180 | 2176 | -10% | -1% | 2132 | -16% | -3% | 1965 | -19% | -6% | 11% of 2176 | +42775% |
| soltracker | 2488 | 2473 | -14% | -50% | 2393 | -24% | -59% | 2095 | -37% | -64% | 14% of 2476 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5443 | 5410 | -12% | -9% | 5265 | -21% | -35% | 4726 | -29% | -50% | 16% of 5417 | +17378% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1505 | 1500 | -5% | -2% | 1448 | -27% | -15% | 1328 | -29% | -31% | 17% of 1501 | +62961% |
| pass | 3938 | 3910 | -14% | -15% | 3817 | -18% | -41% | 3398 | -29% | -52% | 15% of 3916 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3136 | 3111 | -15% | -48% | 3014 | -27% | -59% | 2651 | -39% | -64% | 16% of 3115 | +109% |
| yes | 2307 | 2299 | -7% | -0% | 2251 | -13% | -3% | 2075 | -17% | -6% | 15% of 2302 | +40515% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3249 | 3220 | -13% | -40% | 3119 | -25% | -56% | 2747 | -37% | -62% | 19% of 3227 | +106% |
| yes | 2180 | 2176 | -10% | -1% | 2132 | -16% | -3% | 1965 | -19% | -6% | 11% of 2176 | +42775% |
