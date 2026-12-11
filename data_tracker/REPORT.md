# Coin tracker

Updated 2026-12-11 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8816 (each once, at first sight)
- Scam filter: 6497 pass, 2319 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2982 | 2979 | -14% | -2% | 2943 | -22% | -7% | 2812 | -25% | -12% | 16% of 2979 | +31009% |
| soltracker | 4795 | 4784 | -17% | -49% | 4680 | -29% | -60% | 4289 | -32% | -64% | 15% of 4787 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8816 | 8798 | -15% | -24% | 8663 | -26% | -50% | 8150 | -30% | -56% | 18% of 8805 | +10597% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2319 | 2315 | -7% | -5% | 2280 | -33% | -45% | 2171 | -34% | -56% | 22% of 2316 | +40035% |
| pass | 6497 | 6483 | -18% | -31% | 6383 | -23% | -51% | 5979 | -28% | -56% | 16% of 6489 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5858 | 5845 | -18% | -48% | 5730 | -30% | -60% | 5302 | -33% | -64% | 17% of 5849 | +100% |
| yes | 2958 | 2953 | -8% | -1% | 2933 | -18% | -4% | 2848 | -22% | -9% | 20% of 2956 | +31110% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5808 | 5793 | -15% | -42% | 5694 | -28% | -57% | 5312 | -32% | -62% | 19% of 5800 | +98% |
| yes | 2982 | 2979 | -14% | -2% | 2943 | -22% | -7% | 2812 | -25% | -12% | 16% of 2979 | +31009% |
