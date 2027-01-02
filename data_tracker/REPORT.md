# Coin tracker

Updated 2027-01-02 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21920 (each once, at first sight)
- Scam filter: 14989 pass, 6931 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5642 | 5636 | -19% | -13% | 5612 | -32% | -45% | 5504 | -36% | -62% | 24% of 5636 | +16976% |
| soltracker | 15389 | 15361 | -19% | -50% | 15263 | -33% | -59% | 14899 | -37% | -64% | 15% of 15368 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21920 | 21882 | -18% | -43% | 21763 | -32% | -57% | 21298 | -36% | -63% | 19% of 21893 | +4450% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6931 | 6916 | -15% | -40% | 6877 | -40% | -60% | 6763 | -43% | -65% | 23% of 6920 | +13342% |
| pass | 14989 | 14966 | -20% | -44% | 14886 | -29% | -56% | 14535 | -33% | -62% | 17% of 14973 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17108 | 17079 | -20% | -51% | 16980 | -34% | -60% | 16588 | -38% | -64% | 17% of 17087 | +98% |
| yes | 4812 | 4803 | -11% | -2% | 4783 | -25% | -13% | 4710 | -28% | -25% | 26% of 4806 | +19902% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16243 | 16220 | -18% | -48% | 16125 | -32% | -58% | 15768 | -36% | -63% | 17% of 16231 | +98% |
| yes | 5642 | 5636 | -19% | -13% | 5612 | -32% | -45% | 5504 | -36% | -62% | 24% of 5636 | +16976% |
