# Coin tracker

Updated 2026-12-06 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5832 (each once, at first sight)
- Scam filter: 4221 pass, 1611 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1019 | 1012 | -8% | -8% | 967 | -32% | -31% | 847 | -39% | -49% | 35% of 1016 | +65% |
| jup_trend | 2256 | 2252 | -10% | -1% | 2231 | -16% | -3% | 2113 | -20% | -7% | 11% of 2252 | +40879% |
| soltracker | 2704 | 2689 | -15% | -50% | 2621 | -25% | -59% | 2337 | -38% | -64% | 14% of 2692 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5832 | 5806 | -12% | -11% | 5677 | -22% | -37% | 5166 | -30% | -51% | 16% of 5813 | +16122% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1611 | 1605 | -5% | -2% | 1564 | -28% | -18% | 1433 | -30% | -33% | 18% of 1606 | +58299% |
| pass | 4221 | 4201 | -15% | -18% | 4113 | -19% | -42% | 3733 | -30% | -52% | 16% of 4207 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3427 | 3411 | -16% | -47% | 3312 | -28% | -59% | 2943 | -39% | -64% | 17% of 3415 | +107% |
| yes | 2405 | 2395 | -7% | -0% | 2365 | -14% | -3% | 2223 | -18% | -6% | 16% of 2398 | +38565% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3562 | 3540 | -13% | -40% | 3432 | -26% | -56% | 3039 | -37% | -61% | 20% of 3547 | +104% |
| yes | 2256 | 2252 | -10% | -1% | 2231 | -16% | -3% | 2113 | -20% | -7% | 11% of 2252 | +40879% |
