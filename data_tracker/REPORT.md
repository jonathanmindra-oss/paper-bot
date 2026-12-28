# Coin tracker

Updated 2026-12-28 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19150 (each once, at first sight)
- Scam filter: 13138 pass, 6012 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5001 | 4995 | -18% | -9% | 4982 | -30% | -34% | 4889 | -35% | -50% | 22% of 4995 | +18352% |
| soltracker | 13223 | 13200 | -19% | -51% | 13111 | -33% | -60% | 12740 | -36% | -64% | 16% of 13207 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19150 | 19118 | -18% | -44% | 19016 | -32% | -58% | 18560 | -35% | -63% | 18% of 19129 | +4881% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6012 | 6002 | -14% | -40% | 5967 | -40% | -61% | 5783 | -42% | -65% | 23% of 6006 | +15364% |
| pass | 13138 | 13116 | -20% | -44% | 13049 | -28% | -56% | 12777 | -32% | -61% | 16% of 13123 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14793 | 14768 | -20% | -51% | 14674 | -34% | -61% | 14283 | -37% | -65% | 17% of 14776 | +100% |
| yes | 4357 | 4350 | -11% | -2% | 4342 | -23% | -10% | 4277 | -28% | -19% | 24% of 4353 | +21043% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14123 | 14097 | -18% | -49% | 14008 | -32% | -59% | 13645 | -35% | -63% | 17% of 14108 | +100% |
| yes | 5001 | 4995 | -18% | -9% | 4982 | -30% | -34% | 4889 | -35% | -50% | 22% of 4995 | +18352% |
