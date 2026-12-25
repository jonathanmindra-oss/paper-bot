# Coin tracker

Updated 2026-12-25 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17634 (each once, at first sight)
- Scam filter: 12167 pass, 5467 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4706 | 4698 | -17% | -7% | 4670 | -30% | -29% | 4595 | -34% | -44% | 21% of 4698 | +19573% |
| soltracker | 11976 | 11942 | -18% | -51% | 11821 | -32% | -60% | 11504 | -34% | -64% | 16% of 11949 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17634 | 17589 | -17% | -43% | 17443 | -31% | -57% | 17052 | -34% | -62% | 18% of 17600 | +5315% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5467 | 5452 | -13% | -38% | 5391 | -39% | -60% | 5238 | -40% | -65% | 23% of 5456 | +16997% |
| pass | 12167 | 12137 | -19% | -44% | 12052 | -27% | -56% | 11814 | -31% | -61% | 16% of 12144 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13472 | 13436 | -19% | -51% | 13308 | -33% | -61% | 12972 | -36% | -65% | 17% of 13444 | +104% |
| yes | 4162 | 4153 | -10% | -2% | 4135 | -23% | -9% | 4080 | -27% | -18% | 23% of 4156 | +22091% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12902 | 12865 | -17% | -49% | 12747 | -31% | -59% | 12431 | -34% | -63% | 17% of 12876 | +103% |
| yes | 4706 | 4698 | -17% | -7% | 4670 | -30% | -29% | 4595 | -34% | -44% | 21% of 4698 | +19573% |
