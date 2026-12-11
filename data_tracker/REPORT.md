# Coin tracker

Updated 2026-12-11 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8718 (each once, at first sight)
- Scam filter: 6426 pass, 2292 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2961 | 2949 | -14% | -2% | 2895 | -21% | -6% | 2796 | -24% | -11% | 15% of 2949 | +31522% |
| soltracker | 4716 | 4689 | -17% | -49% | 4591 | -29% | -60% | 4204 | -32% | -64% | 15% of 4692 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8718 | 8677 | -15% | -24% | 8531 | -26% | -50% | 8051 | -29% | -56% | 18% of 8684 | +10759% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2292 | 2283 | -7% | -5% | 2257 | -33% | -43% | 2148 | -34% | -55% | 22% of 2284 | +40441% |
| pass | 6426 | 6394 | -18% | -31% | 6274 | -23% | -51% | 5903 | -28% | -56% | 16% of 6400 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5771 | 5740 | -18% | -48% | 5626 | -30% | -60% | 5210 | -33% | -64% | 17% of 5744 | +100% |
| yes | 2947 | 2937 | -8% | -1% | 2905 | -18% | -4% | 2841 | -22% | -8% | 20% of 2940 | +31410% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5731 | 5702 | -15% | -42% | 5610 | -28% | -57% | 5229 | -32% | -61% | 19% of 5709 | +98% |
| yes | 2961 | 2949 | -14% | -2% | 2895 | -21% | -6% | 2796 | -24% | -11% | 15% of 2949 | +31522% |
