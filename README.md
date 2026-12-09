# Smart-Traffic-Navigation

AI-assisted portfolio reconstruction; not original historical source code.

## Scope
Priority queue, best costs and predecessor map. Nonnegative finite edge weights; caller must provide admissible heuristic with zero at goal. Graph validation scans all edges. Synthetic grid benchmark includes validation; no live GPS or traffic feed.

## Run locally
Python 3.11 or compatible environment.
```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python demo.py
python benchmark.py
```

## Evidence and limitations
Historical resume metrics are not independently reproduced. See [design](docs/design.md) and [contributions](docs/contributions.md). Local evaluation results are specific to the stated workload and environment.
