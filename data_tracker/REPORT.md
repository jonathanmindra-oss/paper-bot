# Coin tracker

Updated 2026-12-05 06:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5156 (each once, at first sight)
- Scam filter: 3725 pass, 1431 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 851 | 841 | -6% | -7% | 826 | -32% | -32% | 677 | -43% | -57% | 34% of 845 | +68% |
| jup_trend | 2108 | 2097 | -10% | -1% | 2067 | -16% | -3% | 1908 | -18% | -5% | 11% of 2097 | +44118% |
| soltracker | 2328 | 2320 | -13% | -50% | 2232 | -23% | -59% | 1879 | -36% | -64% | 14% of 2323 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5156 | 5127 | -11% | -9% | 4996 | -20% | -34% | 4344 | -28% | -49% | 16% of 5134 | +18309% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1431 | 1425 | -5% | -2% | 1399 | -27% | -14% | 1237 | -29% | -26% | 17% of 1426 | +65162% |
| pass | 3725 | 3702 | -14% | -15% | 3597 | -18% | -40% | 3107 | -28% | -51% | 15% of 3708 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2935 | 2925 | -15% | -48% | 2819 | -26% | -59% | 2360 | -39% | -64% | 16% of 2929 | +111% |
| yes | 2221 | 2202 | -7% | -0% | 2177 | -13% | -3% | 1984 | -16% | -5% | 15% of 2205 | +41890% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3034 | 3016 | -12% | -41% | 2915 | -24% | -56% | 2422 | -37% | -62% | 19% of 3023 | +108% |
| yes | 2108 | 2097 | -10% | -1% | 2067 | -16% | -3% | 1908 | -18% | -5% | 11% of 2097 | +44118% |
