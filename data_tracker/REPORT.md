# Coin tracker

Updated 2026-12-25 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17107 (each once, at first sight)
- Scam filter: 11850 pass, 5257 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4609 | 4604 | -17% | -6% | 4571 | -29% | -27% | 4493 | -33% | -42% | 21% of 4604 | +19995% |
| soltracker | 11542 | 11520 | -18% | -51% | 11401 | -31% | -60% | 11023 | -34% | -64% | 16% of 11527 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17107 | 17076 | -17% | -42% | 16925 | -30% | -57% | 16472 | -33% | -62% | 18% of 17087 | +5475% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5257 | 5247 | -13% | -38% | 5189 | -39% | -60% | 5000 | -40% | -65% | 23% of 5251 | +17654% |
| pass | 11850 | 11829 | -19% | -43% | 11736 | -26% | -56% | 11472 | -30% | -61% | 16% of 11836 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13016 | 12991 | -19% | -51% | 12859 | -32% | -61% | 12457 | -35% | -65% | 17% of 12999 | +104% |
| yes | 4091 | 4085 | -10% | -2% | 4066 | -23% | -8% | 4015 | -26% | -17% | 23% of 4088 | +22465% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12472 | 12446 | -17% | -49% | 12328 | -30% | -59% | 11953 | -33% | -63% | 17% of 12457 | +104% |
| yes | 4609 | 4604 | -17% | -6% | 4571 | -29% | -27% | 4493 | -33% | -42% | 21% of 4604 | +19995% |
