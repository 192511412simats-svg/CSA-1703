
colors = ['Red', 'Green', 'Blue']

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

color = {}

def map_coloring(region):
    if region == len(graph):
        return True

    node = list(graph.keys())[region]

    for c in colors:
        if all(color.get(n) != c for n in graph[node]):
            color[node] = c

            if map_coloring(region + 1):
                return True

            del color[node]

    return False

if map_coloring(0):
    print("Map Coloring Solution:")
    print(color)
else:
    print("No solution exists")
