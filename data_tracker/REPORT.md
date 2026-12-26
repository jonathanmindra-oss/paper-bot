# Coin tracker

Updated 2026-12-26 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17951 (each once, at first sight)
- Scam filter: 12376 pass, 5575 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4771 | 4768 | -17% | -7% | 4756 | -30% | -31% | 4653 | -34% | -45% | 22% of 4768 | +19221% |
| soltracker | 12235 | 12211 | -18% | -51% | 12114 | -32% | -60% | 11769 | -35% | -64% | 16% of 12218 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17951 | 17921 | -17% | -43% | 17815 | -31% | -57% | 17374 | -34% | -62% | 18% of 17932 | +5206% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5575 | 5562 | -13% | -38% | 5524 | -39% | -61% | 5362 | -41% | -65% | 23% of 5566 | +16590% |
| pass | 12376 | 12359 | -19% | -44% | 12291 | -27% | -56% | 12012 | -31% | -61% | 16% of 12366 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13742 | 13717 | -20% | -51% | 13618 | -33% | -61% | 13250 | -36% | -65% | 17% of 13725 | +103% |
| yes | 4209 | 4204 | -10% | -2% | 4197 | -23% | -9% | 4124 | -27% | -18% | 23% of 4207 | +21767% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13154 | 13127 | -17% | -49% | 13033 | -31% | -59% | 12695 | -34% | -63% | 17% of 13138 | +103% |
| yes | 4771 | 4768 | -17% | -7% | 4756 | -30% | -31% | 4653 | -34% | -45% | 22% of 4768 | +19221% |
