# Coin tracker

Updated 2026-12-30 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20300 (each once, at first sight)
- Scam filter: 13853 pass, 6447 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5251 | 5249 | -18% | -10% | 5224 | -31% | -39% | 5114 | -35% | -56% | 23% of 5249 | +18230% |
| soltracker | 14138 | 14117 | -19% | -51% | 14036 | -33% | -60% | 13629 | -37% | -64% | 16% of 14124 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20300 | 20273 | -18% | -44% | 20168 | -32% | -58% | 19656 | -36% | -63% | 18% of 20284 | +4795% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6447 | 6439 | -15% | -40% | 6396 | -40% | -61% | 6203 | -43% | -65% | 23% of 6443 | +14341% |
| pass | 13853 | 13834 | -20% | -44% | 13772 | -29% | -56% | 13453 | -32% | -61% | 16% of 13841 | +360% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15767 | 15745 | -21% | -51% | 15656 | -35% | -61% | 15226 | -38% | -65% | 17% of 15753 | +99% |
| yes | 4533 | 4528 | -11% | -2% | 4512 | -24% | -11% | 4430 | -28% | -21% | 24% of 4531 | +21091% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15023 | 14998 | -18% | -48% | 14918 | -33% | -59% | 14516 | -36% | -63% | 17% of 15009 | +99% |
| yes | 5251 | 5249 | -18% | -10% | 5224 | -31% | -39% | 5114 | -35% | -56% | 23% of 5249 | +18230% |
