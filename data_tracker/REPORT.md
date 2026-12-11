# Coin tracker

Updated 2026-12-11 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8787 (each once, at first sight)
- Scam filter: 6476 pass, 2311 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2976 | 2967 | -14% | -2% | 2921 | -21% | -6% | 2804 | -25% | -11% | 15% of 2967 | +31242% |
| soltracker | 4771 | 4746 | -17% | -49% | 4651 | -29% | -60% | 4264 | -32% | -64% | 15% of 4749 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8787 | 8750 | -15% | -24% | 8613 | -26% | -50% | 8118 | -29% | -56% | 18% of 8757 | +10658% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2311 | 2299 | -7% | -5% | 2275 | -33% | -45% | 2165 | -34% | -56% | 22% of 2300 | +40123% |
| pass | 6476 | 6451 | -17% | -31% | 6338 | -23% | -51% | 5953 | -28% | -56% | 16% of 6457 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5833 | 5804 | -18% | -48% | 5693 | -30% | -60% | 5274 | -33% | -64% | 17% of 5808 | +100% |
| yes | 2954 | 2946 | -8% | -1% | 2920 | -18% | -4% | 2844 | -22% | -9% | 20% of 2949 | +31248% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5785 | 5757 | -15% | -42% | 5666 | -28% | -57% | 5288 | -32% | -62% | 19% of 5764 | +99% |
| yes | 2976 | 2967 | -14% | -2% | 2921 | -21% | -6% | 2804 | -25% | -11% | 15% of 2967 | +31242% |
