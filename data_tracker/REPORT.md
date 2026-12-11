# Coin tracker

Updated 2026-12-11 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8890 (each once, at first sight)
- Scam filter: 6549 pass, 2341 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3004 | 2998 | -14% | -2% | 2972 | -22% | -7% | 2826 | -24% | -12% | 15% of 2998 | +30707% |
| soltracker | 4848 | 4831 | -17% | -49% | 4756 | -29% | -60% | 4354 | -32% | -64% | 15% of 4834 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8890 | 8863 | -15% | -24% | 8765 | -26% | -51% | 8229 | -30% | -56% | 18% of 8870 | +10475% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2341 | 2333 | -7% | -6% | 2304 | -34% | -47% | 2186 | -34% | -56% | 22% of 2334 | +39619% |
| pass | 6549 | 6530 | -17% | -31% | 6461 | -23% | -51% | 6043 | -28% | -56% | 16% of 6536 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5913 | 5893 | -18% | -48% | 5816 | -30% | -60% | 5370 | -34% | -64% | 17% of 5897 | +100% |
| yes | 2977 | 2970 | -8% | -1% | 2949 | -18% | -4% | 2859 | -22% | -9% | 20% of 2973 | +30942% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5860 | 5839 | -15% | -42% | 5767 | -28% | -57% | 5377 | -32% | -62% | 19% of 5846 | +99% |
| yes | 3004 | 2998 | -14% | -2% | 2972 | -22% | -7% | 2826 | -24% | -12% | 15% of 2998 | +30707% |
