# Coin tracker

Updated 2026-12-27 01:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18309 (each once, at first sight)
- Scam filter: 12613 pass, 5696 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4840 | 4832 | -17% | -8% | 4798 | -30% | -31% | 4725 | -34% | -47% | 22% of 4832 | +19053% |
| soltracker | 12530 | 12494 | -19% | -51% | 12389 | -33% | -60% | 12020 | -35% | -64% | 16% of 12501 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18309 | 18262 | -18% | -43% | 18125 | -31% | -57% | 17691 | -34% | -62% | 18% of 18273 | +5118% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5696 | 5681 | -13% | -39% | 5638 | -39% | -61% | 5478 | -41% | -65% | 23% of 5685 | +16256% |
| pass | 12613 | 12581 | -20% | -44% | 12487 | -28% | -56% | 12213 | -31% | -61% | 16% of 12588 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14059 | 14020 | -20% | -51% | 13901 | -34% | -61% | 13517 | -37% | -65% | 17% of 14028 | +102% |
| yes | 4250 | 4242 | -11% | -2% | 4224 | -23% | -9% | 4174 | -27% | -19% | 24% of 4245 | +21628% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13443 | 13404 | -18% | -49% | 13301 | -32% | -59% | 12940 | -35% | -63% | 17% of 13415 | +102% |
| yes | 4840 | 4832 | -17% | -8% | 4798 | -30% | -31% | 4725 | -34% | -47% | 22% of 4832 | +19053% |
