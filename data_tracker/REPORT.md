# Coin tracker

Updated 2026-12-10 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8546 (each once, at first sight)
- Scam filter: 6286 pass, 2260 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2897 | 2890 | -13% | -1% | 2840 | -20% | -6% | 2754 | -24% | -11% | 15% of 2890 | +32131% |
| soltracker | 4600 | 4575 | -17% | -49% | 4433 | -29% | -60% | 4084 | -32% | -64% | 15% of 4578 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8546 | 8510 | -15% | -23% | 8321 | -26% | -49% | 7892 | -29% | -55% | 18% of 8517 | +11028% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2260 | 2255 | -7% | -5% | 2207 | -33% | -41% | 2110 | -33% | -54% | 22% of 2256 | +41355% |
| pass | 6286 | 6255 | -17% | -30% | 6114 | -23% | -50% | 5782 | -28% | -56% | 16% of 6261 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5637 | 5608 | -18% | -48% | 5455 | -30% | -60% | 5076 | -33% | -64% | 17% of 5612 | +100% |
| yes | 2909 | 2902 | -8% | -1% | 2866 | -17% | -3% | 2816 | -22% | -8% | 19% of 2905 | +31836% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5623 | 5594 | -15% | -42% | 5455 | -29% | -56% | 5112 | -32% | -61% | 19% of 5601 | +98% |
| yes | 2897 | 2890 | -13% | -1% | 2840 | -20% | -6% | 2754 | -24% | -11% | 15% of 2890 | +32131% |
