# Coin tracker

Updated 2026-12-13 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10237 (each once, at first sight)
- Scam filter: 7471 pass, 2766 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3294 | 3290 | -15% | -2% | 3270 | -24% | -9% | 3182 | -28% | -17% | 17% of 3290 | +27916% |
| soltracker | 5919 | 5893 | -17% | -51% | 5783 | -32% | -60% | 5435 | -35% | -65% | 16% of 5896 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10237 | 10203 | -15% | -30% | 10076 | -28% | -53% | 9642 | -32% | -59% | 18% of 10210 | +9125% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2766 | 2753 | -9% | -10% | 2706 | -36% | -55% | 2549 | -37% | -61% | 23% of 2754 | +33755% |
| pass | 7471 | 7450 | -18% | -35% | 7370 | -26% | -53% | 7093 | -31% | -58% | 17% of 7456 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7051 | 7024 | -19% | -50% | 6912 | -33% | -61% | 6549 | -36% | -65% | 17% of 7028 | +101% |
| yes | 3186 | 3179 | -8% | -1% | 3164 | -19% | -4% | 3093 | -24% | -10% | 21% of 3182 | +28845% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6917 | 6887 | -16% | -45% | 6780 | -31% | -58% | 6434 | -35% | -62% | 19% of 6894 | +100% |
| yes | 3294 | 3290 | -15% | -2% | 3270 | -24% | -9% | 3182 | -28% | -17% | 17% of 3290 | +27916% |
