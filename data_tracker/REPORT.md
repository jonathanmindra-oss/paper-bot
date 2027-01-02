# Coin tracker

Updated 2027-01-02 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22224 (each once, at first sight)
- Scam filter: 15184 pass, 7040 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5690 | 5685 | -18% | -14% | 5659 | -32% | -46% | 5557 | -36% | -63% | 24% of 5685 | +16836% |
| soltracker | 15645 | 15607 | -19% | -50% | 15482 | -32% | -59% | 15123 | -37% | -63% | 15% of 15614 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22224 | 22177 | -18% | -43% | 22026 | -32% | -57% | 21574 | -36% | -63% | 19% of 22188 | +4398% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7040 | 7027 | -15% | -40% | 6975 | -40% | -60% | 6820 | -43% | -65% | 23% of 7031 | +13156% |
| pass | 15184 | 15150 | -20% | -44% | 15051 | -28% | -56% | 14754 | -33% | -62% | 17% of 15157 | +338% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17379 | 17337 | -20% | -50% | 17205 | -34% | -60% | 16830 | -38% | -64% | 17% of 17345 | +98% |
| yes | 4845 | 4840 | -11% | -2% | 4821 | -25% | -13% | 4744 | -28% | -25% | 26% of 4843 | +19746% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16499 | 16457 | -18% | -48% | 16332 | -32% | -58% | 15991 | -36% | -63% | 17% of 16468 | +99% |
| yes | 5690 | 5685 | -18% | -14% | 5659 | -32% | -46% | 5557 | -36% | -63% | 24% of 5685 | +16836% |
