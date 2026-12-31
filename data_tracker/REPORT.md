# Coin tracker

Updated 2026-12-31 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21176 (each once, at first sight)
- Scam filter: 14455 pass, 6721 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5470 | 5463 | -19% | -13% | 5429 | -32% | -43% | 5336 | -35% | -60% | 24% of 5463 | +17545% |
| soltracker | 14805 | 14782 | -19% | -50% | 14715 | -33% | -59% | 14400 | -37% | -64% | 15% of 14789 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21176 | 21142 | -18% | -44% | 21041 | -32% | -58% | 20637 | -36% | -63% | 19% of 21153 | +4599% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6721 | 6712 | -15% | -41% | 6689 | -40% | -60% | 6559 | -43% | -65% | 23% of 6716 | +13716% |
| pass | 14455 | 14430 | -20% | -44% | 14352 | -28% | -56% | 14078 | -33% | -62% | 17% of 14437 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16486 | 16460 | -20% | -51% | 16386 | -34% | -60% | 16052 | -38% | -65% | 17% of 16468 | +98% |
| yes | 4690 | 4682 | -12% | -2% | 4655 | -24% | -12% | 4585 | -27% | -23% | 25% of 4685 | +20446% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15680 | 15653 | -18% | -48% | 15586 | -32% | -58% | 15275 | -36% | -63% | 17% of 15664 | +99% |
| yes | 5470 | 5463 | -19% | -13% | 5429 | -32% | -43% | 5336 | -35% | -60% | 24% of 5463 | +17545% |
