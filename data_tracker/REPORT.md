# Coin tracker

Updated 2026-12-27 10:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18486 (each once, at first sight)
- Scam filter: 12731 pass, 5755 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4877 | 4875 | -18% | -8% | 4862 | -30% | -33% | 4763 | -34% | -47% | 22% of 4875 | +18803% |
| soltracker | 12674 | 12653 | -19% | -51% | 12581 | -32% | -60% | 12184 | -35% | -64% | 16% of 12660 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18486 | 18459 | -18% | -43% | 18376 | -31% | -57% | 17890 | -35% | -62% | 18% of 18470 | +5049% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5755 | 5745 | -14% | -39% | 5714 | -40% | -61% | 5554 | -41% | -65% | 23% of 5749 | +16041% |
| pass | 12731 | 12714 | -20% | -44% | 12662 | -28% | -56% | 12336 | -32% | -61% | 16% of 12721 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14216 | 14194 | -20% | -51% | 14117 | -34% | -61% | 13689 | -37% | -65% | 17% of 14202 | +102% |
| yes | 4270 | 4265 | -11% | -2% | 4259 | -23% | -10% | 4201 | -27% | -19% | 24% of 4268 | +21451% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13583 | 13558 | -18% | -49% | 13488 | -32% | -59% | 13101 | -35% | -63% | 17% of 13569 | +102% |
| yes | 4877 | 4875 | -18% | -8% | 4862 | -30% | -33% | 4763 | -34% | -47% | 22% of 4875 | +18803% |
