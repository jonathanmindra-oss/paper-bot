# Coin tracker

Updated 2026-12-13 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9898 (each once, at first sight)
- Scam filter: 7250 pass, 2648 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3238 | 3231 | -15% | -2% | 3196 | -23% | -9% | 3100 | -27% | -15% | 17% of 3231 | +28560% |
| soltracker | 5633 | 5611 | -17% | -50% | 5495 | -31% | -60% | 5150 | -35% | -64% | 15% of 5614 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9898 | 9866 | -15% | -29% | 9716 | -28% | -53% | 9280 | -32% | -58% | 18% of 9873 | +9460% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2648 | 2637 | -8% | -9% | 2583 | -35% | -54% | 2437 | -36% | -60% | 23% of 2638 | +35357% |
| pass | 7250 | 7229 | -18% | -35% | 7133 | -25% | -52% | 6843 | -31% | -58% | 17% of 7235 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6761 | 6737 | -19% | -50% | 6614 | -32% | -60% | 6239 | -36% | -65% | 17% of 6741 | +101% |
| yes | 3137 | 3129 | -8% | -1% | 3102 | -19% | -4% | 3041 | -24% | -10% | 21% of 3132 | +29420% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6634 | 6609 | -16% | -44% | 6494 | -30% | -58% | 6154 | -35% | -62% | 19% of 6616 | +101% |
| yes | 3238 | 3231 | -15% | -2% | 3196 | -23% | -9% | 3100 | -27% | -15% | 17% of 3231 | +28560% |
