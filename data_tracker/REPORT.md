# Coin tracker

Updated 2026-12-05 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5417 (each once, at first sight)
- Scam filter: 3916 pass, 1501 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 899 | 889 | -6% | -7% | 865 | -31% | -28% | 789 | -41% | -52% | 34% of 893 | +65% |
| jup_trend | 2176 | 2165 | -10% | -1% | 2128 | -16% | -3% | 1957 | -19% | -6% | 11% of 2165 | +42856% |
| soltracker | 2476 | 2461 | -14% | -50% | 2376 | -24% | -59% | 2069 | -37% | -64% | 14% of 2464 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5417 | 5382 | -12% | -9% | 5238 | -21% | -35% | 4687 | -29% | -50% | 16% of 5389 | +17467% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1501 | 1488 | -5% | -2% | 1443 | -27% | -15% | 1321 | -29% | -31% | 17% of 1489 | +63178% |
| pass | 3916 | 3894 | -14% | -15% | 3795 | -18% | -41% | 3366 | -29% | -52% | 15% of 3900 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3115 | 3095 | -15% | -48% | 2994 | -27% | -59% | 2621 | -39% | -64% | 16% of 3099 | +109% |
| yes | 2302 | 2287 | -7% | -0% | 2244 | -13% | -3% | 2066 | -17% | -6% | 15% of 2290 | +40642% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3227 | 3203 | -12% | -40% | 3096 | -24% | -56% | 2716 | -37% | -62% | 19% of 3210 | +106% |
| yes | 2176 | 2165 | -10% | -1% | 2128 | -16% | -3% | 1957 | -19% | -6% | 11% of 2165 | +42856% |
