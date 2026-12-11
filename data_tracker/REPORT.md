# Coin tracker

Updated 2026-12-11 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9107 (each once, at first sight)
- Scam filter: 6708 pass, 2399 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3050 | 3041 | -14% | -2% | 3012 | -22% | -7% | 2893 | -25% | -12% | 16% of 3041 | +30300% |
| soltracker | 5020 | 4996 | -16% | -49% | 4892 | -29% | -60% | 4576 | -33% | -64% | 15% of 4999 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9107 | 9071 | -15% | -25% | 8938 | -26% | -51% | 8514 | -30% | -57% | 18% of 9078 | +10274% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2399 | 2389 | -7% | -6% | 2351 | -33% | -48% | 2256 | -35% | -57% | 23% of 2390 | +38830% |
| pass | 6708 | 6682 | -17% | -32% | 6587 | -24% | -51% | 6258 | -29% | -57% | 16% of 6688 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6100 | 6074 | -18% | -49% | 5958 | -30% | -60% | 5610 | -34% | -65% | 17% of 6078 | +101% |
| yes | 3007 | 2997 | -8% | -1% | 2980 | -18% | -4% | 2904 | -23% | -9% | 20% of 3000 | +30621% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6031 | 6004 | -15% | -42% | 5900 | -28% | -57% | 5595 | -33% | -62% | 19% of 6011 | +99% |
| yes | 3050 | 3041 | -14% | -2% | 3012 | -22% | -7% | 2893 | -25% | -12% | 16% of 3041 | +30300% |
