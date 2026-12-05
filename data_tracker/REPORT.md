# Coin tracker

Updated 2026-12-05 11:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5261 (each once, at first sight)
- Scam filter: 3814 pass, 1447 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 875 | 864 | -6% | -7% | 842 | -32% | -30% | 719 | -42% | -52% | 34% of 868 | +67% |
| jup_trend | 2130 | 2127 | -10% | -1% | 2098 | -16% | -3% | 1929 | -18% | -6% | 11% of 2127 | +43467% |
| soltracker | 2388 | 2370 | -14% | -50% | 2321 | -24% | -59% | 1978 | -37% | -64% | 14% of 2373 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5261 | 5230 | -11% | -9% | 5130 | -21% | -35% | 4506 | -29% | -49% | 16% of 5237 | +17833% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1447 | 1442 | -5% | -2% | 1425 | -27% | -15% | 1276 | -30% | -27% | 17% of 1443 | +63976% |
| pass | 3814 | 3788 | -14% | -15% | 3705 | -19% | -41% | 3230 | -29% | -52% | 15% of 3794 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3010 | 2987 | -15% | -48% | 2927 | -27% | -59% | 2485 | -39% | -64% | 16% of 2991 | +109% |
| yes | 2251 | 2243 | -7% | -0% | 2203 | -13% | -3% | 2021 | -17% | -5% | 15% of 2246 | +41398% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3117 | 3089 | -12% | -40% | 3018 | -25% | -56% | 2563 | -37% | -62% | 19% of 3096 | +107% |
| yes | 2130 | 2127 | -10% | -1% | 2098 | -16% | -3% | 1929 | -18% | -6% | 11% of 2127 | +43467% |
