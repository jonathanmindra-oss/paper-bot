# Coin tracker

Updated 2027-01-02 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22280 (each once, at first sight)
- Scam filter: 15223 pass, 7057 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5704 | 5696 | -18% | -13% | 5666 | -32% | -46% | 5574 | -36% | -63% | 24% of 5696 | +16815% |
| soltracker | 15688 | 15654 | -19% | -50% | 15514 | -32% | -59% | 15169 | -37% | -63% | 15% of 15661 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22280 | 22234 | -18% | -43% | 22065 | -32% | -57% | 21635 | -36% | -63% | 18% of 22245 | +4390% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7057 | 7041 | -15% | -40% | 6989 | -40% | -60% | 6838 | -43% | -65% | 23% of 7045 | +13130% |
| pass | 15223 | 15193 | -19% | -44% | 15076 | -28% | -56% | 14797 | -33% | -62% | 17% of 15200 | +338% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17427 | 17389 | -20% | -50% | 17240 | -34% | -60% | 16878 | -38% | -64% | 16% of 17397 | +98% |
| yes | 4853 | 4845 | -11% | -2% | 4825 | -25% | -13% | 4757 | -28% | -25% | 26% of 4848 | +19730% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16541 | 16503 | -18% | -48% | 16364 | -32% | -58% | 16035 | -36% | -63% | 17% of 16514 | +98% |
| yes | 5704 | 5696 | -18% | -13% | 5666 | -32% | -46% | 5574 | -36% | -63% | 24% of 5696 | +16815% |
