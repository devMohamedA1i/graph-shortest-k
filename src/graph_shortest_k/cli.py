"""CLI for graph-shortest-k."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import bellman_ford, k_shortest_paths


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-shortest-k", description="K shortest paths and negative cycles."
    )
    sub = p.add_subparsers(dest="command", required=True)
    paths = sub.add_parser("paths", help="K shortest loopless paths")
    paths.add_argument("graph", type=Path)
    paths.add_argument("--from", dest="source", required=True)
    paths.add_argument("--to", dest="target", required=True)
    paths.add_argument("--k", type=int, default=3)
    bf = sub.add_parser("bellman-ford", help="negative cycle check")
    bf.add_argument("graph", type=Path)
    bf.add_argument("--from", dest="source", required=True)
    for cmd in (paths, bf):
        cmd.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        data = json.loads(args.graph.read_text(encoding="utf-8"))
        nodes, edges = data.get("nodes", []), data.get("edges", [])
        if args.command == "paths":
            result = {"paths": k_shortest_paths(nodes, edges, args.source, args.target, k=args.k)}
        else:
            result = bellman_ford(nodes, edges, args.source)
        print(json.dumps(result, indent=2) if args.json else result)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
