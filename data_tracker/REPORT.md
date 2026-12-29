# Coin tracker

Updated 2026-12-29 16:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19855 (each once, at first sight)
- Scam filter: 13570 pass, 6285 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5150 | 5144 | -18% | -10% | 5121 | -31% | -37% | 5022 | -35% | -53% | 22% of 5144 | +18595% |
| soltracker | 13789 | 13769 | -19% | -51% | 13654 | -33% | -60% | 13287 | -36% | -64% | 16% of 13776 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19855 | 19826 | -18% | -43% | 19688 | -32% | -58% | 19231 | -35% | -63% | 18% of 19837 | +4910% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6285 | 6278 | -14% | -40% | 6217 | -40% | -61% | 6053 | -43% | -65% | 23% of 6282 | +14751% |
| pass | 13570 | 13548 | -20% | -44% | 13471 | -28% | -56% | 13178 | -32% | -61% | 16% of 13555 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15395 | 15372 | -20% | -51% | 15252 | -34% | -61% | 14866 | -38% | -65% | 17% of 15380 | +100% |
| yes | 4460 | 4454 | -11% | -2% | 4436 | -24% | -11% | 4365 | -27% | -20% | 24% of 4457 | +21452% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14679 | 14656 | -18% | -49% | 14541 | -32% | -59% | 14183 | -36% | -63% | 17% of 14667 | +100% |
| yes | 5150 | 5144 | -18% | -10% | 5121 | -31% | -37% | 5022 | -35% | -53% | 22% of 5144 | +18595% |
