# Coin tracker

Updated 2026-12-26 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17898 (each once, at first sight)
- Scam filter: 12341 pass, 5557 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4763 | 4760 | -17% | -7% | 4743 | -30% | -31% | 4642 | -34% | -44% | 21% of 4760 | +19273% |
| soltracker | 12188 | 12163 | -18% | -51% | 12070 | -32% | -60% | 11714 | -35% | -64% | 16% of 12170 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17898 | 17866 | -17% | -43% | 17758 | -31% | -57% | 17308 | -34% | -62% | 18% of 17877 | +5222% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5557 | 5547 | -13% | -38% | 5503 | -39% | -61% | 5342 | -40% | -65% | 23% of 5551 | +16653% |
| pass | 12341 | 12319 | -19% | -44% | 12255 | -27% | -56% | 11966 | -31% | -61% | 16% of 12326 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13694 | 13667 | -19% | -51% | 13571 | -33% | -61% | 13191 | -36% | -65% | 17% of 13675 | +103% |
| yes | 4204 | 4199 | -10% | -2% | 4187 | -23% | -9% | 4117 | -27% | -18% | 23% of 4202 | +21818% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13109 | 13080 | -17% | -49% | 12989 | -31% | -59% | 12640 | -34% | -63% | 17% of 13091 | +103% |
| yes | 4763 | 4760 | -17% | -7% | 4743 | -30% | -31% | 4642 | -34% | -44% | 21% of 4760 | +19273% |
