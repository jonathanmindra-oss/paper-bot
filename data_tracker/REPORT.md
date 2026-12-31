# Coin tracker

Updated 2026-12-31 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20659 (each once, at first sight)
- Scam filter: 14095 pass, 6564 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5339 | 5333 | -18% | -11% | 5294 | -31% | -40% | 5207 | -35% | -57% | 23% of 5333 | +17991% |
| soltracker | 14415 | 14397 | -20% | -51% | 14289 | -34% | -60% | 13975 | -37% | -64% | 16% of 14404 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20659 | 20631 | -18% | -44% | 20488 | -32% | -58% | 20091 | -36% | -63% | 18% of 20642 | +4721% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6564 | 6558 | -15% | -41% | 6512 | -40% | -60% | 6372 | -43% | -65% | 23% of 6562 | +14087% |
| pass | 14095 | 14073 | -20% | -44% | 13976 | -29% | -56% | 13719 | -33% | -62% | 16% of 14080 | +356% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16068 | 16048 | -21% | -51% | 15932 | -35% | -61% | 15593 | -38% | -65% | 17% of 16056 | +99% |
| yes | 4591 | 4583 | -11% | -2% | 4556 | -24% | -12% | 4498 | -28% | -21% | 25% of 4586 | +20889% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15294 | 15272 | -19% | -48% | 15168 | -33% | -59% | 14858 | -36% | -63% | 17% of 15283 | +99% |
| yes | 5339 | 5333 | -18% | -11% | 5294 | -31% | -40% | 5207 | -35% | -57% | 23% of 5333 | +17991% |
