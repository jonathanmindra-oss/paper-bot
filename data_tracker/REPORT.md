# Coin tracker

Updated 2026-12-05 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5226 (each once, at first sight)
- Scam filter: 3784 pass, 1442 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 868 | 850 | -6% | -7% | 841 | -32% | -30% | 703 | -42% | -54% | 35% of 854 | +67% |
| jup_trend | 2123 | 2117 | -10% | -1% | 2089 | -16% | -3% | 1921 | -18% | -6% | 11% of 2117 | +43655% |
| soltracker | 2366 | 2353 | -13% | -50% | 2302 | -24% | -59% | 1946 | -37% | -64% | 14% of 2356 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5226 | 5189 | -11% | -9% | 5101 | -21% | -35% | 4450 | -29% | -49% | 16% of 5196 | +17934% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1442 | 1437 | -5% | -2% | 1422 | -27% | -15% | 1261 | -30% | -27% | 17% of 1438 | +64110% |
| pass | 3784 | 3752 | -14% | -15% | 3679 | -18% | -41% | 3189 | -28% | -52% | 15% of 3758 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2984 | 2961 | -15% | -48% | 2902 | -27% | -59% | 2443 | -39% | -64% | 16% of 2965 | +110% |
| yes | 2242 | 2228 | -7% | -0% | 2199 | -13% | -3% | 2007 | -16% | -5% | 15% of 2231 | +41473% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3089 | 3058 | -12% | -40% | 2998 | -24% | -56% | 2515 | -37% | -62% | 19% of 3065 | +107% |
| yes | 2123 | 2117 | -10% | -1% | 2089 | -16% | -3% | 1921 | -18% | -6% | 11% of 2117 | +43655% |
