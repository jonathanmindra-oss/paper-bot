# Coin tracker

Updated 2027-01-02 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22169 (each once, at first sight)
- Scam filter: 15146 pass, 7023 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5678 | 5671 | -18% | -13% | 5656 | -32% | -46% | 5543 | -36% | -63% | 24% of 5671 | +16845% |
| soltracker | 15602 | 15557 | -19% | -50% | 15452 | -32% | -59% | 15084 | -37% | -63% | 15% of 15564 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22169 | 22113 | -18% | -43% | 21993 | -32% | -57% | 21521 | -36% | -63% | 18% of 22124 | +4405% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7023 | 7002 | -15% | -40% | 6960 | -40% | -60% | 6810 | -43% | -65% | 23% of 7006 | +13185% |
| pass | 15146 | 15111 | -20% | -44% | 15033 | -28% | -56% | 14711 | -33% | -62% | 17% of 15118 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17332 | 17285 | -20% | -50% | 17174 | -34% | -60% | 16788 | -38% | -64% | 17% of 17293 | +98% |
| yes | 4837 | 4828 | -11% | -2% | 4819 | -25% | -13% | 4733 | -28% | -25% | 26% of 4831 | +19754% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16456 | 16407 | -18% | -48% | 16302 | -32% | -58% | 15952 | -36% | -63% | 17% of 16418 | +99% |
| yes | 5678 | 5671 | -18% | -13% | 5656 | -32% | -46% | 5543 | -36% | -63% | 24% of 5671 | +16845% |
