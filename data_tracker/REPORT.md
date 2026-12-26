# Coin tracker

Updated 2026-12-26 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18022 (each once, at first sight)
- Scam filter: 12431 pass, 5591 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4782 | 4776 | -17% | -7% | 4762 | -30% | -31% | 4670 | -34% | -45% | 22% of 4776 | +19197% |
| soltracker | 12296 | 12265 | -19% | -51% | 12175 | -32% | -60% | 11822 | -35% | -64% | 16% of 12272 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18022 | 17981 | -17% | -43% | 17880 | -31% | -57% | 17444 | -34% | -62% | 18% of 17992 | +5187% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5591 | 5582 | -13% | -39% | 5551 | -39% | -61% | 5392 | -41% | -65% | 23% of 5586 | +16510% |
| pass | 12431 | 12399 | -19% | -44% | 12329 | -27% | -56% | 12052 | -31% | -61% | 16% of 12406 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13806 | 13772 | -20% | -51% | 13680 | -33% | -61% | 13309 | -36% | -65% | 17% of 13780 | +103% |
| yes | 4216 | 4209 | -11% | -2% | 4200 | -23% | -9% | 4135 | -27% | -18% | 23% of 4212 | +21751% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13214 | 13179 | -18% | -49% | 13092 | -31% | -59% | 12748 | -34% | -63% | 17% of 13190 | +103% |
| yes | 4782 | 4776 | -17% | -7% | 4762 | -30% | -31% | 4670 | -34% | -45% | 22% of 4776 | +19197% |
