# Coin tracker

Updated 2026-12-26 11:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17921 (each once, at first sight)
- Scam filter: 12359 pass, 5562 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4766 | 4764 | -17% | -7% | 4749 | -30% | -30% | 4645 | -34% | -44% | 22% of 4764 | +19249% |
| soltracker | 12208 | 12181 | -18% | -51% | 12089 | -32% | -60% | 11742 | -35% | -64% | 16% of 12188 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17921 | 17888 | -17% | -43% | 17783 | -31% | -57% | 17339 | -34% | -62% | 18% of 17899 | +5215% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5562 | 5553 | -13% | -38% | 5514 | -39% | -61% | 5351 | -40% | -65% | 23% of 5557 | +16620% |
| pass | 12359 | 12335 | -19% | -44% | 12269 | -27% | -56% | 11988 | -31% | -61% | 16% of 12342 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13714 | 13686 | -20% | -51% | 13591 | -33% | -61% | 13220 | -36% | -65% | 17% of 13694 | +103% |
| yes | 4207 | 4202 | -10% | -2% | 4192 | -23% | -9% | 4119 | -27% | -18% | 23% of 4205 | +21793% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13129 | 13098 | -17% | -49% | 13008 | -31% | -59% | 12668 | -34% | -63% | 17% of 13109 | +103% |
| yes | 4766 | 4764 | -17% | -7% | 4749 | -30% | -30% | 4645 | -34% | -44% | 22% of 4764 | +19249% |
