from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}

queue = deque(["A"])
visited = []

while queue:
    node = queue.popleft()

    if node not in visited:
        visited.append(node)

        for neighbour in graph[node]:
            queue.append(neighbour)

print(visited)