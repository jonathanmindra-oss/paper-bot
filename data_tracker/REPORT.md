# Coin tracker

Updated 2026-12-05 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5131 (each once, at first sight)
- Scam filter: 3705 pass, 1426 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 841 | -6% | -7% | 819 | -33% | -34% | 672 | -43% | -59% | 34% of 845 | +68% |
| jup_trend | 2097 | 2091 | -10% | -1% | 2057 | -15% | -3% | 1901 | -18% | -5% | 11% of 2091 | +44332% |
| soltracker | 2320 | 2301 | -13% | -50% | 2212 | -23% | -59% | 1867 | -36% | -64% | 14% of 2304 | +124% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5131 | 5102 | -11% | -9% | 4959 | -20% | -34% | 4320 | -28% | -48% | 16% of 5109 | +18445% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1426 | 1422 | -5% | -2% | 1392 | -27% | -13% | 1233 | -29% | -26% | 17% of 1423 | +65489% |
| pass | 3705 | 3680 | -14% | -15% | 3567 | -18% | -40% | 3087 | -28% | -51% | 15% of 3686 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2926 | 2903 | -14% | -48% | 2792 | -26% | -59% | 2342 | -38% | -64% | 16% of 2907 | +111% |
| yes | 2205 | 2199 | -7% | -0% | 2167 | -13% | -3% | 1978 | -16% | -5% | 15% of 2202 | +42084% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3020 | 2997 | -12% | -40% | 2888 | -24% | -56% | 2405 | -37% | -62% | 19% of 3004 | +109% |
| yes | 2097 | 2091 | -10% | -1% | 2057 | -15% | -3% | 1901 | -18% | -5% | 11% of 2091 | +44332% |
