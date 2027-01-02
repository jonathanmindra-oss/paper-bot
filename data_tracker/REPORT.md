# Coin tracker

Updated 2027-01-02 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21788 (each once, at first sight)
- Scam filter: 14901 pass, 6887 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5616 | 5608 | -19% | -13% | 5560 | -32% | -45% | 5482 | -36% | -62% | 24% of 5608 | +17134% |
| soltracker | 15280 | 15251 | -19% | -50% | 15122 | -33% | -59% | 14819 | -37% | -64% | 15% of 15258 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21788 | 21749 | -18% | -43% | 21576 | -32% | -57% | 21197 | -36% | -63% | 18% of 21760 | +4488% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6887 | 6872 | -15% | -40% | 6819 | -40% | -60% | 6726 | -43% | -65% | 23% of 6876 | +13455% |
| pass | 14901 | 14877 | -20% | -44% | 14757 | -28% | -56% | 14471 | -33% | -62% | 16% of 14884 | +343% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16998 | 16969 | -20% | -51% | 16830 | -34% | -60% | 16501 | -39% | -64% | 16% of 16977 | +98% |
| yes | 4790 | 4780 | -11% | -2% | 4746 | -25% | -13% | 4696 | -28% | -25% | 25% of 4783 | +20056% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16146 | 16115 | -18% | -48% | 15990 | -32% | -58% | 15689 | -36% | -63% | 17% of 16126 | +98% |
| yes | 5616 | 5608 | -19% | -13% | 5560 | -32% | -45% | 5482 | -36% | -62% | 24% of 5608 | +17134% |
