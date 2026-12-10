# Coin tracker

Updated 2026-12-10 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8536 (each once, at first sight)
- Scam filter: 6278 pass, 2258 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2894 | 2884 | -13% | -1% | 2838 | -20% | -6% | 2753 | -24% | -11% | 15% of 2884 | +32154% |
| soltracker | 4593 | 4558 | -17% | -49% | 4433 | -29% | -60% | 4082 | -32% | -64% | 15% of 4561 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8536 | 8487 | -15% | -23% | 8319 | -26% | -49% | 7889 | -29% | -55% | 18% of 8494 | +11031% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2258 | 2249 | -7% | -5% | 2207 | -33% | -41% | 2108 | -33% | -54% | 22% of 2250 | +41355% |
| pass | 6278 | 6238 | -17% | -30% | 6112 | -23% | -50% | 5781 | -28% | -56% | 16% of 6244 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5628 | 5590 | -18% | -48% | 5454 | -30% | -60% | 5073 | -33% | -64% | 17% of 5594 | +100% |
| yes | 2908 | 2897 | -8% | -1% | 2865 | -17% | -3% | 2816 | -22% | -8% | 19% of 2900 | +31847% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5616 | 5577 | -15% | -42% | 5455 | -29% | -56% | 5110 | -32% | -61% | 19% of 5584 | +98% |
| yes | 2894 | 2884 | -13% | -1% | 2838 | -20% | -6% | 2753 | -24% | -11% | 15% of 2884 | +32154% |
