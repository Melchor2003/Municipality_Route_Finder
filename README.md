# Municipality Route Finder: Las Navas, Northern Samar

A console program that models the town center (Poblacion) of **Las Navas, Northern Samar** as a graph. The user picks a **starting point**, a **destination** and a **pathfinding algorithm**, and the program prints the route and its total distance.

---

## Team Members

| Member | Role | File |
|---|---|---|
| _Anaviso, Klitz S._ | Map research and graph data | `graph.py` |
| _Morada, Melchor Jr. M._ | Pathfinding algorithms | `pathfinding.py` |
| _Saliva, Leonila Margarette L._ | Menu, user input and error handling | `main.py` |
| _Turcido, Jaquelyn L._ | Testing, documentation and repository | `test_routes.py`, `README.md` |

---

## Features

- A map of **15 real locations** in Las Navas, connected by **20 two-way roads** with distances in meters
- **Three algorithms:** BFS (fewest stops), DFS (any valid route) and Dijkstra (shortest distance)
- **Flexible input:** type a location's number or its name (not case-sensitive)
- **Step-by-step output** that shows the distance of each part of the route and the total in meters and kilometers
- **Error handling** for unknown locations, invalid menu choices and destinations that can't be reached
- **Built-in tests** covering every start and destination pair

---

## Requirements

- Python **3.8 or newer**
- No extra packages are needed. The program uses only the Python standard library.

---

## How to Run

1. Download or clone this repository. Keep all four `.py` files in the **same folder**.
2. Open a terminal in that folder.
3. Start the program:

```bash
python main.py
```

4. Run the tests:

```bash
python test_routes.py
```

---

## Project Structure

```
las_navas_route_finder/
├── main.py           # Starts the program: menu, input, output
├── graph.py          # Locations, roads, distances and build_graph()
├── pathfinding.py    # BFS, DFS and Dijkstra
├── test_routes.py    # Tests and sample routes
└── README.md
```

`main.py` uses `graph.py` and `pathfinding.py`. `test_routes.py` uses all three.

---

## The Map

### Area Modeled

The Poblacion (town center) of Las Navas, Northern Samar, Philippines. Each location was matched to a place on Google Maps:

| # | Location | Google Maps Place |
|---|---|---|
| 1 | CDLN | Colegio de las Navas |
| 2 | Riveryard | The River Yards |
| 3 | Brgy Inuman | Barangay Inuman (**not reachable by road**) |
| 4 | Church | Our Lady's Nativity Parish Church |
| 5 | Municipal Hall | Las Navas Municipal Hall |
| 6 | Las Navas National School | High school near Las Navas Bridge |
| 7 | TESDA | Las Navas TESDA |
| 8 | Elementary Central | Las Navas I Central School |
| 9 | JMtan Market | JM Tan Building, 7th Street |
| 10 | Cloudmart | Cloud Mart Wholesale and Retail |
| 11 | Coliseum | Las Navas Sports Complex |
| 12 | Terminal | D' Turbanada Transport terminal |
| 13 | Markets | Las Navas New Public Market |
| 14 | Hospital | RHU Las Navas (Rural Health Unit) |
| 15 | Long Bridge | Las Navas Bridge |

### Roads and Distances

| Road | Distance (m) |
|---|---|
| Church – Municipal Hall | 38 |
| Church – Riveryard | 96 |
| Municipal Hall – Riveryard | 93 |
| Municipal Hall – Cloudmart | 148 |
| Church – Terminal | 157 |
| Municipal Hall – Elementary Central | 167 |
| Riveryard – Elementary Central | 192 |
| Cloudmart – Markets | 46 |
| Cloudmart – Terminal | 54 |
| Terminal – Markets | 42 |
| Markets – JMtan Market | 61 |
| Cloudmart – Coliseum | 107 |
| Coliseum – CDLN | 86 |
| CDLN – JMtan Market | 126 |
| Coliseum – Elementary Central | 223 |
| Terminal – Hospital | 102 |
| Hospital – TESDA | 320 |
| TESDA – Long Bridge | 167 |
| TESDA – Las Navas National School | 179 |
| Long Bridge – Las Navas National School | 120 |

### Assumptions

1. **Each location is one point (node).** The map is simplified to the 15 places above.
2. **Roads are two-way.** Every road can be traveled in both directions, so the graph is **undirected**.
3. **Distances are straight-line measurements** between each place's Google Maps coordinates, rounded to the nearest meter. Real walking or driving distances are slightly longer because roads curve.
4. **Brgy Inuman cannot be reached by road**, so it has no connections in the graph. It shows how the program handles a destination with no route.
5. **BFS and DFS ignore distance** and count every road as one step. **Dijkstra uses distance.**

---

## How the Graph Is Stored

The map is stored as a **weighted adjacency list**: a Python dictionary where each location maps to its neighbors and the distance to each one.

