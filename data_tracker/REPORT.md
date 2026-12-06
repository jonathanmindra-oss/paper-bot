# Coin tracker

Updated 2026-12-06 09:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5887 (each once, at first sight)
- Scam filter: 4256 pass, 1631 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1032 | 1023 | -8% | -8% | 990 | -33% | -32% | 860 | -39% | -47% | 35% of 1027 | +66% |
| jup_trend | 2265 | 2262 | -10% | -1% | 2241 | -16% | -3% | 2123 | -20% | -6% | 11% of 2262 | +40697% |
| soltracker | 2739 | 2724 | -15% | -50% | 2652 | -26% | -59% | 2364 | -38% | -64% | 14% of 2727 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5887 | 5860 | -12% | -11% | 5740 | -22% | -37% | 5216 | -30% | -51% | 16% of 5867 | +15946% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1631 | 1621 | -5% | -2% | 1588 | -28% | -19% | 1440 | -30% | -32% | 18% of 1622 | +57420% |
| pass | 4256 | 4239 | -15% | -18% | 4152 | -20% | -42% | 3776 | -30% | -52% | 16% of 4245 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3469 | 3451 | -16% | -47% | 3357 | -28% | -59% | 2979 | -40% | -64% | 17% of 3455 | +106% |
| yes | 2418 | 2409 | -7% | -0% | 2383 | -14% | -3% | 2237 | -18% | -6% | 16% of 2412 | +38274% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3608 | 3584 | -14% | -40% | 3485 | -26% | -56% | 3079 | -37% | -61% | 20% of 3591 | +104% |
| yes | 2265 | 2262 | -10% | -1% | 2241 | -16% | -3% | 2123 | -20% | -6% | 11% of 2262 | +40697% |
