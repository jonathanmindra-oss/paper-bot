# Coin tracker

Updated 2026-12-05 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5360 (each once, at first sight)
- Scam filter: 3876 pass, 1484 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 889 | 876 | -6% | -7% | 850 | -32% | -29% | 756 | -41% | -52% | 34% of 880 | +66% |
| jup_trend | 2162 | 2155 | -10% | -1% | 2117 | -16% | -3% | 1942 | -18% | -6% | 11% of 2155 | +43078% |
| soltracker | 2442 | 2430 | -14% | -50% | 2354 | -24% | -59% | 2020 | -37% | -64% | 14% of 2433 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5360 | 5329 | -12% | -9% | 5190 | -21% | -35% | 4594 | -29% | -50% | 16% of 5336 | +17628% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1484 | 1475 | -5% | -2% | 1437 | -27% | -15% | 1299 | -29% | -28% | 17% of 1476 | +63442% |
| pass | 3876 | 3854 | -14% | -15% | 3753 | -18% | -41% | 3295 | -29% | -52% | 15% of 3860 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3076 | 3057 | -15% | -48% | 2962 | -26% | -59% | 2551 | -38% | -64% | 16% of 3061 | +110% |
| yes | 2284 | 2272 | -7% | -0% | 2228 | -13% | -3% | 2043 | -17% | -5% | 15% of 2275 | +40933% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3184 | 3160 | -12% | -40% | 3059 | -24% | -56% | 2638 | -37% | -62% | 19% of 3167 | +107% |
| yes | 2162 | 2155 | -10% | -1% | 2117 | -16% | -3% | 1942 | -18% | -6% | 11% of 2155 | +43078% |
