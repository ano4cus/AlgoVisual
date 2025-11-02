INFI = 99999
graph = {
    "Delhi": {"Patna": 1061, "Mumbai": 1450, "Hyderabad": 1707},
    "Bangalore": {"Mumbai": 993, "Chennai": 363,"Hyderabad": 575},
    "Chennai": {"Bangalore": 363,"Hyderabad": 629},
    "Kolkata":{"Hyderabad": 1490, "Patna": 582},
    "Mumbai": {"Delhi": 1450,"Bangalore": 993,"Hyderabad": 739},
    "Hyderabad": {"Delhi": 1707,"Bangalore": 575, "Chennai": 629, "Mumbai": 739, "Kolkata": 1490},
    "Patna": {"Delhi": 1061, "Kolkata": 582}
}

def solve(source, destination):
    visited = []
    distanceDS = {city: INFI for city in graph}
    route = {city: [] for city in graph}

    def Dijkstra(source, destination=None):
        if not visited:
            distanceDS[source] = 0

        visited.append(source)
        # Relax neighbors
        for city, dist in graph[source].items():
            if distanceDS[city] > distanceDS[source] + dist:
                distanceDS[city] = distanceDS[source] + dist
                route[city] = route[source] + [source]
        # Pick next unvisited node with min distance
        nearest = None
        minDist = INFI
        for city, dist in distanceDS.items():
            if city not in visited and dist < minDist:
                nearest, minDist = city, dist
        if nearest:
            Dijkstra(nearest, destination)

            
        return {
            "destinationDistance": distanceDS[destination],
            "bestRoute": route[destination] + [destination],
            "route": {city: path + [city] for city, path in route.items()},
            "sequence": visited,
            "distance": distanceDS
            }

    return(Dijkstra(source, destination))


# start = "Delhi"
# for key, value in solve(start, "Bangalore").items():
#     print(f"{key}: {value}\n")
