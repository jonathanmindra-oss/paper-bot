# Coin tracker

Updated 2026-12-30 03:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20183 (each once, at first sight)
- Scam filter: 13781 pass, 6402 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5230 | 5221 | -18% | -10% | 5188 | -31% | -38% | 5090 | -35% | -56% | 23% of 5221 | +18356% |
| soltracker | 14041 | 14026 | -19% | -51% | 13913 | -33% | -60% | 13541 | -37% | -64% | 16% of 14033 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20183 | 20156 | -18% | -44% | 20010 | -32% | -58% | 19544 | -36% | -63% | 18% of 20167 | +4832% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6402 | 6395 | -14% | -40% | 6349 | -40% | -61% | 6156 | -43% | -65% | 23% of 6399 | +14446% |
| pass | 13781 | 13761 | -20% | -44% | 13661 | -28% | -56% | 13388 | -32% | -61% | 16% of 13768 | +363% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15664 | 15647 | -21% | -51% | 15523 | -35% | -61% | 15135 | -38% | -65% | 17% of 15655 | +99% |
| yes | 4519 | 4509 | -11% | -2% | 4487 | -24% | -11% | 4409 | -28% | -20% | 24% of 4512 | +21209% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14927 | 14909 | -18% | -49% | 14796 | -33% | -59% | 14428 | -36% | -63% | 17% of 14920 | +100% |
| yes | 5230 | 5221 | -18% | -10% | 5188 | -31% | -38% | 5090 | -35% | -56% | 23% of 5221 | +18356% |
