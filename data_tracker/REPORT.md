# Coin tracker

Updated 2026-12-11 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9187 (each once, at first sight)
- Scam filter: 6775 pass, 2412 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3071 | 3061 | -14% | -2% | 3029 | -22% | -7% | 2918 | -26% | -13% | 16% of 3061 | +30131% |
| soltracker | 5081 | 5049 | -17% | -49% | 4952 | -29% | -60% | 4638 | -33% | -64% | 15% of 5052 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9187 | 9142 | -15% | -26% | 9015 | -26% | -51% | 8597 | -31% | -57% | 18% of 9149 | +10187% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2412 | 2404 | -7% | -6% | 2377 | -34% | -49% | 2271 | -35% | -58% | 23% of 2405 | +38407% |
| pass | 6775 | 6738 | -17% | -32% | 6638 | -24% | -51% | 6326 | -29% | -57% | 16% of 6744 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6163 | 6129 | -18% | -49% | 6026 | -30% | -60% | 5679 | -35% | -65% | 17% of 6133 | +101% |
| yes | 3024 | 3013 | -8% | -1% | 2989 | -18% | -4% | 2918 | -23% | -9% | 20% of 3016 | +30529% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6090 | 6055 | -15% | -43% | 5960 | -29% | -57% | 5653 | -33% | -62% | 19% of 6062 | +100% |
| yes | 3071 | 3061 | -14% | -2% | 3029 | -22% | -7% | 2918 | -26% | -13% | 16% of 3061 | +30131% |
