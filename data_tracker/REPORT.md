# Coin tracker

Updated 2026-12-07 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6689 (each once, at first sight)
- Scam filter: 4865 pass, 1824 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1222 | -31% | -27% | 1088 | -41% | -51% | 35% of 1242 | +64% |
| jup_trend | 2449 | 2443 | -11% | -1% | 2411 | -16% | -4% | 2291 | -19% | -7% | 13% of 2443 | +37834% |
| soltracker | 3165 | 3140 | -15% | -48% | 3100 | -28% | -60% | 2815 | -40% | -64% | 15% of 3143 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6689 | 6654 | -12% | -12% | 6568 | -24% | -41% | 6040 | -31% | -52% | 18% of 6661 | +13947% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1824 | 1816 | -5% | -2% | 1791 | -31% | -26% | 1681 | -32% | -41% | 20% of 1817 | +50932% |
| pass | 4865 | 4838 | -15% | -19% | 4777 | -21% | -44% | 4359 | -30% | -53% | 17% of 4844 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4073 | 4046 | -16% | -46% | 3985 | -29% | -59% | 3593 | -39% | -64% | 17% of 4050 | +104% |
| yes | 2616 | 2608 | -7% | -0% | 2583 | -15% | -3% | 2447 | -19% | -6% | 18% of 2611 | +35315% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4226 | 4197 | -13% | -38% | 4143 | -28% | -56% | 3735 | -39% | -62% | 21% of 4204 | +101% |
| yes | 2449 | 2443 | -11% | -1% | 2411 | -16% | -4% | 2291 | -19% | -7% | 13% of 2443 | +37834% |
