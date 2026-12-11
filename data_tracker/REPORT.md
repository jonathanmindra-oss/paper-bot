# Coin tracker

Updated 2026-12-11 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8798 (each once, at first sight)
- Scam filter: 6486 pass, 2312 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2978 | 2973 | -14% | -2% | 2930 | -22% | -7% | 2808 | -25% | -11% | 15% of 2973 | +31146% |
| soltracker | 4781 | 4768 | -17% | -49% | 4661 | -29% | -60% | 4270 | -32% | -64% | 15% of 4771 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8798 | 8777 | -15% | -24% | 8632 | -26% | -50% | 8128 | -29% | -56% | 18% of 8784 | +10634% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2312 | 2310 | -7% | -5% | 2277 | -33% | -45% | 2166 | -34% | -56% | 22% of 2311 | +40087% |
| pass | 6486 | 6467 | -18% | -31% | 6355 | -23% | -51% | 5962 | -28% | -56% | 16% of 6473 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5843 | 5828 | -18% | -48% | 5706 | -30% | -60% | 5281 | -33% | -64% | 17% of 5832 | +100% |
| yes | 2955 | 2949 | -8% | -1% | 2926 | -18% | -4% | 2847 | -22% | -9% | 20% of 2952 | +31184% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5794 | 5778 | -15% | -42% | 5676 | -28% | -57% | 5294 | -32% | -62% | 19% of 5785 | +98% |
| yes | 2978 | 2973 | -14% | -2% | 2930 | -22% | -7% | 2808 | -25% | -11% | 15% of 2973 | +31146% |
