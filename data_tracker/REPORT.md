# Coin tracker

Updated 2026-12-30 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20329 (each once, at first sight)
- Scam filter: 13869 pass, 6460 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5255 | 5252 | -18% | -10% | 5235 | -32% | -39% | 5120 | -35% | -56% | 23% of 5252 | +18192% |
| soltracker | 14164 | 14131 | -20% | -51% | 14046 | -33% | -60% | 13648 | -37% | -64% | 16% of 14138 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20329 | 20290 | -18% | -44% | 20189 | -32% | -58% | 19681 | -36% | -63% | 18% of 20301 | +4790% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6460 | 6443 | -15% | -40% | 6401 | -40% | -61% | 6217 | -43% | -65% | 23% of 6447 | +14329% |
| pass | 13869 | 13847 | -20% | -44% | 13788 | -29% | -56% | 13464 | -32% | -62% | 16% of 13854 | +360% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15794 | 15759 | -21% | -51% | 15671 | -35% | -61% | 15246 | -38% | -65% | 17% of 15767 | +99% |
| yes | 4535 | 4531 | -11% | -2% | 4518 | -24% | -11% | 4435 | -28% | -21% | 24% of 4534 | +21064% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15048 | 15012 | -18% | -49% | 14928 | -33% | -59% | 14535 | -36% | -63% | 17% of 15023 | +99% |
| yes | 5255 | 5252 | -18% | -10% | 5235 | -32% | -39% | 5120 | -35% | -56% | 23% of 5252 | +18192% |
