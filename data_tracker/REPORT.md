# Coin tracker

Updated 2026-12-25 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17489 (each once, at first sight)
- Scam filter: 12072 pass, 5417 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4674 | 4669 | -17% | -6% | 4642 | -29% | -29% | 4559 | -33% | -43% | 21% of 4669 | +19691% |
| soltracker | 11859 | 11819 | -18% | -51% | 11721 | -32% | -60% | 11364 | -34% | -64% | 16% of 11826 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17489 | 17440 | -17% | -43% | 17315 | -30% | -57% | 16876 | -33% | -62% | 18% of 17451 | +5354% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5417 | 5391 | -13% | -38% | 5344 | -39% | -60% | 5174 | -40% | -65% | 23% of 5395 | +17146% |
| pass | 12072 | 12049 | -19% | -44% | 11971 | -27% | -56% | 11702 | -31% | -61% | 16% of 12056 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13347 | 13305 | -19% | -51% | 13198 | -33% | -61% | 12818 | -36% | -65% | 17% of 13313 | +104% |
| yes | 4142 | 4135 | -10% | -2% | 4117 | -23% | -9% | 4058 | -27% | -17% | 23% of 4138 | +22188% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12789 | 12745 | -17% | -49% | 12647 | -31% | -59% | 12291 | -34% | -63% | 17% of 12756 | +104% |
| yes | 4674 | 4669 | -17% | -6% | 4642 | -29% | -29% | 4559 | -33% | -43% | 21% of 4669 | +19691% |
