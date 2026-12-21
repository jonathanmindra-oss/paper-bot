# Coin tracker

Updated 2026-12-21 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14815 (each once, at first sight)
- Scam filter: 10408 pass, 4407 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4143 | 4138 | -17% | -4% | 4127 | -28% | -18% | 4046 | -32% | -30% | 20% of 4138 | +22136% |
| soltracker | 9690 | 9653 | -18% | -51% | 9582 | -30% | -60% | 9188 | -32% | -64% | 16% of 9660 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14815 | 14770 | -17% | -39% | 14688 | -29% | -56% | 14220 | -32% | -61% | 18% of 14781 | +6293% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4407 | 4389 | -11% | -31% | 4361 | -37% | -60% | 4195 | -38% | -65% | 23% of 4393 | +20985% |
| pass | 10408 | 10381 | -19% | -41% | 10327 | -26% | -55% | 10025 | -30% | -60% | 16% of 10388 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11037 | 10999 | -19% | -51% | 10925 | -32% | -61% | 10505 | -34% | -65% | 17% of 11007 | +104% |
| yes | 3778 | 3771 | -10% | -1% | 3763 | -22% | -7% | 3715 | -27% | -14% | 23% of 3774 | +24266% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10646 | 10606 | -17% | -48% | 10535 | -30% | -59% | 10148 | -32% | -63% | 18% of 10617 | +104% |
| yes | 4143 | 4138 | -17% | -4% | 4127 | -28% | -18% | 4046 | -32% | -30% | 20% of 4138 | +22136% |
