# Coin tracker

Updated 2026-12-28 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19171 (each once, at first sight)
- Scam filter: 13150 pass, 6021 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5002 | 4999 | -18% | -9% | 4983 | -30% | -34% | 4890 | -35% | -50% | 22% of 4999 | +18349% |
| soltracker | 13243 | 13204 | -19% | -51% | 13119 | -33% | -60% | 12745 | -36% | -64% | 16% of 13211 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19171 | 19126 | -18% | -44% | 19025 | -32% | -58% | 18566 | -35% | -63% | 18% of 19137 | +4879% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6021 | 6004 | -14% | -40% | 5970 | -40% | -61% | 5785 | -42% | -65% | 23% of 6008 | +15356% |
| pass | 13150 | 13122 | -20% | -44% | 13055 | -28% | -56% | 12781 | -32% | -61% | 16% of 13129 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14814 | 14773 | -20% | -51% | 14682 | -34% | -61% | 14289 | -37% | -65% | 17% of 14781 | +100% |
| yes | 4357 | 4353 | -11% | -2% | 4343 | -23% | -10% | 4277 | -28% | -19% | 24% of 4356 | +21038% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14143 | 14101 | -18% | -49% | 14016 | -32% | -59% | 13650 | -35% | -63% | 17% of 14112 | +100% |
| yes | 5002 | 4999 | -18% | -9% | 4983 | -30% | -34% | 4890 | -35% | -50% | 22% of 4999 | +18349% |
