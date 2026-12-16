
"""Perbandingan MST menggunakan A*, Prim, dan Kruskal
pada 5 titik geografis (B01 sampai B05).
"""

import heapq
import json
import sys

from backend.mst_algorithms import kruskal_mst, prim_mst


def astar_mst(nodes, weight, start):
    """Mencari MST menggunakan algoritma A*."""

    min_weight = {
        node: min(
            weight[node][other]
            for other in nodes if other != node
        )
        for node in nodes
    }

    def heuristic(state):
        remaining = [node for node in nodes if node not in state]
        return round(sum(min_weight[node] for node in remaining), 2)

    initial_state = frozenset([start])
    counter = 0

    priority_queue = [
        (heuristic(initial_state), counter, 0.0, initial_state, ())
    ]

    best_cost = {initial_state: 0.0}
    expanded = 0
    generated = 1
    trace = []

    while priority_queue:
        f, _, g, state, edges = heapq.heappop(priority_queue)

        if g > best_cost.get(state, float("inf")) + 1e-9:
            continue

        expanded += 1
        trace.append((expanded, sorted(state), g, heuristic(state), f))

        if len(state) == len(nodes):
            return g, edges, expanded, generated, trace

        for next_node in sorted(set(nodes) - state):
            closest_node = min(
                sorted(state),
                key=lambda node: weight[node][next_node]
            )

            edge_weight = weight[closest_node][next_node]
            next_state = state | {next_node}
            new_cost = round(g + edge_weight, 2)

            if new_cost < best_cost.get(next_state, float("inf")) - 1e-9:
                best_cost[next_state] = new_cost

                counter += 1
                generated += 1

                estimated_cost = round(
                    new_cost + heuristic(next_state), 2
                )

                new_edges = edges + (
                    (closest_node, next_node, edge_weight),
                )

                heapq.heappush(
                    priority_queue,
                    (
                        estimated_cost,
                        counter,
                        new_cost,
                        next_state,
                        new_edges
                    )
                )

    raise RuntimeError("Graf tidak terhubung.")


if __name__ == "__main__":

    # Membaca data geografis.
    with open("data/geographic_edges.json", "r") as file:
        raw_data = json.load(file)

    nodes = ["B01", "B02", "B03", "B04", "B05"]

    edges = [
        {
            "source": item["source"],
            "target": item["target"],
            "weight": round(item["weight_m"], 2)
        }
        for item in raw_data
        if item["source"] in nodes and item["target"] in nodes
    ]

    weight = {node: {} for node in nodes}

    for edge in edges:
        source = edge["source"]
        target = edge["target"]
        distance = edge["weight"]

        weight[source][target] = distance
        weight[target][source] = distance

    result_prim = prim_mst(nodes, edges, start_node="B01")
    result_kruskal = kruskal_mst(nodes, edges)

    astar_cost, astar_edges, expanded, generated, trace = astar_mst(
        nodes, weight, "B01"
    )

    assert abs(astar_cost - result_prim.total_weight) < 1e-6
    assert abs(result_prim.total_weight - result_kruskal.total_weight) < 1e-6

    print(f"Prim    : total = {result_prim.total_weight:.2f} m | ops = {result_prim.operations}")
    print(f"Kruskal : total = {result_kruskal.total_weight:.2f} m | ops = {result_kruskal.operations}")
    print(f"A* MST  : total = {astar_cost:.2f} m | expanded = {expanded}, generated = {generated}")

    print("\nSisi MST A*:")
    for source, target, distance in astar_edges:
        print(f"{source} - {target}: {distance:.2f} m")

    print("\nJejak ekspansi A*:")
    for step, state, g, h, f in trace:
        print(
            f"{step}. S={state}, "
            f"g={g:.2f}, h={h:.2f}, f={f:.2f}"
        )
