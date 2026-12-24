# Stocks as Markov Chains

Code and results for our paper "Stocks as Markov Chains: Memorable and Concordant", by Adam Deng, Cenhao Zhu, and Daniel Benavides.

We turn each stock's price movements into a Markov chain and ask how many of its past movements help predict the next one. **Concordance** scores how closely the sequences of movements we observe match what a chain with 0, 1, or 2 steps of memory would produce. We then compare that score with what random data would get.

Unfortunately, Yahoo Finance prohibits any "redistribution" of data, with the API (used through the popular Python package `yfinance`) available only for personal use. As a result, the data used for replicating this paper is not on this GitHub.

## What is here

| Path | Contents |
|---|---|
| `dpsp_all.ipynb` | Main notebook. Produces the paper's results |
| `ten_repetitions.py` | The 10 repetitions in the comparison with standard tests |
| `figures/` | Figures made by the notebook |
| `results/` | Result tables made by the notebook, as CSV files |

## How to run

You need Python 3.9 or later. No GPU is needed.

Since Yahoo Finance bans putting .csv files here, you'd have to insert your own `data/prices_daily.csv` and `data/prices_hourly.csv` (create a folder called `data`). The file format is: first column is dates; second column is opening prices per stock at the given interval.

```
pip install -r requirements.txt
jupyter notebook dpsp_all.ipynb
```

Run the notebook from top to bottom. It takes a few minutes on a laptop, and overwrites the files in `figures/` and `results/`. Random seeds are fixed, so you should get similar numbers with your `data`.

For the 10 repetitions:

```
python ten_repetitions.py                  # all cases
python ten_repetitions.py --processes 4    # faster
python ten_repetitions.py --repetitions 1  # quick look
```

## Settings you can change

They are at the top of the notebook:

| Name | Meaning | Paper |
|---|---|---|
| `K` | Number of equal-sized buckets | 5 |
| `W` | Power in the concordance weights | 1.5 |
| `R` | Random sequences per stock for each baseline | 99 |
| `FLIPS` | Random sign flips in the direction test | 999 |

To use other stocks, replace the two files in `data/`. Each has dates in the first column and one column of opening prices per stock. The notebook's comments and some of its checks are written for our 29 stocks.

## License

The code is under the MIT License (see `LICENSE`).

This code is for research and is not financial advice.
