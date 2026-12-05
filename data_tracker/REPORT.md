# Coin tracker

Updated 2026-12-05 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5285 (each once, at first sight)
- Scam filter: 3830 pass, 1455 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 877 | 870 | -6% | -7% | 847 | -32% | -30% | 725 | -42% | -52% | 34% of 874 | +66% |
| jup_trend | 2134 | 2130 | -10% | -1% | 2108 | -15% | -3% | 1932 | -18% | -6% | 11% of 2130 | +43262% |
| soltracker | 2406 | 2385 | -14% | -50% | 2326 | -24% | -59% | 1988 | -37% | -64% | 14% of 2388 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5285 | 5253 | -11% | -9% | 5150 | -21% | -35% | 4524 | -29% | -49% | 16% of 5260 | +17764% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1455 | 1446 | -5% | -2% | 1430 | -27% | -15% | 1279 | -30% | -27% | 17% of 1447 | +63752% |
| pass | 3830 | 3807 | -14% | -15% | 3720 | -18% | -41% | 3245 | -29% | -52% | 15% of 3813 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3029 | 3006 | -15% | -47% | 2932 | -27% | -59% | 2497 | -39% | -64% | 16% of 3010 | +109% |
| yes | 2256 | 2247 | -7% | -0% | 2218 | -13% | -3% | 2027 | -17% | -5% | 15% of 2250 | +41118% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3137 | 3109 | -12% | -40% | 3028 | -25% | -56% | 2578 | -37% | -62% | 19% of 3116 | +107% |
| yes | 2134 | 2130 | -10% | -1% | 2108 | -15% | -3% | 1932 | -18% | -6% | 11% of 2130 | +43262% |
