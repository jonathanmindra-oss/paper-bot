# Coin tracker

Updated 2027-01-02 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22046 (each once, at first sight)
- Scam filter: 15062 pass, 6984 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5661 | 5658 | -18% | -13% | 5644 | -32% | -46% | 5521 | -36% | -62% | 24% of 5658 | +16881% |
| soltracker | 15496 | 15472 | -19% | -50% | 15395 | -32% | -59% | 14997 | -37% | -64% | 15% of 15479 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22046 | 22015 | -18% | -43% | 21924 | -32% | -57% | 21413 | -36% | -63% | 18% of 22026 | +4418% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6984 | 6970 | -15% | -40% | 6933 | -40% | -60% | 6785 | -43% | -65% | 23% of 6974 | +13236% |
| pass | 15062 | 15045 | -19% | -44% | 14991 | -28% | -56% | 14628 | -33% | -62% | 17% of 15052 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17222 | 17195 | -20% | -50% | 17113 | -34% | -60% | 16693 | -38% | -64% | 17% of 17203 | +99% |
| yes | 4824 | 4820 | -11% | -2% | 4811 | -25% | -13% | 4720 | -28% | -25% | 26% of 4823 | +19787% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16350 | 16322 | -18% | -48% | 16245 | -32% | -58% | 15866 | -36% | -63% | 17% of 16333 | +99% |
| yes | 5661 | 5658 | -18% | -13% | 5644 | -32% | -46% | 5521 | -36% | -62% | 24% of 5658 | +16881% |
