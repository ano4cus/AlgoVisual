from math import sqrt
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

cityCoordinates = {
  "Delhi": { "x": 245, "y": 231 },
  "Mumbai": { "x": 137, "y": 466 },
  "Patna": { "x": 446, "y": 305 },
  "Kolkata": { "x": 520, "y": 383 },
  "Hyderabad": { "x": 278, "y": 513 },
  "Bangalore": { "x": 252, "y": 622 },
  "Chennai": { "x": 315, "y": 622 }
};

def getAstar(source, destination):
    close = []
    g = {city: INFI for city in cityCoordinates.keys()}
    f = {city: INFI for city in cityCoordinates.keys()}
    route = {city: [] for city in cityCoordinates.keys()}

    destinCoords = cityCoordinates[destination]
    heuristic = { city: sqrt((coords["x"] - destinCoords["x"])**2 + (coords["y"] - destinCoords["y"])**2) 
                  for city, coords in cityCoordinates.items() }

    def aStar(source, destination):
        if not close:
            g[source] = 0
            f[source] = heuristic[source]
            route[source] = [source]

        close.append(source)

        for city, distance in graph[source].items():
            if f[city] > g[source] + distance + heuristic[city]:
                g[city] = g[source] + distance
                f[city] = g[city] + heuristic[city]
                route[city] = route[source] + [city]

        minDist = INFI
        nearest = None
        for city, fscore in f.items():
            if fscore < minDist and city not in close:
                minDist, nearest = fscore, city

        if nearest is not None and source != destination:
            return aStar(nearest, destination)

        return {
            "sequence": close,
            "g": g,
            "f": f,
            "bestRoute": route[destination],
            "route": route,
            "heuristic": heuristic
        }

    return aStar(source, destination)


# result = getAstar("Delhi", "Hyderabad")
# for key, value in result.items():
#     print(f"{key}:- {value} \n")