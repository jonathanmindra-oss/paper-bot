# Coin tracker

Updated 2026-12-05 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5150 (each once, at first sight)
- Scam filter: 3721 pass, 1429 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 847 | 841 | -6% | -7% | 825 | -32% | -32% | 676 | -43% | -57% | 34% of 845 | +68% |
| jup_trend | 2106 | 2095 | -10% | -1% | 2065 | -16% | -3% | 1907 | -18% | -5% | 11% of 2095 | +44160% |
| soltracker | 2328 | 2317 | -13% | -50% | 2232 | -23% | -59% | 1879 | -36% | -64% | 14% of 2320 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5150 | 5122 | -11% | -9% | 4993 | -20% | -34% | 4342 | -28% | -49% | 16% of 5129 | +18320% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1429 | 1425 | -5% | -2% | 1398 | -27% | -13% | 1236 | -29% | -25% | 17% of 1426 | +65208% |
| pass | 3721 | 3697 | -14% | -15% | 3595 | -18% | -40% | 3106 | -28% | -51% | 15% of 3703 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2934 | 2920 | -15% | -48% | 2818 | -26% | -59% | 2359 | -39% | -64% | 16% of 2924 | +111% |
| yes | 2216 | 2202 | -7% | -0% | 2175 | -13% | -3% | 1983 | -16% | -5% | 15% of 2205 | +41929% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3030 | 3013 | -12% | -40% | 2914 | -24% | -56% | 2421 | -37% | -62% | 19% of 3020 | +109% |
| yes | 2106 | 2095 | -10% | -1% | 2065 | -16% | -3% | 1907 | -18% | -5% | 11% of 2095 | +44160% |
