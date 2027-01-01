# Coin tracker

Updated 2027-01-01 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21262 (each once, at first sight)
- Scam filter: 14507 pass, 6755 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5491 | 5488 | -19% | -13% | 5457 | -32% | -44% | 5359 | -35% | -60% | 24% of 5488 | +17456% |
| soltracker | 14872 | 14851 | -19% | -50% | 14778 | -33% | -59% | 14483 | -37% | -64% | 15% of 14858 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21262 | 21234 | -19% | -44% | 21132 | -32% | -58% | 20743 | -36% | -63% | 19% of 21245 | +4580% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6755 | 6741 | -15% | -41% | 6709 | -40% | -60% | 6583 | -43% | -65% | 23% of 6745 | +13675% |
| pass | 14507 | 14493 | -20% | -44% | 14423 | -29% | -56% | 14160 | -33% | -62% | 17% of 14500 | +348% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16558 | 16535 | -20% | -51% | 16454 | -34% | -60% | 16138 | -38% | -65% | 17% of 16543 | +98% |
| yes | 4704 | 4699 | -12% | -2% | 4678 | -25% | -13% | 4605 | -28% | -23% | 25% of 4702 | +20346% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15745 | 15720 | -18% | -48% | 15649 | -32% | -58% | 15358 | -36% | -63% | 17% of 15731 | +98% |
| yes | 5491 | 5488 | -19% | -13% | 5457 | -32% | -44% | 5359 | -35% | -60% | 24% of 5488 | +17456% |
