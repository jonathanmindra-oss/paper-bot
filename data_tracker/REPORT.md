# Coin tracker

Updated 2026-12-06 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5872 (each once, at first sight)
- Scam filter: 4247 pass, 1625 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1030 | 1022 | -8% | -8% | 985 | -33% | -32% | 850 | -39% | -48% | 35% of 1026 | +66% |
| jup_trend | 2264 | 2259 | -10% | -1% | 2240 | -16% | -3% | 2117 | -20% | -7% | 11% of 2259 | +40715% |
| soltracker | 2727 | 2716 | -15% | -50% | 2647 | -25% | -59% | 2354 | -38% | -64% | 14% of 2719 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5872 | 5848 | -12% | -11% | 5729 | -22% | -37% | 5190 | -30% | -51% | 16% of 5855 | +15977% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1625 | 1616 | -5% | -2% | 1585 | -28% | -18% | 1437 | -30% | -33% | 18% of 1617 | +57529% |
| pass | 4247 | 4232 | -15% | -18% | 4144 | -20% | -42% | 3753 | -30% | -52% | 16% of 4238 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3456 | 3442 | -16% | -47% | 3349 | -28% | -59% | 2962 | -39% | -64% | 17% of 3446 | +106% |
| yes | 2416 | 2406 | -7% | -0% | 2380 | -14% | -3% | 2228 | -18% | -6% | 16% of 2409 | +38323% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3594 | 3575 | -14% | -40% | 3475 | -26% | -56% | 3059 | -37% | -61% | 20% of 3582 | +104% |
| yes | 2264 | 2259 | -10% | -1% | 2240 | -16% | -3% | 2117 | -20% | -7% | 11% of 2259 | +40715% |
