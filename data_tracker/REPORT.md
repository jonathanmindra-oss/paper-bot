# Coin tracker

Updated 2026-12-31 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20941 (each once, at first sight)
- Scam filter: 14287 pass, 6654 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5400 | 5395 | -18% | -12% | 5373 | -32% | -42% | 5261 | -35% | -59% | 23% of 5395 | +17727% |
| soltracker | 14639 | 14618 | -19% | -51% | 14521 | -33% | -60% | 14193 | -37% | -64% | 15% of 14625 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20941 | 20911 | -18% | -44% | 20794 | -32% | -58% | 20360 | -36% | -63% | 18% of 20922 | +4653% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6654 | 6644 | -15% | -41% | 6596 | -40% | -60% | 6471 | -43% | -65% | 23% of 6648 | +13908% |
| pass | 14287 | 14267 | -20% | -44% | 14198 | -28% | -56% | 13889 | -33% | -62% | 16% of 14274 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16302 | 16279 | -20% | -51% | 16180 | -34% | -60% | 15826 | -38% | -65% | 17% of 16287 | +99% |
| yes | 4639 | 4632 | -11% | -2% | 4614 | -25% | -12% | 4534 | -27% | -22% | 25% of 4635 | +20627% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15515 | 15490 | -18% | -48% | 15395 | -32% | -58% | 15073 | -36% | -63% | 17% of 15501 | +99% |
| yes | 5400 | 5395 | -18% | -12% | 5373 | -32% | -42% | 5261 | -35% | -59% | 23% of 5395 | +17727% |
