# Coin tracker

Updated 2026-12-20 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14298 (each once, at first sight)
- Scam filter: 10076 pass, 4222 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4056 | 4049 | -16% | -4% | 4039 | -28% | -17% | 3951 | -32% | -29% | 20% of 4049 | +22615% |
| soltracker | 9253 | 9222 | -19% | -51% | 9128 | -30% | -60% | 8755 | -35% | -64% | 16% of 9229 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14298 | 14257 | -17% | -39% | 14153 | -29% | -56% | 13696 | -34% | -61% | 18% of 14268 | +6527% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4222 | 4208 | -12% | -31% | 4170 | -36% | -60% | 4003 | -41% | -65% | 23% of 4212 | +21941% |
| pass | 10076 | 10049 | -19% | -40% | 9983 | -26% | -55% | 9693 | -31% | -60% | 16% of 10056 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10574 | 10540 | -20% | -51% | 10443 | -31% | -61% | 10045 | -36% | -65% | 17% of 10548 | +104% |
| yes | 3724 | 3717 | -10% | -1% | 3710 | -22% | -6% | 3651 | -26% | -14% | 22% of 3720 | +24611% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10216 | 10182 | -17% | -48% | 10088 | -29% | -59% | 9719 | -35% | -63% | 18% of 10193 | +104% |
| yes | 4056 | 4049 | -16% | -4% | 4039 | -28% | -17% | 3951 | -32% | -29% | 20% of 4049 | +22615% |
