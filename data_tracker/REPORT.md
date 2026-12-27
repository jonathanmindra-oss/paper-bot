# Coin tracker

Updated 2026-12-27 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18749 (each once, at first sight)
- Scam filter: 12883 pass, 5866 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4931 | 4921 | -18% | -8% | 4890 | -30% | -33% | 4808 | -34% | -49% | 22% of 4921 | +18696% |
| soltracker | 12887 | 12847 | -19% | -51% | 12744 | -33% | -60% | 12415 | -36% | -64% | 16% of 12854 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18749 | 18695 | -18% | -43% | 18565 | -31% | -57% | 18159 | -35% | -63% | 18% of 18706 | +4998% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5866 | 5841 | -14% | -40% | 5784 | -40% | -61% | 5648 | -42% | -65% | 23% of 5845 | +15848% |
| pass | 12883 | 12854 | -20% | -44% | 12781 | -28% | -56% | 12511 | -32% | -61% | 16% of 12861 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14445 | 14402 | -20% | -51% | 14288 | -34% | -61% | 13932 | -37% | -65% | 17% of 14410 | +101% |
| yes | 4304 | 4293 | -10% | -2% | 4277 | -23% | -10% | 4227 | -27% | -19% | 24% of 4296 | +21361% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13792 | 13748 | -18% | -49% | 13649 | -32% | -59% | 13325 | -35% | -63% | 17% of 13759 | +101% |
| yes | 4931 | 4921 | -18% | -8% | 4890 | -30% | -33% | 4808 | -34% | -49% | 22% of 4921 | +18696% |
