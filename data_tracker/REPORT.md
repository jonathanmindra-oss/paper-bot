# Coin tracker

Updated 2026-12-28 07:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18991 (each once, at first sight)
- Scam filter: 13033 pass, 5958 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4978 | 4976 | -18% | -9% | 4951 | -30% | -34% | 4873 | -35% | -50% | 22% of 4976 | +18467% |
| soltracker | 13086 | 13059 | -19% | -51% | 12981 | -33% | -60% | 12618 | -36% | -64% | 16% of 13066 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18991 | 18958 | -18% | -44% | 18857 | -32% | -58% | 18423 | -35% | -63% | 18% of 18969 | +4922% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5958 | 5941 | -14% | -40% | 5906 | -40% | -61% | 5730 | -42% | -65% | 23% of 5945 | +15522% |
| pass | 13033 | 13017 | -20% | -44% | 12951 | -28% | -56% | 12693 | -32% | -61% | 16% of 13024 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14649 | 14621 | -21% | -51% | 14540 | -34% | -61% | 14159 | -37% | -65% | 17% of 14629 | +101% |
| yes | 4342 | 4337 | -10% | -2% | 4317 | -23% | -10% | 4264 | -28% | -19% | 24% of 4340 | +21164% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13987 | 13956 | -18% | -49% | 13880 | -32% | -59% | 13524 | -35% | -63% | 17% of 13967 | +101% |
| yes | 4978 | 4976 | -18% | -9% | 4951 | -30% | -34% | 4873 | -35% | -50% | 22% of 4976 | +18467% |
