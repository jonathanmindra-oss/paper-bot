# Coin tracker

Updated 2027-01-02 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22074 (each once, at first sight)
- Scam filter: 15081 pass, 6993 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5666 | 5661 | -19% | -13% | 5649 | -32% | -46% | 5530 | -36% | -62% | 24% of 5661 | +16866% |
| soltracker | 15519 | 15489 | -19% | -50% | 15417 | -32% | -59% | 15012 | -37% | -64% | 15% of 15496 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22074 | 22035 | -18% | -43% | 21951 | -32% | -57% | 21436 | -36% | -63% | 18% of 22046 | +4413% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6993 | 6980 | -15% | -40% | 6943 | -40% | -60% | 6789 | -43% | -65% | 23% of 6984 | +13217% |
| pass | 15081 | 15055 | -20% | -44% | 15008 | -28% | -56% | 14647 | -33% | -62% | 17% of 15062 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17246 | 17214 | -20% | -50% | 17136 | -34% | -60% | 16712 | -38% | -64% | 17% of 17222 | +98% |
| yes | 4828 | 4821 | -11% | -2% | 4815 | -25% | -13% | 4724 | -28% | -25% | 26% of 4824 | +19770% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16373 | 16339 | -18% | -48% | 16267 | -32% | -58% | 15880 | -36% | -63% | 17% of 16350 | +99% |
| yes | 5666 | 5661 | -19% | -13% | 5649 | -32% | -46% | 5530 | -36% | -62% | 24% of 5661 | +16866% |
