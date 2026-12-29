# Coin tracker

Updated 2026-12-29 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20058 (each once, at first sight)
- Scam filter: 13695 pass, 6363 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5197 | 5190 | -18% | -10% | 5149 | -31% | -37% | 5069 | -35% | -55% | 23% of 5190 | +18495% |
| soltracker | 13948 | 13925 | -19% | -51% | 13784 | -33% | -60% | 13448 | -37% | -64% | 16% of 13932 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20058 | 20024 | -18% | -43% | 19845 | -32% | -58% | 19431 | -36% | -63% | 18% of 20035 | +4872% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6363 | 6353 | -14% | -40% | 6281 | -40% | -61% | 6120 | -43% | -65% | 23% of 6357 | +14602% |
| pass | 13695 | 13671 | -20% | -44% | 13564 | -28% | -56% | 13311 | -32% | -61% | 16% of 13678 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15561 | 15537 | -20% | -51% | 15388 | -34% | -61% | 15037 | -38% | -65% | 17% of 15545 | +100% |
| yes | 4497 | 4487 | -11% | -2% | 4457 | -24% | -11% | 4394 | -27% | -20% | 24% of 4490 | +21351% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14835 | 14808 | -18% | -49% | 14670 | -32% | -59% | 14336 | -36% | -63% | 17% of 14819 | +100% |
| yes | 5197 | 5190 | -18% | -10% | 5149 | -31% | -37% | 5069 | -35% | -55% | 23% of 5190 | +18495% |
