# Coin tracker

Updated 2026-12-27 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18774 (each once, at first sight)
- Scam filter: 12901 pass, 5873 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4932 | 4930 | -18% | -8% | 4891 | -30% | -33% | 4813 | -34% | -49% | 22% of 4930 | +18692% |
| soltracker | 12911 | 12880 | -19% | -51% | 12751 | -33% | -60% | 12449 | -36% | -64% | 16% of 12887 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18774 | 18737 | -18% | -44% | 18573 | -31% | -57% | 18198 | -35% | -63% | 18% of 18748 | +4996% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5873 | 5862 | -14% | -40% | 5787 | -40% | -61% | 5664 | -42% | -65% | 23% of 5866 | +15840% |
| pass | 12901 | 12875 | -20% | -44% | 12786 | -28% | -56% | 12534 | -32% | -61% | 16% of 12882 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14469 | 14437 | -20% | -51% | 14296 | -34% | -61% | 13968 | -37% | -65% | 17% of 14445 | +101% |
| yes | 4305 | 4300 | -11% | -2% | 4277 | -23% | -10% | 4230 | -28% | -19% | 24% of 4303 | +21361% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13816 | 13781 | -18% | -49% | 13656 | -32% | -59% | 13359 | -35% | -63% | 17% of 13792 | +101% |
| yes | 4932 | 4930 | -18% | -8% | 4891 | -30% | -33% | 4813 | -34% | -49% | 22% of 4930 | +18692% |
