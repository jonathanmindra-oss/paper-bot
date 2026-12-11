# Coin tracker

Updated 2026-12-11 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8743 (each once, at first sight)
- Scam filter: 6445 pass, 2298 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2963 | 2958 | -14% | -2% | 2904 | -21% | -6% | 2799 | -24% | -11% | 15% of 2958 | +31424% |
| soltracker | 4739 | 4713 | -17% | -49% | 4617 | -29% | -60% | 4234 | -32% | -64% | 15% of 4716 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8743 | 8708 | -15% | -24% | 8564 | -26% | -50% | 8083 | -30% | -56% | 18% of 8715 | +10718% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2298 | 2291 | -7% | -5% | 2263 | -33% | -43% | 2158 | -34% | -55% | 22% of 2292 | +40335% |
| pass | 6445 | 6417 | -18% | -31% | 6301 | -23% | -51% | 5925 | -28% | -56% | 16% of 6423 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5794 | 5766 | -18% | -48% | 5654 | -30% | -60% | 5242 | -33% | -64% | 17% of 5770 | +100% |
| yes | 2949 | 2942 | -8% | -1% | 2910 | -18% | -4% | 2841 | -22% | -8% | 20% of 2945 | +31356% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5754 | 5724 | -15% | -42% | 5634 | -28% | -57% | 5258 | -32% | -61% | 19% of 5731 | +98% |
| yes | 2963 | 2958 | -14% | -2% | 2904 | -21% | -6% | 2799 | -24% | -11% | 15% of 2958 | +31424% |
