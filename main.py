"""
Municipality Route Finder - Las Navas, Northern Samar
=====================================================

"""

from graph import LOCATIONS, ROADS, build_graph
from pathfinding import bfs, dfs, dijkstra, route_distance


ALGORITHMS = {
    "1": ("BFS (Breadth-First Search)", bfs),
    "2": ("DFS (Depth-First Search)", dfs),
    "3": ("Dijkstra (Shortest Distance)", dijkstra),
}


# ---------------------------------------------------------------------------
# 3. USER INTERACTION
# ---------------------------------------------------------------------------

def show_locations(locations):
    print("\nAvailable locations:")
    for i, name in enumerate(locations, start=1):
        print(f"  {i:>2}. {name}")


def find_location(user_text, locations):
    """
    Accepts a number from the list or a name (not case-sensitive).
    Returns the exact location name, or None if it is unknown.
    """
    text = user_text.strip()
    if text.isdigit():
        index = int(text)
        if 1 <= index <= len(locations):
            return locations[index - 1]
        return None
    for name in locations:
        if name.lower() == text.lower():
            return name
    return None


def ask_location(prompt, locations):
    """Keep asking until the user types a known location."""
    while True:
        answer = input(prompt)
        name = find_location(answer, locations)
        if name:
            return name
        print(f'  Unknown location: "{answer.strip()}". '
              "Type a number or a name from the list.")


def ask_algorithm():
    print("\nChoose an algorithm:")
    for key, (label, _) in ALGORITHMS.items():
        print(f"  {key}. {label}")
    while True:
        choice = input("> ").strip()
        if choice in ALGORITHMS:
            return ALGORITHMS[choice]
        print("  Invalid choice. Please type 1, 2 or 3.")


def print_route(graph, route, start, goal):
    if route is None:
        print(f"\nNo route exists between {start} and {goal}.")
        return
    print("\nRoute found:")
    print("  " + " -> ".join(route))
    print("\n  Step-by-step:")
    for i in range(len(route) - 1):
        a, b = route[i], route[i + 1]
        print(f"    {a} -> {b}: {graph[a][b]} m")
    meters = route_distance(graph, route)
    print(f"\n  Total: {len(route) - 1} connection(s), {meters} m "
          f"({meters / 1000:.2f} km)")


def main():
    graph = build_graph(LOCATIONS, ROADS)

    print("=" * 55)
    print("  MUNICIPALITY ROUTE FINDER - LAS NAVAS, NORTHERN SAMAR")
    print("=" * 55)

    while True:
        show_locations(LOCATIONS)
        start = ask_location("\nStarting point: ", LOCATIONS)
        goal = ask_location("Destination: ", LOCATIONS)
        label, algorithm = ask_algorithm()

        print(f"\nRunning {label} from {start} to {goal}...")
        route = algorithm(graph, start, goal)
        print_route(graph, route, start, goal)

        again = input("\nFind another route? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the Route Finder. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
