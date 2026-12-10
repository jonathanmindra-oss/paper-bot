# Coin tracker

Updated 2026-12-10 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8445 (each once, at first sight)
- Scam filter: 6210 pass, 2235 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2875 | 2863 | -13% | -1% | 2830 | -20% | -6% | 2737 | -24% | -11% | 15% of 2863 | +32245% |
| soltracker | 4521 | 4481 | -17% | -49% | 4373 | -29% | -59% | 4042 | -32% | -64% | 15% of 4484 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8445 | 8390 | -15% | -22% | 8252 | -26% | -49% | 7834 | -29% | -55% | 18% of 8397 | +11120% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2235 | 2227 | -6% | -4% | 2193 | -33% | -41% | 2092 | -33% | -54% | 22% of 2228 | +41619% |
| pass | 6210 | 6163 | -18% | -29% | 6059 | -23% | -50% | 5742 | -28% | -55% | 16% of 6169 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5551 | 5508 | -18% | -48% | 5392 | -30% | -60% | 5029 | -33% | -64% | 17% of 5512 | +100% |
| yes | 2894 | 2882 | -8% | -1% | 2860 | -17% | -3% | 2805 | -22% | -8% | 19% of 2885 | +31903% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5544 | 5501 | -15% | -41% | 5396 | -28% | -56% | 5071 | -32% | -61% | 19% of 5508 | +98% |
| yes | 2875 | 2863 | -13% | -1% | 2830 | -20% | -6% | 2737 | -24% | -11% | 15% of 2863 | +32245% |
