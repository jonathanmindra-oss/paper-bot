# Coin tracker

Updated 2026-12-29 06:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19627 (each once, at first sight)
- Scam filter: 13431 pass, 6196 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5106 | 5100 | -18% | -10% | 5081 | -31% | -36% | 4978 | -34% | -52% | 22% of 5100 | +18740% |
| soltracker | 13604 | 13580 | -19% | -51% | 13489 | -33% | -60% | 13070 | -36% | -64% | 16% of 13587 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19627 | 19593 | -18% | -44% | 19483 | -32% | -58% | 18971 | -35% | -63% | 18% of 19604 | +4961% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6196 | 6179 | -14% | -40% | 6140 | -40% | -61% | 5946 | -42% | -65% | 23% of 6183 | +14935% |
| pass | 13431 | 13414 | -20% | -44% | 13343 | -28% | -56% | 13025 | -32% | -62% | 16% of 13421 | +370% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15200 | 15174 | -20% | -51% | 15081 | -34% | -61% | 14632 | -38% | -65% | 17% of 15182 | +100% |
| yes | 4427 | 4419 | -11% | -2% | 4402 | -24% | -10% | 4339 | -27% | -20% | 24% of 4422 | +21616% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14495 | 14467 | -18% | -49% | 14376 | -32% | -59% | 13967 | -36% | -63% | 17% of 14478 | +100% |
| yes | 5106 | 5100 | -18% | -10% | 5081 | -31% | -36% | 4978 | -34% | -52% | 22% of 5100 | +18740% |
