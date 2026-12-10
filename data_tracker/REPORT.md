# Coin tracker

Updated 2026-12-10 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8570 (each once, at first sight)
- Scam filter: 6306 pass, 2264 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2904 | 2894 | -13% | -1% | 2848 | -20% | -6% | 2756 | -24% | -11% | 15% of 2894 | +32041% |
| soltracker | 4619 | 4590 | -17% | -49% | 4445 | -29% | -60% | 4093 | -32% | -64% | 15% of 4593 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8570 | 8529 | -15% | -23% | 8340 | -26% | -49% | 7903 | -29% | -55% | 18% of 8536 | +11003% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2264 | 2257 | -7% | -5% | 2212 | -33% | -41% | 2113 | -33% | -54% | 22% of 2258 | +41262% |
| pass | 6306 | 6272 | -17% | -30% | 6128 | -23% | -50% | 5790 | -28% | -56% | 16% of 6278 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5657 | 5624 | -18% | -48% | 5468 | -30% | -60% | 5085 | -33% | -64% | 17% of 5628 | +100% |
| yes | 2913 | 2905 | -8% | -1% | 2872 | -18% | -3% | 2818 | -22% | -8% | 19% of 2908 | +31770% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5640 | 5609 | -15% | -42% | 5466 | -29% | -56% | 5121 | -32% | -61% | 19% of 5616 | +97% |
| yes | 2904 | 2894 | -13% | -1% | 2848 | -20% | -6% | 2756 | -24% | -11% | 15% of 2894 | +32041% |
