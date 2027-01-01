# Coin tracker

Updated 2027-01-01 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21354 (each once, at first sight)
- Scam filter: 14580 pass, 6774 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5514 | 5511 | -19% | -13% | 5489 | -32% | -44% | 5386 | -36% | -61% | 24% of 5511 | +17354% |
| soltracker | 14941 | 14918 | -19% | -50% | 14860 | -33% | -59% | 14582 | -37% | -64% | 15% of 14925 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21354 | 21324 | -18% | -44% | 21244 | -32% | -57% | 20866 | -36% | -63% | 19% of 21335 | +4556% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6774 | 6766 | -15% | -40% | 6747 | -40% | -60% | 6624 | -43% | -65% | 23% of 6770 | +13598% |
| pass | 14580 | 14558 | -20% | -44% | 14497 | -29% | -56% | 14242 | -33% | -62% | 17% of 14565 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16635 | 16611 | -20% | -51% | 16545 | -34% | -60% | 16243 | -38% | -65% | 17% of 16619 | +98% |
| yes | 4719 | 4713 | -12% | -2% | 4699 | -25% | -13% | 4623 | -28% | -23% | 25% of 4716 | +20256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15814 | 15787 | -18% | -48% | 15729 | -32% | -58% | 15454 | -36% | -63% | 17% of 15798 | +98% |
| yes | 5514 | 5511 | -19% | -13% | 5489 | -32% | -44% | 5386 | -36% | -61% | 24% of 5511 | +17354% |
