# Coin tracker

Updated 2026-12-30 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20314 (each once, at first sight)
- Scam filter: 13859 pass, 6455 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5253 | 5249 | -18% | -10% | 5232 | -32% | -39% | 5116 | -35% | -56% | 23% of 5249 | +18202% |
| soltracker | 14150 | 14123 | -20% | -51% | 14040 | -33% | -60% | 13639 | -37% | -64% | 16% of 14130 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20314 | 20279 | -18% | -44% | 20180 | -32% | -58% | 19668 | -36% | -63% | 18% of 20290 | +4792% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6455 | 6442 | -15% | -40% | 6399 | -40% | -61% | 6210 | -43% | -65% | 23% of 6446 | +14334% |
| pass | 13859 | 13837 | -20% | -44% | 13781 | -29% | -56% | 13458 | -32% | -61% | 16% of 13844 | +360% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15779 | 15751 | -21% | -51% | 15663 | -35% | -61% | 15236 | -38% | -65% | 17% of 15759 | +99% |
| yes | 4535 | 4528 | -11% | -2% | 4517 | -24% | -11% | 4432 | -28% | -21% | 24% of 4531 | +21068% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15035 | 15004 | -18% | -49% | 14922 | -33% | -59% | 14526 | -36% | -63% | 17% of 15015 | +99% |
| yes | 5253 | 5249 | -18% | -10% | 5232 | -32% | -39% | 5116 | -35% | -56% | 23% of 5249 | +18202% |
