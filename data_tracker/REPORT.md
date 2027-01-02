# Coin tracker

Updated 2027-01-02 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21771 (each once, at first sight)
- Scam filter: 14890 pass, 6881 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5611 | 5602 | -19% | -13% | 5554 | -32% | -45% | 5479 | -36% | -62% | 24% of 5602 | +17153% |
| soltracker | 15268 | 15237 | -19% | -50% | 15113 | -33% | -59% | 14814 | -37% | -64% | 15% of 15244 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21771 | 21729 | -18% | -43% | 21561 | -32% | -57% | 21189 | -36% | -63% | 18% of 21740 | +4491% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6881 | 6868 | -15% | -40% | 6818 | -40% | -60% | 6724 | -43% | -65% | 23% of 6872 | +13457% |
| pass | 14890 | 14861 | -20% | -44% | 14743 | -28% | -56% | 14465 | -33% | -62% | 16% of 14868 | +343% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16986 | 16953 | -20% | -51% | 16820 | -34% | -60% | 16496 | -39% | -64% | 16% of 16961 | +98% |
| yes | 4785 | 4776 | -11% | -2% | 4741 | -25% | -13% | 4693 | -28% | -24% | 25% of 4779 | +20077% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16134 | 16101 | -18% | -48% | 15981 | -32% | -58% | 15684 | -36% | -63% | 17% of 16112 | +98% |
| yes | 5611 | 5602 | -19% | -13% | 5554 | -32% | -45% | 5479 | -36% | -62% | 24% of 5602 | +17153% |
