# Coin tracker

Updated 2026-12-10 11:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8245 (each once, at first sight)
- Scam filter: 6056 pass, 2189 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2827 | 2824 | -13% | -1% | 2804 | -20% | -6% | 2702 | -24% | -10% | 15% of 2824 | +32543% |
| soltracker | 4365 | 4347 | -17% | -49% | 4264 | -29% | -59% | 3899 | -40% | -64% | 15% of 4350 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8245 | 8220 | -14% | -21% | 8118 | -25% | -48% | 7657 | -33% | -55% | 18% of 8227 | +11302% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2189 | 2186 | -6% | -4% | 2165 | -33% | -40% | 2052 | -33% | -53% | 22% of 2187 | +42155% |
| pass | 6056 | 6034 | -17% | -28% | 5953 | -23% | -50% | 5605 | -34% | -55% | 16% of 6040 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5383 | 5362 | -18% | -48% | 5274 | -29% | -59% | 4876 | -40% | -64% | 17% of 5366 | +101% |
| yes | 2862 | 2858 | -8% | -0% | 2844 | -18% | -3% | 2781 | -22% | -8% | 19% of 2861 | +32082% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5392 | 5370 | -15% | -41% | 5288 | -28% | -56% | 4941 | -39% | -61% | 19% of 5377 | +99% |
| yes | 2827 | 2824 | -13% | -1% | 2804 | -20% | -6% | 2702 | -24% | -10% | 15% of 2824 | +32543% |
