# Coin tracker

Updated 2026-12-05 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5536 (each once, at first sight)
- Scam filter: 4013 pass, 1523 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 936 | 922 | -7% | -7% | 877 | -31% | -28% | 807 | -41% | -51% | 34% of 926 | +65% |
| jup_trend | 2201 | 2192 | -10% | -1% | 2156 | -16% | -3% | 1993 | -19% | -6% | 11% of 2192 | +42299% |
| soltracker | 2537 | 2522 | -15% | -50% | 2431 | -24% | -59% | 2153 | -38% | -64% | 14% of 2525 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5536 | 5499 | -12% | -9% | 5332 | -21% | -35% | 4824 | -30% | -51% | 16% of 5506 | +17160% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1523 | 1519 | -6% | -2% | 1476 | -28% | -16% | 1352 | -30% | -32% | 17% of 1520 | +61767% |
| pass | 4013 | 3980 | -14% | -16% | 3856 | -18% | -41% | 3472 | -30% | -52% | 15% of 3986 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3205 | 3184 | -16% | -47% | 3059 | -27% | -59% | 2723 | -39% | -64% | 16% of 3188 | +108% |
| yes | 2331 | 2315 | -7% | -0% | 2273 | -13% | -3% | 2101 | -18% | -6% | 15% of 2318 | +40123% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3321 | 3293 | -13% | -40% | 3162 | -24% | -56% | 2817 | -37% | -62% | 19% of 3300 | +106% |
| yes | 2201 | 2192 | -10% | -1% | 2156 | -16% | -3% | 1993 | -19% | -6% | 11% of 2192 | +42299% |
