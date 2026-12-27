# Coin tracker

Updated 2026-12-27 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18311 (each once, at first sight)
- Scam filter: 12615 pass, 5696 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4842 | 4837 | -18% | -8% | 4800 | -30% | -31% | 4728 | -34% | -47% | 22% of 4837 | +19045% |
| soltracker | 12530 | 12512 | -19% | -51% | 12389 | -33% | -60% | 12029 | -35% | -64% | 16% of 12519 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18311 | 18284 | -18% | -43% | 18127 | -31% | -57% | 17703 | -34% | -62% | 18% of 18295 | +5117% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5696 | 5690 | -14% | -39% | 5638 | -39% | -61% | 5483 | -41% | -65% | 23% of 5694 | +16256% |
| pass | 12615 | 12594 | -20% | -44% | 12489 | -28% | -56% | 12220 | -31% | -61% | 16% of 12601 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14060 | 14040 | -20% | -51% | 13902 | -34% | -61% | 13528 | -37% | -65% | 17% of 14048 | +102% |
| yes | 4251 | 4244 | -11% | -2% | 4225 | -23% | -9% | 4175 | -27% | -19% | 24% of 4247 | +21623% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13443 | 13421 | -18% | -49% | 13301 | -32% | -59% | 12949 | -35% | -63% | 17% of 13432 | +102% |
| yes | 4842 | 4837 | -18% | -8% | 4800 | -30% | -31% | 4728 | -34% | -47% | 22% of 4837 | +19045% |
