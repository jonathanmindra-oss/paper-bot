# Coin tracker

Updated 2026-12-22 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15283 (each once, at first sight)
- Scam filter: 10723 pass, 4560 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4244 | 4238 | -17% | -5% | 4208 | -28% | -20% | 4119 | -31% | -33% | 20% of 4238 | +21711% |
| soltracker | 10066 | 10038 | -18% | -51% | 9945 | -31% | -60% | 9560 | -33% | -64% | 16% of 10045 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15283 | 15245 | -17% | -40% | 15126 | -29% | -56% | 14660 | -32% | -62% | 18% of 15256 | +6113% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4560 | 4545 | -12% | -32% | 4505 | -37% | -60% | 4350 | -39% | -65% | 23% of 4549 | +20317% |
| pass | 10723 | 10700 | -19% | -42% | 10621 | -26% | -55% | 10310 | -30% | -60% | 16% of 10707 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11442 | 11411 | -19% | -51% | 11312 | -32% | -61% | 10900 | -34% | -65% | 17% of 11419 | +104% |
| yes | 3841 | 3834 | -10% | -1% | 3814 | -22% | -7% | 3760 | -26% | -14% | 23% of 3837 | +23942% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11013 | 10981 | -17% | -48% | 10892 | -30% | -59% | 10515 | -33% | -63% | 18% of 10992 | +104% |
| yes | 4244 | 4238 | -17% | -5% | 4208 | -28% | -20% | 4119 | -31% | -33% | 20% of 4238 | +21711% |
