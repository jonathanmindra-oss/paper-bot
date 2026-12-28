# Coin tracker

Updated 2026-12-28 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19262 (each once, at first sight)
- Scam filter: 13192 pass, 6070 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5025 | 5010 | -18% | -9% | 4989 | -31% | -34% | 4903 | -35% | -51% | 22% of 5010 | +18327% |
| soltracker | 13313 | 13271 | -19% | -51% | 13146 | -33% | -60% | 12793 | -36% | -64% | 16% of 13278 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19262 | 19203 | -18% | -44% | 19058 | -32% | -58% | 18626 | -35% | -63% | 18% of 19214 | +4871% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6070 | 6041 | -14% | -40% | 5984 | -40% | -61% | 5807 | -42% | -65% | 23% of 6045 | +15321% |
| pass | 13192 | 13162 | -20% | -44% | 13074 | -28% | -56% | 12819 | -32% | -61% | 16% of 13169 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14893 | 14846 | -20% | -51% | 14712 | -34% | -61% | 14343 | -37% | -65% | 17% of 14854 | +100% |
| yes | 4369 | 4357 | -11% | -2% | 4346 | -23% | -10% | 4283 | -28% | -19% | 24% of 4360 | +21023% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14211 | 14167 | -18% | -49% | 14043 | -32% | -59% | 13697 | -35% | -63% | 17% of 14178 | +100% |
| yes | 5025 | 5010 | -18% | -9% | 4989 | -31% | -34% | 4903 | -35% | -51% | 22% of 5010 | +18327% |
