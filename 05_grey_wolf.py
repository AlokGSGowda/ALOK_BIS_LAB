import random

random.seed(42)
num_wolves, dim, iterations = 5, 2, 100
lb, ub = -10, 10

def fitness(x):
    return sum(v * v for v in x)

wolves = [[random.uniform(lb, ub) for _ in range(dim)]
          for _ in range(num_wolves)]
best = min(wolves, key=fitness)[:]

for t in range(iterations):
    wolves.sort(key=fitness)
    alpha, beta, delta = wolves[:3]
    a = 2 - 2 * t / iterations
    updated = []
    for wolf in wolves:
        position = []
        for d in range(dim):
            candidates = []
            for leader in (alpha, beta, delta):
                r1, r2 = random.random(), random.random()
                A = 2 * a * r1 - a
                C = 2 * r2
                D = abs(C * leader[d] - wolf[d])
                candidates.append(leader[d] - A * D)
            value = sum(candidates) / 3
            position.append(max(lb, min(ub, value)))
        updated.append(position)
    wolves = updated
    candidate = min(wolves, key=fitness)
    if fitness(candidate) < fitness(best):
        best = candidate[:]

print('Number of wolves:', num_wolves)
print('Dimensions:', dim)
print('Iterations:', iterations)
print('Best solution:', [float(format(v, '.8g')) for v in best])
print('Best fitness:', format(fitness(best), '.10g'))
