# Coin tracker

Updated 2026-12-20 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14214 (each once, at first sight)
- Scam filter: 10021 pass, 4193 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4045 | 4041 | -16% | -4% | 4030 | -28% | -17% | 3943 | -32% | -28% | 20% of 4041 | +22666% |
| soltracker | 9179 | 9154 | -19% | -51% | 9074 | -30% | -60% | 8691 | -35% | -64% | 16% of 9161 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14214 | 14181 | -17% | -39% | 14090 | -29% | -56% | 13624 | -34% | -61% | 18% of 14192 | +6556% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4193 | 4182 | -12% | -31% | 4144 | -37% | -60% | 3972 | -41% | -65% | 23% of 4186 | +22077% |
| pass | 10021 | 9999 | -19% | -41% | 9946 | -26% | -55% | 9652 | -31% | -60% | 16% of 10006 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10496 | 10470 | -20% | -51% | 10388 | -31% | -61% | 9978 | -36% | -65% | 17% of 10478 | +104% |
| yes | 3718 | 3711 | -10% | -1% | 3702 | -22% | -6% | 3646 | -26% | -14% | 22% of 3714 | +24664% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10143 | 10114 | -17% | -48% | 10034 | -29% | -59% | 9655 | -35% | -63% | 18% of 10125 | +104% |
| yes | 4045 | 4041 | -16% | -4% | 4030 | -28% | -17% | 3943 | -32% | -28% | 20% of 4041 | +22666% |
