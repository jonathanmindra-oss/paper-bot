# Coin tracker

Updated 2026-12-21 21:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15038 (each once, at first sight)
- Scam filter: 10562 pass, 4476 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4186 | 4174 | -17% | -4% | 4148 | -28% | -19% | 4078 | -32% | -32% | 20% of 4174 | +22024% |
| soltracker | 9874 | 9837 | -18% | -51% | 9702 | -30% | -60% | 9373 | -33% | -64% | 16% of 9844 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15038 | 14986 | -17% | -40% | 14828 | -29% | -56% | 14434 | -32% | -61% | 18% of 14997 | +6235% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4476 | 4459 | -11% | -32% | 4409 | -37% | -60% | 4265 | -38% | -65% | 23% of 4463 | +20758% |
| pass | 10562 | 10527 | -19% | -41% | 10419 | -26% | -55% | 10169 | -30% | -60% | 16% of 10534 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11236 | 11195 | -19% | -51% | 11051 | -31% | -61% | 10704 | -34% | -65% | 17% of 11203 | +104% |
| yes | 3802 | 3791 | -10% | -1% | 3777 | -22% | -7% | 3730 | -27% | -14% | 23% of 3794 | +24176% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10826 | 10786 | -17% | -48% | 10654 | -30% | -59% | 10330 | -32% | -63% | 18% of 10797 | +104% |
| yes | 4186 | 4174 | -17% | -4% | 4148 | -28% | -19% | 4078 | -32% | -32% | 20% of 4174 | +22024% |
