# Coin tracker

Updated 2026-12-24 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16735 (each once, at first sight)
- Scam filter: 11625 pass, 5110 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4529 | 4525 | -17% | -6% | 4512 | -29% | -26% | 4400 | -33% | -40% | 21% of 4525 | +20256% |
| soltracker | 11248 | 11225 | -18% | -51% | 11150 | -31% | -60% | 10685 | -34% | -64% | 16% of 11232 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16735 | 16704 | -17% | -42% | 16618 | -30% | -57% | 16044 | -33% | -62% | 18% of 16715 | +5575% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5110 | 5100 | -13% | -37% | 5060 | -38% | -60% | 4830 | -39% | -65% | 23% of 5104 | +18102% |
| pass | 11625 | 11604 | -19% | -43% | 11558 | -26% | -56% | 11214 | -30% | -61% | 16% of 11611 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12695 | 12670 | -19% | -51% | 12591 | -32% | -61% | 12095 | -35% | -65% | 17% of 12678 | +105% |
| yes | 4040 | 4034 | -10% | -1% | 4027 | -23% | -8% | 3949 | -26% | -17% | 23% of 4037 | +22682% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12180 | 12153 | -17% | -48% | 12080 | -30% | -59% | 11618 | -33% | -63% | 17% of 12164 | +105% |
| yes | 4529 | 4525 | -17% | -6% | 4512 | -29% | -26% | 4400 | -33% | -40% | 21% of 4525 | +20256% |
