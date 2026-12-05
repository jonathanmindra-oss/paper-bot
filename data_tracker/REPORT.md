# Coin tracker

Updated 2026-12-05 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5350 (each once, at first sight)
- Scam filter: 3871 pass, 1479 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 883 | 874 | -6% | -7% | 850 | -32% | -29% | 748 | -42% | -52% | 34% of 878 | +66% |
| jup_trend | 2158 | 2153 | -10% | -1% | 2116 | -16% | -3% | 1939 | -18% | -6% | 11% of 2153 | +43098% |
| soltracker | 2442 | 2419 | -14% | -50% | 2354 | -24% | -59% | 2011 | -37% | -64% | 14% of 2422 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5350 | 5314 | -11% | -9% | 5189 | -21% | -35% | 4575 | -29% | -50% | 16% of 5321 | +17632% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1479 | 1468 | -5% | -2% | 1437 | -27% | -15% | 1292 | -30% | -28% | 17% of 1469 | +63442% |
| pass | 3871 | 3846 | -14% | -15% | 3752 | -18% | -41% | 3283 | -29% | -52% | 15% of 3852 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3072 | 3043 | -15% | -48% | 2962 | -26% | -59% | 2536 | -39% | -64% | 16% of 3047 | +110% |
| yes | 2278 | 2271 | -7% | -0% | 2227 | -13% | -3% | 2039 | -17% | -5% | 15% of 2274 | +40952% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3178 | 3147 | -12% | -40% | 3059 | -24% | -56% | 2622 | -37% | -62% | 19% of 3154 | +107% |
| yes | 2158 | 2153 | -10% | -1% | 2116 | -16% | -3% | 1939 | -18% | -6% | 11% of 2153 | +43098% |
