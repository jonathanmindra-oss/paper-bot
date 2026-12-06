# Coin tracker

Updated 2026-12-06 08:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5854 (each once, at first sight)
- Scam filter: 4238 pass, 1616 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1025 | 1015 | -8% | -8% | 972 | -33% | -31% | 850 | -39% | -48% | 35% of 1019 | +65% |
| jup_trend | 2259 | 2255 | -10% | -1% | 2234 | -16% | -3% | 2115 | -20% | -7% | 11% of 2255 | +40825% |
| soltracker | 2719 | 2701 | -15% | -50% | 2630 | -25% | -59% | 2342 | -38% | -64% | 14% of 2704 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5854 | 5824 | -12% | -11% | 5694 | -22% | -37% | 5176 | -30% | -51% | 16% of 5831 | +16075% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1616 | 1610 | -5% | -2% | 1572 | -28% | -18% | 1435 | -30% | -33% | 18% of 1611 | +58003% |
| pass | 4238 | 4214 | -15% | -18% | 4122 | -20% | -42% | 3741 | -30% | -52% | 16% of 4220 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3446 | 3423 | -16% | -47% | 3324 | -28% | -59% | 2950 | -39% | -64% | 17% of 3427 | +106% |
| yes | 2408 | 2401 | -7% | -0% | 2370 | -14% | -3% | 2226 | -18% | -6% | 16% of 2404 | +38484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3581 | 3555 | -14% | -40% | 3446 | -26% | -56% | 3047 | -37% | -61% | 20% of 3562 | +104% |
| yes | 2259 | 2255 | -10% | -1% | 2234 | -16% | -3% | 2115 | -20% | -7% | 11% of 2255 | +40825% |
