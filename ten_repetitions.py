"""Planted-memory and false-alarm rows of the paper's comparison with standard tests.

The notebook runs each case once. This script repeats each case 10 times with new random
sequences and averages the results. It takes its functions from dpsp_all.ipynb.

    python ten_repetitions.py                  # all cases, one process
    python ten_repetitions.py --processes 4    # faster
    python ten_repetitions.py --repetitions 1  # quick look
"""
import argparse, json, os
from multiprocessing import Pool

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('MPLBACKEND', 'Agg')

LENGTHS = (726, 2000, None)                     # differentials per stock; None = all of them
CASES = [(1, 0), (0, 0), (1, 1), (2, 2)]        # (planted steps of memory, steps we test against)
NB = {}                                         # the notebook's functions and data


def load_notebook():
    with open('dpsp_all.ipynb', encoding='utf8') as f:
        cells = [''.join(c['source']) for c in json.load(f)['cells'] if c['cell_type'] == 'code']
    for start in ('import csv', 'daily  =', 'def equal_buckets', 'def compare_stats'):
        code = next(c for c in cells if c.startswith(start))
        if start == 'def compare_stats':
            code = code[:code.index('def step_information')]      # only the functions, not the notebook's own run
        exec(code, NB)


def run(job):
    planted, tested, length, rep = job
    if not NB:
        load_notebook()
    hits = NB['compare'](NB['H'], tested, f'big{rep}', planted, length, 5)
    return job, [int(v) for v in hits.values()]


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--repetitions', type=int, default=10)
    a.add_argument('--processes', type=int, default=1)
    a = a.parse_args()
    jobs = [(p, m, n, r) for n in LENGTHS for p, m in CASES for r in range(1, a.repetitions+1)]
    done = {}
    with Pool(a.processes) as pool:
        for i, (job, hits) in enumerate(pool.imap_unordered(run, jobs), 1):
            done[job] = hits
            print(f'\r{i}/{len(jobs)} runs done', end='', flush=True)

    load_notebook()
    stocks = len(NB['H'])
    print(f'\n\nStocks flagged out of {stocks}, average of {a.repetitions} repetition(s)')
    print(f"{'':48s}{'Concordance':>12s}{'Likelihood':>12s}{'Chi-square':>12s}")
    for n in LENGTHS:
        v = [h for (p, m, k, _), h in done.items() if k == n and (p, m) == (1, 0)]
        name = f"Planted 1 step vs. 0 steps, {n or 'all'} differentials"
        print(f'{name:48s}' + ''.join(f'{sum(c)/len(c):12.1f}' for c in zip(*v)))
    v = [h for (p, m, _, _), h in done.items() if m >= p]
    print(f"{'False alarms, percent of stocks':48s}" + ''.join(f'{100*sum(c)/(len(c)*stocks):11.1f}%' for c in zip(*v)))
