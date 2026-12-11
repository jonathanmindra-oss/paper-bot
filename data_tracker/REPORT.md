# Coin tracker

Updated 2026-12-11 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8823 (each once, at first sight)
- Scam filter: 6501 pass, 2322 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2982 | 2980 | -14% | -2% | 2945 | -22% | -7% | 2812 | -25% | -12% | 16% of 2980 | +30988% |
| soltracker | 4802 | 4784 | -17% | -49% | 4690 | -29% | -60% | 4299 | -32% | -64% | 15% of 4787 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8823 | 8799 | -15% | -24% | 8674 | -26% | -50% | 8160 | -30% | -56% | 18% of 8806 | +10583% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2322 | 2316 | -7% | -6% | 2282 | -33% | -45% | 2174 | -34% | -56% | 22% of 2317 | +40000% |
| pass | 6501 | 6483 | -18% | -31% | 6392 | -24% | -51% | 5986 | -28% | -56% | 16% of 6489 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5865 | 5845 | -18% | -48% | 5740 | -30% | -60% | 5312 | -33% | -64% | 17% of 5849 | +100% |
| yes | 2958 | 2954 | -8% | -1% | 2934 | -18% | -4% | 2848 | -22% | -9% | 20% of 2957 | +31100% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5815 | 5793 | -15% | -42% | 5703 | -28% | -57% | 5322 | -32% | -62% | 19% of 5800 | +98% |
| yes | 2982 | 2980 | -14% | -2% | 2945 | -22% | -7% | 2812 | -25% | -12% | 16% of 2980 | +30988% |
