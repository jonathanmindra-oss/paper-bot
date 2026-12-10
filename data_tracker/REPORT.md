# Coin tracker

Updated 2026-12-10 18:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8442 (each once, at first sight)
- Scam filter: 6207 pass, 2235 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2872 | 2859 | -13% | -1% | 2829 | -20% | -6% | 2735 | -24% | -11% | 15% of 2859 | +32256% |
| soltracker | 4521 | 4481 | -17% | -49% | 4373 | -29% | -59% | 4042 | -32% | -64% | 15% of 4484 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8442 | 8386 | -15% | -22% | 8251 | -26% | -49% | 7832 | -29% | -55% | 18% of 8393 | +11121% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2235 | 2224 | -6% | -4% | 2193 | -33% | -41% | 2092 | -33% | -54% | 22% of 2225 | +41619% |
| pass | 6207 | 6162 | -18% | -29% | 6058 | -23% | -50% | 5740 | -28% | -55% | 16% of 6168 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5550 | 5507 | -18% | -48% | 5391 | -30% | -59% | 5028 | -33% | -64% | 17% of 5511 | +100% |
| yes | 2892 | 2879 | -8% | -1% | 2860 | -17% | -3% | 2804 | -22% | -8% | 19% of 2882 | +31903% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5544 | 5501 | -15% | -41% | 5396 | -28% | -56% | 5071 | -32% | -61% | 19% of 5508 | +98% |
| yes | 2872 | 2859 | -13% | -1% | 2829 | -20% | -6% | 2735 | -24% | -11% | 15% of 2859 | +32256% |
