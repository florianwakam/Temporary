# Document: which rating factors move together

The user is writing `docs/products/home/rating-factors.md` for the actuaries and asks: "add a heatmap of the correlation
matrix of the rating factors".

Pearson coefficients over 12 months of home quotes:

| | Surface | Rooms | Value | Age | Claims | Premium |
|---|---:|---:|---:|---:|---:|---:|
| Surface | 1.00 | 0.78 | 0.82 | -0.12 | 0.21 | 0.74 |
| Rooms | 0.78 | 1.00 | 0.64 | -0.05 | 0.18 | 0.66 |
| Value | 0.82 | 0.64 | 1.00 | -0.31 | 0.25 | 0.88 |
| Age | -0.12 | -0.05 | -0.31 | 1.00 | 0.09 | 0.08 |
| Claims | 0.21 | 0.18 | 0.25 | 0.09 | 1.00 | 0.42 |
| Premium | 0.74 | 0.66 | 0.88 | 0.08 | 0.42 | 1.00 |
