# Healthcare utilization | Where does the model miss?

**Can a model improve individual errors and still underestimate workload?** Yes. In the West sample it estimated 4,392 visits against 5,082 observed. Across all four regional folds it beat the training mean on mean absolute error, yet in the poor-health subgroup MAE rose from 5.99 to 6.24.

![Results](results.svg)

[Public NMES1988 data and field definitions](https://vincentarelbundock.github.io/Rdatasets/doc/AER/NMES1988.html) · 4,406 survey records. Each region is held out in turn. Fit a regularized Poisson regression on chronic condition count, reported health and daily activity limitations. Build dummy variables within each fold. The [subgroup audit](subgroups.csv) pools out-of-fold estimates. Positive bias means overestimation.

**Decision.** Investigate regional and subgroup calibration before estimating workload. Unweighted historical survey counts cannot establish current population demand. The predictors are contemporaneous and the analysis is descriptive. No individual predictions are published or used for clinical decisions.

## Reproduce

Use Python 3.12 in a clean virtual environment. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python report.py
```

The first run downloads a public CSV from Rdatasets and verifies SHA-256. Only aggregates are committed. [Full results](scores.csv) and the chart are regenerated on each run. Run on a clean checkout to preserve previous results.
