# Coin tracker

Updated 2026-12-27 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18329 (each once, at first sight)
- Scam filter: 12630 pass, 5699 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4847 | 4840 | -18% | -8% | 4802 | -30% | -31% | 4733 | -34% | -47% | 22% of 4840 | +19037% |
| soltracker | 12543 | 12523 | -19% | -51% | 12400 | -33% | -60% | 12039 | -35% | -64% | 16% of 12530 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18329 | 18298 | -18% | -43% | 18140 | -31% | -57% | 17718 | -34% | -62% | 18% of 18309 | +5114% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5699 | 5692 | -14% | -39% | 5644 | -39% | -61% | 5489 | -41% | -65% | 23% of 5696 | +16239% |
| pass | 12630 | 12606 | -20% | -44% | 12496 | -28% | -56% | 12229 | -31% | -61% | 16% of 12613 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14074 | 14051 | -20% | -51% | 13914 | -34% | -61% | 13540 | -37% | -65% | 17% of 14059 | +102% |
| yes | 4255 | 4247 | -11% | -2% | 4226 | -23% | -9% | 4178 | -27% | -19% | 24% of 4250 | +21618% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13456 | 13432 | -18% | -49% | 13312 | -32% | -59% | 12959 | -35% | -63% | 17% of 13443 | +102% |
| yes | 4847 | 4840 | -18% | -8% | 4802 | -30% | -31% | 4733 | -34% | -47% | 22% of 4840 | +19037% |
