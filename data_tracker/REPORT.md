# Coin tracker

Updated 2026-12-25 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17645 (each once, at first sight)
- Scam filter: 12175 pass, 5470 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4709 | 4704 | -17% | -7% | 4673 | -29% | -29% | 4598 | -34% | -44% | 21% of 4704 | +19561% |
| soltracker | 11985 | 11959 | -18% | -51% | 11839 | -32% | -60% | 11516 | -34% | -64% | 16% of 11966 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17645 | 17611 | -17% | -43% | 17464 | -31% | -57% | 17067 | -34% | -62% | 18% of 17622 | +5309% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5470 | 5460 | -13% | -38% | 5405 | -39% | -60% | 5245 | -40% | -65% | 23% of 5464 | +16953% |
| pass | 12175 | 12151 | -19% | -44% | 12059 | -27% | -56% | 11822 | -31% | -61% | 16% of 12158 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13481 | 13453 | -19% | -51% | 13326 | -33% | -61% | 12985 | -36% | -65% | 17% of 13461 | +104% |
| yes | 4164 | 4158 | -10% | -2% | 4138 | -23% | -9% | 4082 | -27% | -18% | 23% of 4161 | +22075% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12910 | 12881 | -17% | -49% | 12765 | -31% | -59% | 12443 | -34% | -63% | 17% of 12892 | +103% |
| yes | 4709 | 4704 | -17% | -7% | 4673 | -29% | -29% | 4598 | -34% | -44% | 21% of 4704 | +19561% |
