"""Yen K-shortest loopless paths and Bellman-Ford negative-cycle detection."""

from __future__ import annotations

import heapq
import math


def _adjacency(nodes, edges):
    adjacency = {str(n): [] for n in nodes or []}
    for edge in edges or []:
        src, dst = str(edge[0]), str(edge[1])
        weight = float(edge[2]) if len(edge) > 2 else 1.0
        adjacency.setdefault(src, []).append((dst, weight))
        adjacency.setdefault(dst, [])
    return adjacency


def dijkstra(adjacency, source, target, banned_nodes=frozenset(), banned_edges=frozenset()):
    dist = {source: 0.0}
    prev = {}
    heap = [(0.0, source)]
    while heap:
        current, node = heapq.heappop(heap)
        if current > dist.get(node, math.inf):
            continue
        if node == target:
            break
        for nxt, weight in adjacency.get(node, []):
            if nxt in banned_nodes:
                continue
            if (node, nxt) in banned_edges:
                continue
            tentative = current + weight
            if tentative < dist.get(nxt, math.inf):
                dist[nxt] = tentative
                prev[nxt] = node
                heapq.heappush(heap, (tentative, nxt))
    if target not in dist:
        return None, math.inf
    path = [target]
    while path[-1] != source:
        path.append(prev[path[-1]])
    path.reverse()
    return path, dist[target]


def k_shortest_paths(nodes, edges, source, target, k=3):
    adjacency = _adjacency(nodes, edges)
    source, target = str(source), str(target)
    first, first_cost = dijkstra(adjacency, source, target)
    if first is None:
        return []
    results = [{"path": first, "cost": first_cost}]
    candidates = []
    seen = {tuple(first)}
    for _ in range(int(k) - 1):
        prev_path = results[-1]["path"]
        for i in range(len(prev_path) - 1):
            spur = prev_path[i]
            root = prev_path[: i + 1]
            banned_edges = set()
            for entry in results:
                path = entry["path"]
                if len(path) > i + 1 and path[: i + 1] == root:
                    banned_edges.add((path[i], path[i + 1]))
            banned_nodes = set(root[:-1])
            spur_path, spur_cost = dijkstra(
                adjacency, spur, target, banned_nodes=banned_nodes, banned_edges=banned_edges
            )
            if spur_path is None:
                continue
            total_path = root[:-1] + spur_path
            root_cost = 0.0
            for a, b in zip(root, root[1:], strict=False):
                for dst, weight in adjacency.get(a, []):
                    if dst == b:
                        root_cost += weight
                        break
            total_cost = root_cost + spur_cost
            key = tuple(total_path)
            if key not in seen:
                seen.add(key)
                heapq.heappush(candidates, (total_cost, total_path))
        if not candidates:
            break
        cost, path = heapq.heappop(candidates)
        results.append({"path": path, "cost": cost})
    return results


def bellman_ford(nodes, edges, source):
    adjacency_nodes = {str(n) for n in nodes or []}
    parsed = []
    for edge in edges or []:
        src, dst = str(edge[0]), str(edge[1])
        weight = float(edge[2]) if len(edge) > 2 else 1.0
        parsed.append((src, dst, weight))
        adjacency_nodes.update({src, dst})
    dist = {n: math.inf for n in adjacency_nodes}
    dist[str(source)] = 0.0
    prev = {}
    for _ in range(len(adjacency_nodes) - 1):
        updated = False
        for src, dst, weight in parsed:
            if dist[src] + weight < dist[dst]:
                dist[dst] = dist[src] + weight
                prev[dst] = src
                updated = True
        if not updated:
            break
    negative = []
    for src, dst, weight in parsed:
        if dist[src] + weight < dist[dst] - 1e-12:
            node = dst
            for _ in range(len(adjacency_nodes)):
                node = prev.get(node, node)
            cycle = [node]
            cursor = prev.get(node)
            while cursor is not None and cursor != node:
                cycle.append(cursor)
                cursor = prev.get(cursor)
            cycle.append(node)
            negative.append(list(reversed(cycle)))
    return {
        "distances": {k: (None if v == math.inf else v) for k, v in dist.items()},
        "has_negative_cycle": bool(negative),
        "negative_cycles": negative,
    }
