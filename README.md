# Smart-Traffic-Navigation

AI-assisted portfolio reconstruction; not original historical source code.

Dijkstra with zero heuristic; A* with a caller-supplied admissible heuristic that is zero at the goal. Edge weights represent travel costs; update them and rerun to model traffic. Node IDs are strings.

## Setup
Python 3.10+. Install dependencies: `pip install -r requirements.txt`.

## Tests
`python -m unittest -v`

## Documentation
See docs/design.md. Historical resume metrics are not independently reproduced.
