# Coin tracker

Updated 2026-12-28 16:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19215 (each once, at first sight)
- Scam filter: 13169 pass, 6046 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5011 | 5003 | -18% | -9% | 4986 | -31% | -34% | 4900 | -35% | -51% | 22% of 5003 | +18338% |
| soltracker | 13278 | 13236 | -19% | -51% | 13133 | -33% | -60% | 12767 | -36% | -64% | 16% of 13243 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19215 | 19161 | -18% | -44% | 19042 | -32% | -58% | 18597 | -35% | -63% | 18% of 19172 | +4875% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6046 | 6017 | -14% | -40% | 5975 | -40% | -61% | 5796 | -42% | -65% | 23% of 6021 | +15344% |
| pass | 13169 | 13144 | -20% | -44% | 13067 | -28% | -56% | 12801 | -32% | -61% | 16% of 13151 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14854 | 14806 | -20% | -51% | 14697 | -34% | -61% | 14316 | -37% | -65% | 17% of 14814 | +100% |
| yes | 4361 | 4355 | -11% | -2% | 4345 | -23% | -10% | 4281 | -28% | -19% | 24% of 4358 | +21028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14178 | 14132 | -18% | -49% | 14030 | -32% | -59% | 13671 | -35% | -63% | 17% of 14143 | +100% |
| yes | 5011 | 5003 | -18% | -9% | 4986 | -31% | -34% | 4900 | -35% | -51% | 22% of 5003 | +18338% |
