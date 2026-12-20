# Coin tracker

Updated 2026-12-20 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14269 (each once, at first sight)
- Scam filter: 10057 pass, 4212 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4050 | 4047 | -16% | -4% | 4036 | -28% | -17% | 3948 | -32% | -28% | 20% of 4047 | +22632% |
| soltracker | 9229 | 9197 | -19% | -51% | 9109 | -30% | -60% | 8732 | -35% | -64% | 16% of 9204 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14269 | 14230 | -17% | -39% | 14131 | -29% | -56% | 13670 | -34% | -61% | 18% of 14241 | +6537% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4212 | 4198 | -12% | -31% | 4159 | -36% | -60% | 3994 | -41% | -65% | 23% of 4202 | +21998% |
| pass | 10057 | 10032 | -19% | -40% | 9972 | -26% | -55% | 9676 | -31% | -60% | 16% of 10039 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10548 | 10514 | -20% | -51% | 10424 | -31% | -61% | 10020 | -36% | -65% | 17% of 10522 | +104% |
| yes | 3721 | 3716 | -10% | -1% | 3707 | -22% | -6% | 3650 | -26% | -14% | 22% of 3719 | +24631% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10193 | 10157 | -17% | -48% | 10069 | -29% | -59% | 9696 | -35% | -63% | 18% of 10168 | +104% |
| yes | 4050 | 4047 | -16% | -4% | 4036 | -28% | -17% | 3948 | -32% | -28% | 20% of 4047 | +22632% |
