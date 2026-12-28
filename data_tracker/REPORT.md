# Coin tracker

Updated 2026-12-28 19:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19331 (each once, at first sight)
- Scam filter: 13239 pass, 6092 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5043 | 5034 | -18% | -9% | 4995 | -31% | -34% | 4916 | -35% | -51% | 22% of 5034 | +18305% |
| soltracker | 13367 | 13338 | -19% | -51% | 13193 | -33% | -60% | 12831 | -36% | -64% | 16% of 13345 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19331 | 19290 | -18% | -43% | 19111 | -32% | -58% | 18676 | -35% | -63% | 18% of 19301 | +4858% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6092 | 6078 | -14% | -40% | 6000 | -40% | -61% | 5830 | -42% | -65% | 23% of 6082 | +15280% |
| pass | 13239 | 13212 | -20% | -44% | 13111 | -28% | -56% | 12846 | -32% | -61% | 16% of 13219 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14950 | 14918 | -20% | -51% | 14761 | -34% | -61% | 14384 | -37% | -65% | 17% of 14926 | +100% |
| yes | 4381 | 4372 | -11% | -2% | 4350 | -23% | -10% | 4292 | -28% | -19% | 24% of 4375 | +21004% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14262 | 14230 | -18% | -49% | 14090 | -32% | -59% | 13734 | -35% | -63% | 17% of 14241 | +100% |
| yes | 5043 | 5034 | -18% | -9% | 4995 | -31% | -34% | 4916 | -35% | -51% | 22% of 5034 | +18305% |
