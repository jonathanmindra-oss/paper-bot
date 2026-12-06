# Coin tracker

Updated 2026-12-06 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5703 (each once, at first sight)
- Scam filter: 4128 pass, 1575 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 978 | 967 | -8% | -8% | 932 | -32% | -29% | 833 | -40% | -49% | 34% of 971 | +65% |
| jup_trend | 2235 | 2231 | -10% | -1% | 2198 | -16% | -3% | 2078 | -20% | -6% | 11% of 2231 | +41492% |
| soltracker | 2632 | 2614 | -15% | -49% | 2535 | -25% | -59% | 2268 | -38% | -64% | 14% of 2617 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5703 | 5670 | -12% | -10% | 5527 | -21% | -36% | 5049 | -30% | -51% | 16% of 5677 | +16558% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1575 | 1562 | -6% | -2% | 1522 | -28% | -16% | 1407 | -29% | -31% | 17% of 1563 | +59903% |
| pass | 4128 | 4108 | -15% | -17% | 4005 | -19% | -42% | 3642 | -30% | -52% | 16% of 4114 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3328 | 3305 | -16% | -47% | 3202 | -27% | -59% | 2862 | -39% | -64% | 17% of 3309 | +107% |
| yes | 2375 | 2365 | -7% | -0% | 2325 | -13% | -3% | 2187 | -18% | -6% | 15% of 2368 | +39227% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3454 | 3425 | -13% | -40% | 3315 | -25% | -56% | 2957 | -37% | -62% | 19% of 3432 | +105% |
| yes | 2235 | 2231 | -10% | -1% | 2198 | -16% | -3% | 2078 | -20% | -6% | 11% of 2231 | +41492% |
