# Coin tracker

Updated 2026-12-29 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19591 (each once, at first sight)
- Scam filter: 13417 pass, 6174 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5099 | 5095 | -18% | -10% | 5071 | -31% | -36% | 4970 | -34% | -52% | 22% of 5095 | +18777% |
| soltracker | 13575 | 13544 | -19% | -51% | 13458 | -33% | -60% | 13055 | -36% | -64% | 16% of 13551 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19591 | 19552 | -18% | -43% | 19443 | -32% | -58% | 18948 | -35% | -63% | 18% of 19563 | +4971% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6174 | 6162 | -14% | -40% | 6124 | -40% | -61% | 5939 | -42% | -65% | 23% of 6166 | +14973% |
| pass | 13417 | 13390 | -20% | -44% | 13319 | -28% | -56% | 13009 | -32% | -62% | 16% of 13397 | +370% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15170 | 15138 | -20% | -51% | 15047 | -34% | -61% | 14615 | -38% | -65% | 17% of 15146 | +100% |
| yes | 4421 | 4414 | -11% | -2% | 4396 | -24% | -10% | 4333 | -27% | -20% | 24% of 4417 | +21646% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14466 | 14431 | -18% | -49% | 14346 | -32% | -59% | 13952 | -36% | -63% | 17% of 14442 | +100% |
| yes | 5099 | 5095 | -18% | -10% | 5071 | -31% | -36% | 4970 | -34% | -52% | 22% of 5095 | +18777% |
