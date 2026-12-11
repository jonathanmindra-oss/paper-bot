# Coin tracker

Updated 2026-12-11 01:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8666 (each once, at first sight)
- Scam filter: 6385 pass, 2281 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2940 | 2930 | -14% | -2% | 2880 | -21% | -6% | 2782 | -24% | -11% | 15% of 2930 | +31686% |
| soltracker | 4682 | 4660 | -17% | -49% | 4545 | -29% | -60% | 4170 | -32% | -64% | 15% of 4663 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8666 | 8631 | -15% | -23% | 8470 | -26% | -50% | 8005 | -29% | -56% | 18% of 8638 | +10836% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2281 | 2277 | -7% | -5% | 2243 | -33% | -43% | 2136 | -34% | -55% | 22% of 2278 | +40693% |
| pass | 6385 | 6354 | -17% | -30% | 6227 | -23% | -50% | 5869 | -28% | -56% | 16% of 6360 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5730 | 5705 | -18% | -48% | 5575 | -30% | -60% | 5171 | -33% | -64% | 17% of 5709 | +100% |
| yes | 2936 | 2926 | -8% | -1% | 2895 | -18% | -4% | 2834 | -22% | -8% | 20% of 2929 | +31518% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5700 | 5675 | -15% | -42% | 5564 | -29% | -57% | 5197 | -32% | -61% | 19% of 5682 | +98% |
| yes | 2940 | 2930 | -14% | -2% | 2880 | -21% | -6% | 2782 | -24% | -11% | 15% of 2930 | +31686% |
