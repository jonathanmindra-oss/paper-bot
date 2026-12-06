# Coin tracker

Updated 2026-12-06 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5720 (each once, at first sight)
- Scam filter: 4139 pass, 1581 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 983 | 968 | -8% | -8% | 932 | -32% | -29% | 836 | -40% | -49% | 34% of 972 | +65% |
| jup_trend | 2237 | 2232 | -10% | -1% | 2201 | -16% | -3% | 2079 | -20% | -6% | 11% of 2232 | +41435% |
| soltracker | 2642 | 2620 | -15% | -49% | 2535 | -25% | -59% | 2278 | -38% | -64% | 14% of 2623 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5720 | 5678 | -12% | -10% | 5530 | -21% | -36% | 5063 | -30% | -51% | 16% of 5685 | +16549% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1581 | 1565 | -6% | -2% | 1522 | -28% | -16% | 1410 | -30% | -32% | 17% of 1566 | +59903% |
| pass | 4139 | 4113 | -15% | -17% | 4008 | -19% | -42% | 3653 | -30% | -52% | 16% of 4119 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3343 | 3311 | -16% | -47% | 3202 | -27% | -59% | 2872 | -39% | -64% | 17% of 3315 | +107% |
| yes | 2377 | 2367 | -7% | -0% | 2328 | -13% | -3% | 2191 | -18% | -6% | 15% of 2370 | +39177% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3469 | 3432 | -13% | -40% | 3315 | -25% | -56% | 2970 | -37% | -62% | 19% of 3439 | +105% |
| yes | 2237 | 2232 | -10% | -1% | 2201 | -16% | -3% | 2079 | -20% | -6% | 11% of 2232 | +41435% |
