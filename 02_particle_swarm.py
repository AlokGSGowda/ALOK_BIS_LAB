import random

random.seed(42)
N, T = 20, 50
low, high = -10, 10
c1, c2 = 1.5, 1.5

def fitness(x):
    return x ** 2

x = [random.uniform(low, high) for _ in range(N)]
v = [random.uniform(-1, 1) for _ in range(N)]
pbest = x[:]
gbest = min(pbest, key=fitness)

for t in range(T):
    for i in range(N):
        r1, r2 = random.random(), random.random()
        # Velocity and position updates from the notebook.
        v[i] = (v[i] + c1 * r1 * (pbest[i] - x[i])
                + c2 * r2 * (gbest - x[i]))
        x[i] = max(low, min(high, x[i] + v[i]))
        if fitness(x[i]) < fitness(pbest[i]):
            pbest[i] = x[i]
        if fitness(pbest[i]) < fitness(gbest):
            gbest = pbest[i]

print('Number of particles:', N)
print('Iterations:', T)
print('Best solution:', format(gbest, '.8f'))
print('Minimum fitness:', format(fitness(gbest), '.10g'))
