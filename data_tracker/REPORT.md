# Coin tracker

Updated 2026-12-11 08:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8833 (each once, at first sight)
- Scam filter: 6510 pass, 2323 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2984 | 2980 | -14% | -2% | 2952 | -22% | -7% | 2816 | -24% | -12% | 16% of 2980 | +30914% |
| soltracker | 4811 | 4792 | -17% | -49% | 4701 | -29% | -60% | 4312 | -32% | -64% | 15% of 4795 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8833 | 8807 | -15% | -24% | 8691 | -26% | -50% | 8177 | -29% | -56% | 18% of 8814 | +10563% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2323 | 2318 | -7% | -6% | 2288 | -33% | -45% | 2177 | -34% | -56% | 22% of 2319 | +39895% |
| pass | 6510 | 6489 | -18% | -31% | 6403 | -24% | -51% | 6000 | -28% | -56% | 16% of 6495 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5874 | 5853 | -18% | -48% | 5752 | -30% | -60% | 5326 | -33% | -64% | 17% of 5857 | +100% |
| yes | 2959 | 2954 | -8% | -1% | 2939 | -18% | -4% | 2851 | -22% | -9% | 20% of 2957 | +31047% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5823 | 5801 | -15% | -42% | 5713 | -29% | -57% | 5335 | -32% | -62% | 19% of 5808 | +98% |
| yes | 2984 | 2980 | -14% | -2% | 2952 | -22% | -7% | 2816 | -24% | -12% | 16% of 2980 | +30914% |
