# Coin tracker

Updated 2027-01-02 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22278 (each once, at first sight)
- Scam filter: 15221 pass, 7057 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5702 | 5695 | -18% | -14% | 5664 | -32% | -46% | 5570 | -36% | -63% | 24% of 5695 | +16821% |
| soltracker | 15688 | 15654 | -19% | -50% | 15501 | -32% | -59% | 15150 | -37% | -63% | 15% of 15661 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22278 | 22233 | -18% | -43% | 22050 | -32% | -57% | 21614 | -36% | -63% | 18% of 22244 | +4393% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7057 | 7041 | -15% | -40% | 6985 | -40% | -60% | 6832 | -43% | -65% | 23% of 7045 | +13138% |
| pass | 15221 | 15192 | -19% | -44% | 15065 | -28% | -56% | 14782 | -33% | -62% | 17% of 15199 | +338% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17426 | 17388 | -20% | -50% | 17226 | -34% | -60% | 16859 | -38% | -64% | 16% of 17396 | +98% |
| yes | 4852 | 4845 | -11% | -2% | 4824 | -25% | -13% | 4755 | -28% | -25% | 26% of 4848 | +19734% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16541 | 16503 | -18% | -48% | 16351 | -32% | -58% | 16018 | -36% | -63% | 17% of 16514 | +98% |
| yes | 5702 | 5695 | -18% | -14% | 5664 | -32% | -46% | 5570 | -36% | -63% | 24% of 5695 | +16821% |
