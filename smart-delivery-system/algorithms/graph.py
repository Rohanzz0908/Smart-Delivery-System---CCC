"""
GRAPH ALGORITHM — Dijkstra's Shortest Delivery Route

Finds the shortest path from Warehouse to Destination
through the city delivery network using Dijkstra's algorithm
with a min-heap priority queue.
"""

import heapq

from data import CITY_GRAPH
from utils import print_header, print_subheader, print_table


def dijkstra_shortest_path():
    print_header("GRAPH ALGORITHM — Dijkstra's Shortest Route")

    print("""
  ┌─────────────────────────────────────────────────────────┐
  │  PROBLEM: Find the shortest delivery route from         │
  │  Warehouse to Destination through the city network.     │
  │                                                         │
  │  APPROACH: Dijkstra's algorithm with min-heap.          │
  │                                                         │
  │  TIME COMPLEXITY: O((V+E) log V)   SPACE: O(V)        │
  └─────────────────────────────────────────────────────────┘""")

    # Show the graph
    print_subheader("City Delivery Network")
    print("""
              4           7
  Warehouse ───── Hub-A ───── Zone-1
      │    ╲     │  ╲         │  ╲
    8 │   3 ╲  6 │  3 ╲    2 │  5 ╲
      │      ╲   │    ╲     │    ╲
    Hub-B ──── Zone-2 ──── Zone-3   Destination
         4          3         6
  """)

    print_subheader("Adjacency List")
    for node, edges in CITY_GRAPH.items():
        neighbors = ", ".join(f"{n}({d}km)" for n, d in edges)
        print(f"  {node:15s} → {neighbors}")

    # Dijkstra's Algorithm
    source = "Warehouse"
    dist = {node: float('inf') for node in CITY_GRAPH}
    prev = {node: None for node in CITY_GRAPH}
    dist[source] = 0
    visited = set()
    heap = [(0, source)]

    print_subheader("Dijkstra's Execution")
    print(f"  {'Step':<6} {'Visit':<15} {'Distance':<10} {'Update Neighbors'}")
    print(f"  {'─'*6} {'─'*15} {'─'*10} {'─'*30}")

    step = 0
    while heap:
        d, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        step += 1

        updates = []
        for neighbor, weight in CITY_GRAPH[u]:
            if neighbor not in visited and dist[u] + weight < dist[neighbor]:
                dist[neighbor] = dist[u] + weight
                prev[neighbor] = u
                heapq.heappush(heap, (dist[neighbor], neighbor))
                updates.append(f"{neighbor}={dist[neighbor]}km")

        update_str = ", ".join(updates) if updates else "—"
        print(f"  {step:<6} {u:<15} {d:<10} {update_str}")

    # Reconstruct path
    path = []
    node = "Destination"
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()

    print_subheader("Shortest Distances from Warehouse")
    headers = ["City", "Distance (km)", "Via"]
    rows = [(city, dist[city], prev[city] or "—") for city in CITY_GRAPH]
    print_table(headers, rows)

    print_subheader("Optimal Delivery Route")
    route_str = " → ".join(path)
    print(f"  🚚 {route_str}")
    print(f"  📏 Total distance: {dist['Destination']} km")
