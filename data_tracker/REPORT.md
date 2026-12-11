# Coin tracker

Updated 2026-12-11 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8680 (each once, at first sight)
- Scam filter: 6397 pass, 2283 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2945 | 2933 | -14% | -2% | 2881 | -21% | -6% | 2783 | -24% | -11% | 15% of 2933 | +31675% |
| soltracker | 4692 | 4671 | -17% | -49% | 4545 | -29% | -60% | 4179 | -32% | -64% | 15% of 4674 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8680 | 8644 | -15% | -23% | 8471 | -26% | -50% | 8015 | -29% | -56% | 18% of 8651 | +10834% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2283 | 2278 | -7% | -5% | 2243 | -33% | -43% | 2138 | -34% | -55% | 22% of 2279 | +40693% |
| pass | 6397 | 6366 | -17% | -30% | 6228 | -23% | -50% | 5877 | -28% | -56% | 16% of 6372 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5743 | 5717 | -18% | -48% | 5576 | -30% | -60% | 5181 | -33% | -64% | 17% of 5721 | +100% |
| yes | 2937 | 2927 | -8% | -1% | 2895 | -18% | -4% | 2834 | -22% | -8% | 20% of 2930 | +31518% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5709 | 5685 | -15% | -42% | 5564 | -29% | -57% | 5206 | -32% | -61% | 19% of 5692 | +98% |
| yes | 2945 | 2933 | -14% | -2% | 2881 | -21% | -6% | 2783 | -24% | -11% | 15% of 2933 | +31675% |
