# Coin tracker

Updated 2026-12-07 16:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6675 (each once, at first sight)
- Scam filter: 4852 pass, 1823 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1214 | -32% | -27% | 1080 | -40% | -50% | 35% of 1242 | +64% |
| jup_trend | 2444 | 2437 | -11% | -1% | 2409 | -16% | -4% | 2288 | -19% | -7% | 12% of 2437 | +37865% |
| soltracker | 3156 | 3129 | -15% | -48% | 3099 | -28% | -60% | 2808 | -40% | -64% | 15% of 3132 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6675 | 6637 | -12% | -12% | 6557 | -24% | -41% | 6024 | -31% | -52% | 18% of 6644 | +13971% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1823 | 1810 | -5% | -2% | 1788 | -31% | -26% | 1675 | -32% | -40% | 20% of 1811 | +51017% |
| pass | 4852 | 4827 | -15% | -19% | 4769 | -21% | -44% | 4349 | -30% | -53% | 17% of 4833 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4063 | 4036 | -16% | -46% | 3980 | -29% | -59% | 3582 | -39% | -64% | 17% of 4040 | +104% |
| yes | 2612 | 2601 | -7% | -0% | 2577 | -15% | -3% | 2442 | -19% | -6% | 18% of 2604 | +35397% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4217 | 4186 | -13% | -38% | 4134 | -28% | -56% | 3722 | -39% | -61% | 21% of 4193 | +101% |
| yes | 2444 | 2437 | -11% | -1% | 2409 | -16% | -4% | 2288 | -19% | -7% | 12% of 2437 | +37865% |
