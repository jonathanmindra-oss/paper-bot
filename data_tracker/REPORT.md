# Coin tracker

Updated 2026-12-11 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9119 (each once, at first sight)
- Scam filter: 6718 pass, 2401 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3051 | 3042 | -14% | -2% | 3013 | -22% | -7% | 2894 | -25% | -12% | 16% of 3042 | +30290% |
| soltracker | 5032 | 5003 | -16% | -49% | 4905 | -29% | -60% | 4591 | -33% | -64% | 15% of 5006 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9119 | 9079 | -15% | -25% | 8952 | -26% | -51% | 8530 | -30% | -57% | 18% of 9086 | +10258% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2401 | 2394 | -7% | -6% | 2356 | -34% | -48% | 2257 | -35% | -57% | 22% of 2395 | +38748% |
| pass | 6718 | 6685 | -17% | -32% | 6596 | -24% | -51% | 6273 | -29% | -57% | 16% of 6691 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6112 | 6081 | -18% | -49% | 5972 | -30% | -60% | 5625 | -34% | -65% | 17% of 6085 | +101% |
| yes | 3007 | 2998 | -8% | -1% | 2980 | -18% | -4% | 2905 | -23% | -9% | 20% of 3001 | +30621% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6042 | 6011 | -15% | -42% | 5913 | -28% | -57% | 5610 | -33% | -62% | 19% of 6018 | +99% |
| yes | 3051 | 3042 | -14% | -2% | 3013 | -22% | -7% | 2894 | -25% | -12% | 16% of 3042 | +30290% |
