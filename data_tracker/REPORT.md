# Coin tracker

Updated 2026-12-10 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8011 (each once, at first sight)
- Scam filter: 5874 pass, 2137 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2782 | 2775 | -13% | -1% | 2741 | -20% | -5% | 2659 | -23% | -10% | 14% of 2775 | +33287% |
| soltracker | 4172 | 4143 | -16% | -49% | 4067 | -29% | -60% | 3732 | -40% | -64% | 15% of 4146 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8011 | 7971 | -14% | -20% | 7862 | -26% | -48% | 7450 | -33% | -54% | 18% of 7978 | +11666% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2137 | 2127 | -6% | -4% | 2101 | -32% | -38% | 1984 | -33% | -51% | 22% of 2128 | +43436% |
| pass | 5874 | 5844 | -17% | -27% | 5761 | -23% | -49% | 5466 | -33% | -55% | 16% of 5850 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5174 | 5143 | -17% | -47% | 5055 | -30% | -59% | 4697 | -40% | -64% | 17% of 5147 | +100% |
| yes | 2837 | 2828 | -8% | -0% | 2807 | -17% | -3% | 2753 | -21% | -8% | 19% of 2831 | +32503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5203 | 5170 | -15% | -40% | 5095 | -28% | -56% | 4777 | -39% | -61% | 20% of 5177 | +98% |
| yes | 2782 | 2775 | -13% | -1% | 2741 | -20% | -5% | 2659 | -23% | -10% | 14% of 2775 | +33287% |
