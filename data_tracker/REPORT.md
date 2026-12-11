# Coin tracker

Updated 2026-12-11 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8650 (each once, at first sight)
- Scam filter: 6371 pass, 2279 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2932 | 2921 | -13% | -1% | 2875 | -21% | -6% | 2776 | -24% | -11% | 15% of 2921 | +31741% |
| soltracker | 4674 | 4650 | -16% | -49% | 4519 | -29% | -60% | 4158 | -32% | -64% | 15% of 4653 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8650 | 8612 | -14% | -23% | 8439 | -26% | -50% | 7987 | -29% | -56% | 18% of 8619 | +10875% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2279 | 2275 | -7% | -5% | 2234 | -33% | -42% | 2130 | -34% | -55% | 22% of 2276 | +40857% |
| pass | 6371 | 6337 | -17% | -30% | 6205 | -23% | -50% | 5857 | -28% | -56% | 16% of 6343 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5721 | 5692 | -18% | -48% | 5548 | -30% | -60% | 5159 | -33% | -64% | 17% of 5696 | +100% |
| yes | 2929 | 2920 | -8% | -1% | 2891 | -18% | -4% | 2828 | -22% | -8% | 20% of 2923 | +31561% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5692 | 5665 | -15% | -42% | 5538 | -29% | -57% | 5185 | -32% | -61% | 19% of 5672 | +98% |
| yes | 2932 | 2921 | -13% | -1% | 2875 | -21% | -6% | 2776 | -24% | -11% | 15% of 2921 | +31741% |
