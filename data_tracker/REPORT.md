# Coin tracker

Updated 2026-12-29 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20082 (each once, at first sight)
- Scam filter: 13710 pass, 6372 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5201 | 5194 | -18% | -10% | 5152 | -31% | -37% | 5071 | -35% | -55% | 23% of 5194 | +18484% |
| soltracker | 13968 | 13933 | -19% | -51% | 13803 | -33% | -60% | 13459 | -37% | -64% | 16% of 13940 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20082 | 20036 | -18% | -44% | 19866 | -32% | -58% | 19444 | -36% | -63% | 18% of 20047 | +4867% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6372 | 6355 | -14% | -40% | 6289 | -40% | -61% | 6125 | -43% | -65% | 23% of 6359 | +14583% |
| pass | 13710 | 13681 | -20% | -44% | 13577 | -28% | -56% | 13319 | -32% | -61% | 16% of 13688 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15583 | 15545 | -20% | -51% | 15408 | -34% | -61% | 15048 | -38% | -65% | 17% of 15553 | +100% |
| yes | 4499 | 4491 | -11% | -2% | 4458 | -24% | -11% | 4396 | -27% | -20% | 24% of 4494 | +21346% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14855 | 14816 | -18% | -49% | 14688 | -32% | -59% | 14347 | -36% | -63% | 17% of 14827 | +100% |
| yes | 5201 | 5194 | -18% | -10% | 5152 | -31% | -37% | 5071 | -35% | -55% | 23% of 5194 | +18484% |
