# Coin tracker

Updated 2026-12-05 08:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5181 (each once, at first sight)
- Scam filter: 3745 pass, 1436 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 853 | 847 | -6% | -7% | 832 | -32% | -31% | 689 | -42% | -56% | 35% of 851 | +67% |
| jup_trend | 2115 | 2111 | -10% | -1% | 2076 | -15% | -3% | 1913 | -18% | -6% | 11% of 2111 | +43927% |
| soltracker | 2344 | 2330 | -14% | -50% | 2268 | -24% | -59% | 1910 | -37% | -64% | 14% of 2333 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5181 | 5157 | -11% | -9% | 5046 | -21% | -34% | 4392 | -28% | -49% | 16% of 5164 | +18128% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1436 | 1432 | -5% | -2% | 1407 | -27% | -15% | 1250 | -30% | -26% | 17% of 1433 | +64792% |
| pass | 3745 | 3725 | -14% | -15% | 3639 | -18% | -41% | 3142 | -28% | -51% | 15% of 3731 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2952 | 2936 | -15% | -48% | 2861 | -27% | -59% | 2400 | -39% | -64% | 16% of 2940 | +110% |
| yes | 2229 | 2221 | -7% | -0% | 2185 | -13% | -3% | 1992 | -16% | -5% | 15% of 2224 | +41738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3052 | 3032 | -12% | -40% | 2956 | -24% | -56% | 2465 | -37% | -62% | 19% of 3039 | +108% |
| yes | 2115 | 2111 | -10% | -1% | 2076 | -15% | -3% | 1913 | -18% | -6% | 11% of 2111 | +43927% |
