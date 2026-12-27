# Coin tracker

Updated 2026-12-27 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18346 (each once, at first sight)
- Scam filter: 12641 pass, 5705 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4850 | 4844 | -18% | -8% | 4810 | -30% | -32% | 4735 | -34% | -47% | 22% of 4844 | +19006% |
| soltracker | 12557 | 12536 | -19% | -51% | 12431 | -33% | -60% | 12048 | -35% | -64% | 16% of 12543 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18346 | 18315 | -18% | -43% | 18177 | -31% | -57% | 17729 | -34% | -62% | 18% of 18326 | +5104% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5705 | 5695 | -14% | -39% | 5657 | -39% | -61% | 5494 | -41% | -65% | 23% of 5699 | +16202% |
| pass | 12641 | 12620 | -20% | -44% | 12520 | -28% | -56% | 12235 | -31% | -61% | 16% of 12627 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14090 | 14065 | -20% | -51% | 13949 | -34% | -61% | 13550 | -37% | -65% | 17% of 14073 | +102% |
| yes | 4256 | 4250 | -11% | -2% | 4228 | -23% | -9% | 4179 | -27% | -19% | 24% of 4253 | +21608% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13470 | 13445 | -18% | -49% | 13341 | -32% | -59% | 12968 | -35% | -63% | 17% of 13456 | +102% |
| yes | 4850 | 4844 | -18% | -8% | 4810 | -30% | -32% | 4735 | -34% | -47% | 22% of 4844 | +19006% |
