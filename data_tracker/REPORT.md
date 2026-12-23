# Coin tracker

Updated 2026-12-23 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16266 (each once, at first sight)
- Scam filter: 11345 pass, 4921 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4437 | 4433 | -17% | -5% | 4407 | -29% | -24% | 4294 | -32% | -37% | 21% of 4433 | +20736% |
| soltracker | 10866 | 10822 | -17% | -51% | 10708 | -31% | -60% | 10344 | -33% | -64% | 16% of 10829 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16266 | 16214 | -17% | -41% | 16074 | -30% | -57% | 15602 | -33% | -62% | 18% of 16225 | +5760% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4921 | 4898 | -12% | -36% | 4840 | -38% | -60% | 4674 | -39% | -65% | 23% of 4902 | +18920% |
| pass | 11345 | 11316 | -18% | -43% | 11234 | -26% | -55% | 10928 | -30% | -61% | 16% of 11323 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12289 | 12243 | -19% | -51% | 12122 | -32% | -61% | 11731 | -35% | -65% | 17% of 12251 | +105% |
| yes | 3977 | 3971 | -10% | -1% | 3952 | -23% | -8% | 3871 | -25% | -15% | 23% of 3974 | +23110% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11803 | 11755 | -16% | -48% | 11641 | -30% | -59% | 11282 | -33% | -63% | 17% of 11766 | +105% |
| yes | 4437 | 4433 | -17% | -5% | 4407 | -29% | -24% | 4294 | -32% | -37% | 21% of 4433 | +20736% |
