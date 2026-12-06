# Coin tracker

Updated 2026-12-06 02:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5724 (each once, at first sight)
- Scam filter: 4140 pass, 1584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 987 | 968 | -8% | -8% | 933 | -32% | -29% | 836 | -40% | -49% | 34% of 972 | +65% |
| jup_trend | 2237 | 2233 | -10% | -1% | 2201 | -16% | -3% | 2082 | -20% | -6% | 11% of 2233 | +41435% |
| soltracker | 2642 | 2620 | -15% | -49% | 2535 | -25% | -59% | 2278 | -38% | -64% | 14% of 2623 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5724 | 5679 | -12% | -10% | 5531 | -21% | -36% | 5066 | -30% | -51% | 16% of 5686 | +16546% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1584 | 1566 | -5% | -2% | 1522 | -28% | -16% | 1411 | -30% | -31% | 17% of 1567 | +59903% |
| pass | 4140 | 4113 | -15% | -17% | 4009 | -19% | -42% | 3655 | -30% | -52% | 16% of 4119 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3346 | 3311 | -16% | -47% | 3203 | -27% | -59% | 2873 | -39% | -64% | 17% of 3315 | +107% |
| yes | 2378 | 2368 | -7% | -0% | 2328 | -13% | -3% | 2193 | -18% | -6% | 15% of 2371 | +39177% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3473 | 3432 | -13% | -40% | 3316 | -25% | -56% | 2970 | -37% | -62% | 19% of 3439 | +105% |
| yes | 2237 | 2233 | -10% | -1% | 2201 | -16% | -3% | 2082 | -20% | -6% | 11% of 2233 | +41435% |
