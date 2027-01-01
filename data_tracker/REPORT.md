# Coin tracker

Updated 2027-01-01 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21552 (each once, at first sight)
- Scam filter: 14736 pass, 6816 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5550 | 5540 | -19% | -13% | 5519 | -32% | -44% | 5430 | -36% | -61% | 24% of 5540 | +17261% |
| soltracker | 15104 | 15069 | -19% | -50% | 14971 | -33% | -59% | 14716 | -37% | -64% | 15% of 15076 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21552 | 21503 | -18% | -44% | 21385 | -32% | -57% | 21043 | -36% | -63% | 18% of 21514 | +4527% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6816 | 6805 | -15% | -40% | 6779 | -40% | -60% | 6690 | -43% | -65% | 23% of 6809 | +13534% |
| pass | 14736 | 14698 | -20% | -44% | 14606 | -28% | -56% | 14353 | -33% | -62% | 17% of 14705 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16810 | 16772 | -20% | -51% | 16665 | -34% | -60% | 16387 | -39% | -65% | 17% of 16780 | +98% |
| yes | 4742 | 4731 | -12% | -2% | 4720 | -25% | -13% | 4656 | -28% | -24% | 25% of 4734 | +20166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15976 | 15937 | -18% | -48% | 15840 | -32% | -58% | 15587 | -36% | -63% | 17% of 15948 | +98% |
| yes | 5550 | 5540 | -19% | -13% | 5519 | -32% | -44% | 5430 | -36% | -61% | 24% of 5540 | +17261% |
