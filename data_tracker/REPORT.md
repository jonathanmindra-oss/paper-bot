# Coin tracker

Updated 2026-12-05 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5351 (each once, at first sight)
- Scam filter: 3871 pass, 1480 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 884 | 875 | -6% | -7% | 850 | -32% | -29% | 749 | -42% | -52% | 34% of 879 | +66% |
| jup_trend | 2158 | 2155 | -10% | -1% | 2116 | -16% | -3% | 1940 | -18% | -6% | 11% of 2155 | +43098% |
| soltracker | 2442 | 2419 | -14% | -50% | 2354 | -24% | -59% | 2011 | -37% | -64% | 14% of 2422 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5351 | 5317 | -11% | -9% | 5189 | -21% | -35% | 4577 | -29% | -50% | 16% of 5324 | +17632% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1480 | 1468 | -5% | -2% | 1437 | -27% | -15% | 1292 | -30% | -28% | 17% of 1469 | +63442% |
| pass | 3871 | 3849 | -14% | -15% | 3752 | -18% | -41% | 3285 | -29% | -52% | 15% of 3855 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3073 | 3046 | -15% | -48% | 2962 | -26% | -59% | 2537 | -39% | -64% | 16% of 3050 | +110% |
| yes | 2278 | 2271 | -7% | -0% | 2227 | -13% | -3% | 2040 | -17% | -5% | 15% of 2274 | +40952% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3179 | 3148 | -12% | -40% | 3059 | -24% | -56% | 2623 | -37% | -62% | 19% of 3155 | +107% |
| yes | 2158 | 2155 | -10% | -1% | 2116 | -16% | -3% | 1940 | -18% | -6% | 11% of 2155 | +43098% |
