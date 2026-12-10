# Coin tracker

Updated 2026-12-10 16:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8377 (each once, at first sight)
- Scam filter: 6157 pass, 2220 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2855 | 2844 | -13% | -1% | 2825 | -20% | -6% | 2723 | -24% | -11% | 15% of 2844 | +32302% |
| soltracker | 4471 | 4444 | -17% | -49% | 4348 | -29% | -59% | 3999 | -31% | -64% | 15% of 4447 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8377 | 8335 | -15% | -22% | 8222 | -25% | -49% | 7778 | -29% | -55% | 18% of 8342 | +11160% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2220 | 2210 | -6% | -4% | 2186 | -33% | -40% | 2078 | -33% | -54% | 22% of 2211 | +41752% |
| pass | 6157 | 6125 | -18% | -29% | 6036 | -23% | -50% | 5700 | -27% | -55% | 16% of 6131 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5497 | 5466 | -18% | -48% | 5363 | -30% | -59% | 4983 | -33% | -64% | 17% of 5470 | +100% |
| yes | 2880 | 2869 | -8% | -1% | 2859 | -17% | -3% | 2795 | -22% | -8% | 19% of 2872 | +31914% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5496 | 5465 | -15% | -41% | 5371 | -28% | -56% | 5029 | -32% | -61% | 19% of 5472 | +98% |
| yes | 2855 | 2844 | -13% | -1% | 2825 | -20% | -6% | 2723 | -24% | -11% | 15% of 2844 | +32302% |
