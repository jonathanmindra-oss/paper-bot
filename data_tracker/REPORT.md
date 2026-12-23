# Coin tracker

Updated 2026-12-23 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16028 (each once, at first sight)
- Scam filter: 11204 pass, 4824 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4396 | 4393 | -17% | -5% | 4378 | -29% | -24% | 4256 | -32% | -36% | 21% of 4393 | +20872% |
| soltracker | 10669 | 10646 | -18% | -51% | 10569 | -30% | -60% | 10133 | -33% | -64% | 16% of 10653 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16028 | 15998 | -17% | -41% | 15907 | -29% | -57% | 15356 | -33% | -62% | 18% of 16009 | +5819% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4824 | 4813 | -13% | -36% | 4790 | -38% | -60% | 4587 | -39% | -65% | 23% of 4817 | +19116% |
| pass | 11204 | 11185 | -19% | -42% | 11117 | -26% | -55% | 10769 | -30% | -61% | 16% of 11192 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12079 | 12054 | -19% | -51% | 11970 | -32% | -61% | 11509 | -35% | -65% | 17% of 12062 | +105% |
| yes | 3949 | 3944 | -10% | -1% | 3937 | -23% | -8% | 3847 | -26% | -15% | 23% of 3947 | +23198% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11606 | 11579 | -17% | -48% | 11503 | -30% | -59% | 11074 | -33% | -63% | 17% of 11590 | +105% |
| yes | 4396 | 4393 | -17% | -5% | 4378 | -29% | -24% | 4256 | -32% | -36% | 21% of 4393 | +20872% |
