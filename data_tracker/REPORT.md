# Coin tracker

Updated 2026-12-26 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18084 (each once, at first sight)
- Scam filter: 12460 pass, 5624 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4793 | 4786 | -17% | -7% | 4766 | -30% | -31% | 4680 | -34% | -45% | 22% of 4786 | +19181% |
| soltracker | 12348 | 12305 | -19% | -51% | 12203 | -32% | -60% | 11868 | -35% | -64% | 16% of 12312 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18084 | 18031 | -18% | -43% | 17912 | -31% | -57% | 17499 | -34% | -62% | 18% of 18042 | +5178% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5624 | 5597 | -13% | -39% | 5558 | -39% | -61% | 5422 | -41% | -65% | 23% of 5601 | +16489% |
| pass | 12460 | 12434 | -19% | -44% | 12354 | -27% | -56% | 12077 | -31% | -61% | 16% of 12441 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13859 | 13815 | -20% | -51% | 13708 | -33% | -61% | 13356 | -36% | -65% | 17% of 13823 | +103% |
| yes | 4225 | 4216 | -11% | -2% | 4204 | -23% | -9% | 4143 | -27% | -18% | 23% of 4219 | +21731% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13265 | 13219 | -18% | -49% | 13120 | -31% | -59% | 12793 | -34% | -63% | 17% of 13230 | +103% |
| yes | 4793 | 4786 | -17% | -7% | 4766 | -30% | -31% | 4680 | -34% | -45% | 22% of 4786 | +19181% |