```python
graph = {
    "Church":         {"Municipal Hall": 38, "Riveryard": 96, "Terminal": 157},
    "Municipal Hall": {"Church": 38, "Cloudmart": 148, "Elementary Central": 167, "Riveryard": 93},
    "Brgy Inuman":    {},          # no roads
    ...
}
```

`build_graph()` in `graph.py` creates it from the `ROADS` list. Each road is added in **both directions**.

**Why an adjacency list?** Each place connects to only a few others. An adjacency list stores only the roads that exist, which saves memory, and it makes listing a place's neighbors fast. Both qualities suit a town map.

---

## Algorithms

All three are in `pathfinding.py`. Each one takes `(graph, start, goal)` and returns the route as a list of names, or `None` if no route exists.

### 1. BFS (Breadth-First Search): Fewest Stops

- Uses a **queue** (first in, first out).
- Checks every place **1 road away**, then every place **2 roads away**, and so on.
- The first time it reaches the destination, that route has the **fewest stops possible**.
- Ignores distance, so the fewest stops is not always the fewest meters.

### 2. DFS (Depth-First Search): Any Valid Route

- Uses a **stack** (last in, first out).
- Follows one road **as far as it can go**, then backs up and tries another.
- Always finds a route if one exists, but the route is **often longer** than necessary.

### 3. Dijkstra's Algorithm: Shortest Distance

- Keeps track of the **shortest known distance** from the start to every place.
- Always visits next the unvisited place with the **smallest total distance**, then updates its neighbors if a shorter way through it is found.
- When it reaches the destination, the route has the **fewest meters possible**.
- To keep the code simple, it picks the closest place with `min()` instead of a priority queue. That is fast enough for a small map.

### Rebuilding the Route

All three algorithms record **where each place was reached from** (`came_from`). Once the destination is found, `rebuild_route()` walks backward from the destination to the start and then reverses the list.

### Comparison

| | BFS | DFS | Dijkstra |
|---|---|---|---|
| Data structure | Queue | Stack | Distance table |
| Uses distance? | No | No | Yes |
| Guarantees | Fewest stops | A valid route | Fewest meters |

---

## Sample Output

### Successful Route (Dijkstra)

```
Starting point: riveryard
Destination: cdln

Choose an algorithm:
  1. BFS (Breadth-First Search)
  2. DFS (Depth-First Search)
  3. Dijkstra (Shortest Distance)
> 3

Running Dijkstra (Shortest Distance) from Riveryard to CDLN...

Route found:
  Riveryard -> Municipal Hall -> Cloudmart -> Coliseum -> CDLN

  Step-by-step:
    Riveryard -> Municipal Hall: 93 m
    Municipal Hall -> Cloudmart: 148 m
    Cloudmart -> Coliseum: 107 m
    Coliseum -> CDLN: 86 m

  Total: 4 connection(s), 434 m (0.43 km)
```

### Same Trip, Three Algorithms

| Algorithm | Riveryard → CDLN | Stops | Distance |
|---|---|---|---|
| BFS | Riveryard → Elementary Central → Coliseum → CDLN | **3** | 501 m |
| DFS | Riveryard → Church → Municipal Hall → Cloudmart → Coliseum → CDLN | 5 | 475 m |
| Dijkstra | Riveryard → Municipal Hall → Cloudmart → Coliseum → CDLN | 4 | **434 m** |

BFS finds the fewest stops, and Dijkstra finds the shortest distance. They are not always the same route.

### No Route

```
Running Dijkstra (Shortest Distance) from Markets to Brgy Inuman...

No route exists between Markets and Brgy Inuman.
```

### Invalid Input

```
Starting point: Mall of Asia
  Unknown location: "Mall of Asia". Type a number or a name from the list.
```

```
> 5
  Invalid choice. Please type 1, 2 or 3.
```

---

## Testing

Run `python test_routes.py`. The program checks:

| Test | What It Checks |
|---|---|
| Graph size | The map has at least 15 locations |
| Connections | Every location except Brgy Inuman has at least one road |
| Unreachable place | Brgy Inuman has no roads |
| All pairs | BFS, DFS and Dijkstra return a valid route for all **196** pairs of reachable places: it starts and ends at the right places, and every step uses a real road |
| BFS is optimal | BFS never uses more stops than DFS or Dijkstra |
| Dijkstra is optimal | Dijkstra never gives more meters than BFS or DFS |
| Same start and end | Returns a route with one location |
| No route | All three algorithms return "no route" to and from Brgy Inuman, and on a small test graph |
| Input handling | Unknown names and out-of-range numbers are rejected, names ignore capital letters, and number selection works |

**Result:**

```
15 passed, 0 failed
```

---

## Limitations and Future Improvements

- All roads are treated as two-way. One-way streets could be added as a directed graph.
- The map covers only the town center. More barangays could be added to `graph.py` without changing the other files.
- A graphical map could replace the text interface.

---

## Contributions

See [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) for the detailed work of each member.
