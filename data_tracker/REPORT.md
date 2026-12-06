# Coin tracker

Updated 2026-12-06 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5773 (each once, at first sight)
- Scam filter: 4179 pass, 1594 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1006 | 988 | -8% | -8% | 944 | -32% | -30% | 841 | -39% | -49% | 35% of 992 | +64% |
| jup_trend | 2246 | 2241 | -10% | -1% | 2212 | -16% | -3% | 2091 | -20% | -7% | 11% of 2241 | +41230% |
| soltracker | 2666 | 2651 | -15% | -49% | 2563 | -25% | -59% | 2302 | -38% | -64% | 14% of 2654 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5773 | 5737 | -12% | -10% | 5580 | -21% | -36% | 5103 | -30% | -51% | 16% of 5744 | +16401% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1594 | 1587 | -5% | -2% | 1537 | -28% | -17% | 1422 | -30% | -33% | 18% of 1588 | +59320% |
| pass | 4179 | 4150 | -15% | -17% | 4043 | -19% | -42% | 3681 | -30% | -52% | 16% of 4156 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3380 | 3355 | -16% | -47% | 3238 | -27% | -59% | 2904 | -39% | -64% | 17% of 3359 | +107% |
| yes | 2393 | 2382 | -7% | -0% | 2342 | -13% | -3% | 2199 | -18% | -6% | 16% of 2385 | +38943% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3513 | 3482 | -13% | -40% | 3354 | -25% | -56% | 2998 | -37% | -61% | 19% of 3489 | +104% |
| yes | 2246 | 2241 | -10% | -1% | 2212 | -16% | -3% | 2091 | -20% | -7% | 11% of 2241 | +41230% |
