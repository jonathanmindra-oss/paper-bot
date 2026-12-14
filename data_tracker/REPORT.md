# Coin tracker

Updated 2026-12-14 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10561 (each once, at first sight)
- Scam filter: 7664 pass, 2897 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3337 | 3332 | -14% | -2% | 3315 | -24% | -9% | 3259 | -28% | -18% | 17% of 3332 | +27538% |
| soltracker | 6203 | 6182 | -18% | -51% | 6112 | -32% | -61% | 5722 | -36% | -65% | 16% of 6185 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10561 | 10532 | -16% | -31% | 10446 | -29% | -54% | 10004 | -33% | -59% | 18% of 10539 | +8805% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2897 | 2891 | -9% | -13% | 2847 | -37% | -56% | 2684 | -38% | -62% | 23% of 2892 | +32089% |
| pass | 7664 | 7641 | -18% | -35% | 7599 | -26% | -53% | 7320 | -32% | -59% | 16% of 7647 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7343 | 7318 | -19% | -50% | 7244 | -33% | -61% | 6851 | -37% | -65% | 17% of 7322 | +100% |
| yes | 3218 | 3214 | -8% | -1% | 3202 | -19% | -4% | 3153 | -24% | -10% | 21% of 3217 | +28504% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7198 | 7174 | -16% | -46% | 7105 | -31% | -58% | 6719 | -36% | -63% | 19% of 7181 | +100% |
| yes | 3337 | 3332 | -14% | -2% | 3315 | -24% | -9% | 3259 | -28% | -18% | 17% of 3332 | +27538% |
