# Coin tracker

Updated 2026-12-23 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16134 (each once, at first sight)
- Scam filter: 11272 pass, 4862 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4414 | 4409 | -17% | -5% | 4389 | -29% | -24% | 4273 | -32% | -36% | 21% of 4409 | +20820% |
| soltracker | 10757 | 10726 | -18% | -51% | 10636 | -30% | -60% | 10212 | -33% | -64% | 16% of 10733 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16134 | 16094 | -17% | -41% | 15984 | -29% | -57% | 15450 | -33% | -62% | 18% of 16105 | +5792% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4862 | 4846 | -12% | -36% | 4809 | -38% | -60% | 4617 | -39% | -65% | 23% of 4850 | +19041% |
| pass | 11272 | 11248 | -19% | -43% | 11175 | -26% | -55% | 10833 | -30% | -61% | 16% of 11255 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12173 | 12141 | -19% | -51% | 12042 | -32% | -61% | 11591 | -35% | -65% | 17% of 12149 | +105% |
| yes | 3961 | 3953 | -10% | -1% | 3942 | -23% | -8% | 3859 | -26% | -15% | 23% of 3956 | +23168% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11694 | 11659 | -17% | -48% | 11569 | -30% | -59% | 11151 | -33% | -63% | 17% of 11670 | +105% |
| yes | 4414 | 4409 | -17% | -5% | 4389 | -29% | -24% | 4273 | -32% | -36% | 21% of 4409 | +20820% |
