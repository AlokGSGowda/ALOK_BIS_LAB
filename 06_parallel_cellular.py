import random
from concurrent.futures import ThreadPoolExecutor

random.seed(42)
size, iterations = 3, 50
low, high = -5, 5

def fitness(p):
    return sum(x * x for x in p)

cells = [[random.uniform(low, high) for _ in range(2)]
         for _ in range(size * size)]

def update(i, snapshot, rate, noise):
    r, c = divmod(i, size)
    # Four adjacent cells, with wrap-around boundaries.
    neighbors = [i, ((r-1) % size)*size+c,
                 ((r+1) % size)*size+c,
                 r*size+(c-1) % size, r*size+(c+1) % size]
    best = min((snapshot[j] for j in neighbors), key=fitness)
    old = snapshot[i]
    candidate = [max(low, min(high, x + rate*(b-x) + e))
                 for x, b, e in zip(old, best, noise)]
    return candidate if fitness(candidate) < fitness(old) else old

with ThreadPoolExecutor(max_workers=9) as pool:
    for t in range(iterations):
        snapshot = [p[:] for p in cells]
        rates = [random.random() for _ in cells]
        scale = 0.3 * (1 - t / iterations)
        noise = [[random.gauss(0, scale) for _ in range(2)]
                 for _ in cells]
        jobs = [pool.submit(update, i, snapshot, rates[i], noise[i])
                for i in range(len(cells))]
        cells = [job.result() for job in jobs]

best = min(cells, key=fitness)
print('Number of cells:', len(cells))
print('Number of iterations:', iterations)
print('Best position:', [round(v, 8) for v in best])
print('Minimum fitness value:', format(fitness(best), '.10g'))
