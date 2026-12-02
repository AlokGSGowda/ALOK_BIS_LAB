import math
import random

random.seed(42)
cities = [(0, 0), (2, 6), (5, 2), (6, 6),
          (8, 3), (7, 0), (3, 1)]
n = len(cities)
ants, iterations = 7, 100
alpha, beta, rho = 1.0, 5.0, 0.5
D = [[math.dist(a, b) for b in cities] for a in cities]
tau = [[1.0] * n for _ in range(n)]
best_route, best_distance = None, float('inf')

for t in range(iterations):
    tours = []
    for ant in range(ants):
        start = ant % n
        route = [start]
        unvisited = set(range(n)) - {start}
        while unvisited:
            i = route[-1]
            choices = sorted(unvisited)
            weights = [tau[i][j] ** alpha * (1 / D[i][j]) ** beta
                       for j in choices]
            j = random.choices(choices, weights, k=1)[0]
            route.append(j)
            unvisited.remove(j)
        route.append(start)
        length = sum(D[i][j] for i, j in zip(route, route[1:]))
        tours.append((route, length))
        if length < best_distance:
            best_route, best_distance = route[:], length
    # Evaporate pheromones and reinforce all constructed tours.
    for i in range(n):
        for j in range(n):
            tau[i][j] *= 1 - rho
    for route, length in tours:
        for i, j in zip(route, route[1:]):
            tau[i][j] += 1 / length
            tau[j][i] += 1 / length

print('Number of ants:', ants)
print('Iterations:', iterations)
print('Best route:', ' -> '.join('ABCDEFG'[i] for i in best_route))
print('Best distance:', format(best_distance, '.3f'))
