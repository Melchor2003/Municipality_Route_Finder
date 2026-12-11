"""
pathfinding.py - Route-finding algorithms

- bfs()      : fewest stops (ignores distance)
- dfs()      : a valid route, not necessarily the shortest
- dijkstra() : fewest meters (uses distance)

Every algorithm takes (graph, start, goal) and returns the route as a list
of location names, or None if no route exists.
"""

from collections import deque


def bfs(graph, start, goal):
    """
    Breadth-First Search.
    Explores the map level by level (all places 1 step away, then 2 steps,
    and so on) using a queue. The first time it reaches the goal, that route
    has the FEWEST connections possible.
    Returns the route as a list, or None if no route exists.
    """
    if start == goal:
        return [start]

    queue = deque([start])
    came_from = {start: None}          # also works as the "visited" set

    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in came_from:
                came_from[neighbor] = current
                if neighbor == goal:
                    return rebuild_route(came_from, goal)
                queue.append(neighbor)
    return None


def dfs(graph, start, goal):
    stack = [start]
    came_from = {start: None}
    visited = set()

    while stack:
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            return rebuild_route(came_from, goal)

        # Push neighbors in reverse so the alphabetically first one is explored first.
        for neighbor in reversed(graph[current]):
            if neighbor not in visited:
                came_from[neighbor] = current
                stack.append(neighbor)
    return None


def dijkstra(graph, start, goal):
    distance = {name: float("inf") for name in graph}
    distance[start] = 0
    came_from = {start: None}
    unvisited = set(graph)

    while unvisited:
        # Pick the unvisited place with the smallest known distance.
        current = min(unvisited, key=lambda name: (distance[name], name))
        if distance[current] == float("inf"):
            return None                     # the rest cannot be reached
        if current == goal:
            return rebuild_route(came_from, goal)
        unvisited.remove(current)

        for neighbor, meters in graph[current].items():
            new_distance = distance[current] + meters
            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                came_from[neighbor] = current
    return None


def route_distance(graph, route):
    """Total meters along a route."""
    return sum(graph[route[i]][route[i + 1]] for i in range(len(route) - 1))


def rebuild_route(came_from, goal):
    """Walk backwards from the goal to the start, then flip the list."""
    route = []
    node = goal
    while node is not None:
        route.append(node)
        node = came_from[node]
    route.reverse()
    return route


def is_valid_route(graph, route):
    """A route is valid if every pair of consecutive locations is connected."""
    return all(route[i + 1] in graph[route[i]] for i in range(len(route) - 1))
