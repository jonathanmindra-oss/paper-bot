# Coin tracker

Updated 2026-12-31 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21081 (each once, at first sight)
- Scam filter: 14384 pass, 6697 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5439 | 5434 | -18% | -12% | 5403 | -32% | -43% | 5305 | -35% | -59% | 23% of 5434 | +17629% |
| soltracker | 14741 | 14720 | -19% | -50% | 14645 | -33% | -59% | 14328 | -37% | -64% | 15% of 14727 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21081 | 21051 | -18% | -44% | 20946 | -32% | -58% | 20538 | -36% | -63% | 18% of 21062 | +4620% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6697 | 6692 | -15% | -41% | 6657 | -40% | -60% | 6528 | -43% | -65% | 23% of 6696 | +13782% |
| pass | 14384 | 14359 | -20% | -44% | 14289 | -28% | -56% | 14010 | -33% | -62% | 16% of 14366 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16417 | 16392 | -20% | -51% | 16309 | -34% | -60% | 15972 | -38% | -65% | 17% of 16400 | +99% |
| yes | 4664 | 4659 | -11% | -2% | 4637 | -24% | -12% | 4566 | -27% | -22% | 25% of 4662 | +20525% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15616 | 15591 | -18% | -48% | 15517 | -32% | -58% | 15207 | -36% | -63% | 17% of 15602 | +99% |
| yes | 5439 | 5434 | -18% | -12% | 5403 | -32% | -43% | 5305 | -35% | -59% | 23% of 5434 | +17629% |
