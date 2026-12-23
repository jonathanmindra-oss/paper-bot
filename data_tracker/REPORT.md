# Coin tracker

Updated 2026-12-23 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16019 (each once, at first sight)
- Scam filter: 11199 pass, 4820 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4393 | 4388 | -17% | -5% | 4375 | -29% | -24% | 4255 | -32% | -36% | 21% of 4388 | +20886% |
| soltracker | 10663 | 10634 | -18% | -51% | 10548 | -30% | -60% | 10124 | -33% | -64% | 16% of 10641 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16019 | 15981 | -17% | -41% | 15883 | -29% | -57% | 15346 | -33% | -62% | 18% of 15992 | +5828% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4820 | 4809 | -13% | -36% | 4784 | -38% | -60% | 4584 | -39% | -65% | 23% of 4813 | +19140% |
| pass | 11199 | 11172 | -19% | -42% | 11099 | -26% | -55% | 10762 | -30% | -61% | 16% of 11179 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12072 | 12039 | -19% | -51% | 11947 | -32% | -61% | 11499 | -35% | -65% | 17% of 12047 | +105% |
| yes | 3947 | 3942 | -10% | -1% | 3936 | -23% | -8% | 3847 | -26% | -15% | 23% of 3945 | +23204% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11600 | 11567 | -17% | -48% | 11482 | -30% | -59% | 11065 | -33% | -63% | 17% of 11578 | +105% |
| yes | 4393 | 4388 | -17% | -5% | 4375 | -29% | -24% | 4255 | -32% | -36% | 21% of 4388 | +20886% |
