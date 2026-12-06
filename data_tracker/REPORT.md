# Coin tracker

Updated 2026-12-06 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5653 (each once, at first sight)
- Scam filter: 4096 pass, 1557 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 960 | 947 | -8% | -7% | 911 | -32% | -29% | 825 | -40% | -50% | 34% of 951 | +65% |
| jup_trend | 2227 | 2221 | -10% | -1% | 2180 | -15% | -3% | 2066 | -20% | -6% | 11% of 2221 | +41834% |
| soltracker | 2607 | 2588 | -15% | -49% | 2499 | -24% | -59% | 2232 | -37% | -64% | 14% of 2591 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5653 | 5615 | -12% | -10% | 5454 | -21% | -36% | 4994 | -30% | -50% | 16% of 5622 | +16779% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1557 | 1548 | -6% | -2% | 1508 | -28% | -15% | 1399 | -29% | -31% | 17% of 1549 | +60459% |
| pass | 4096 | 4067 | -14% | -16% | 3946 | -18% | -42% | 3595 | -30% | -52% | 15% of 4073 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3292 | 3264 | -16% | -47% | 3149 | -27% | -59% | 2818 | -39% | -64% | 16% of 3268 | +108% |
| yes | 2361 | 2351 | -7% | -0% | 2305 | -13% | -3% | 2176 | -18% | -6% | 15% of 2354 | +39567% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3412 | 3380 | -13% | -40% | 3260 | -25% | -56% | 2914 | -37% | -62% | 19% of 3387 | +106% |
| yes | 2227 | 2221 | -10% | -1% | 2180 | -15% | -3% | 2066 | -20% | -6% | 11% of 2221 | +41834% |
