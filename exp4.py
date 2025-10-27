from queue import PriorityQueue

def a_star(graph, heuristics, start, goal):
    pq = PriorityQueue()
    pq.put((0, [start]))  # (f = g + h, path)
    g_costs = {start: 0}

    while not pq.empty():
        (f, path) = pq.get()
        node = path[-1]

        if node == goal:
            return path, g_costs[node]

        for neighbor, cost in graph[node].items():
            new_g = g_costs[node] + cost
            new_f = new_g + heuristics.get(neighbor, 0)

            if neighbor not in g_costs or new_g < g_costs[neighbor]:
                g_costs[neighbor] = new_g
                new_path = list(path)
                new_path.append(neighbor)
                pq.put((new_f, new_path))

    return None, float('inf')


# Example Graph (Weighted)
graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 3, 'E': 1},
    'C': {'F': 5},
    'D': {'G': 5},
    'E': {'G': 2},
    'F': {'G': 2},
    'G': {}
}

# Heuristic values (estimated distance to goal)
heuristics = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 1,
    'G': 0
}

# Driver Code
start = 'A'
goal = 'G'

path, cost = a_star(graph, heuristics, start, goal)
print("A* Path:", path)
print("Total Cost:", cost)