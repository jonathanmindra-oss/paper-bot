# Coin tracker

Updated 2026-11-30 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1345 (each once, at first sight)
- Scam filter: 882 pass, 463 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 115 | 104 | -27% | -21% | 80 | -44% | -51% | 0 | - | - | 30% of 106 | +52% |
| jup_trend | 870 | 826 | -2% | -0% | 687 | -4% | -1% | 0 | - | - | 2% of 826 | +132654% |
| soltracker | 382 | 356 | -17% | -48% | 248 | -28% | -58% | 0 | - | - | 11% of 356 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1345 | 1267 | -8% | -1% | 1003 | -13% | -3% | 0 | - | - | 7% of 1269 | +90886% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 463 | 441 | +0% | -0% | 359 | -10% | -1% | 0 | - | - | 9% of 441 | +253879% |
| pass | 882 | 826 | -12% | -2% | 644 | -15% | -4% | 0 | - | - | 5% of 828 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 457 | 423 | -21% | -49% | 299 | -32% | -59% | 0 | - | - | 12% of 424 | +78% |
| yes | 888 | 844 | -2% | -0% | 704 | -5% | -1% | 0 | - | - | 4% of 845 | +129453% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 475 | 441 | -19% | -43% | 316 | -32% | -58% | 0 | - | - | 15% of 443 | +79% |
| yes | 870 | 826 | -2% | -0% | 687 | -4% | -1% | 0 | - | - | 2% of 826 | +132654% |
