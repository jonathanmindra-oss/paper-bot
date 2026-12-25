# Coin tracker

Updated 2026-12-25 15:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17451 (each once, at first sight)
- Scam filter: 12056 pass, 5395 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4669 | 4662 | -17% | -6% | 4641 | -29% | -29% | 4556 | -33% | -43% | 21% of 4662 | +19695% |
| soltracker | 11826 | 11796 | -18% | -51% | 11713 | -32% | -60% | 11330 | -34% | -64% | 16% of 11803 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17451 | 17410 | -17% | -43% | 17306 | -30% | -57% | 16839 | -33% | -62% | 18% of 17421 | +5357% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5395 | 5375 | -13% | -38% | 5341 | -39% | -60% | 5158 | -40% | -65% | 23% of 5379 | +17156% |
| pass | 12056 | 12035 | -19% | -44% | 11965 | -27% | -56% | 11681 | -30% | -61% | 16% of 12042 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13313 | 13280 | -19% | -51% | 13189 | -33% | -61% | 12784 | -36% | -65% | 17% of 13288 | +104% |
| yes | 4138 | 4130 | -10% | -2% | 4117 | -23% | -9% | 4055 | -27% | -17% | 23% of 4133 | +22188% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12756 | 12722 | -17% | -49% | 12639 | -31% | -59% | 12257 | -34% | -63% | 17% of 12733 | +104% |
| yes | 4669 | 4662 | -17% | -6% | 4641 | -29% | -29% | 4556 | -33% | -43% | 21% of 4662 | +19695% |
