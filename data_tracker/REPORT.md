# Coin tracker

Updated 2026-12-24 12:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16769 (each once, at first sight)
- Scam filter: 11644 pass, 5125 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4539 | 4531 | -17% | -6% | 4518 | -29% | -26% | 4408 | -33% | -40% | 21% of 4531 | +20229% |
| soltracker | 11272 | 11249 | -18% | -51% | 11170 | -31% | -60% | 10718 | -33% | -64% | 16% of 11256 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16769 | 16734 | -17% | -42% | 16644 | -30% | -57% | 16085 | -33% | -62% | 18% of 16745 | +5566% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5125 | 5111 | -13% | -37% | 5073 | -38% | -60% | 4844 | -39% | -65% | 23% of 5115 | +18056% |
| pass | 11644 | 11623 | -19% | -43% | 11571 | -26% | -56% | 11241 | -30% | -61% | 16% of 11630 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12722 | 12695 | -19% | -51% | 12613 | -32% | -61% | 12133 | -35% | -65% | 17% of 12703 | +105% |
| yes | 4047 | 4039 | -10% | -1% | 4031 | -23% | -8% | 3952 | -26% | -17% | 23% of 4042 | +22659% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12204 | 12177 | -17% | -49% | 12100 | -30% | -59% | 11651 | -33% | -63% | 17% of 12188 | +105% |
| yes | 4539 | 4531 | -17% | -6% | 4518 | -29% | -26% | 4408 | -33% | -40% | 21% of 4531 | +20229% |
