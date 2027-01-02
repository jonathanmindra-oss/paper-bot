# Coin tracker

Updated 2027-01-02 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22301 (each once, at first sight)
- Scam filter: 15234 pass, 7067 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5705 | 5698 | -18% | -13% | 5667 | -32% | -46% | 5580 | -36% | -63% | 24% of 5698 | +16813% |
| soltracker | 15708 | 15673 | -19% | -50% | 15514 | -32% | -59% | 15169 | -37% | -63% | 15% of 15680 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22301 | 22255 | -18% | -43% | 22066 | -32% | -57% | 21641 | -36% | -63% | 18% of 22266 | +4390% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7067 | 7052 | -15% | -40% | 6989 | -40% | -60% | 6841 | -43% | -65% | 23% of 7056 | +13130% |
| pass | 15234 | 15203 | -19% | -44% | 15077 | -28% | -56% | 14800 | -33% | -62% | 17% of 15210 | +338% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17448 | 17409 | -20% | -50% | 17241 | -34% | -60% | 16879 | -38% | -64% | 16% of 17417 | +98% |
| yes | 4853 | 4846 | -11% | -2% | 4825 | -25% | -13% | 4762 | -28% | -25% | 26% of 4849 | +19730% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16561 | 16522 | -18% | -48% | 16364 | -32% | -58% | 16035 | -36% | -63% | 17% of 16533 | +98% |
| yes | 5705 | 5698 | -18% | -13% | 5667 | -32% | -46% | 5580 | -36% | -63% | 24% of 5698 | +16813% |
