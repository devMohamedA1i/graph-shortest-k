import json

from graph_shortest_k import bellman_ford, k_shortest_paths
from graph_shortest_k.cli import main

NODES = ["a", "b", "c", "d"]
EDGES = [["a", "b", 1], ["a", "c", 2], ["b", "d", 1], ["c", "d", 1], ["b", "c", 1]]


def test_yen_k_paths_loopless_sorted():
    results = k_shortest_paths(NODES, EDGES, "a", "d", k=3)
    assert len(results) == 3
    costs = [r["cost"] for r in results]
    assert costs == sorted(costs)
    for entry in results:
        assert len(set(entry["path"])) == len(entry["path"])
        assert entry["path"][0] == "a" and entry["path"][-1] == "d"


def test_bellman_ford_negative_cycle():
    cyclic = [["a", "b", 1], ["b", "c", -3], ["c", "b", 1]]
    result = bellman_ford(["a", "b", "c"], cyclic, "a")
    assert result["has_negative_cycle"] is True
    clean = bellman_ford(NODES, EDGES, "a")
    assert clean["has_negative_cycle"] is False
    assert clean["distances"]["d"] == 2.0


def test_cli(tmp_path, capsys):
    graph = tmp_path / "g.json"
    graph.write_text(json.dumps({"nodes": NODES, "edges": EDGES}))
    assert main(["paths", str(graph), "--from", "a", "--to", "d", "--k", "2", "--json"]) == 0
    assert len(json.loads(capsys.readouterr().out)["paths"]) == 2
