# Coin tracker

Updated 2026-12-05 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5338 (each once, at first sight)
- Scam filter: 3861 pass, 1477 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 881 | 873 | -6% | -7% | 850 | -32% | -29% | 744 | -42% | -52% | 34% of 877 | +66% |
| jup_trend | 2156 | 2152 | -10% | -1% | 2116 | -16% | -3% | 1935 | -18% | -6% | 11% of 2152 | +43098% |
| soltracker | 2433 | 2411 | -14% | -50% | 2348 | -24% | -59% | 2011 | -37% | -64% | 14% of 2414 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5338 | 5304 | -11% | -9% | 5183 | -21% | -35% | 4568 | -29% | -50% | 16% of 5311 | +17652% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1477 | 1465 | -5% | -2% | 1437 | -27% | -15% | 1290 | -30% | -28% | 17% of 1466 | +63442% |
| pass | 3861 | 3839 | -14% | -15% | 3746 | -18% | -41% | 3278 | -29% | -52% | 15% of 3845 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3062 | 3034 | -15% | -48% | 2956 | -26% | -59% | 2534 | -39% | -64% | 16% of 3038 | +110% |
| yes | 2276 | 2270 | -7% | -0% | 2227 | -13% | -3% | 2034 | -17% | -5% | 15% of 2273 | +40952% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3168 | 3138 | -12% | -40% | 3053 | -24% | -56% | 2619 | -37% | -62% | 19% of 3145 | +107% |
| yes | 2156 | 2152 | -10% | -1% | 2116 | -16% | -3% | 1935 | -18% | -6% | 11% of 2152 | +43098% |
