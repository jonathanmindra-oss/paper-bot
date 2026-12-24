# Coin tracker

Updated 2026-12-24 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16673 (each once, at first sight)
- Scam filter: 11586 pass, 5087 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4522 | 4518 | -17% | -6% | 4497 | -29% | -25% | 4387 | -33% | -40% | 21% of 4518 | +20323% |
| soltracker | 11192 | 11168 | -18% | -51% | 11069 | -31% | -60% | 10627 | -34% | -64% | 16% of 11175 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16673 | 16642 | -17% | -42% | 16522 | -30% | -57% | 15973 | -33% | -62% | 18% of 16653 | +5607% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5087 | 5073 | -13% | -37% | 5023 | -38% | -60% | 4807 | -39% | -65% | 23% of 5077 | +18234% |
| pass | 11586 | 11569 | -19% | -43% | 11499 | -26% | -56% | 11166 | -30% | -61% | 16% of 11576 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12638 | 12611 | -19% | -51% | 12506 | -32% | -61% | 12032 | -35% | -65% | 17% of 12619 | +105% |
| yes | 4035 | 4031 | -10% | -1% | 4016 | -22% | -8% | 3941 | -26% | -17% | 23% of 4034 | +22744% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12125 | 12098 | -17% | -48% | 11999 | -30% | -59% | 11560 | -33% | -63% | 17% of 12109 | +105% |
| yes | 4522 | 4518 | -17% | -6% | 4497 | -29% | -25% | 4387 | -33% | -40% | 21% of 4518 | +20323% |
