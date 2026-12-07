# Coin tracker

Updated 2026-12-07 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6855 (each once, at first sight)
- Scam filter: 5003 pass, 1852 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1122 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2500 | 2490 | -11% | -1% | 2451 | -17% | -4% | 2343 | -19% | -7% | 13% of 2490 | +37218% |
| soltracker | 3282 | 3254 | -15% | -48% | 3163 | -29% | -60% | 2912 | -40% | -64% | 15% of 3257 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6855 | 6814 | -13% | -13% | 6685 | -24% | -41% | 6214 | -32% | -52% | 18% of 6821 | +13705% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1852 | 1847 | -5% | -2% | 1823 | -31% | -27% | 1728 | -33% | -42% | 20% of 1848 | +50039% |
| pass | 5003 | 4967 | -15% | -20% | 4862 | -21% | -44% | 4486 | -31% | -54% | 17% of 4973 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4208 | 4177 | -16% | -46% | 4071 | -29% | -58% | 3724 | -40% | -64% | 17% of 4181 | +103% |
| yes | 2647 | 2637 | -7% | -0% | 2614 | -15% | -3% | 2490 | -19% | -7% | 19% of 2640 | +34898% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4341 | 4310 | -14% | -38% | 4220 | -28% | -56% | 3857 | -39% | -61% | 20% of 4317 | +100% |
| yes | 2500 | 2490 | -11% | -1% | 2451 | -17% | -4% | 2343 | -19% | -7% | 13% of 2490 | +37218% |
