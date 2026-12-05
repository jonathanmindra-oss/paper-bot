# Coin tracker

Updated 2026-12-05 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5234 (each once, at first sight)
- Scam filter: 3791 pass, 1443 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 868 | 853 | -6% | -7% | 841 | -32% | -30% | 711 | -42% | -52% | 34% of 857 | +67% |
| jup_trend | 2124 | 2121 | -10% | -1% | 2091 | -16% | -3% | 1922 | -18% | -6% | 11% of 2121 | +43613% |
| soltracker | 2373 | 2359 | -13% | -50% | 2302 | -24% | -59% | 1946 | -37% | -64% | 14% of 2362 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5234 | 5202 | -11% | -9% | 5103 | -21% | -35% | 4459 | -29% | -49% | 16% of 5209 | +17927% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1443 | 1439 | -5% | -2% | 1422 | -27% | -15% | 1262 | -30% | -27% | 17% of 1440 | +64110% |
| pass | 3791 | 3763 | -14% | -15% | 3681 | -18% | -41% | 3197 | -28% | -52% | 15% of 3769 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2991 | 2970 | -15% | -48% | 2904 | -27% | -59% | 2448 | -39% | -64% | 16% of 2974 | +110% |
| yes | 2243 | 2232 | -7% | -0% | 2199 | -13% | -3% | 2011 | -16% | -5% | 15% of 2235 | +41473% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3096 | 3067 | -12% | -40% | 2998 | -24% | -56% | 2523 | -37% | -62% | 19% of 3074 | +107% |
| yes | 2124 | 2121 | -10% | -1% | 2091 | -16% | -3% | 1922 | -18% | -6% | 11% of 2121 | +43613% |
