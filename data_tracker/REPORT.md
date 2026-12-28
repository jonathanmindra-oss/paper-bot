# Coin tracker

Updated 2026-12-28 18:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19319 (each once, at first sight)
- Scam filter: 13231 pass, 6088 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5038 | 5030 | -18% | -9% | 4992 | -31% | -34% | 4912 | -35% | -51% | 22% of 5030 | +18316% |
| soltracker | 13359 | 13323 | -19% | -51% | 13179 | -33% | -60% | 12819 | -36% | -64% | 16% of 13330 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19319 | 19272 | -18% | -43% | 19094 | -32% | -58% | 18660 | -35% | -63% | 18% of 19283 | +4862% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6088 | 6074 | -14% | -40% | 5996 | -40% | -61% | 5824 | -42% | -65% | 23% of 6078 | +15290% |
| pass | 13231 | 13198 | -20% | -44% | 13098 | -28% | -56% | 12836 | -32% | -61% | 16% of 13205 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14940 | 14903 | -20% | -51% | 14746 | -34% | -61% | 14372 | -37% | -65% | 17% of 14911 | +100% |
| yes | 4379 | 4369 | -11% | -2% | 4348 | -23% | -10% | 4288 | -28% | -19% | 24% of 4372 | +21014% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14255 | 14216 | -18% | -49% | 14076 | -32% | -59% | 13722 | -35% | -63% | 17% of 14227 | +100% |
| yes | 5038 | 5030 | -18% | -9% | 4992 | -31% | -34% | 4912 | -35% | -51% | 22% of 5030 | +18316% |
