# thesis-code

Code for my Master's thesis at Solvay Brussels School (ULB): how discrete emotions on finance Reddit (r/wallstreetbets, r/investing, r/stocks, 2019–2024) respond to US stock market moves.

## Notebooks (run in this order)

| Notebook | Content |
|---|---|
| 01 | Market data (SPY, VIX) |
| 02 | Reddit collection |
| 03–04b | First version of the anchors and scoring, embedding cache |
| 05–07 | AI-written anchors (v2), post scoring, anticipation category |
| 08–09 | Earlier modelling tests (emotions and the VIX) |
| 10 | Timing and daily dataset |
| 11 | RQ1: VAR, Granger tests, impulse responses |
| 12 | RQ2: local projections and asymmetry |
| 13 | RQ3: comparison of measures |
| 14 | Tables and figures of the paper |

## Reproducing the results

1. Install the packages: `pip install -r requirements.txt`
2. Run notebooks 11 to 14. They use the daily datasets in `data/processed/`, so no data collection is needed.

## Not included

- Raw Reddit posts, because of Reddit's terms of use.
- The embedding cache (about 270 MB). Rebuild it by running notebook 04b.

## Release

The results in the paper correspond to the release tagged `thesis`.
