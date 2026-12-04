# Coin tracker

Updated 2026-12-04 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4497 (each once, at first sight)
- Scam filter: 3225 pass, 1272 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 722 | 710 | -4% | -10% | 672 | -34% | -42% | 530 | -50% | -69% | 35% of 714 | +76% |
| jup_trend | 1927 | 1921 | -10% | -1% | 1901 | -13% | -3% | 1728 | -16% | -4% | 9% of 1921 | +47968% |
| soltracker | 1968 | 1945 | -11% | -50% | 1867 | -19% | -60% | 1473 | -37% | -63% | 13% of 1946 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4497 | 4456 | -10% | -7% | 4320 | -18% | -31% | 3620 | -28% | -44% | 14% of 4461 | +21174% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1272 | 1262 | -3% | -1% | 1233 | -25% | -9% | 1076 | -27% | -18% | 16% of 1262 | +73978% |
| pass | 3225 | 3194 | -12% | -11% | 3087 | -15% | -37% | 2544 | -29% | -49% | 14% of 3199 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2475 | 2446 | -12% | -48% | 2342 | -23% | -60% | 1858 | -41% | -65% | 15% of 2448 | +120% |
| yes | 2022 | 2010 | -7% | -0% | 1978 | -11% | -2% | 1762 | -15% | -4% | 13% of 2013 | +46102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2556 | 2521 | -10% | -43% | 2405 | -21% | -57% | 1892 | -39% | -63% | 18% of 2526 | +118% |
| yes | 1927 | 1921 | -10% | -1% | 1901 | -13% | -3% | 1728 | -16% | -4% | 9% of 1921 | +47968% |
