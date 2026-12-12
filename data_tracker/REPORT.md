# Coin tracker

Updated 2026-12-12 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9233 (each once, at first sight)
- Scam filter: 6805 pass, 2428 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3083 | 3079 | -14% | -2% | 3036 | -22% | -7% | 2938 | -26% | -13% | 16% of 3079 | +30061% |
| soltracker | 5115 | 5100 | -17% | -49% | 4984 | -29% | -60% | 4680 | -34% | -64% | 15% of 5103 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9233 | 9210 | -15% | -26% | 9054 | -26% | -51% | 8658 | -31% | -57% | 18% of 9217 | +10144% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2428 | 2423 | -7% | -6% | 2387 | -34% | -49% | 2280 | -35% | -58% | 23% of 2424 | +38247% |
| pass | 6805 | 6787 | -17% | -32% | 6667 | -24% | -51% | 6378 | -29% | -57% | 16% of 6793 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6200 | 6182 | -18% | -49% | 6060 | -30% | -60% | 5727 | -35% | -65% | 17% of 6186 | +101% |
| yes | 3033 | 3028 | -8% | -1% | 2994 | -18% | -4% | 2931 | -23% | -9% | 20% of 3031 | +30478% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6124 | 6105 | -15% | -43% | 5992 | -29% | -57% | 5694 | -33% | -62% | 19% of 6112 | +100% |
| yes | 3083 | 3079 | -14% | -2% | 3036 | -22% | -7% | 2938 | -26% | -13% | 16% of 3079 | +30061% |
