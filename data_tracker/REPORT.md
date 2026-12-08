# Coin tracker

Updated 2026-12-08 06:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7024 (each once, at first sight)
- Scam filter: 5134 pass, 1890 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1175 | -39% | -47% | 36% of 1242 | +63% |
| jup_trend | 2552 | 2547 | -11% | -1% | 2517 | -18% | -4% | 2399 | -20% | -8% | 13% of 2547 | +36244% |
| soltracker | 3404 | 3385 | -16% | -48% | 3314 | -29% | -59% | 3055 | -40% | -64% | 15% of 3388 | +112% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7024 | 6996 | -13% | -15% | 6898 | -24% | -42% | 6465 | -31% | -52% | 18% of 7003 | +13284% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1890 | 1886 | -5% | -2% | 1863 | -31% | -27% | 1775 | -32% | -45% | 20% of 1887 | +48967% |
| pass | 5134 | 5110 | -16% | -21% | 5035 | -22% | -45% | 4690 | -31% | -53% | 17% of 5116 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4346 | 4326 | -16% | -46% | 4242 | -29% | -58% | 3907 | -39% | -64% | 17% of 4330 | +102% |
| yes | 2678 | 2670 | -7% | -0% | 2656 | -16% | -3% | 2558 | -20% | -7% | 19% of 2673 | +34348% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4458 | 4435 | -14% | -38% | 4367 | -28% | -55% | 4052 | -38% | -61% | 20% of 4442 | +99% |
| yes | 2552 | 2547 | -11% | -1% | 2517 | -18% | -4% | 2399 | -20% | -8% | 13% of 2547 | +36244% |
