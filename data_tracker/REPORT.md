# Coin tracker

Updated 2026-12-27 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18325 (each once, at first sight)
- Scam filter: 12626 pass, 5699 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4843 | 4838 | -18% | -8% | 4800 | -30% | -31% | 4728 | -34% | -47% | 22% of 4838 | +19045% |
| soltracker | 12543 | 12512 | -19% | -51% | 12400 | -33% | -60% | 12029 | -35% | -64% | 16% of 12519 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18325 | 18285 | -18% | -43% | 18138 | -31% | -57% | 17703 | -34% | -62% | 18% of 18296 | +5114% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5699 | 5690 | -14% | -39% | 5644 | -39% | -61% | 5483 | -41% | -65% | 23% of 5694 | +16239% |
| pass | 12626 | 12595 | -20% | -44% | 12494 | -28% | -56% | 12220 | -31% | -61% | 16% of 12602 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14073 | 14040 | -20% | -51% | 13913 | -34% | -61% | 13528 | -37% | -65% | 17% of 14048 | +102% |
| yes | 4252 | 4245 | -11% | -2% | 4225 | -23% | -9% | 4175 | -27% | -19% | 24% of 4248 | +21623% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13456 | 13421 | -18% | -49% | 13312 | -32% | -59% | 12949 | -35% | -63% | 17% of 13432 | +102% |
| yes | 4843 | 4838 | -18% | -8% | 4800 | -30% | -31% | 4728 | -34% | -47% | 22% of 4838 | +19045% |
