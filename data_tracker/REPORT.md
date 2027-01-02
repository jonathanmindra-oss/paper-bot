# Coin tracker

Updated 2027-01-02 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22088 (each once, at first sight)
- Scam filter: 15092 pass, 6996 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5669 | 5664 | -18% | -13% | 5650 | -32% | -46% | 5531 | -36% | -62% | 24% of 5664 | +16863% |
| soltracker | 15530 | 15499 | -19% | -50% | 15425 | -32% | -59% | 15025 | -37% | -64% | 15% of 15506 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22088 | 22048 | -18% | -43% | 21960 | -32% | -57% | 21450 | -36% | -63% | 18% of 22059 | +4411% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6996 | 6985 | -15% | -40% | 6949 | -40% | -60% | 6793 | -43% | -65% | 23% of 6989 | +13205% |
| pass | 15092 | 15063 | -20% | -44% | 15011 | -28% | -56% | 14657 | -33% | -62% | 17% of 15070 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17258 | 17224 | -20% | -50% | 17144 | -34% | -60% | 16726 | -38% | -64% | 17% of 17232 | +98% |
| yes | 4830 | 4824 | -11% | -2% | 4816 | -25% | -13% | 4724 | -28% | -25% | 26% of 4827 | +19766% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16384 | 16349 | -18% | -48% | 16275 | -32% | -58% | 15893 | -36% | -63% | 17% of 16360 | +99% |
| yes | 5669 | 5664 | -18% | -13% | 5650 | -32% | -46% | 5531 | -36% | -62% | 24% of 5664 | +16863% |
