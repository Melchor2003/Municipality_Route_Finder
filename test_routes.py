"""
test_routes.py - Tests for the Route Finder.

"""

import sys

from graph import LOCATIONS, ROADS, build_graph
from pathfinding import bfs, dfs, dijkstra, route_distance, is_valid_route
from main import find_location

# The place that cannot be reached by road
UNREACHABLE = "Brgy Inuman"


def run_tests():
    graph = build_graph(LOCATIONS, ROADS)
    passed = 0
    failed = 0

    def check(description, condition):
        nonlocal passed, failed
        if condition:
            passed += 1
            print(f"  PASS  {description}")
        else:
            failed += 1
            print(f"  FAIL  {description}")

    print("Running tests...\n")

    # Graph requirements
    check("Graph has at least 15 locations", len(graph) >= 15)
    check("Every location except Brgy Inuman has at least one road",
          all(len(n) > 0 for name, n in graph.items() if name != UNREACHABLE))
    check("Brgy Inuman has no roads (not reachable by road)",
          len(graph[UNREACHABLE]) == 0)

    # Every pair of locations: both algorithms must return a valid route
    # that starts and ends at the right places.
    all_valid = True
    bfs_fewest_stops = True
    dijkstra_shortest = True
    reachable = [name for name in LOCATIONS if name != UNREACHABLE]
    for a in reachable:
        for b in reachable:
            r_bfs = bfs(graph, a, b)
            r_dfs = dfs(graph, a, b)
            r_dij = dijkstra(graph, a, b)
            for r in (r_bfs, r_dfs, r_dij):
                if r is None or r[0] != a or r[-1] != b or not is_valid_route(graph, r):
                    all_valid = False
            if not all_valid:
                continue
            if len(r_bfs) > min(len(r_dfs), len(r_dij)):
                bfs_fewest_stops = False
            if route_distance(graph, r_dij) > min(route_distance(graph, r_bfs),
                                                  route_distance(graph, r_dfs)):
                dijkstra_shortest = False
    check(f"BFS, DFS and Dijkstra return valid routes for all "
          f"{len(reachable) ** 2} pairs of reachable places", all_valid)
    check("BFS never uses more stops than DFS or Dijkstra", bfs_fewest_stops)
    check("Dijkstra never gives more meters than BFS or DFS", dijkstra_shortest)

    # Same start and destination
    check("Start equals destination returns a one-location route",
          bfs(graph, "Church", "Church") == ["Church"]
          and dfs(graph, "Church", "Church") == ["Church"]
          and dijkstra(graph, "Church", "Church") == ["Church"])

    # Brgy Inuman: no route to or from any other place, with any algorithm
    no_route_ok = all(
        algo(graph, UNREACHABLE, other) is None and algo(graph, other, UNREACHABLE) is None
        for algo in (bfs, dfs, dijkstra)
        for other in reachable
    )
    check("No route exists to or from Brgy Inuman (all 3 algorithms)", no_route_ok)

    # Unknown location handling
    check("Unknown name is rejected", find_location("Mall of Asia", LOCATIONS) is None)
    check("Out-of-range number is rejected", find_location("99", LOCATIONS) is None)
    check("Name matching ignores case",
          find_location("municipal hall", LOCATIONS) == "Municipal Hall")
    check("Number selection works", find_location("1", LOCATIONS) == "CDLN")

    # No-route case: the real map is fully connected, so we test with a
    # small graph that has a location with no roads to it.
    test_graph = build_graph(["A", "B", "C", "Isolated"],
                             [("A", "B", 10), ("B", "C", 10)])
    check("BFS returns None when no route exists",
          bfs(test_graph, "A", "Isolated") is None)
    check("DFS returns None when no route exists",
          dfs(test_graph, "A", "Isolated") is None)
    check("Dijkstra returns None when no route exists",
          dijkstra(test_graph, "A", "Isolated") is None)

    # Example outputs for the README
    print("\nSample routes:")
    for a, b in [("CDLN", "Long Bridge"), ("TESDA", "Elementary Central"),
                 ("Riveryard", "CDLN"), ("Markets", UNREACHABLE)]:
        for label, algo in (("BFS", bfs), ("DFS", dfs), ("Dijkstra", dijkstra)):
            r = algo(graph, a, b)
            if r is None:
                print(f"  {label:<8} {a} -> {b}: No route exists")
            else:
                print(f"  {label:<8} {a} -> {b}: " + " -> ".join(r)
                      + f"  [{len(r) - 1} steps, {route_distance(graph, r)} m]")
        print()

    print(f"\n{passed} passed, {failed} failed")
    return failed == 0


if __name__ == "__main__":
    sys.exit(0 if run_tests() else 1)
