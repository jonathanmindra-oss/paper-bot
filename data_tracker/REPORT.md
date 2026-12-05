# Coin tracker

Updated 2026-12-05 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5508 (each once, at first sight)
- Scam filter: 3988 pass, 1520 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 927 | 913 | -7% | -7% | 873 | -31% | -28% | 800 | -41% | -51% | 34% of 917 | +65% |
| jup_trend | 2193 | 2182 | -10% | -1% | 2152 | -15% | -3% | 1983 | -19% | -6% | 11% of 2182 | +42378% |
| soltracker | 2525 | 2498 | -14% | -50% | 2412 | -24% | -59% | 2134 | -38% | -64% | 14% of 2501 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5508 | 5457 | -12% | -9% | 5305 | -21% | -35% | 4788 | -30% | -50% | 16% of 5464 | +17247% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1520 | 1510 | -5% | -2% | 1465 | -27% | -15% | 1344 | -30% | -32% | 17% of 1511 | +62231% |
| pass | 3988 | 3947 | -14% | -16% | 3840 | -18% | -41% | 3444 | -30% | -52% | 15% of 3953 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3189 | 3150 | -15% | -47% | 3035 | -27% | -59% | 2698 | -39% | -64% | 16% of 3154 | +109% |
| yes | 2319 | 2307 | -7% | -0% | 2270 | -13% | -3% | 2090 | -17% | -6% | 15% of 2310 | +40176% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3301 | 3261 | -13% | -40% | 3139 | -25% | -56% | 2791 | -37% | -62% | 19% of 3268 | +106% |
| yes | 2193 | 2182 | -10% | -1% | 2152 | -15% | -3% | 1983 | -19% | -6% | 11% of 2182 | +42378% |
