# graph-shortest-k

Yen K-shortest loopless path enumeration plus Bellman–Ford shortest paths with negative-cycle extraction. A Python package for graph algorithms, solvers, and knowledge graphs that runs locally, with a test suite designed to pass completely offline.

## Problem

Alternatives matter: second-best routes hedge closures. Yen algorithm spurs from each prefix with banned nodes/edges to enumerate loopless paths in order.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Two shortest paths:

```bash
graph-shortest-k paths graph.json --from a --to d --k 2 --json
```

3. Negative-cycle check:

```bash
graph-shortest-k bellman-ford graph.json --from a --json
```

## Architecture

Dijkstra is the spur subroutine (non-negative weights). Bellman–Ford relaxes all edges, then walks predecessors to materialize a concrete negative cycle when one exists.

## Usage

```python
from graph_shortest_k import k_shortest_paths

print(k_shortest_paths(nodes, edges, "a", "d", k=3))
```

CLI commands: `paths GRAPH --from S --to T [--k]` and `bellman-ford GRAPH --from S`, each with `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
