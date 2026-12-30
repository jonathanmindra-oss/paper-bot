# Coin tracker

Updated 2026-12-30 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20274 (each once, at first sight)
- Scam filter: 13836 pass, 6438 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5247 | 5242 | -18% | -10% | 5216 | -31% | -38% | 5109 | -35% | -56% | 23% of 5242 | +18258% |
| soltracker | 14116 | 14084 | -19% | -51% | 14004 | -33% | -60% | 13610 | -37% | -64% | 16% of 14091 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20274 | 20233 | -18% | -44% | 20129 | -32% | -58% | 19632 | -36% | -63% | 18% of 20244 | +4804% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6438 | 6417 | -14% | -40% | 6383 | -40% | -61% | 6199 | -43% | -65% | 23% of 6421 | +14370% |
| pass | 13836 | 13816 | -20% | -44% | 13746 | -29% | -56% | 13433 | -32% | -61% | 16% of 13823 | +361% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15745 | 15711 | -21% | -51% | 15625 | -35% | -61% | 15205 | -38% | -65% | 17% of 15719 | +99% |
| yes | 4529 | 4522 | -11% | -2% | 4504 | -24% | -11% | 4427 | -28% | -21% | 24% of 4525 | +21129% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15001 | 14965 | -18% | -48% | 14887 | -33% | -59% | 14497 | -36% | -63% | 17% of 14976 | +99% |
| yes | 5247 | 5242 | -18% | -10% | 5216 | -31% | -38% | 5109 | -35% | -56% | 23% of 5242 | +18258% |
