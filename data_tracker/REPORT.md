# Coin tracker

Updated 2026-12-23 15:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16183 (each once, at first sight)
- Scam filter: 11298 pass, 4885 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4427 | 4420 | -17% | -5% | 4395 | -29% | -24% | 4282 | -32% | -36% | 21% of 4420 | +20792% |
| soltracker | 10793 | 10763 | -18% | -51% | 10664 | -30% | -60% | 10261 | -33% | -64% | 16% of 10770 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16183 | 16142 | -17% | -41% | 16018 | -30% | -57% | 15508 | -33% | -62% | 18% of 16153 | +5779% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4885 | 4864 | -12% | -36% | 4819 | -38% | -60% | 4637 | -39% | -65% | 23% of 4868 | +19002% |
| pass | 11298 | 11278 | -19% | -43% | 11199 | -26% | -55% | 10871 | -30% | -61% | 16% of 11285 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12214 | 12179 | -19% | -51% | 12073 | -32% | -61% | 11643 | -35% | -65% | 17% of 12187 | +105% |
| yes | 3969 | 3963 | -10% | -1% | 3945 | -23% | -8% | 3865 | -26% | -15% | 23% of 3966 | +23151% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11730 | 11696 | -17% | -48% | 11597 | -30% | -59% | 11200 | -33% | -63% | 17% of 11707 | +105% |
| yes | 4427 | 4420 | -17% | -5% | 4395 | -29% | -24% | 4282 | -32% | -36% | 21% of 4420 | +20792% |
