# Coin tracker

Updated 2026-12-10 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8271 (each once, at first sight)
- Scam filter: 6074 pass, 2197 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2833 | 2829 | -13% | -1% | 2811 | -20% | -6% | 2708 | -24% | -10% | 15% of 2829 | +32462% |
| soltracker | 4385 | 4372 | -17% | -49% | 4289 | -29% | -60% | 3927 | -31% | -64% | 15% of 4375 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8271 | 8250 | -14% | -21% | 8149 | -25% | -49% | 7691 | -29% | -55% | 18% of 8257 | +11259% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2197 | 2193 | -6% | -4% | 2171 | -33% | -40% | 2059 | -33% | -53% | 22% of 2194 | +42039% |
| pass | 6074 | 6057 | -17% | -28% | 5978 | -23% | -50% | 5632 | -27% | -55% | 16% of 6063 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5405 | 5390 | -18% | -48% | 5301 | -30% | -59% | 4905 | -33% | -64% | 17% of 5394 | +101% |
| yes | 2866 | 2860 | -8% | -0% | 2848 | -18% | -3% | 2786 | -22% | -8% | 19% of 2863 | +32037% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5412 | 5395 | -15% | -41% | 5312 | -28% | -56% | 4969 | -31% | -61% | 19% of 5402 | +98% |
| yes | 2833 | 2829 | -13% | -1% | 2811 | -20% | -6% | 2708 | -24% | -10% | 15% of 2829 | +32462% |
