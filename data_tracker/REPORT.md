# Coin tracker

Updated 2026-12-25 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17653 (each once, at first sight)
- Scam filter: 12182 pass, 5471 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4710 | 4705 | -17% | -7% | 4674 | -29% | -29% | 4600 | -34% | -44% | 21% of 4705 | +19557% |
| soltracker | 11992 | 11969 | -18% | -51% | 11854 | -32% | -60% | 11516 | -34% | -64% | 16% of 11976 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17653 | 17622 | -17% | -43% | 17480 | -31% | -57% | 17069 | -34% | -62% | 18% of 17633 | +5304% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5471 | 5463 | -13% | -38% | 5413 | -39% | -60% | 5245 | -40% | -65% | 23% of 5467 | +16928% |
| pass | 12182 | 12159 | -19% | -44% | 12067 | -27% | -56% | 11824 | -31% | -61% | 16% of 12166 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13488 | 13463 | -19% | -51% | 13341 | -33% | -61% | 12986 | -36% | -65% | 17% of 13471 | +103% |
| yes | 4165 | 4159 | -10% | -2% | 4139 | -23% | -9% | 4083 | -27% | -18% | 23% of 4162 | +22071% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12917 | 12891 | -17% | -49% | 12780 | -31% | -59% | 12443 | -34% | -63% | 17% of 12902 | +103% |
| yes | 4710 | 4705 | -17% | -7% | 4674 | -29% | -29% | 4600 | -34% | -44% | 21% of 4705 | +19557% |
