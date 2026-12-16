

LOCATIONS = [
    "CDLN",
    "Riveryard",
    "Brgy Inuman",
    "Church",
    "Municipal Hall",
    "Las Navas National School",
    "TESDA",
    "Elementary Central",
    "JMtan Market",
    "Cloudmart",
    "Coliseum",
    "Terminal",
    "Markets",
    "Hospital",
    "Long Bridge",
]

ROADS = [
    # West side: Church / Municipal Hall / Riveryard / Elementary Central
    ("Church", "Municipal Hall", 38),
    ("Church", "Riveryard", 96),
    ("Municipal Hall", "Riveryard", 93),
    ("Municipal Hall", "Cloudmart", 148),
    ("Church", "Terminal", 157),
    ("Municipal Hall", "Elementary Central", 167),
    ("Riveryard", "Elementary Central", 192),

    # Market area
    ("Cloudmart", "Markets", 46),
    ("Cloudmart", "Terminal", 54),
    ("Terminal", "Markets", 42),
    ("Markets", "JMtan Market", 61),

    # South side: Coliseum / CDLN
    ("Cloudmart", "Coliseum", 107),
    ("Coliseum", "CDLN", 86),
    ("CDLN", "JMtan Market", 126),
    ("Coliseum", "Elementary Central", 223),

    # North side: Hospital, TESDA, the school and Long Bridge
    ("Terminal", "Hospital", 102),
    ("Hospital", "TESDA", 320),
    ("TESDA", "Long Bridge", 167),
    ("TESDA", "Las Navas National School", 179),
    ("Long Bridge", "Las Navas National School", 120),
]


def build_graph(locations, roads):
    """
    Build a weighted adjacency list:
        {location: {neighbor: distance_in_meters, ...}}
    """
    graph = {name: {} for name in locations}
    for a, b, meters in roads:
        if a not in graph or b not in graph:
            raise ValueError(f"Road uses an unknown location: {a} - {b}")
        graph[a][b] = meters
        graph[b][a] = meters
    # Sort neighbors so results are the same every time the program runs.
    return {name: dict(sorted(nbrs.items())) for name, nbrs in graph.items()}
