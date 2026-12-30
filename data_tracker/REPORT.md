# Coin tracker

Updated 2026-12-30 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20495 (each once, at first sight)
- Scam filter: 13979 pass, 6516 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5292 | 5288 | -18% | -11% | 5259 | -31% | -40% | 5159 | -35% | -56% | 23% of 5288 | +18109% |
| soltracker | 14294 | 14263 | -20% | -51% | 14185 | -34% | -60% | 13813 | -37% | -64% | 16% of 14270 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20495 | 20456 | -18% | -44% | 20350 | -32% | -58% | 19883 | -36% | -63% | 18% of 20467 | +4752% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6516 | 6503 | -15% | -40% | 6465 | -40% | -61% | 6296 | -43% | -65% | 23% of 6507 | +14188% |
| pass | 13979 | 13953 | -20% | -44% | 13885 | -29% | -56% | 13587 | -32% | -61% | 16% of 13960 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15938 | 15904 | -20% | -51% | 15817 | -35% | -61% | 15420 | -38% | -65% | 17% of 15912 | +99% |
| yes | 4557 | 4552 | -11% | -2% | 4533 | -24% | -12% | 4463 | -27% | -21% | 24% of 4555 | +20994% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15177 | 15142 | -18% | -48% | 15065 | -33% | -59% | 14698 | -36% | -63% | 17% of 15153 | +99% |
| yes | 5292 | 5288 | -18% | -11% | 5259 | -31% | -40% | 5159 | -35% | -56% | 23% of 5288 | +18109% |
