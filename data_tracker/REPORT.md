# Coin tracker

Updated 2026-12-13 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10002 (each once, at first sight)
- Scam filter: 7319 pass, 2683 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3258 | 3250 | -15% | -2% | 3236 | -24% | -9% | 3131 | -27% | -16% | 17% of 3250 | +28208% |
| soltracker | 5717 | 5706 | -17% | -50% | 5631 | -31% | -60% | 5251 | -35% | -65% | 15% of 5709 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10002 | 9979 | -16% | -30% | 9890 | -28% | -53% | 9410 | -32% | -58% | 18% of 9986 | +9295% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2683 | 2678 | -8% | -9% | 2647 | -36% | -54% | 2470 | -36% | -60% | 23% of 2679 | +34504% |
| pass | 7319 | 7301 | -18% | -35% | 7243 | -25% | -53% | 6940 | -31% | -58% | 17% of 7307 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6847 | 6835 | -19% | -50% | 6757 | -32% | -61% | 6349 | -36% | -65% | 17% of 6839 | +101% |
| yes | 3155 | 3144 | -8% | -1% | 3133 | -19% | -4% | 3061 | -23% | -10% | 21% of 3147 | +29130% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6718 | 6703 | -16% | -45% | 6628 | -30% | -58% | 6253 | -35% | -62% | 19% of 6710 | +100% |
| yes | 3258 | 3250 | -15% | -2% | 3236 | -24% | -9% | 3131 | -27% | -16% | 17% of 3250 | +28208% |
