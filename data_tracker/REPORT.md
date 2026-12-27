# Coin tracker

Updated 2026-12-27 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18792 (each once, at first sight)
- Scam filter: 12912 pass, 5880 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4933 | 4931 | -18% | -8% | 4900 | -30% | -33% | 4816 | -34% | -49% | 22% of 4931 | +18658% |
| soltracker | 12928 | 12897 | -19% | -51% | 12766 | -33% | -60% | 12456 | -36% | -64% | 16% of 12904 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18792 | 18755 | -18% | -44% | 18596 | -31% | -57% | 18208 | -35% | -63% | 18% of 18766 | +4990% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5880 | 5867 | -14% | -40% | 5795 | -40% | -61% | 5667 | -42% | -65% | 23% of 5871 | +15818% |
| pass | 12912 | 12888 | -20% | -44% | 12801 | -28% | -56% | 12541 | -32% | -61% | 16% of 12895 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14486 | 14454 | -20% | -51% | 14315 | -34% | -61% | 13976 | -37% | -65% | 17% of 14462 | +101% |
| yes | 4306 | 4301 | -10% | -2% | 4281 | -23% | -10% | 4232 | -28% | -19% | 24% of 4304 | +21341% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13833 | 13798 | -18% | -49% | 13670 | -32% | -59% | 13366 | -35% | -63% | 17% of 13809 | +101% |
| yes | 4933 | 4931 | -18% | -8% | 4900 | -30% | -33% | 4816 | -34% | -49% | 22% of 4931 | +18658% |
