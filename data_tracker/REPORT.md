# Coin tracker

Updated 2026-12-05 07:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5180 (each once, at first sight)
- Scam filter: 3744 pass, 1436 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 853 | 847 | -6% | -7% | 832 | -32% | -31% | 686 | -42% | -56% | 35% of 851 | +67% |
| jup_trend | 2114 | 2111 | -10% | -1% | 2074 | -15% | -3% | 1913 | -18% | -6% | 11% of 2111 | +43970% |
| soltracker | 2344 | 2330 | -14% | -50% | 2259 | -24% | -59% | 1910 | -37% | -64% | 14% of 2333 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5180 | 5157 | -11% | -9% | 5035 | -21% | -34% | 4389 | -29% | -49% | 16% of 5164 | +18168% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1436 | 1432 | -5% | -2% | 1406 | -27% | -15% | 1250 | -30% | -26% | 17% of 1433 | +64838% |
| pass | 3744 | 3725 | -14% | -15% | 3629 | -18% | -40% | 3139 | -28% | -51% | 15% of 3731 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2952 | 2936 | -15% | -48% | 2852 | -26% | -59% | 2398 | -39% | -64% | 16% of 2940 | +110% |
| yes | 2228 | 2221 | -7% | -0% | 2183 | -13% | -3% | 1991 | -16% | -5% | 15% of 2224 | +41776% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3052 | 3032 | -12% | -40% | 2947 | -24% | -56% | 2462 | -37% | -62% | 19% of 3039 | +108% |
| yes | 2114 | 2111 | -10% | -1% | 2074 | -15% | -3% | 1913 | -18% | -6% | 11% of 2111 | +43970% |
