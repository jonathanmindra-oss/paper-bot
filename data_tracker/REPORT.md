# Coin tracker

Updated 2026-12-07 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6278 (each once, at first sight)
- Scam filter: 4539 pass, 1739 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1132 | 1126 | -9% | -10% | 1100 | -34% | -36% | 955 | -39% | -47% | 35% of 1130 | +69% |
| jup_trend | 2360 | 2351 | -10% | -1% | 2304 | -15% | -3% | 2226 | -20% | -6% | 12% of 2351 | +39589% |
| soltracker | 2949 | 2928 | -15% | -49% | 2839 | -27% | -60% | 2605 | -39% | -64% | 15% of 2931 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6278 | 6242 | -12% | -12% | 6086 | -23% | -40% | 5645 | -30% | -51% | 17% of 6249 | +15047% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1739 | 1733 | -5% | -2% | 1692 | -30% | -23% | 1555 | -30% | -34% | 19% of 1734 | +53902% |
| pass | 4539 | 4509 | -15% | -19% | 4394 | -20% | -44% | 4090 | -30% | -53% | 16% of 4515 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3771 | 3745 | -16% | -47% | 3627 | -28% | -59% | 3288 | -39% | -64% | 17% of 3749 | +107% |
| yes | 2507 | 2497 | -7% | -0% | 2459 | -15% | -3% | 2357 | -18% | -6% | 17% of 2500 | +37094% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3904 | 3877 | -13% | -40% | 3768 | -27% | -56% | 3405 | -37% | -61% | 20% of 3884 | +104% |
| yes | 2360 | 2351 | -10% | -1% | 2304 | -15% | -3% | 2226 | -20% | -6% | 12% of 2351 | +39589% |
