# Coin tracker

Updated 2026-12-25 07:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17258 (each once, at first sight)
- Scam filter: 11934 pass, 5324 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4636 | 4632 | -17% | -6% | 4613 | -30% | -29% | 4521 | -33% | -42% | 21% of 4632 | +19814% |
| soltracker | 11666 | 11647 | -18% | -51% | 11556 | -32% | -60% | 11188 | -34% | -64% | 16% of 11654 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17258 | 17231 | -17% | -43% | 17121 | -30% | -57% | 16664 | -33% | -62% | 18% of 17242 | +5413% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5324 | 5317 | -13% | -38% | 5262 | -39% | -61% | 5084 | -40% | -65% | 23% of 5321 | +17411% |
| pass | 11934 | 11914 | -19% | -44% | 11859 | -27% | -56% | 11580 | -30% | -61% | 16% of 11921 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13141 | 13120 | -19% | -51% | 13029 | -33% | -61% | 12632 | -35% | -65% | 17% of 13128 | +104% |
| yes | 4117 | 4111 | -10% | -2% | 4092 | -23% | -8% | 4032 | -26% | -17% | 23% of 4114 | +22322% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12596 | 12573 | -17% | -49% | 12482 | -31% | -59% | 12117 | -33% | -63% | 17% of 12584 | +104% |
| yes | 4636 | 4632 | -17% | -6% | 4613 | -30% | -29% | 4521 | -33% | -42% | 21% of 4632 | +19814% |
